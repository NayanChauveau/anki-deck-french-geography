"""The Engrami output carries the exact identity of the Anki package (history is kept)."""

from pathlib import Path

import pytest

from french_geography.build import note_guid
from french_geography.engrami import compiled_deck
from french_geography.locales import load_locale
from french_geography.project import load

ROOT = Path(__file__).resolve().parents[1]


def test_same_identity_as_the_package_and_valid():
    project = load(ROOT)
    deck, files = compiled_deck(project, language="fr", version="test")
    locale = load_locale(ROOT, "fr")
    assert [n["guid"] for n in deck["notes"]] == [
        note_guid(card.id, "fr", definition=locale.export) for card in project.cards
    ]
    (notetype,) = deck["notetypes"]
    assert notetype["anki_id"] == locale.export["model_id"]
    assert notetype["name"] == locale.text.ui["model_name"]
    assert deck["deck"]["name"] == "Géographie française"
    assert {m["filename"] for m in deck["media"]} == {f.name for f in files}
    check = pytest.importorskip("engrami.format", reason="engrami library (dev extra)")
    assert check.check_deck(deck) == []
