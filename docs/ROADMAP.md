# Ultimate French Geography — roadmap

Reference document for the progress of the content and the engine.
Updated: 21 October 2026.

Checked boxes describe features that are implemented or checks that were carried out.
The other items are future work, with no announced delivery date.
The lists of objects below are candidate selections to be validated, not
inventories already present in the deck, nor targets of completeness.

## 1. Ambition

Build a solid mental map of France: recognise places, know where they
are and understand how they relate. Cover administrative, physical and human
geography step by step, in metropolitan France as in overseas France.

The name "Ultimate" refers to the richness and consistency of the course. The number of
cards is not a goal in itself. A new series must bring landmarks that are
useful, legible and verifiable, with a reasonable review load.

### Learning principles

- A question must ask for a clearly defined recall.
- Favour lasting landmarks and the main geographic relations.
- Start with the large units, then add their details.
- Link the items: city → department → region; river → tributary or outlet.
- Enable the useful recall directions, without automatically multiplying every permutation.
- Distinguish a place, an area, a relation and an order of magnitude.
- Keep explanations short, below the image, with a reference suited to the fact explained.
- Prefer orders of magnitude to systematic exact populations or elevations.
- Document ambiguities: approximate boundaries, historical names, homonyms and statuses.

### Card families

| Family | Example | Expected presentation |
| --- | --- | --- |
| Recognise | Area or point → name | Highlighted target without a label; answer on the back |
| Locate | Name → position | Background without highlight on the front; same frame with the target on the back |
| Identify a code | Highlighted department → number | Name and code shown on the back |
| Relate | City → department; river → river it joins | Text question or map with suitable context |
| Understand | Massif → landmark peak; river → basin | Short relation with a sourced explanation |
| Estimate | Peak → order of magnitude of elevation | Answer suited to the goal, without needless precision |

The current location cards are reviewed mentally or by pointing at the area,
then comparing with the back. They have no interactive click and no automatic
grading. These options would be a separate project.

## 2. Actual state of the project

### Available content

- [x] 32 river identification cards and six tributary → river-it-joins relations.
- [x] Catalogue of the 101 departments, with name, text code and linked geometry.
- [x] 303 department cards: name → position, position → name, position → number.
- [x] Back of the number questions: name and code, for example "Ain (01)".
- [x] Department order in batches of ten: ten locations, ten names, ten numbers (last batch of eleven).
- [x] Other directions of the triangle implemented, but disabled: name → code, code → name, code → position.
- [x] Local overseas views and an Île-de-France view with a metropolitan inset.

- [x] 148 region cards and department → region relations, from the COG 2025.
- [x] 437 city cards: 113 communes, including the 101 prefectures, and department relations.
- [x] Seven relief areas, including two explicitly flagged diagrams; fourteen location cards.
- [x] Four landmark peaks and twelve cards: location in both directions and linked major unit.
- [x] Twenty lakes/reservoirs (forty cards), five sea areas and five port/seaboard relations (fifteen cards).
- [x] Location of five overseas territories and ocean basin (fifteen cards).
- [x] Core areas of the eleven national parks, in both directions (twenty-two cards).

Total generated: **1,034 notes, each producing one card**. This number does not
necessarily describe the number of notes in an Anki collection already in use: old
notes left over from identifier changes may remain there.

### Available foundation

- [x] Python/uv, locked dependencies, CLI and Make commands.
- [x] Separation of geometries, editorial catalogues, rules and rendering.
- [x] Notes generated in memory, without repeating the questions in the catalogues.
- [x] Validation of catalogues, object references, views and data hashes.
- [x] Projections, shared framings, thematic layers and insets.
- [x] Rendering of points, lines and polygons, including multi-part shapes and holes.
- [x] SVG/PNG with no text drawn on the images; explanations in the Anki template.
- [x] Department credits below the image and references at the bottom of the card.
- [x] Media named by hash and embedded in the Anki package.
- [x] Local HTML gallery, genanki export and AnkiConnect commands.
- [x] Check CI and package/gallery artefacts defined in the repository.
- [x] Automated tests: 57 tests passing at the latest checks.
- [x] Package of 880 cards built and imported via AnkiConnect on 20 October 2026; sync requested.

