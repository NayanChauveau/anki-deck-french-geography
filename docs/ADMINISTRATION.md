# Regions, capitals and administrative relations

The catalogues use the COG as of 1 January 2025: 18 regions, 101 departments and
101 capital communes (chefs-lieux). `data/administration/cog-2025.json` keeps the selected
INSEE rows. It is checked by hash, without being treated as a geometry layer.
Names and codes are not inferred from the outlines.

- `catalog/regions.yml`: code, name, capital and regional view.
- `catalog/departments.yml`: department, region and capital commune.
- `catalog/cities.yml`: commune, department and region, reused by several rules.
- `geo/features/regions.geojson`: Etalab/IGN regional outlines, 2025 vintage, 1000m.
- `geo/features/cities.geojson`: Etalab/IGN town hall positions, 2025 vintage.

The positions are urban reference points, not the outlines of urban areas.
Names, relations and capitals are dated 2025; the cities are not a
selection of the largest populations. Additional large cities (métropoles) remain
a later batch. The five DROM and their capitals use the shared world map, with no zoom or inset.

## Generated cards

The rules in `cards/regions.yml` and `cards/cities.yml` produce 148 region cards
and 401 city cards. The questions include recognition and location,
region → capital, department → region, department → capital and city → department.
Questions whose wording already contains the whole answer are excluded. Names
and codes are entered once; text answers embed no image.

Position cards are grouped in batches of ten, with the locations first, then
the recognitions. A last batch of fewer than five objects is merged with the
previous one, so that a card never directly follows its reverse; rivers follow
the same rule (ten identifications, then the ten locations). The same point or polygon is reused across directions. The
references are available on the Anki back side and in the gallery.

## Provenance and reproduction

The registry `geo/sources.yml` holds the URLs, versions, licences and hashes.
The COG is under Licence Ouverte 2.0 (Source: Insee, 2025). The regional outlines
and town hall positions come from the Etalab dataset declared under ODbL 1.0.
Their attribution is shown in HTML below the images. The derived databases are still
provided in the repository, with the transformations documented.

Preparation outside the build, after explicitly acquiring the registry files:

```sh
uv run --frozen python scripts/prepare_administration.py \
  /chemin/regions-1000m.geojson \
  /chemin/v_region_2025.csv \
  /chemin/v_departement_2025.csv \
  /chemin/v_commune_2025.csv \
  /chemin/mairies.geojson
```

The script excludes the COM from the regional catalogue, repairs invalid polygons and
reduces the geographic properties to IDs. The join keys and names stay
in the catalogues. The initial department preparation can be followed by this
step to restore the region and capital fields. No network access during the build.

The tests check the relations against the COG tables, the capitals of Normandie
and Bourgogne-Franche-Comté, the coverage of points and regions, and the stability
of older notes. Display in each Anki client remains a real-world validation,
separate from these automatic checks.

## Additional city selection of 21 October 2026

Twelve editorial landmarks are added to the 101 capitals: Antibes, Cannes,
Aix-en-Provence, Brest, Saint-Malo, Reims, Roubaix, Tourcoing, Mulhouse,
Villeurbanne, Le Havre and Saint-Denis (Seine-Saint-Denis). This is not a
population ranking. The selection and the COG codes are in
`catalog/additional-cities.yml`, reused by the administrative preparation.
The 113 points remain 2025 town halls, without claiming to represent urban areas.

The questions specify « Île-de-France » or « océan Indien » (Indian Ocean) for the two
Saint-Denis; these hints avoid giving away the department in a
city → department question. The Saint-Denis in Île-de-France shares the local Paris framing.
