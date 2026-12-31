# Detailed maps for Luxembourg: a proposal

This proposal is for discussion. It leaves the choice of region and sources to the maintainers.
It follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). The [companion JSON](regions-lu-proposed.json)
lists one country and twelve canton alternatives, with source titles, download URLs and full hashes.
No code reads it. Nothing here changes the app or ships in a pack.

## How things were checked

An AI assistant checked the sources on **29 December 2026 UTC** and ran the repository’s code at `2ec41fb`.
**Opened** means the page, licence, API reply or stated part of a file was fetched and read.
**Search only** means a search result without a readable source. No recommendation relies on one.
**Not checked** marks a specific gap, including blocked pages. **Measured** means a count or test on the
files named here. All cited data downloads worked without an account or API key. A partial HTTP 206
response verifies only the bytes read.

- **One map avoids duplication.** Twelve padded canton boxes would include 1,100,895 address rows between them.
  The whole country has 179,871 rows in the same file.
- **Address points are approximate.** Luxembourg publishes coordinates under CC0, but some are parcel
  centres. The official address register also has thousands of numbered records without a matching point.
- **A name can be present in the input and missing from search.** The extract carries all three names
  for Luxembourg, Esch-sur-Alzette and Differdange. The current place builder drops the six Luxembourgish
  and German alternatives in those examples.
- **The first build can stay small.** The existing place builder produced 2,592 places and 2,348 help
  points in under 1 MiB. The national rescue markers and AED locations need separate treatment.

## What a region is