### Limits to address

- [ ] Methodically validate rendering, updates and settings on Anki Desktop and mobile.
- [x] Complete the factual references of the 18 existing hydrography explanations.
- [ ] Extend the factual review to the next explanations and series.
- [ ] Improve some incomplete river lines, notably the Rhine and the Saône.
- [ ] Check credits and redistribution obligations before public release.
- [x] Configure and test the publication of releases. Superseded: Engrami publishes each
  push to `main` (30 December 2026).

An import that responded without error is not a visual check of every card,
nor confirmation that a sync has finished on every device.

## 3. Proposed development order

Alternate administrative and physical series to enrich the mental map without
focusing the whole course on administrative codes.

| Batch | Main content | Expected result | Dependencies |
| --- | --- | --- | --- |
| 0 | Quality of the existing foundation | Sourced texts, explicit limitations, reliable import | No new theme |
| 1 | Regions and regional capitals | Large administrative units and first urban landmarks | Relation catalogues and urban points |
| 2 | Major massifs and relief | Reading the physical structure of the country | Documented approximate areas |
| 3 | Cities and department prefectures | Link cities to departments and regions | Batch 1 and department foundation |
| 4 | Richer hydrography | Missing rivers, tributaries and basins | More complete sources, hydrological relations |
| 5 | Coastline and major lakes | Outlines, seaboards and coastal landmarks | Validated target types and framings |
| 6 | Overseas France at world scale | World location and local knowledge | World background and suitable projections |
| 7 | Landscapes and territories | Natural and historical regions, forests and parks | Convention on fuzzy areas and dated reference datasets |
| 8 | Human geography | Ports, routes and major areas of activity | Sourced relations and editorial facts |

### Batch status after the latest import

| Batch | Actual status |
| --- | --- |
| 0 | Review of the 18 texts finished; full check in the Anki clients still open |
| 1 | 18 regions and capitals generated and imported; institutional documentation to complete |
| 2 | Pilot of five units imported; other units, peaks and passes to do |
| 3 | 101 prefectures and relations generated and imported; additional major cities to select |
| 4 to 8 | Not implemented; the existing series do not count as delivering these extensions |

Overseas France must also be included in every relevant batch. Batch 6 goes deeper into
its location and relations; it does not mean ignoring it before that stage.

## 4. Priority 1 — regions, cities and administrative structure

### 4.1 Regions

- [x] Prepare a dated reference dataset of the regions and their outlines.
- [x] Add the official name, any common names and the regional capital.
- [x] Link each department to its region in the data.
- [x] Generate region → position and position → region.
- [x] Generate region → capital when the learning benefit is clear.
- [x] Generate department → region, avoiding the reverse direction as a long list.
- [ ] Document institutional particularities without confusing region, department and collectivité.

The catalogue must distinguish the chosen administrative label from the wording of the
question. Statuses must not be inferred from a polygon alone.

**Done when:** all regions in the chosen scope are represented, the
department/region relations are checked, the overseas views are legible and
the new objects do not change the background of the existing series.

### 4.2 First urban landmarks

- [x] Add the regional capitals as the first set of cities.
- [x] Define twelve additional urban landmarks, an editorial selection with no population ranking.
- [ ] Distinguish commune, urban area and catchment area in any selection criteria.
- [x] Document the geographic point chosen to represent each city.
- [x] Generate city → position and position → city.
- [x] Link the cities to their departments and regions.
- [x] Distinguish the two Saint-Denis in the questions; extend the check to future additions.

Do not use "the largest cities" without stating the criterion and the vintage year.
A population figure must not become a dependency of the note's identity.

### 4.3 Department prefectures

