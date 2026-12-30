# Image migration — final state

The shared SVG has been the only production rendering since 22 October 2026.
Each edition has 1,034 cards and weighs about 5 MB, compared with 50 MB before.

- [x] Inventory and PNG reference.
- [x] Prototype and choice of the shared SVG.
- [x] Geometry optimisation without changing the sources.
- [x] Shared integration into the build, the gallery and `make push`.
- [x] Review of the ten layers: departments, regions, cities, peaks, rivers,
  lakes, massifs, parks, overseas and seas.
- [x] Chromium/WebKit checks and imports into throwaway collections.
- [x] Switch and `make push` requested by the author; import confirmed in Anki.
- [x] Removal of the old engine and of the temporary tools/reports.
- [ ] Usage feedback on Android/AnkiWeb; iOS not checked.

The backend trials kept the identities, five reviews and one suspension,
with note updating enabled and scheduling import disabled. They do not
replace visual trials on a phone. The author asked for the switch
before these trials were finished. No Git commit or push was made.

Current operation is described in [CARTOGRAPHY.md](CARTOGRAPHY.md).
Local captures and measurements stay in the ignored folder `build/review/`.