Use **one country region, `LU`, with the existing map key `eu-lu`**. Luxembourg covers 2,586 km².
Its [12 cantons](https://luxembourg.public.lu/en/society-and-culture/territoire-et-climat/territoire.html) group 100 municipalities
(*communes*). The cantons have no separate administration. The [cadastre](https://data.public.lu/fr/datasets/limites-administratives-du-grand-duche-de-luxembourg/)
keeps the three districts abolished in 2015 as historical data (both pages opened).

A canton cut would duplicate most of what someone needs next door. Of 66 pairs of canton boxes, 23
overlap in positive area before padding and 64 after it. To measure that effect, I joined the
[BD-Adresses CSV](https://download.data.public.lu/resources/adresses-georeferencees-bd-adresses/20261221-033127/addresses.csv) by `lau2` to the
boundary file’s `communes.LAU2`, read `CANTON` and tested each longitude and latitude against all twelve
rectangles, edges included. Every row matched a commune and fell inside its own unpadded box.

| Selection | Address rows counted across boxes | Copies per source row |
|---|---:|---:|
| National box, with or without margin | 179,871 | 1 |
| Twelve raw boxes | 259,593 | 1–3 |
| Twelve padded boxes | 1,100,895 | 2–11 |

Even Vianden’s padded box takes 38,307 rows for just 2,007 of its own. Luxembourg canton takes 150,490,
including 109,190 from elsewhere. A padded box filter would select each address row 6.12 times on
average. Compression and indexing would affect file sizes.

### Codes

I checked `LU`, `eu-lu`, all twelve ISO 3166-2:LU codes and their suffixes against the 52
`STATE_CODES` in [address_search.py](../engine/address_search.py) and the 52 `NAMES` keys in
[state_maps.py](../packaging/state_maps.py). Neither table contains `LU`, `eu-lu` or a full canton code.
The same three suffixes collide in both tables.

| Canton | Bare code | Existing use |
|---|---|---|
| `LU-CA` Capellen | `CA` | California |
| `LU-ME` Mersch | `ME` | Maine |
| `LU-WI` Wiltz | `WI` | Wisconsin |

Keep all prefixes. Dropping the prefix from `LU-LU` would also confuse the canton with the country.
The codes come from [GeoNames](https://www.geonames.org/lu/administrative-division-luxembourg.html) and the trilingual
[ISO list reproduced on Wikipedia](https://en.wikipedia.org/wiki/ISO_3166-2:LU) (opened via the web reader,
direct GET 403). The [exonym table](https://www.geonames.de/coulu.html) agrees but cites the same list.
[ISO itself](https://www.iso.org/obp/ui/#iso:code:3166:LU) was **not checked** beyond a 403 challenge and a JavaScript shell.

- [europe-countries.json](../packaging/europe-countries.json) already calls the extract `luxembourg`,
  ISO `LU`, map `eu-lu`. Its Geofabrik box is `5.733, 49.4455, 6.5322, 50.185`. Both
  [build_packs.py](../packaging/build_packs.py) and `state_maps.py` add 0.15° per side without
  rounding, giving `5.583, 49.2955, 6.6822, 50.335`. The ACT proposal below rounds outward.
- [country-publication.json](../packaging/country-publication.json) has an empty country list.
  A recognised map key alone does not publish a map. A future `addresses/LU.sqlite` fits the two-capital
  index rules in [manifest.py](../engine/setup/manifest.py) and [install.py](../engine/setup/install.py).
  Neither `eu-lu` nor a full canton code fits those address rules.

### Boxes

The Administration du cadastre et de la topographie (ACT) publishes [Limites administratives du Grand-Duché
de Luxembourg](https://data.public.lu/fr/datasets/limites-administratives-du-grand-duche-de-luxembourg/) under CC0. I used the 5 December
[limadmin.geojson](https://download.data.public.lu/resources/limites-administratives-du-grand-duche-de-luxembourg/20261205-040014/limadmin.geojson) (opened, 1,208,395 bytes,
SHA-256 `78befcec…2a27d687`). It groups four FeatureCollections. The extrema of every vertex of the
twelve `cantons` together equal those of `pays`. Coordinates below are WGS84 degrees in **west, south,
east, north** order. Subtract 0.15° west and south, add 0.15° east and north, then round the lower
edges down and the upper edges up to 0.01°. This keeps the `map_sets.state` margin.

| Code | French | Luxembourgish | German | Polygons | Raw box | With margin |
|---|---|---|---|---:|---|---|
| `LU` | Luxembourg | Lëtzebuerg | Luxemburg | 1 | 5.7357079521, 49.4478586751, 6.530897832, 50.1827988706 | 5.58, 49.29, 6.69, 50.34 |
| `LU-CA` | Capellen | Kapellen | Capellen | 1 | 5.8477613482, 49.5462030836, 6.1041848419, 49.72372864 | 5.69, 49.39, 6.26, 49.88 |
| `LU-CL` | Clervaux | Klierf | Clerf | 1 | 5.8189870003, 49.9323280683, 6.1726141123, 50.1827988706 | 5.66, 49.78, 6.33, 50.34 |
| `LU-DI` | Diekirch | Diekrech | Diekirch | 1 | 5.9701871002, 49.7853785475, 6.3143105073, 49.9552514537 | 5.82, 49.63, 6.47, 50.11 |
| `LU-EC` | Echternach | Iechternach | Echternach | 1 | 6.2366575067, 49.730415848, 6.530897832, 49.8598819965 | 6.08, 49.58, 6.69, 50.01 |
| `LU-ES` | Esch-sur-Alzette | Esch-Uelzecht | Esch an der Alzette | 1 | 5.8081259655, 49.4478586751, 6.2406510528, 49.5898225026 | 5.65, 49.29, 6.40, 49.74 |
| `LU-GR` | Grevenmacher | Gréivemaacher | Grevenmacher | 1 | 6.1669980783, 49.5900392481, 6.5171487933, 49.7556533909 | 6.01, 49.44, 6.67, 49.91 |
| `LU-LU` | Luxembourg | Lëtzebuerg | Luxemburg | 1 | 5.9984344785, 49.5169888214, 6.3096337733, 49.6923056425 | 5.84, 49.36, 6.46, 49.85 |
| `LU-ME` | Mersch | Miersch | Mersch | 1 | 5.9859216044, 49.6813430068, 6.2795370197, 49.8344381038 | 5.83, 49.53, 6.43, 49.99 |
| `LU-RD` | Redange | Réiden-Atert | Redingen | 1 | 5.7393131306, 49.7019582458, 6.0411567898, 49.8886912716 | 5.58, 49.55, 6.20, 50.04 |
| `LU-RM` | Remich | Réimech | Remich | 1 | 6.2192148599, 49.4595053338, 6.3822904017, 49.6284112486 | 6.06, 49.30, 6.54, 49.78 |
| `LU-VD` | Vianden | Veianen | Vianden | 1 | 6.087198162, 49.8707251878, 6.235389025, 49.9875640619 | 5.93, 49.72, 6.39, 50.14 |
| `LU-WI` | Wiltz | Wolz | Wiltz | 1 | 5.7357079521, 49.8524316857, 6.0608407934, 50.0322095156 | 5.58, 49.70, 6.22, 50.19 |

- **Pieces and neighbours.** The generalized national polygon has no holes or detached territory.
  Each canton is also one polygon without holes. The 100 communes have 101 polygon parts because
  Steinfort (`0110`) has two. The box reaches into Belgium, France and Germany.
- **River border.** The [environment portal](https://environnement.public.lu/fr/waasser/rivieres/reseau_hydrographique.html)
  describes shared German and Luxembourg territory on the border reaches of the Our, Sûre and Moselle.
  The [detailed ACT Shapefile](https://download.data.public.lu/resources/limites-administratives-du-grand-duche-de-luxembourg/20261205-041955/limadmin-shp.zip)
  has two separate `LIMADM_CONDOMINIUM` polygons. They reach 6.531248° E, just beyond the raw
  `pays` box. Transforming the detailed LUREF data from EPSG:2169 to WGS84 gave the same padded
  national box. It includes both polygons, and each detailed canton fits its own padded box (opened,
  measured). Keep the box as a selection window. It cannot settle jurisdiction.
- **Independent check.** [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)
  v5.1.1 (opened via the [direct ZIP](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip))
  gives `5.714927, 49.441324, 6.502579, 50.174975` for `LUX`. The largest edge difference is
  0.02832° in the east. Use ACT for the build.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). The [JSON](regions-lu-proposed.json) gives each publisher’s
catalogue title and the exact files tested. The checks below used anonymous GETs. **Opened** includes
the catalogue and licence for each source. A byte range is labelled explicitly.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | ACT [Lidar 2024](https://data.public.lu/fr/datasets/lidar-2024-releve-3d-du-territoire-luxembourgeois/), bare-earth MNT | CC0 | opened, first 64 KiB of the GeoTIFF (206) |
| Water (`water.sqlite`) | USGS NHD | Administration de la gestion de l’eau [Cours d’eau](https://data.public.lu/fr/datasets/cours-deau/) and ACT [Surface d’eau](https://data.public.lu/fr/datasets/bd-l-tc-surface-deau/) | CC0 | opened, full GeoPackage and GeoJSON |
| Dams and flood zones | USACE NID | Géoportail [Dam or Weir](https://data.public.lu/fr/datasets/inspire-annex-i-theme-hydrography-physical-waters-man-made-object-dam-or-weir-bd-l-tc-2/) and [extreme flood hazard](https://data.public.lu/fr/datasets/inspire-annex-iii-theme-natural-risk-zones-flood-hazard-maps-extreme-3/) | CC0 | opened, both GML files in full |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Ministry of Housing and Spatial Planning, [LIS-L Land Use](https://data.public.lu/fr/datasets/lis-l-land-use-2007-2015-2018-2021-2024/) and [Land Cover](https://data.public.lu/fr/datasets/lis-l-land-cover-2018-2021-2024/) | CC0 | opened, manual, workbook and first 1 MiB and 64 KiB of the respective data files (206) |
| Buildings (`buildings.sqlite`) | Microsoft footprints, OSM heights | ACT [BD-L-BATI3D 2023](https://data.public.lu/fr/datasets/base-de-donnees-nationale-des-batiments-3d-2023/), revision 2 | CC0 | opened, full footprint ZIP and first MiB of Beaufort CityGML ZIP (206) |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | [OpenStreetMap via Geofabrik](https://download.geofabrik.de/europe/luxembourg/index.html) for names and ACT for administrative units | ODbL 1.0, CC0 | opened, full PBF and boundaries. OSM places built |
| Roads (base map) | OSM | OpenStreetMap contributors via the same [country extract](https://download.geofabrik.de/europe/luxembourg/luxembourg-261228.osm.pbf) | ODbL 1.0 | opened, 141,783 ways carrying `highway`. Road build not checked |
| Addresses (`addresses/LU.sqlite`) | Overture Maps | ACT [BD-Adresses](https://data.public.lu/fr/datasets/adresses-georeferencees-bd-adresses/) and [national register (CACLR)](https://data.public.lu/fr/datasets/registre-national-des-localites-et-des-rues/) | CC0 | opened, full CSV and register ZIP |
| Help points (`poi` in `national.sqlite`) | OSM | OpenStreetMap contributors via Geofabrik, then the two CGDIS files below | ODbL 1.0, CC0 by source | opened, PBF built and both official CSVs counted separately |

### What the files actually contain

- **Terrain.** The 0.5 m ground model has 114,617 × 163,687 cells in LUREF (EPSG:2169). Its file
  alone is 40,131,787,860 bytes. Reproject and resample before tiling. The surface model (MNS)
  includes objects above ground. Full raster values were **not checked**.
- **Water.** The 6,032 stream records include 4,556 temporary ones. Preserve the distinction from
  312 primary and 1,164 secondary records. In the 2022 surface file, take `NATURE` 0 (935 flowing)
  and 1 (2,951 standing, including impoundments) from 5,280 polygons. Other codes include treatment
  basins and pools. Neither file establishes drinking-water safety.
- **Dams.** The 66 `DamOrWeir` lines combine two types of structure. All conditions are unknown.
  Leave capacity, height and hazard rating empty. The separate `HWGK2021_HQext` scenario has
  2,819 polygon patches in one surface collection. Its likelihood and intensity are missing.
  Keep it apart from structures and live warnings. Both files use EPSG:3035.
- **Crops.** In `LandUse_status_2024.LU1_2024`, use 231 for vineyards and 232 for fruit trees as
  an orchard proxy. Some orchards also fall in 220 (grassland). The [manual](https://download.data.public.lu/resources/lis-l-land-use-2007-2015-2018-2021-2024/20260928-070324/luxembourg-lis-l-land-use-database-2007-2015-2018-2021-and-2024-user-manual.pdf)
  (pp. 9, 21, 50–52) and primary [nomenclature](https://download.data.public.lu/resources/lis-l-land-use-2007-2015-2018-2021-2024/20260928-071201/nomenclature-lisl-full.xlsx)
  say 233 means other uses, despite the workbook’s INSPIRE sheet saying *verger*. Exclude 233 pending
  clarification. No separate berry class was identified. Use physical land cover for context only.
  Parcel counts and raster contents were **not checked**.
- **Buildings.** The ACT file contains 238,189 roof-derived outlines, including 1,101 with non-Luxembourg
  commune labels. Its survey description mentions 20 m², yet 6,983 records have an area at or below
  that threshold. Keep the actual records. The `zmin` column gives no building height. All 438 complete
  buildings read in the Beaufort sample had `bldg:measuredHeight` in metres and `gml:id` matching
  a footprint `buildingid`. Nationwide height coverage was **not checked**.

### Help points and emergency numbers

The [Corps grand-ducal d’incendie et de secours (CGDIS)](https://112.public.lu/fr/urgences/112.html)
confirms **112** for urgent medical help, fire and rescue. The [Police Grand-Ducale](https://police.public.lu/fr/votre-police/appel-urgence-113.html)
separately confirms **113** for police emergencies (both opened). These numbers apply nationwide.
This proposal adds no emergency content to the app.

The measured OSM output includes 15 hospitals, 17 clinics, 110 pharmacies, 58 police points,
146 fire stations, 153 drinking-water points and 40 shelters. These are mapped features. Emergency
departments, opening hours, current access and operational status were **not checked**.

- Of 1,398 raw `amenity=shelter` objects, 914 specify `public_transport`. The builder excludes that
  type. It keeps weather shelters, basic huts, named untyped shelters and certain tourism huts.
  A shelter pin promises neither evacuation assistance nor an overnight bed.
- The PBF has 258 `emergency=defibrillator` nodes. Only 60 explicitly say `access=yes` and 187 lack
  an access tag. The builder has no AED class. No AED availability can be inferred from these counts.
- CGDIS publishes [fire and rescue centres](https://data.public.lu/fr/datasets/emplacements-des-centres-dincendie-et-de-secours/)
  (CC0, 95 rows with WGS84 and LUREF, decimal commas) and [Rettungspunkte](https://data.public.lu/fr/datasets/installation-des-points-de-secours-rettungspunkte/)
  (ODbL, 2,029 named rescue markers at 2,027 coordinate pairs). Both opened. The latter page describes
  a 59-point pilot, while its 8 December CSV covers many more. Keep both codes at repeated locations.
  Confirm the marker datum before import. A marker identifies a meeting point for rescuers.
  Check the centres for overlap with OSM before adding them.

**Not usable as found.** The following pages opened, but no open redistribution terms for these location
lists were verified. Exclude them from the build.

| Source | Limit |
|---|---|
| [Staying Alive LU](https://stayingalive.lu/en/homepage/) and its [privacy policy](https://stayingalive.lu/sa_lu/gdpr_en.html) | Public AED locator. No verified open register download. |
| [Wiltz public defibrillators](https://www.wiltz.lu/fr/vie-locale/sante-et-soins/defibrillateurs-publics) | Municipal page reserves rights. |
| [Infocrise reception centres](https://infocrise.public.lu/fr/accident-nucleaire/gestes-protection/evacuation-et-centres-accueil/centres-accueil.html) and [terms](https://infocrise.public.lu/fr/support/aspects-legaux.html) | Guidance for a nuclear evacuation. No open feed of active centres verified. |
| [Foyers d’urgence](https://mfsva.gouvernement.lu/fr/le-ministere/attributions/solidarite/sans-abrisme-logement/foyers-d-urgence.html) and [terms](https://mfsva.gouvernement.lu/fr/support/aspects-legaux.html) | Overnight accommodation for people facing homelessness. The right to read or print a page does not establish redistribution rights. |

## How addresses are written

[POST Luxembourg](https://www.post.lu/fr/particuliers/colis-courrier/bien-rediger-une-adresse) and the
[Universal Postal Union’s Luxembourg sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/luxEn.pdf)
(opened) put the addressee first, then the house number, comma and street. The next line has
`L-` and four digits **before the locality**. Add the country for mail from abroad.
The [ACT specification](https://act.public.lu/dam-assets/fr/publications/documents-techniques/specs_fichiers_adresses.pdf)
gives this example, also present in BD-Adresses.

```text
54, Avenue Gaston Diderich
L-1420 Luxembourg
```

POST shows P.O. boxes (`BP`) and bulk user codes separately. Its advice to use the first number
for a postal form like `6/8` should not turn a compound map address into a guessed point.
Keep the four digits as text and accept the prefix or bare digits in a locality search.

### What the address files cover

The [BD-Adresses page](https://data.public.lu/fr/datasets/adresses-georeferencees-bd-adresses/) and its
[API record](https://data.public.lu/api/1/datasets/adresses-georeferencees-bd-adresses/) link the
21 December CSV (opened, 28,225,700 bytes, SHA-256 `a75e1aa2…3edcf1b3`). Measured after the header
in this UTF-8 file with a byte order mark and semicolon separators.

| Check | Result |
|---|---|
| Rows and keys | 179,871 rows and distinct `id_geoportail` values, 179,288 distinct `id_caclr_bat` values |
| Coordinates | All rows have finite `lon_wgs84`, `lat_wgs84`, `coord_est_luref` and `coord_nord_luref`. Both systems give 179,838 distinct pairs. Three positions have 12 rows each |
| Display address | 179,289 distinct combinations of `rue`, `numero`, `localite` and `code_postal`. 536 combinations recur |
| Postcodes | 4,201 distinct values, all four digits. 55,800 rows share a number and postcode with another row |
| Places and streets | 542 locality strings in 100 communes. `localite` differs from `commune` on 81,372 rows. 5,762 street strings, 8,748 street IDs |
| House numbers | 162,436 digits only, 17,156 with one letter, 241 numeric ranges, 18 with several letters, 5 other hyphenated forms and 15 blank |

ACT describes manual placement and automated centroids of the parcel or its largest building.
The cadastral plan can be offset relative to LUREF. There is no placement-method or apartment column.
Treat these as approximate address points. Preserve the source ID even at shared coordinates. Keep
`65A`, `1BIS`, `22-26` and `18C-D` intact, with any user-entered flat or floor separate and unverified.
Do not invent entrances, intermediate numbers or a house match for a blank number.

**Omissions measured against the register.** The same day’s [CACLR ZIP](https://download.data.public.lu/resources/registre-national-des-localites-et-des-rues/20261221-033003/caclr.zip)
is open without credentials. ACT requires registration with the CTIE gateway and approval for separate
REST access (**not checked**). I used the [ASCII specification](https://act.public.lu/fr/publications/telechargement-documents/technique/specs_fichiers_adresses.html)
and joined `IMMEUBLE.NUMERO_INTERNE` numerically to `id_caclr_bat`. Of 248,802 IDs, 203,485 had
no end date (`?` in column 28). All 179,288 distinct CSV IDs matched, and every street ID agreed.

Of the **24,197** open-ended IDs absent from the CSV, 9,379 had number `000` and three other records
were provisional. The remaining 14,815 had nonzero numbers with `INDIC_NO_INDEF` and
`INDIC_PROVISOIRE` both `N`. Those street-ID and number-with-suffix pairs were also absent.
This counts register records. It cannot tell us how many homes lack a point. One matched ID,
`235162` in Echternach, has two CSV points with different postcodes (`5417` and `6417`).
The register says `6417`. Flag the disagreement for review.

### Three languages in one search

| Luxembourgish | French / CSV locality | German | CSV rows with that locality | OSM node |
|---|---|---|---:|---:|
| Lëtzebuerg | Luxembourg | Luxemburg | 21,233 | 52943358 |
| Esch-Uelzecht | Esch-sur-Alzette | Esch an der Alzette | 7,309 | 1628731564 |
| Déifferdeng | Differdange | Differdingen | 2,993 | 265466889 |

All three OSM nodes carry the Luxembourgish and German names. None of those six names occurs as an
exact CSV locality or commune or in the register’s locality aliases. The register has 144 locality
alias rows and 1,539 street alias rows, including historical links and entries without a language.
Use street IDs and locality together. For example, `Gaessel` links to *Rue de la Forêt* in Garnich
(`00814`), a different street from the Luxembourg example below (`00242`).

The CSV itself has *Haaptstrooss*, *Mühlenweg* and *Rue de la Forêt*. Street names on 29,088 rows
contain non-ASCII characters. In the PBF, 62 ways with `highway` have `name` and all three language
tags. Way 9646329 has *Mënstergaass*, *Rue Munster* and *Münstergasse*. These are way counts.
Do not assume trilingual coverage or translate street names mechanically.

### What the current search does

I called [address_search.py](../engine/address_search.py) with three separate `LU.sqlite` test indexes,
each holding the same five real ACT rows. Two used the existing `us` and `de-1` normalizers.
The third used US keys with an unrecognised `meta.norm` of `lu-1` to test dispatch. These five rows
test specific cases. They cannot establish national search accuracy.

| Query or test | Measured result |
|---|---|
| `65A, Rue de la Forêt, L-1534 Luxembourg` | The comma fails `is_address_query()`. `_parts_de()` takes `1534` as the house number. No hit |
| `65A Rue de la Forêt, L-1534 Luxembourg` | `_parts()` leaves `l 1534` in the words. Both paths expect a five-digit postcode. No hit even with bare `1534` |
| `1420 Luxembourg` or `L-1420 Luxembourg` | The first looks like US house 1420. The German parser reads the second as house 1420 on street `l` |
| `65A Rue de la Forêt Luxembourg` | Both existing schemes find the point. The US path credits Overture Maps despite ACT metadata. `65 A` and `Foret` substitutions miss |
| `22-26 Rue d’Oetrange Canach` | Only the US path matches |
| Each of the three locality triplets above | With `65A Rue de la Forêt`, `32A Rue Zénon Bernard` and `2A Avenue de la Liberté` respectively, only the three CSV spellings match in each existing scheme. No `lu-1` query matches |

Both normalizers give `rue de la for t`, `l tzebuerg` and `d ifferdeng`. A future `lu-1` rule needs
explicit dispatch, correct source display, original spellings, accent-folded secondary keys, scoped
aliases, optional punctuation and exact house-number matching. Parse the postcode separately from the
number and locality. [build_addresses.py](../tools/build_addresses.py) filters `country = 'US'`, takes
two state letters and five postcode characters and title-cases the city. Even a Luxembourg box would
retain the US filter, and a literal `L-1534` would lose its last digit.

## Licences and attribution

- **CC0 1.0, no share-alike.** The ACT, water administration, Géoportail, LIS-L and CGDIS centre
  records above link the [deed](https://creativecommons.org/publicdomain/zero/1.0/). Both the deed and
  [legal code](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) opened. The publisher waives its
  copyright and related rights, including database rights, as far as the law permits, with a fallback
  licence covering reuse including commercial use. No credit wording is required. Retain publisher,
  dataset, date and checksum for provenance. Third-party rights and accuracy remain separate questions.
- **ODbL 1.0, share-alike for derivative databases.** Use “© OpenStreetMap contributors” and identify
  the data as licensed under the Open Database License 1.0. The [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  accept that wording. Show a legible credit with the map and include the [copyright URL](https://www.openstreetmap.org/copyright)
  and [ODbL text or URI](https://opendatacommons.org/licenses/odbl/1-0/) in the offline material. Keep notices with the
  database and documentation. For public use of a derivative database or its output, offer the database
  in machine-readable form under ODbL or provide the changes and method including additions
  (§§4.2–4.7, opened).
- **CGDIS rescue markers also carry ODbL.** The [linked summary](https://opendatacommons.org/licenses/odbl/summary/)
  and full terms opened. No publisher-specific wording was found. A proposed notice under §4.3 is
  “Contains information from Installation des points de secours "Rettungspunkte", which is made
  available here under the Open Database License (ODbL).” Link the dataset and licence. Keep the
  CGDIS source distinct from OSM and the CC0 centre file.
- **Natural Earth**, [public domain](https://www.naturalearthdata.com/about/terms-of-use/) (opened), requires
  neither credit nor share-alike. “Made with Natural Earth.” is optional. Only the extent was compared.
  The four help sources without verified redistribution terms stay out.

## Suggested first pilot build

Build **places and help points for the whole country** in a fresh local directory. Use
[build_places_region.py](../tools/build_places_region.py) unchanged. Pin these two inputs by the
full SHA-256 values under `osm_extract` and `bbox_source` in the [JSON](regions-lu-proposed.json).

| Input | What to check | SHA-256, abbreviated |
|---|---|---|
| [Geofabrik Luxembourg PBF](https://download.geofabrik.de/europe/luxembourg/luxembourg-261228.osm.pbf) | 48,217,917 bytes, header timestamp `2026-12-28T21:21:02Z` | `7d91aa83…dbf90928` |
| [ACT boundary file](https://download.data.public.lu/resources/limites-administratives-du-grand-duche-de-luxembourg/20261205-040014/limadmin.geojson) | 1,208,395 bytes. Derive and verify the rectangle before running the builder | `78befcec…2a27d687` |

The public latest link redirected to the dated PBF above. Archive those bytes for repeatability.
The builder takes the rectangle derived from ACT. For a repeat run, use a Python environment with
`osmium` installed, save the PBF as `lu.osm.pbf` in the scratch directory and run from the repository root.

```powershell
$work = 'D:\lastbook-builds\regions\lu'
python -B tools/build_places_region.py "$work\lu.osm.pbf" --region LU --bbox=5.58,49.29,6.69,50.34 --out "$work\pilot-lu"
```

**Measured at `2ec41fb`** on Windows with Python 3.13.13, osmium 4.4.0 and SQLite 3.50.4.
Both runs used new output directories. Both files passed `PRAGMA integrity_check` in each run.

| Output | Stored rows | Bytes with `--region LU` | Bytes with `--region Luxembourg` |
|---|---:|---:|---:|
| `places.sqlite` (`place` plus `place_fts`) | 2,592 | 475,136 | 495,616 |
| `national.sqlite` (`poi` only, plus builder metadata) | 2,348 | 262,144 | 262,144 |
| **Two files** | | **737,280** | **757,760** |

The same locations occur in both runs. Prefer `LU` because the region label is stored in every indexed
`detail`. With the full label, the `Luxembourg` prefix query matches all 2,592 places. With `LU` it
matches four, with the city first by rank and BM25. `Lu` still matches every row. These tests used
the first full set of prefix terms from [server.py](../server.py) directly in FTS5, before any
fallback, result limit or app ranking. The builder’s `local_name()` keeps at most one alternative,
prefers Chinese for the capital and selects Russian for the other two towns. It never tries `name:lb`
or `name:de`. None of the six alternatives in the table above matched that full query.

**Border check.** All rows also fit the current `eu-lu` packaging box. Testing stored points against
the generalized ACT `pays` polygon left 68 places and 54 help points outside. Keep these visible in
the build report as border context, without assuming jurisdiction. Summing selections of these same
rows across the twelve padded canton boxes would give 16,086 place and 14,794 help-point occurrences.

For the first builder change, check both input hashes, the box, stored counts, both integrity results
and a capital search. Keep an ODbL notice with the output. The two files measure the finder and
help points only. Leave roads, terrain, water, crops, buildings, address indexing, alias changes,
official rescue layers, AEDs, Setup and publication for later work. No installed app or complete
map pack was tested. The country publication checks still require detailed layers and visible credits.