- [x] Add the 101 communes that are department prefectures in the COG 2025.
- [x] Store the department → prefecture relation only once.
- [x] Choose the recall directions: department → prefecture and/or city → department.
- [x] Reuse a city already in the catalogue rather than duplicating it.
- [ ] Check special cases, spellings and the chef-lieu/prefecture distinctions.
- [ ] Add sub-prefectures only as an advanced extension, once their value is confirmed.

## 5. Priority 2 — relief

### 5.1 Major units

Candidate selection: Alps, Pyrenees, Massif Central, Jura, Vosges, Armorican Massif
and Corsican relief; major basins, plains and structuring valleys.

- [ ] Distinguish mountain ranges, massifs, basins and plains in the object types.
- [x] Choose the indicative areas of the pilot: Alps, Pyrenees, Massif Central, Jura and Vosges.
- [x] Add explicitly indicative teaching diagrams for the Armorican Massif and the Corsican relief.
- [ ] Study replacing them with a suitable physical reference dataset; basins and plains still to do.
- [x] Document the approximate boundaries of the five Natural Earth polygons of the pilot.
- [x] Generate name → area and area → name for the five units of the pilot.
- [x] Complete the seven major units with 29 regional relief features (2026-10-27):
  Morvan, relief of the Massif Central and the Loire valley, Alpine and
  Provençal massifs; 72 name ↔ position cards, in French and in English. Sourced
  schematic areas, all of France, one geographic explanation per relief feature.
- [ ] Evaluate a subtle relief background that does not hurt the legibility of the targets.
- [ ] Plan shared framings for the regional series.

### 5.2 Peaks and passes

- [x] First selection of three landmark peaks (mont Blanc, puy de Sancy, crêt de la Neige); other units to complete.
- [ ] Store name, position, massif and elevation reference with its vintage year if needed.
- [x] Generate peak → position, position → peak and peak → major unit for this selection.
- [ ] Keep exact elevations for the landmarks where they are truly useful.
- [ ] Then add the structuring passes to understand the routes between valleys.
- [ ] Check cross-border questions and elevation conventions.

**Done when:** you can recognise the major units and link the selected peaks
to their massif, without giving the approximate areas false precision.

## 6. Priority 3 — hydrography

The current selection matches the objects present in a simplified Natural Earth
file. It is not the list of the main rivers to learn.

### 6.1 Complete and fix the river lines

- [ ] Set up an editorial selection independent of what is available in Natural Earth.
- [ ] Add the important missing rivers, including coastal rivers.
- [x] Add the Adour, Somme, Vilaine, Charente, Aude, Hérault, Var and Orne via BD TOPAGE 2024.
- [ ] Choose a suitable source, for example BD TOPAGE/Sandre after studying its coverage and licence.
- [ ] Check the continuity of the lines, confluences, mouths and lake crossings.
- [x] Replace the Saône and complete the French border section of the Rhine with BD TOPAGE.
- [ ] Complete the international course of the Rhine with a suitable source: it is still partial.
- [ ] Keep object identifiers when a geometry changes.
- [ ] Check the shared background: all landmarks of the series visible, a single highlighted target.

### 6.2 Tributaries and basins

- [ ] Add the main tributaries of the major basins, from a documented selection.
- [x] Add the Allier, Cher, Oise, Lot, Isère and Ain with their Sandre identifiers.
- [x] Explicitly store six "joins this river" relations.
- [ ] Distinguish direct tributary, sub-tributary, basin and sea outlet.
- [x] Generate the first six river → river-it-joins cards.
- [ ] Add an overview of the major drainage basins.
- [ ] Generate basin → position and, if useful, river → sea or ocean it flows into.
- [ ] Handle shared estuaries and ambiguous classification cases with a sourced explanation.

### 6.3 Major lakes

- [x] First selection: Léman, Bourget, Annecy, Serre-Ponçon and Sainte-Croix; to be extended.
- [ ] Distinguish natural lake, reservoir and pond when the distinction matters.
- [ ] Add name, geometry, territory and any relation to a river.
- [x] Plan local views with insets for the five lakes and reservoirs.
- [ ] Avoid selecting only the objects best represented in the source dataset.

