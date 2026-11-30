"""Write the deck in the Engrami format (`engrami/1`), from the same pieces as the Anki package.

The notes, their GUIDs, the notetype (id, name, fields, template, CSS), the theme decks and
the map files are those of `build.build`: a learner who installed the `.apkg` keeps every card
and its review history when the Engrami add-on takes the deck over (it recognizes the notes by
GUID and the notetype by its Anki id).
"""

from __future__ import annotations

import hashlib
import html
import json
import os
import shutil
from pathlib import Path

from french_geography.build import map_field, note_guid, references_html, template_html
from french_geography.cartography.shared import maps
from french_geography.distribution import THEME_KEYS, load_registry
from french_geography.locales import load_locale
from french_geography.project import Project

DECK_ID = "french-geography"
HOMEPAGE = "https://github.com/NayanChauveau/anki-deck-french-geography"
LICENSE = "CC-BY-SA-4.0"
ICON = "🗺️"
FIELDS = ["NoteId", "Question", "MapFront", "Answer", "MapBack", "Explanation", "Sources"]
DESCRIPTIONS = {
    "fr": "Géographie de la France sur carte : fleuves, départements, régions, villes, relief, "
    "lacs, littoral, outre-mer, parcs et rues.",
    "en": "Geography of France on the map: rivers, departments, regions, cities, landforms, "
    "lakes, coasts, overseas territories, parks and streets.",
}


def compiled_deck(
    project: Project, *, language: str, version: str
) -> tuple[dict[str, object], list[Path]]:
    """The `engrami/1` deck and the media files it lists."""
    from french_geography.languages import localize

    locale = load_locale(project.root, language)
    project = localize(project, language)
    ui = locale.text.ui
    media_dir = project.root / "build/media"
    manifest = maps(project, media_dir)
    templates = project.root / "templates/anki"
    themes = {theme: locale.text.themes[key] for theme, key in THEME_KEYS.items()}
    roots = {theme.name.split("::", 1)[0] for theme in themes.values()}
    if len(roots) != 1:
        raise ValueError(f"theme decks do not share one root deck: {sorted(roots)}")
    root = roots.pop()
    notes: list[dict[str, object]] = []
    media: set[Path] = set()
    for card in project.cards:
        records = {side: manifest[card.id][side] for side in ("front", "back")}
        media.update(media_dir / r["shared_svg"] for r in records.values() if r)
        front, back = (
            map_field(project, card, record, locale, side=side) for side, record in records.items()
        )
        theme = themes[card.theme]
        values = [
            card.id,
            html.escape(card.question),
            front,
            html.escape(card.answer),
            back,
            html.escape(card.explanation),
            references_html(card.references),
        ]
        notes.append(
            {
                "guid": note_guid(card.id, language, definition=locale.export),
                "notetype": "map",
                "deck": theme.name.split("::", 1)[1] if "::" in theme.name else "",
                "fields": dict(zip(FIELDS, values, strict=True)),
                "tags": [
                    "french-geography",
                    f"language::{language}",
                    f"theme::{theme.tag}",
                    f"direction::{card.direction}",
                    f"id::{card.id}",
                ],
            }
        )
    files = sorted(media)
    deck = {
        "format": "engrami/1",
        "deck": {
            "id": DECK_ID,
            "edition": language,
            "name": root,
            "description": DESCRIPTIONS.get(language, DESCRIPTIONS["en"]),
            "language": [language],
            "icon": ICON,
            "homepage": HOMEPAGE,
            "license": LICENSE,
            "version": version,
            "generator": "french-geography",
        },
        "notetypes": [
            {
                "id": "map",
                "anki_id": locale.export["model_id"],
                "name": ui["model_name"],
                "kind": "standard",
                "fields": FIELDS,
                "templates": [
                    {
                        "name": ui["template_name"],
                        "front": template_html(templates / "front.html", locale),
                        "back": template_html(templates / "back.html", locale),
                    }
                ],
                "css": (templates / "style.css").read_text(),
            }
        ],
        "notes": notes,
        "media": [
            {
                "filename": f.name,
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                "size": f.stat().st_size,
            }
            for f in files
        ],
    }
    return deck, files


def write_engrami(project: Project, out_dir: Path, *, language: str, version: str) -> Path:
    """Write `<out_dir>/<language>/deck.json` and its `media/` folder; return the deck path."""
    deck, files = compiled_deck(project, language=language, version=version)
    edition = out_dir / language
    if edition.exists():
        shutil.rmtree(edition)
    (edition / "media").mkdir(parents=True)
    for f in files:
        shutil.copyfile(f, edition / "media" / f.name)
    path = edition / "deck.json"
    path.write_text(json.dumps(deck, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return path


def build_engrami(project: Project, out_dir: Path, language: str = "all") -> list[Path]:
    """Every registered edition (or one), versioned by ENGRAMI_VERSION (set by CI), else "local"."""
    languages = tuple(load_registry(project.root)) if language == "all" else (language,)
    version = os.environ.get("ENGRAMI_VERSION") or "local"
    return [write_engrami(project, out_dir, language=item, version=version) for item in languages]
