# French Geography — Anki

[![Follow on Engrami](https://engrami.app/badge/nayan/french-geography.svg)](https://engrami.app/en/d/nayan/french-geography)

Learn to place French rivers, departments, cities and landscapes on a map — and
remember them with Anki. **Over 1,000 cards**, available as complete English and
French editions, with maps included in every package.

**Install it and keep it up to date with [Engrami](https://engrami.app/en/d/nayan/french-geography)**:
the Engrami add-on follows the deck and brings each new version into Anki, note by note.

## What you’ll learn

- **Departments:** locate a department from its name, or recall its name and code from a map.
- **Regions and cities:** place them on a map and learn their administrative relationships and capitals.
- **Rivers and lakes:** recognize 67 rivers, including Loire, Rhône, Saône and Garonne tributaries
  and the Gironde estuary, and learn which river each one flows into.
- **Landscapes:** locate 49 mountain areas, from the Alps and Massif Central to the Morvan,
  Forez, Vercors, Montagne Noire, Corbières, Côte d’Or and Montagne de Reims, and identify
  landmark peaks.
- **Coasts, overseas France and national parks:** build a broader picture of French geography.
- **Marseille streets:** find 300 main Marseille streets on a zoomable map, and name a highlighted one.

The deck is split into ten themed subdecks, so you can start with one subject.
Map cards use highlighted features and uncluttered backgrounds; explanations and
sources appear below the images. Questions run in both directions where useful,
so you practise finding a place as well as naming it.

Choose the language you want to study in. Both editions cover the same geography;
they can also coexist in one Anki collection.

## Install with Engrami

1. In Anki, choose **Tools → Add-ons → Get Add-ons**, paste the code of the
   [Engrami add-on](https://ankiweb.net/shared/info/33416300), **`33416300`**,
   then restart Anki.
2. Open the deck’s [page on Engrami](https://engrami.app/en/d/nayan/french-geography) and
   follow it. Or, in Anki, open **Tools → Engrami → Add**, paste
   `https://github.com/NayanChauveau/anki-deck-french-geography`, and choose the English or
   French edition.

Each push to `main` publishes a new version on Engrami. In **Tools → Engrami**, **Check**
looks for updates and **Apply** brings them in. The deck keeps stable note identities, so
existing notes are updated and your review history stays.

## Sources and coverage

Maps use Natural Earth, IGN/OFB/Sandre BD TOPAGE, OpenStreetMap (Marseille streets) and official French administrative
and national park data. Sources are linked on the cards; dataset versions,
licences and transformations are recorded in [the source registry](geo/sources.yml).
Schematic relief boundaries are identified in the explanations.

This is a growing learning deck, with a selection of geographic features rather
than an exhaustive atlas. Each version on Engrami reflects the `main` branch at the time it
was published.

## Contribute

Found a misplaced feature, an unclear question or a translation to improve?
[Open an issue](https://github.com/NayanChauveau/anki-deck-french-geography/issues)
with the place, edition and correction you suggest. Factual corrections are most
useful with a source. Content, translation and code contributions are welcome.

To build locally, install Python 3.12+, [uv](https://docs.astral.sh/uv/) and Make:

```sh
uv sync --frozen --extra dev
make check
make build
make preview
```

`make build` creates both language packages in `dist/`.
`make preview` creates a French card gallery at `build/preview/index.html`.
Serve it with `python3 -m http.server 8000 --bind 127.0.0.1 --directory build/preview`
and open `http://127.0.0.1:8000/`; shared SVG maps require HTTP.
Packages use shared SVGs instead of individual PNG maps (about 2.4 MB per edition).
Normal builds use pinned local geographic inputs and need no geographic downloads.

Editorial content lives in `catalog/`, generation rules in `cards/`, translations
in `locales/`, and prepared geography in `geo/features/`. To learn how to extend
the deck, see [cartography](docs/CARTOGRAPHY.md),
[localization](docs/LOCALIZATION.md), [stable Anki IDs](docs/ANKI_IDS.md) and the
[roadmap](docs/ROADMAP.md).

## Licence

Each geographic dataset keeps its own licence, recorded with its source and changes in
[the source registry](geo/sources.yml); each card lists its sources on the back.
The bundled Noto Sans font is under the [SIL Open Font License 1.1](assets/fonts/README.md).
A licence for the code and editorial content has not been chosen yet
(see the [roadmap](docs/ROADMAP.md)).