## 7. Priority 4 — coastline, seas and islands

### 7.1 Seaboards and major landmarks

- [ ] Locate the seas and oceans bordering French territories.
- [ ] Identify the main seaboards and stretches of coast.
- [ ] Cover the major straits, gulfs, capes and estuaries.
- [ ] Separate point targets, line targets and approximate sea areas.
- [ ] Check that a sea target can be highlighted without being hidden by the land background.

Candidate selection: Manche, mer du Nord, Atlantique, Méditerranée, Pas-de-Calais,
golfe de Gascogne, golfe du Lion, cap Gris-Nez, pointe du Raz, cap Corse and major
estuaries. The granularity and boundaries will be set when the batch opens.

### 7.2 Islands and archipelagos

- [ ] Add the major islands and landmark archipelagos, in metropolitan and overseas France.
- [ ] Link island → seaboard, territory or archipelago as appropriate.
- [ ] Distinguish an island from an administrative unit with a similar name.
- [ ] Reuse the geometries already present when the geographic meaning is the same.
- [ ] Plan the useful insets for small islands and scattered archipelagos.

**Done when:** the shape of the coastline lets you recognise the main landmarks,
with targets suited to their nature and no confusion between an area and a precise point.

## 8. Priority 5 — overseas France and European context

### 8.1 World position

The current overseas department views are local. They are not enough
to learn where these territories are in the world.

- [x] Embed the Natural Earth 50m v5.1.2 world background, local and documented.
- [x] Add the Atlantic/Antilles and Indian Ocean views, with world insets.
- [ ] Cover the relevant overseas territories beyond the department catalogue alone.
- [ ] Explicitly store the territory type and a dated reference for statuses.
- [ ] Link territory → ocean, regional grouping and main neighbours.
- [ ] Add the main cities and capitals following the urban progression.
- [ ] Test archipelagos, scattered territories and antimeridian crossings.
- [ ] Never move geometries without flagging that it is a diagram or an inset.

### 8.2 France and its neighbours

- [ ] Locate France in Europe and identify the countries bordering metropolitan France.
- [ ] Also cover the land neighbours of the relevant overseas territories.
- [ ] Distinguish border, maritime neighbourhood and geographic proximity.
- [ ] Link borders and major natural landmarks when the relation is exact and useful.

## 9. Priority 6 — landscapes, natural and historical regions

This part comes after the structuring administrative and physical landmarks.

- [ ] Choose a first list of commonly encountered natural and historical regions.
- [ ] Distinguish these objects from the current administrative regions.
- [ ] Document fuzzy, variable or historical boundaries.
- [ ] Add the major forests as landscape landmarks.
- [x] Add the core areas of the eleven national parks from the official dataset of 11 February 2026.
- [ ] Distinguish national park, regional natural park and other protection categories.
- [ ] Separately evaluate the value of extending to regional natural parks.
- [ ] Link landscapes to the major physical units, without reducing a territory to a cliché.

Examples of candidate families: Beauce, Sologne, Camargue, Landes, Morvan, major
forests and protected areas. Membership of a family and the chosen outline will have to
be justified before the cards are generated.

## 10. Priority 7 — human geography and territorial organisation

### 10.1 Ports and transport

- [ ] Select the major ports and their seaboard.
- [ ] Locate the main transport routes and structuring passages.
- [ ] Distinguish schematic routes from precise geographic lines.
- [ ] Favour connections that are useful to understand over memorising every road number.
- [ ] Link cities, valleys, passes, seaboards and major corridors.

### 10.2 Settlement and activities

- [ ] Define a few major landmarks of population distribution.
- [ ] Add the main agricultural and industrial areas within an explicit scope.
- [ ] Source and date economic facts and any rankings.
- [ ] Distinguish structural information from statistics likely to become outdated quickly.
- [ ] Avoid cards whose only answer is a long list or an unstable figure.

Annual rankings, exact populations, anecdotal records and very specialised
inventories remain optional extensions, after the foundation.

## 11. Editorial quality and references

