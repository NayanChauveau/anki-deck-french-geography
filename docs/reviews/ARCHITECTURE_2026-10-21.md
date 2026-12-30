# Architecture review — 21 October 2026

Scope: the whole repository at commit `7353175`, then a check of Deck Manager
compatibility. This review covers logic, maintainability and the cost of adding
content. The findings below are separate from the geographic extensions,
which the author asked to set aside.

## Status and conclusion

1,014 notes, nine subdecks, 50 tests pass. Package built and checked:
326 embedded PNGs, correct checksums, all media references resolved.
The 889 identifiers of the previous commit are present in the new project.

The foundation is usable and several decisions must be kept: local
data, geometries separate from questions, shared rules instead of notes written
one by one, identifiers independent of the text, shared SVG/PNG scenes and
content-addressed media. These choices already make it possible to change a large number
of notes with few rules.

On the other hand, the quick addition of themes has created double sources of truth and
domain-specific branches in the shared components. These boundaries must be consolidated
before the extensions resume. There is no need to rewrite the project,
add a database or build a plugin system.

Priorities: **canonical catalogues, non-destructive preparation, correct propagation
of rules, then explicit configuration of rendering and export**.

## Priority findings

### R1 — P1: an object can have several competing names and facts

References: [hydrography preparation](../../scripts/prepare_hydrography.py#L42),
[relation generation](../../src/french_geography/generate.py#L157),
[destination catalogue](../../catalog/river-destinations.yml),
[relation catalogue](../../catalog/river-relations.yml).

The Rhône is named in `rivers.yml` and in `river-destinations.yml`. The names,
explanations and references of the tributaries exist in `hydrography-extension.yml`,
`rivers.yml` and `river-relations.yml`. The port cities also copy the names
from `cities.yml` into `port-coasts.yml`. These copies are validated one by one,
with no guarantee that they always describe the same object.

**Reproduced on a temporary copy:** renaming the Rhône in
`catalog/rivers.yml` produces « Le Rhône modifié » (the modified Rhône) on its card, while the relation
Isère → Rhône still answers « Rhône ». Loading succeeds.

**Recommended fix:** keep one canonical record per object. Relations
reference its identifiers; any facts and references of their own are carried
by the relation. Rules select the objects and resolve their names in the
same in-memory registry. Keep thematic catalogues, not one huge
universal file. Derived files must be clearly marked and checked if we
choose to keep them.

**Acceptance criterion:** a change to the canonical name carries over to all
the affected questions/answers, with no other edit and no change of identity.

### R2 — P1: the preparers can overwrite editorial content and certify a review

References: [peaks](../../scripts/prepare_peaks.py#L14),
[writing their catalogue](../../scripts/prepare_peaks.py#L73),
[lakes and explanations](../../scripts/prepare_water_places.py#L59),
[hydrography review status](../../scripts/prepare_hydrography.py#L55).

The scripts contain French names, explanations, framings and references, then
rewrite the catalogues. An editorial fix in the YAML can vanish at the next
preparation. Adding a peak or a lake still requires editing the
Python script. More troubling, `prepare_hydrography.py` always sets
`verified` and the date `2026-10-20`, even after the text or the references change.
A technical run is not a factual review.

**Recommended fix:** separate the technical selections (upstream codes and
transformations), the normalised data and the maintained editorial records.
Preparers produce geometries and sourced attributes, without rewriting
validated texts. The review status must be tied to a checksum of the text and the
references: a change sends the record back for review, without certifying it automatically.

**Acceptance criterion:** rerunning a preparation keeps an editorial fix;
changing a fact cannot silently keep an old validation.

### R3 — P1: the identification rule ignores its layer when the note is created

References: [accepted rule](../../src/french_geography/schema.py#L87),
[Card construction](../../src/french_geography/generate.py#L60),
[default values](../../src/french_geography/schema.py#L18).

The generator reads the geometries of `rule.layer`, but does not pass this layer to
`Card`. The note therefore gets the default value `rivers`. The theme also stays
`Fleuves`. The current series works because it happens to use that very layer.

**Reproduced:** an identification rule configured on a
`streams` layer generates a note whose `layer == 'rivers'`. A new family can therefore
look valid while showing the wrong context or failing at render time.

**Recommended fix:** propagate the rule's properties explicitly and
make clear whether this rule is generic or only for hydrography. Add a
non-regression case with a different layer name. Keep the existing IDs.

## Boundaries to clarify

### R4 — P2: new themes still require cross-cutting changes

References: [optional relations](../../src/french_geography/schema.py#L139),
[relation enum](../../src/french_geography/schema.py#L180),
[Insee text in the generator](../../src/french_geography/generate.py#L178),
[credits](../../src/french_geography/build.py#L24),
[decks](../../src/french_geography/build.py#L196),
[rendering by layer name](../../src/french_geography/cartography/__init__.py#L106).

`PlaceEntry` piles up the optional fields `capital`, `department`, `massif`,
`downstream`, `ocean`, `coast`. Adding a relation type means touching the schema
and the generator. Adding a theme requires a deck in Python, often credits
and sometimes branches in the rendering. The generator also decides that an
administrative relation comes from Insee 2025. The sources can change without this text and
the hard-coded credits following.

**Reproduced:** replacing the theme of the parks rule with
« Nouveau thème » (new theme) passes `load()`, then the export fails with `KeyError('Nouveau thème')`.

**Simple target:** a deck registry with stable IDs; layer metadata
that declares style, context and attribution; relations whose templates and
references are declared. Thematic models can stay separate: DRY does not
mean forcing every possible field on every object.

The Île-de-France case should be a context declaration (« frontières départementales
dans cette vue », departmental borders in this view), also used for the cache dependencies, rather than a
domain condition copied between rendering and export.

### R5 — P2: preparation is a series of scripts whose order stays implicit

References: [initial foundation](../../scripts/prepare_geography.py#L19),
[rewriting the outputs](../../scripts/prepare_geography.py#L54),
[world background](../../scripts/prepare_world_context.py#L29),
[writing the composite inputs](../../scripts/prepare_water_places.py#L25).

`prepare_geography.py` and the extension scripts write the same files.
Rerunning only the first one can bring back 18 rivers and a background limited to
Europe. Catalogues, geometries and registries are written one after another, which
can leave a partial state if an error occurs. The scripts rebuild the same
read/write, repair, checksum and registry update operations.
Some version labels are fixed, with no check that the input matches the
expected vintage.

**Recommended fix:** small shared preparation functions, steps
with explicit inputs/outputs and a command that shows their order. Compute then
validate all outputs before replacing anything. Check the expected upstream checksums.
The prepared data stays available for ordinary offline builds.
A short orchestrator is enough; no ETL framework is needed at this stage.

### R6 — P2: the cache works, but does too much work per note

References: [key and checks](../../src/french_geography/build.py#L80),
[SVG font](../../src/french_geography/cartography/__init__.py#L151),
[PNG font](../../src/french_geography/cartography/__init__.py#L186).

The key includes all views: adding an unrelated view invalidates the other
renders. The same context dependency is described separately in the cache and
the renderer. Each front/back re-checks files already checked and copies the
same media into the gallery again. The SVG embeds a whole font even though the
images no longer contain text; the PNG also loads this font.

**Local measurements, not a universal benchmark:** for 1,014 cards and 326 distinct PNG
media, a warm-cache run performed 2,684 media reads,
that is 1,069.8 MiB, in 0.79 s on this machine. The 326 active SVGs take 208.8 MiB,
against 42.7 MiB of PNG. The historical cache holds more files; these
sizes are not those of the compressed package.

**Recommended fix:** first build the unique render requests,
check/copy each media file once per run, include only the view and its
inset in the dependencies, remove the text/font path that is no longer needed. The
images must still be named by checksum. Put off parallelism and a
spatial index as long as no measurement justifies their complexity.

### R7 — P2: strengthen the contracts and the tests for additions

References: [source registry](../../src/french_geography/project.py#L26),
[final validation](../../src/french_geography/project.py#L88),
[package fixture](../../tests/test_project.py#L25).

The source registry is a loosely typed dictionary. Duplicate detection
relies on `layers`, which does not record non-geographic references: two
`kind: reference` sources with the same ID are accepted. This case was reproduced.
The theme, the target/layer consistency and the context dependencies are not
all checked before export. The import scenarios and the preparers are not
covered end to end by the current CI.

The existing tests have real value; however the test named
`test_offline_package_contains_all_notes_and_media` uses only the hydrography
identifications. Another one covers a sample of departments. This is
not automatic coverage of all the export themes.

**Recommended fix:** a source schema with an independent ID registry,
validation of themes/layers/relations before rendering, a minimal offline multi-theme
export and targeted regeneration tests. Add the R1/R2/R3 cases to the tests
when they are fixed, without filling the suite with tests that copy each YAML.

### R8 — P2: make inventory and identity changes visible

References: [excluding answers contained in the questions](../../src/french_geography/generate.py#L165),
[GUID and export](../../src/french_geography/build.py#L20),
[current conventions](../ANKI_IDS.md).

Identities are correctly based on stable keys. But the inventory depends
on editorial conditions: changing a name or a qualifier can make a relation appear
or disappear. A substring exclusion does not always prove
that a question gives away its answer. Package updates do not remove
old notes from the collection; this calls for an explicit policy.

**Recommended fix:** a note inventory and a summary of additions/removals per
build/release, explicit exclusion reasons, tests for ID preservation and for
updates. Any algorithm change must keep the IDs already published; do not
rename `villes-chefs-lieux` just to harmonise its technical name.

## What must stay simple

- Keep Python, YAML and GeoJSON; no server or database needed.
- Keep rendering separate from export, and generation in memory.
- Share the technical invariants, not the domain details that really differ.
- Move frequent variation into the data, without building a rule language.
- Keep one canonical catalogue reader and a few preparation functions.
- Put the safety of editorial changes before speed optimisations.

## Proposed consolidation order

1. **Logic fixes:** layer propagation (R3), theme validation and
   duplicate sources (part of R7). Small changes with regression tests.
2. **Source of truth:** canonical catalogues, relations by IDs, review tied to
   content and non-destructive preparers (R1/R2). This is the main DRY gain.
3. **Adding a theme:** registry of decks/layers/attributions and relation templates
   (R4). Route the existing series through these same contracts.
4. **Reproducible preparation:** explicit steps, validated outputs, shared
   functions, a test of a full regeneration (R5).
5. **Cache and maintenance:** unique requests, removal of unneeded fonts,
   note inventory and multi-theme coverage (R6/R7/R8).

At each step: same IDs, same answers except for a deliberate, documented fix,
no loss of history on import, offline build and exact credits. The review
is not an automatic rewrite of the engine: the refactorings are still
to be done once their order is agreed.

## Deck Manager compatibility and validation limits

The additional check was detailed in `docs/DECK_MANAGER.md` (removed on 30 December 2026).
It uses the real Deck Manager code, not a reimplementation of its rules.
The 67 tests of its checkout `b58df24ee3c3a0851ba04dae466f1ce334f59811` pass.

An isolated test with the Anki 26.9.3 backend imported the 1,014 notes, then changed
a question in a second package and reimported. The number of notes and cards stays
1,014, the note identity is kept, as well as a synthetic review record
and the test scheduling values. No user collection
was opened. This test does not validate the add-on dialogs or mobile.

The remote GitHub checks and installation from a real release are still
to be verified after publication. The repository was configured and `main` pushed at the
author's request during this review. Publishing a release was not requested.

## Status after preparing the distribution

The seven workflow contract tests bring the local check to **57 passing tests**.
The Deck Manager script passes against the pinned revision with the real package; GitHub
is simulated in this test. The remote check confirms that the new repository is
public. The publishing workflow and its artifact path are checked, with no
tag or release created. Findings R1 to R8 remain consolidation work,
except for the distribution checks already added.

A possible separation target, to evolve step by step:

```mermaid
flowchart LR
    S[Pinned sources] --> P[Geographic preparation]
    P --> G[Normalised geometries]
    C[Canonical catalogues and relations] --> V[Validation and note generation]
    R[Question rules] --> V
    G --> V
    V --> M[Unique render requests]
    L[Layers, views and attributions] --> M
    M --> E[Gallery and Anki package]
    V --> E
    E --> D[Versioned release and Deck Manager]
```

This diagram describes the recommended direction, not a refactoring already done.
