# Departments: name, number and position

The catalogue `catalog/departments.yml` contains 101 objects (96 in metropolitan France and the
five DROM of the reference data). Each object has a geographic identifier,
a **text** department code, a name and, when needed, a specific view.
The geometry is kept separately, in `geo/features/departments.geojson`, under the same ID.
Codes keep their leading zeros (`01`), their letters (`2A`, `2B`) and the three
overseas digits (`971`, `972`, `973`, `974`, `976`).

`cards/departments.yml` defines a single rule. The three active directions are:

| Direction | Front | Back |
| --- | --- | --- |
| `name-map` | Name and map with no highlight | Department area highlighted |
| `map-name` | Highlighted area, with no name or code | Department name |
| `map-code` | Same highlighted area, with no name or code | Name and department code |

The first direction is reviewed by placing the area mentally or pointing at it, then
comparing with the back. There is no interactive click and no automatic grading.
The other two directions are free recall, with Anki's usual grading.
The map on the back of all three directions keeps the same framing as the front.

This produces **303 notes/cards**, under `Géographie française::Départements`.
The 18 hydrography cards stay in their original sub-deck.
The tags `direction::name-map`, `direction::map-name` and `direction::map-code`
let you work on one particular direction.

Three more directions are implemented but disabled: `name-code`,
`code-name`, `code-map`. To enable them, add them to `directions` in the rule.
The first two are text-only: no image is generated or embedded for them.
The name and code must be entered only once, in the catalogue.

## Views and legibility

Department cards show the department boundaries, without the river
network. River cards keep their hydrographic background without
the departments. Only one target is highlighted, and no name or number is drawn
on the question images.

The metropolitan view is shared. Paris and the petite couronne (inner ring) use an
Île-de-France framing with a metropolitan inset. The five DROM share the `world` map, with no zoom or inset.
Overseas outlines stay at their real coordinates so that learners pick up
their position in the world.

## Data and reproduction

Source: Etalab / data.gouv.fr, **Contours administratifs, millésime 2025, 1000m**,
derived from IGN Admin Express for the departments. The dataset page states the licence
[ODbL 1.0](https://www.data.gouv.fr/datasets/contours-administratifs).
The dated URL, the upstream and local hashes, and the changes are kept
in `geo/sources.yml`. The derived database is distributed in the repository, under this
licence; the Anki cards and the gallery show the Etalab / IGN attribution and the licence
link below the image, outside the SVG/PNG.

The upstream file also includes overseas collectivities (collectivités d’outre-mer), excluded from this
department series. Invalid polygons are repaired with `make_valid`; the
linear leftovers of collapse are discarded. No further simplification
is applied. Kilometre-level outlines are used for teaching orientation.

To reproduce the preparation, explicitly download the upstream file from the
registry, check its `upstream_sha256` hash, then run:

```sh
uv run --frozen python scripts/prepare_departments.py /chemin/departements-1000m.geojson
make check preview build
```

The script prepares the geometries, extracts the catalogue of names/codes and updates
the registry. Review any view choices after this operation.
The ordinary build uses only local files.

Anki identifiers are derived from the rule, the code and the direction, for example
`fr-geo-departements-01-map-code`. Changing a question or a framing does not change them.

## Learning order

Departments are sorted by code, with 2A/2B between 19 and 21, then grouped in
batches of `batch_size: 10`. For the same ten departments, generation produces
10 « Où se situe… » (Where is…) cards, then 10 cards asking for the name, then 10 asking for the
number, before moving on to the next ten. The last batch contains one department.
The package assigns increasing positions to new cards in each
sub-deck. Note identifiers stay independent of this order.

Anki must show new cards in order of their position, without random
draws. A re-import updates the texts but may keep the positions
of cards already present: reposition them in the Anki browser if needed.
Reviews already scheduled remain governed by the scheduler.