### Priority work on the existing content

- [x] Proofread the 18 hydrography explanations.
- [x] Link each statement to a reference that actually supports it.
- [x] Start with the Loire, Seine and Rhône texts, which at first came mostly with cartographic references.
- [x] Distinguish geometry references from geographic knowledge references.
- [x] Remove or reword unverified statements.
- [ ] Check French names, articles, accents, aliases and homonyms.
- [ ] Explain partial sections without suggesting that their end is a source or a mouth.

The short sentences are editorial summaries written for this deck. They are
neither extracted from the GeoJSON nor presented as quotations. A line reference
is not on its own a source for the whole text of a card.

### Convention for new series

- [x] Plan factual references at the level of objects or relations.
- [x] Date administrative facts and current selections: COG/Etalab 2025.
- [ ] Date future statistical facts and their selection criteria.
- [x] Plan an editorial review status separate from the technical validity of the YAML.
- [ ] Set up a method to report, fix and track content errors.
- [ ] Keep questions short and keep the context for the back.

## 12. Evolution of the data model and generation

### Object catalogues and relations

- [x] Extend the catalogues to regions, cities and five relief areas.
- [ ] Extend the catalogues to peaks, lakes and coastal landmarks.
- [x] Reference department/region, city/department and capitals by identifiers.
- [x] Add the first peak/major unit relations.
- [x] Add six direct tributary relations; other tributaries and outlets to complete.
- [x] Validate that administrative targets exist and test the matches with the COG 2025.
- [ ] Extend consistency checks to future physical relations.
- [x] Reuse the same object in several series without copying its properties.
- [x] Keep the separation between geographic source, editorial content and rendering.
- [x] Keep administrative codes and identifiers as text properties.

### Generation rules

- [x] Add the new question families through shared rules.
- [x] Allow explicit activation of the useful directions for each series.
- [x] Extend learning batches to other series when it brings a benefit.
- [ ] Avoid creating two equivalent cards through two different generation paths.
- [ ] Produce a summary of the objects, cards and directions generated per series.
- [x] Separate the directions actually enabled from the options merely available in the engine.

Do not add compatibility layers or complex abstraction before a concrete need.
The existing code provides a model to extend, not an obligation to fit every
theme into the same rule.

### Identity and updates

- [ ] Lock the identification conventions before the first public release.
- [ ] Guarantee that a change of text, framing or geometry does not recreate the note.
- [ ] Document suspending or removing cards that are no longer useful.
- [ ] Test an update on a collection with review history.
- [x] Separately document the package order, the positions already present in Anki and the review order.

The identifier changes already allowed during development must not
become a maintenance practice after release.

## 13. Cartography and review experience

### Legibility

- [ ] Check rendering on small screens and in dark mode.
- [ ] Check the contrast of targets, borders and context landmarks.
- [ ] Check small areas, islands and departments, as well as targets close to a border.
- [x] Plan shared views per family and insets when they are needed.
- [x] Distinguish context layers from the studied theme and avoid overloading the images.
- [x] Keep an identical front/back framing for the same question.
- [x] Keep images free of decorative text; show answers, explanations and credits in HTML.

### New capabilities to examine

- [ ] Subtle relief background for physical themes.
- [ ] World and ocean backgrounds for overseas France.
- [ ] Conventional representation of approximate areas and schematic routes.
- [ ] Multiple landmarks only when needed for a requested relation.
- [ ] Gallery filterable by theme, view and direction when the size of the deck justifies it.
- [x] Persistent render cache based on the effective inputs to speed up repeated builds.

Interactivity, clickable answers and automatic grading are to be evaluated
later. The basic behaviour must stay usable with classic Anki cards
and mobile clients.

## 14. Data, licences and reproducibility

