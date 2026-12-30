# Anki identity

- GUID namespace: `ultimate-french-geography-v1`.
- Deck `Géographie française::Fleuves`: `1976423100`.
- Model `Géographie française — carte physique`: `1976423101`.
- Note identifier: `fr-geo-{rule.id}-{feature.id}`.
- GUID: `genanki.guid_for(namespace, identifiant_de_note)`.
- One note produces one card, template `Identifier`, ordinal 0.

For example, the rule `hydrographie-identification` and the object `loire` give
`fr-geo-hydrographie-identification-loire`. The question text, the French name,
the catalogue path and the coordinates play no part in this identity.
There is no longer a manual registry of card identifiers.

The old IDs `fr-geo-fleuve-…` and `fr-geo-cours-eau-…` were replaced with
the author's explicit agreement during development. This switch does not migrate
notes already imported into Anki. The build does not start any import.

From this convention on, keep the rule and object IDs so that reviews are kept
across updates. Never reassign a released ID to another
object. The deck and model IDs stay specific to this project.

## Departments

- Sub-deck `Géographie française::Départements`: `1976423102`.
- Shared model: `1976423101`, same fields and same template ordinal.
- Identifier: `fr-geo-{rule.id}-{lowercase code}-{direction}`.
- Example: `fr-geo-departements-2a-map-name`.
- The GUID uses the same namespace as the hydrography notes.

Each direction has a distinct identity. Catalogue codes stay
strings (`01`, `2A`, `971`); only the ID component is lowercased.

## Regions, cities and landforms

- Regions: deck `1976423103`, names and positions `fr-geo-regions-reg-{code}-{direction}`.
- Cities: deck `1976423104`, positions `fr-geo-villes-chefs-lieux-city-{code}-{direction}`.
- Landforms: deck `1976423105`, positions `fr-geo-relief-massifs-mountain-{id}-{direction}`.
- Relations: `fr-geo-{rule id}-{lowercase source object id}`.

The existing model and namespace are shared. The old river
and department IDs do not change. A text or geometry correction keeps
the note's identity; relations with no recall value are excluded before export.

## Lakes, coasts, overseas and national parks

- Lakes: sub-deck `1976423106`, rule `hydrographie-lacs`.
- Coasts: sub-deck `1976423107`, rules `littoral-mers` and `villes-portuaires-facade`.
- Overseas: sub-deck `1976423108`, rules `outre-mer-situation` and `outre-mer-ocean`.
- National parks: sub-deck `1976423109`, rule `parcs-nationaux-coeurs`.
- Marseille streets: sub-deck `1976423110` (English edition `1976423210`), rule
  `marseille-rues`, identifier `fr-geo-marseille-rues-street-{id}-name-map`.

The existing model `1976423101` and namespace remain shared. The notes for the
additional cities keep the historical rule `villes-chefs-lieux` so as not to
rename existing notes; this technical name no longer defines the scope.
The new relations use distinct identities, without duplicating the
city locations already present.

## Multilingual editions and fixed package names

- French: `french-geography-fr.apkg`, namespace `ultimate-french-geography-v1`;
  historical model/deck IDs and note IDs remain unchanged.
- English: `french-geography-en.apkg`, namespace `ultimate-french-geography-v1-en`;
  source note ID plus `-en`; model ID `1976423201`.
- English Rivers deck: `1976423200`. Departments, Regions, Cities, Landforms,
  Lakes, Coasts, Overseas and National parks: `1976423202` through `1976423209`.

Both editions now contain 1,034 notes. Permanent registrations live in
`locales/languages.json`; text lives under the same semantic keys in each locale.
No missing translation silently falls back to another language. Canonical proper
names can deliberately be retained by policy.

Every note uses the same identity derivation from its canonical rule/feature IDs
and the registered language suffix/namespace. There is no note-specific migration
or compatibility mechanism. `LOCALIZATION.md` describes language registration.


## Retired overseas city location cards

The five overseas capitals retain their city IDs and textual department relations.
Their ten `villes-chefs-lieux` location notes (two directions per city) are no longer
included in new packages. Their released note IDs remain reserved and must never be
reused. Standard APKG updates do not delete existing notes: users who imported these
cards earlier can suspend or delete those ten location notes in Anki’s browser.
This applies independently to both language editions; all retained identities stay unchanged.