- [x] For each new dataset, document source, URL, version, licence and changes.
- [x] Keep the upstream hashes and those of the prepared files.
- [x] Separate acquisition/preparation from the ordinary build; never download sources during the build.
- [ ] Check that the scale and precision suit the theme shown.
- [ ] Keep the preparation scripts reproducible and check geometry changes.
- [x] Document geometry repairs and scope exclusions.
- [ ] Check the obligations for attribution, share-alike of derived databases and media redistribution.
- [x] Keep the required credits attached to the cards, outside the PNGs when possible.
- [x] Keep all referenced media embedded and named by their content.

Candidate sources to study depending on the batch: administrative reference datasets and INSEE
codes, IGN/Etalab outlines, BD TOPAGE/Sandre, data from the relevant geographic
or environmental bodies. Their availability does not validate the licence,
the vintage year or the fit with the need.

## 15. Tests, Anki integration and publication

### Automated tests to extend as features are added

- [ ] Coverage of the expected objects per series and no orphan objects.
- [ ] Consistency of the generated names, codes, relations and directions.
- [ ] No answer revealed in the image or the text of the front.
- [ ] Consistent shared background and a single target in the identification series.
- [ ] Consistent front/back framing and behaviour of local views/insets.
- [ ] Stability of identities and order of the batches in the package.
- [ ] No download during the build.
- [ ] Presence of all referenced media, including after reuse between cards.
- [ ] Coverage of complex geometries, overseas cases and tiny targets.

The existing checks already cover part of these properties. Extend them
when a new type of data or behaviour creates a real risk, without adding
tests that merely copy the implementation.

### Validation on the apps

- [ ] Clean import on Anki Desktop.
- [ ] Update of the same package without duplicates or loss of history.
- [ ] Visual check on AnkiMobile and AnkiDroid, depending on the devices available.
- [ ] Check of the order of new cards with the recommended settings.
- [ ] Check of the behaviour after re-import on a collection already in use.
- [ ] Check of the sync of media and source links.
- [ ] Explicit procedure for the old development notes.

### Publication

- [ ] Define the licences of the code and of the editorial content, separate from the data licences.
- [ ] Define the public name, the subdecks and the first released version.
- [x] Configure releases from main and versioned releases on tags. Superseded: GitHub
  releases were removed on 30 December 2026; Engrami publishes each push to `main`.
- [ ] Publish the package, a gallery or accessible preview, release notes and data provenance.
- [ ] Document installation, updates and error reporting.
- [x] Check the release workflow on a real case before announcing it as working.
  Superseded by Engrami publishing (30 December 2026).

## 16. Definition of done for a batch

A batch is done when all of the following are true:

1. The editorial scope and the exclusions are explicit.
2. The data is local, documented and suited to the rendering scale.
3. Names, codes and facts are checked; limits are explained.
4. The catalogues and rules generate the cards without needless manual duplication.
5. The identities of existing notes are kept.
6. The renders are inspected in the gallery, including the hard cases of the batch.
7. The relevant checks and the build pass; the media are embedded.
8. The new behaviours are checked in Anki when the batch changes them.
9. The documentation clearly separates what works from what is still planned.

## 17. Next concrete sequence

### Done in the latest sequence

- [x] Review of the 18 hydrography explanations, with a report and factual references.
- [x] COG 2025 catalogues of the regions, capitals and administrative relations.
- [x] Generation of 148 region cards and 401 city cards.
- [x] Relief pilot of five units, ten cards and explicit approximate boundaries.
- [x] Persistent render cache and references viewable in the gallery.
- [x] 40 tests passing, package of 880 cards built and imported; sync requested.

### Next steps

- [ ] Visually check the new series in Anki and verify their actual order.
- [ ] Finish documenting the institutional cases and the urban homonyms.
- [x] Complete the relief pilot with two schematic areas for Corsica and Armorica, without presenting them as official outlines.
- [x] Add three landmark peaks with separate geometric and factual sources.
- [x] Define and add twelve additional cities, with no population ranking.
- [x] Add fourteen more rivers, six relations, the Saône fix and a Rhine addition.

Further additions are paused at the author's request after this batch,
for a commit and then an overall review of the architecture and maintainability.
Validation in the Anki clients remains open; a local build does not replace it.

## 18. Reference links

- [README](../README.md): commands and current behaviour.
- [Cartography](CARTOGRAPHY.md): pipeline, views and data limits.
- [Departments](DEPARTMENTS.md): recall triangle and batch order.
- [Anki identifiers](ANKI_IDS.md): identity conventions and development migrations.
- [Éduscol: approaches to mountains and geographic landmarks](https://eduscol.education.gouv.fr/6582/la-montagne-approches-croisees): teaching context.

This roadmap describes the project's choices; it does not claim to reproduce an
official school curriculum or to offer an exhaustive inventory of French places.

## Progress on 20 October 2026 — state after import

The hydrography review is recorded in `docs/reviews/`. The administrative batch
prepares the 18 regions, their capitals, the 101 department relations and the
101 urban points from the COG/Etalab 2025. The catalogues are separate from the
rules, and unchanged images are reused through a hash-controlled cache.
Relief has a pilot of five areas; the full relief batch remains open.
Commit `fec1eb1` contains this set. `make build` and `make push` succeeded
for 880 cards, then the sync was requested. The exhaustive visual validation
in the Anki clients and the future series remain to be done.

### Resumption: peaks and urban framings

Nine peak cards bring the local total to 889. The four capitals of
Paris and the petite couronne use the Île-de-France view, with context department
borders and a national inset. Existing identifiers are
kept. This extension remains local, with no new Anki import.

Local validation of this resumption: 43 tests passing, 889 notes validated;
previews of mont Blanc and Bobigny inspected. A mobile check and the import
of this extension remain to be done.

## State on 21 October 2026 — pause for review

The local batch contains 1,014 cards: Fleuves 38, Départements 303, Régions 148,
Villes 437, Relief 26, Lacs 10, Littoral 15, Outre-mer 15 and Paysages 22.
The 50 tests pass. No import of this batch is announced; the last confirmed
import is still the one with 880 cards. The earlier dated paragraphs are historical.

The requested priority becomes the review of the logic, of DRY, of the data
preparation and of the cost of adding a theme. The batches stay extensible: basins/plains,
passes, other peaks, islands/capes/estuaries, overseas territories beyond the five DOM,
natural/historical regions and transport are not considered finished.
The international Rhine remains incomplete. The relief diagrams are not reference
physical boundaries. The editorial choices of cities are not a ranking.

### Priorities revised at the author's request

Basins/plains, passes, other peaks, capes/islands/estuaries, other overseas
territories and transport are **deferred**, with no automatic resumption. They remain
content ideas, not tasks for the next sequence.

The priority is consolidating the existing work: see the
[architecture review](reviews/ARCHITECTURE_2026-10-21.md). Compatibility with
Deck Manager is checked locally; the versioned release workflow is prepared,
but a publication from a tag remains to be tested. See `docs/DECK_MANAGER.md` (removed on
30 December 2026).
Content commit `7353175` is pushed to `origin/main`. The review and the
Deck Manager additions are separate from the content batch.

Overall review finished: eight prioritised findings and a consolidation order in
the report. The engine refactorings are not applied yet. The local
checks now count 57 tests, in addition to the direct check with Deck Manager. The
repository is public; a stable release is still needed to install via the add-on.

### Automatic publication requested next

The workflow now follows the WSET 3 approach: a stable release on every validated
push to `main`, patch number incremented automatically, package with a constant name.
Pull requests do not publish. The first remote run must be checked
before announcing a downloadable version; tracked in `docs/DECK_MANAGER.md`.

### Bilingual build — deliberately minimal scope

- [x] Automatic publication of `v0.1.0` verified from `main`.
- [x] Main README in English; historical working notes kept in French.
- [x] `make build` produces two packages: `french-geography-en.apkg` and `french-geography-fr.apkg`.
- [x] English pilot limited to the Loire, one card; French edition at 1,014 cards.
- [x] French identities kept and English identities separate.
- [x] Publication adapted to attach both files to the same release.
- [x] Full translation of the 1,014 cards; multilingual structure described in `LOCALIZATION.md`.

The file names are now fixed. The first single-file release came before
this transition, which the author approved; future assets keep the language suffixes.

### Build and test optimisation

- [x] Bilingual test limited to a river/department/city sample; full build kept in CI.
- [x] Deterministic rendering tests on four representative rivers, with separate tests for
  points, polygons with holes and insets.
- [x] Projected backgrounds shared per layer/view during a generation run.
- [x] Embedded font only for scenes that actually contain text.
- [x] Hash checks and deduplicated copies per media file; repair of corrupted files tested.
- [x] `build/media` cache added to the CI workflow (remote gain to measure after a run).

### Complete translation and shared localization architecture

- [x] 1,014 English notes covering all nine existing themes.
- [x] Shared schema for French/English, stable semantic text keys and neutral catalogues/rules.
- [x] Explicit language registry for asset names, namespaces, models and decks.
- [x] Shared generator, localized UI/templates/gallery and registry-driven publication.
- [x] Data-only third-locale fixture exercises addition of another language.
Publication of the translation and multilingual refactoring uses the existing
automatic release workflow after a successful main-branch build.

Current architecture: [LOCALIZATION.md](LOCALIZATION.md). The earlier pilot-only
translation log describes a previous step and is superseded by this completion.

### Lake map framing

- [x] Show all five lakes on the shared metropolitan France map, without local zooms or insets.
- [x] Update preparation defaults and remove the two unused lake views.

### Overseas map framing

- [x] Show the five overseas location points on one shared world map, without zooms or insets.
- [x] Align preparation defaults, localized descriptions and the existing geography check.

### Major lakes expansion

- [x] Extend from 5 to 20 metropolitan freshwater lakes/reservoirs (40 cards per language).
- [x] Pin exact Sandre codes and contours; unite Hourtin-Carcans and exclude Vassivière homonyms.
- [x] Separate lake preparation, geographic selection, editorial catalogue and localized text.
- [x] Keep a shared France view, without zooms; explain seasonal Grand-Lieu outlines.

Current total: **1,044 cards per language**. Earlier audit totals describe their dated snapshots.

### Relief map framing

- [x] Show all mountain areas and peaks on the shared France map, including Corsica, without zooms or insets.

- [x] Extend the France framing without zoom to the eight metropolitan national parks.

- [x] Shared world map for all overseas cards, including regions, departments, cities and parks; local views removed.

- [x] Remove the ten location cards of the five overseas cities and keep the city/department relations. Current total: **1,034 cards per language**.

### Shared SVG maps

- [x] Replace the PNGs with a shared SVG; about 5 MB per edition instead of 50 MB.
- [x] Check the ten layers and preserve texts, framings and Anki identities.
- [x] Check import, history, suspension and re-import with the Anki backend.
- [x] Import the new deck with `make push` and request its sync.
- [x] Remove the PNG engine, the prototypes and the temporary migration tools/reports.
- [ ] Confirm rendering and sync on Android and AnkiWeb; iOS not checked.

How it works and its limits: [cartography](CARTOGRAPHY.md).

### Cartographic appearance

- [x] Add a pinned, detailed European background (Natural Earth 10m, joint 250 m simplification).
- [x] Crop after projection to remove artificial interior edges, preserving shared frames.
- [x] Refine the palette and line weights; add legible white-ringed point markers.
- [x] Compress the APKG archive using standard ZIP deflate.
- [x] Keep preparation separate from offline builds and retain stable Anki identities.

### GitHub releases removed (30 December 2026)

- [x] Remove the `release` job, `scripts/publish_release.py` and its tests. The deck is
  installed and updated with the Engrami add-on; each push to `main` publishes a new
  version on [engrami.app](https://engrami.app/en/d/nayan/french-geography).
- [x] Point the README install section to Engrami, without release or `.apkg` links.
- [x] Remove the Deck Manager compatibility check (`scripts/check_deck_manager.py` and its CI
  step) and `docs/DECK_MANAGER.md`: they belonged to the old install flow.
