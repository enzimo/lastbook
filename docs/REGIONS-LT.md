# Detailed maps for Lithuania: a proposal

This is a proposal for discussion. It leaves the decision on detailed maps for Lithuania to the maintainers.
It follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and the [UAE](REGIONS-AE.md) and
[Netherlands](REGIONS-NL.md) examples. No code reads [regions-lt-proposed.json](regions-lt-proposed.json).
Nothing here changes the app or the build, and nothing ships.

**How things were checked.** On 31 December 2026 UTC an AI assistant read public records and downloads
without an account, checked the repository at `7abe0b4` and ran the existing place builder on scratch storage.
**Opened** means the named page, file or stated portion was fetched and read. **Search only** means the
content appeared in search but the page was inaccessible or returned only a shell. **Not checked** marks
a missing test. **Measured** identifies results from files or code. Retrieval dates describe the checks.

Four findings shape the proposal.

- **One map fits the first build.** The place finder and points of interest (POIs) took 4.52 MiB together.
  Cutting ten padded rectangles would count 18,397 of its 22,741 place rows more than once.
- **The extract crosses borders.** The unfiltered builder gave a village in Russia the detail
  `Lithuania (OpenStreetMap)`. The national Address Register (AR) provides county polygons for a membership test.
- **Address points are available.** The point and text files share 1,134,106 IDs. Some rows lack a street or
  postcode, and 150 IDs occur on only one side of the join.
- **Spelling and aliases behave differently.** `Siauliai` finds Šiauliai in the scratch index.
  `Wilno` misses Vilnius even though the OSM city node has the Polish name.

## What a region is

**Propose one nationwide region, `LT` (Lietuva).** The [Ministry of Foreign Affairs](https://www.mfa.lt/en/travel-and-residence/about-lithuania/1338)
gives about 65,300 km² and ten counties (*apskritys*) containing 60 municipalities (*savivaldybės*)
(opened via web reader). The register files give the same counts. Keep the counties as possible later
download units if terrain, buildings or address indexes make a national pack too large.

Geofabrik offers a [single national extract](https://download.geofabrik.de/europe/lithuania/index.html) (opened). A county cut would need to select
its own features. Counting the scratch rows in each rectangle shows the cost of simply using boxes.

| Selection | Place rows | POI rows |
|---|---:|---:|
| Whole extract, once | 22,741 | 7,748 |
| Inside or touching a county polygon | 22,090 | 7,720 |
| Sum across ten unpadded boxes | 36,741 | 10,331 |
| Sum across ten padded boxes | 50,761 | 13,607 |
| Distinct rows in at least two padded boxes | 18,397 | 4,130 |

The ten padded boxes together include every scratch row. Kaunas County alone has 2,658 places by polygon
and 8,222 by padded box. The JSON gives all ten comparisons. Counts use stored points, including the
builder's representative points for areas. No point matched two county polygons. The sums measure
overlap in this extract. They do not predict the size of a complete map.

### Codes

Use `LT` for the country. Reserve full ISO 3166-2:LT codes for any county split. The ten codes below
match the [ISO list reproduced on Wikipedia](https://en.wikipedia.org/wiki/ISO_3166-2:LT) and all ten geoBoundaries `shapeISO`
values (opened). Municipal codes run from `LT-01` to `LT-60`. ISO's own register was **not checked**.

- In both [STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py),
  `AL` is Alabama and `UT` is Utah. Neither contains `LT`, `KL`, `KU`, `MR`, `PN`, `SA`, `TA`, `TE` or `VL`.
  Never shorten `LT-AL` or `LT-UT` to its suffix. `LT.sqlite` fits the two-capital address rule in
  [manifest.py](../engine/setup/manifest.py) and [install.py](../engine/setup/install.py).
  County IDs and `eu-lt` do not.
- Keep the existing `eu-lt` build key in [europe-countries.json](../packaging/europe-countries.json),
  with `iso: LT`, extract `lithuania` and box `20.6186, 53.8922, 26.8387, 56.4533`.
  [country-publication.json](../packaging/country-publication.json) has an empty `countries` object.
  Lithuania is not enabled for publication. The coverage and attribution checks still apply.

### Boxes

Registrų centras publishes [counties](https://data.gov.lt/datasets/1344/) and [municipalities](https://data.gov.lt/datasets/1345/)
as high-value datasets under CC BY 4.0 (opened). The full [county file](https://www.registrucentras.lt/aduomenys/?byla=adr_gra_apskritys.json) was
9,590,360 bytes, SHA-256 `63df82e2…f16fd456`. The [municipal file](https://www.registrucentras.lt/aduomenys/?byla=adr_gra_savivaldybes.json)
was 18,365,159 bytes, SHA-256 `1928f02c…720a4f4d`. Both have `formav_dat = 2026-12-01` throughout.
That field records file formation. Retrieval was 2026-12-31 UTC.

I transformed all 269,334 county vertices, counting ring closures, from EPSG:3346 to WGS 84 with longitude
first. The table shows extrema to eight decimals. From the unrounded values, expand each side by 0.15°
and round **out** to 0.01°. [build_packs.py](../packaging/build_packs.py) adds the same margin to US ZIP
centres or to the stored country box. Outward rounding is the proposal's reporting convention.
The JSON includes file and canonical feature hashes, per-feature IDs, vertex counts, and all 60 municipality
names grouped by `APS_KODAS`.

| Code | Name | Local name | Municipalities | Polygons | West, south, east, north | With margin |
|---|---|---|---:|---:|---|---|
| `LT` | Lithuania | Lietuva | 60 | 10 source polygons | 20.95398656, 53.89679137, 26.83551815, 56.45040651 | 20.80, 53.74, 26.99, 56.61 |
| `LT-AL` | Alytus | Alytaus apskritis | 5 | 1 | 23.31240721, 53.89679137, 25.02479062, 54.56349613 | 23.16, 53.74, 25.18, 54.72 |
| `LT-KL` | Klaipėda | Klaipėdos apskritis | 7 | 1 | 20.95398656, 55.18038501, 22.02484717, 56.38514413 | 20.80, 55.03, 22.18, 56.54 |
| `LT-KU` | Kaunas | Kauno apskritis | 8 | 1 | 22.67003606, 54.45469416, 24.81160525, 55.57674290 | 22.52, 54.30, 24.97, 55.73 |
| `LT-MR` | Marijampolė | Marijampolės apskritis | 5 | 1 | 22.58924225, 54.25334036, 23.79379345, 55.10486491 | 22.43, 54.10, 23.95, 55.26 |
| `LT-PN` | Panevėžys | Panevėžio apskritis | 6 | 1 | 23.87944419, 55.38666250, 26.04615172, 56.45040651 | 23.72, 55.23, 26.20, 56.61 |
| `LT-SA` | Šiauliai | Šiaulių apskritis | 7 | 1 | 22.46561526, 55.46302829, 24.18259871, 56.41485201 | 22.31, 55.31, 24.34, 56.57 |
| `LT-TA` | Tauragė | Tauragės apskritis | 4 | 1 | 21.64993213, 55.02383168, 23.50427522, 55.68829524 | 21.49, 54.87, 23.66, 55.84 |
| `LT-TE` | Telšiai | Telšių apskritis | 4 | 1 | 21.51201021, 55.59698017, 22.73815186, 56.43235396 | 21.36, 55.44, 22.89, 56.59 |
| `LT-UT` | Utena | Utenos apskritis | 6 | 1 | 24.65303828, 55.03087913, 26.83551815, 55.94410544 | 24.50, 54.88, 26.99, 56.10 |
| `LT-VL` | Vilnius | Vilniaus apskritis | 8 | 1 | 24.38668258, 54.12765523, 26.75936715, 55.51768731 | 24.23, 53.97, 26.91, 55.67 |

**Cross-check.** The full [geoBoundaries ADM0](https://www.geoboundaries.org/api/current/gbOpen/LTU/ADM0/) and [ADM1](https://www.geoboundaries.org/api/current/gbOpen/LTU/ADM1/)
files (opened, build 2026-12-22) agree to eight decimals on every edge. Both use the same underlying
Address Register, so this checks processing and code assignment. Geofabrik supplies a separate comparison.

### Where a rectangle fails

- The PBF header gives `20.618591, 53.892206, 26.838730, 56.453290`. Its western limit is about 0.335°
  beyond the county envelope. The [Geofabrik polygon](https://download.geofabrik.de/europe/lithuania/lithuania.poly) (opened) has slightly
  lower precision. Although the extract box contains the register box, 39 Vilnius County vertices
  and one Klaipėda County vertex lie outside this polygon. The contemporary file cannot establish the exact
  earlier cut or a count of lost features.
- The [Curonian Spit](https://whc.unesco.org/en/list/994/) crosses the Lithuanian–Russian border (UNESCO, opened).
  Nida and Juodkrantė on the spit and Rusnė in the delta all tested inside `LT-KL`. Dieveniškės, in the
  salient toward Belarus, tested inside `LT-VL`. The PBF includes all four named nodes. Each county has
  one polygon without holes. The file shows no county exclaves, foreign enclaves or separate overseas units.
  At municipal level Panevėžys district has two pieces, and the city polygon has a hole.
- **Negative control.** The [OSM node for Детское](https://www.openstreetmap.org/node/2201658578) (Kindervietė,
  [Kaliningrad Oblast, Russia](https://www.wikidata.org/wiki/Special:EntityData/Q1201567.json), opened) is at 22.7381488 E, 54.6307977 N.
  It is in the PBF, the clipping polygon and both country rectangles. It is about 502 m outside the
  nearest county in EPSG:3346. A Lithuanian cut should exclude it.

## Sources, layer by layer

The [JSON](regions-lt-proposed.json) gives the records, file URLs, licences and limits of each check. **Opened**
below means anonymous access without an account or key to the extent stated. Only places and POIs went
through a Lastbook builder.

| Layer | US source today | Proposed Lithuanian source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), EU and ESA, DLR and Airbus | WorldDEM-30 | opened, [AWS](https://registry.opendata.aws/copernicus-dem/) list and one tile header anonymously. CDSE downloads require registration |
| Water (`water.sqlite`) | USGS NHD | [INSPIRE Hydrography](https://www.geoportal.lt/metadata-catalog/catalog/search/resource/details.page?uuid=%7B3D3C80E8-8BA2-42C4-A694-7AF725EAAB44%7D) from the environmental agency and agriculture ministry via SSVA, with open GRPK as an alternative | CC BY 4.0 | opened, [ZIP](https://www.inspire-geoportal.lt/resources/atom/hy/data/AnnexI_HY_Hydrography.zip) directory and one member. Water geometry quality not checked |
| Dams and flood defences | USACE NID | Same service, `DamOrWeir` points. OSM dams, weirs and dykes separately | CC BY 4.0 and ODbL 1.0 respectively | opened, complete dam member and PBF. Flood-defence completeness not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [Open GRPK](https://data.gov.lt/datasets/3424/) land cover via SSVA, OSM orchards and vineyards as a supplement | CC BY 4.0 and ODbL 1.0 respectively | opened, ZIP prefixes and PBF. GRPK crop classes not checked |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM contributors, footprints and mapped heights | ODbL 1.0 | opened, full [Geofabrik PBF](https://download.geofabrik.de/europe/lithuania/index.html). Height coverage not checked |
| Places (`places.sqlite`) | GNIS, Census and OSM | OSM names, later [AR localities](https://data.gov.lt/datasets/1287/) and boundaries from Registrų centras | ODbL 1.0 and CC BY 4.0 respectively | opened, PBF processed, CSV and GeoJSON downloaded |
| Roads and base map | OSM | OSM contributors via Geofabrik. Open GRPK transport is an alternative | ODbL 1.0 or CC BY 4.0 | opened, PBF and GRPK archive prefixes. No roads built |
| Addresses (`addresses/LT.sqlite`) | Overture addresses | [AR points](https://data.gov.lt/datasets/1351/) and [text](https://data.gov.lt/datasets/1342/) from Registrų centras | CC BY 4.0 on the records | opened, national ZIP and CSV compared. See file-version caveat below |
| POIs (`national.sqlite`) | OSM | OSM contributors via Geofabrik | ODbL 1.0 | opened, full PBF and scratch build. National AED register not checked |

### What the national catalogues actually offer

- **GDR10LT and GRPK.** The [full static 1:10,000 record](https://www.geoportal.lt/metadata-catalog/catalog/search/resource/details.page?uuid=%7B9F44EFEC-709F-1696-7D93-B0EA850A2D0E%7D) identifies the product as
  `GDR10LT`. Its copyright and licence fields do not establish open redistribution. **Not usable as found.**
  The [open subset](https://www.geoportal.lt/metadata-catalog/catalog/search/resource/details.page?uuid=%7B83C067E7-7EE1-4AF2-B573-2CC09250E70C%7D) is smaller. [Geoportal](https://www.geoportal.lt/geoportal/atviri-duomenys) says SSVA
  (VšĮ Statybos sektoriaus vystymo agentūra) updates it monthly. The first 4 KiB of both the
  [SHP](https://www.geoportal.lt/download/opendata/GRPK/GRPK_Open_SHP.zip) and [GDB](https://www.geoportal.lt/download/opendata/GRPK/GRPK_Open_GDB.zip) downloads contained ZIP headers (opened).
  Full archive contents and suitability for water, transport, land cover and names were **not checked**.
- **GDR50LT.** The [national catalogue](https://data.gov.lt/datasets/2561/?resource_version=612) names Nacionalinė žemės tarnyba (NŽT),
  CC BY 4.0 and a high-value 1:50,000 dataset including hydrography, relief and administrative boundaries.
  Its [Geoportal entry](https://www.geoportal.lt/metadata-catalog/catalog/search/resource/details.page?uuid=%7BC8F4086B-03E0-38A5-F5EF-F7A29A15923B%7D) gives generic restrictions. The download link led to
  [an HTML catalogue](https://www.geoportal.lt/geoportal/web/gdr50lt#savedSearchId=%7B7E555272-FD39-4916-946C-4760C534E2A8%7D&collapsed=true) (opened). Anonymous access to the vectors remains **not checked**.
  [NŽT describes registration for orders](https://nzt.lrv.lt/lt/naujienos/kaip-gauti-valstybinius-erdvinius-duomenis-ir-kodel-ne-visi-zemelapiai-yra-laisvai-prieinami-wjpi/) (opened via web reader).
  Keep this source out until the delivered file and terms can be checked.
- **Hydrography.** The [EU high-value dataset framework](https://data.europa.eu/en/news-events/news/high-value-datasets-what-has-changed-and-what-will-come-next) helps locate bulk releases.
  Check the licence of each product. The Lithuanian INSPIRE record explicitly lists CC BY 4.0 and a monthly
  release (opened). The 385,448,528-byte ZIP directory lists wetland, crossing, dam, river drainage basin,
  sluice, standing water and watercourse GML files. Two HTTP 206 ranges yielded the directory and complete
  dam member. Its 1,274 points share the `DamOrWeir` class. This count cannot distinguish dams from weirs.
  The member has no height or width elements.
  Read EPSG:4258 positions latitude first. Keep the distinction between these structures, flood defences and
  safe water supplies. There is no separate defence file in this ZIP.
- **Crops.** [NMA agricultural parcels](https://data.gov.lt/datasets/3396/) look closer to the US crop layer, but
  [the metadata](https://www.geoportal.lt/metadata-catalog/catalog/search/resource/details.page?uuid=%7B7AF3F5B2-DC58-4EC5-916C-813E994B2DCF%7D) gives copyright restrictions and no open grant (opened).
  **Not usable as found.** A raw OSM scan counted 1,739 `landuse=orchard` and 6 `landuse=vineyard`
  objects. These counts cannot establish how much cultivated land is represented. Leave the crop layer off
  until orchard, vineyard and berry classes can be mapped reliably.
- **Terrain.** GLO-30 measures the surface, including trees and roofs. The [AWS list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt)
  contained all 32 one-degree tile names in the wider N53–56 by E020–027 rectangle. The
  [Vilnius tile](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N54_00_E025_00_DEM/Copernicus_DSM_COG_10_N54_00_E025_00_DEM.tif) returned bytes 0–16383 of 30,546,011 anonymously (HTTP 206).
  The header gives 2,400 × 3,600 float32 cells. Pixels and downloads of other tiles were **not checked**.

## How addresses are written

The [UPU sheet for Lithuania](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/ltuEn.pdf) and [Lietuvos paštas](https://www.post.lt/lt/duk) (opened)
put the street before the house and the five-digit postcode before the locality. Incoming international mail
uses `LT-XXXXX`. Domestic mail can omit `LT-`. Keep the digits as text. For example, the UPU gives

```text
Laisvės pr. 40-12
LT-04340 Vilnius
LITHUANIA
```

Here `40` is the house and `12` the flat. [Postal delivery fields](https://www.post.lt/lt/prenumerata-verslui) (opened) also allow
a letter attached to the house (`2A`), a separate block (`Savanorių pr. 18 K1`) and letters on flats.
A village can have its own line followed by the post office or district municipality. Accept addresses
without a street. Keep postal boxes separate from building locations.

[Municipal language guidance](https://raseiniai.lt/kalbos-klaidos/) (opened via web reader) and the [street table](https://data.gov.lt/datasets/1293/)
support `g.` (*gatvė*), `pr.` (*prospektas*), `al.` (*alėja*) and `a.` (*aikštė*). Match types in
context. `al.` at the end of a Lithuanian street should never select Alabama. Keep the registered form for
display and add case-insensitive, accent-folded keys. The locality file has both `Abakų` and `Abakai`.
Translations require separate aliases. OSM way `211463686` in the PBF gives `Laisvės alėja`, `Aleja Wolności`
and `Laisvės Avenue`. Preserve the source and language of each, as for `Vilnius` and `Wilno`.

### A register check, separate from the builder

[Geoportal’s open products page](https://www.geoportal.lt/geoportal/atviri-duomenys) covers original AR points under CC BY 4.0.
The [RC landing page](https://www.registrucentras.lt/atviri-duomenys-ir-statistika/adresu-registro-pirminiai-duomenys-raw-data) returned a JavaScript shell (**search only** for its content).
The [catalogue attachment](https://data.gov.lt/media/filer_public/c7/57/c75751c9-7484-41e4-bb35-1f8f9a74de0e/adresai_lt.json) is dated 2021-08-25 in the record. Only its prefix was read.
A [two-row API request](https://get.data.gov.lt/datasets/gov/rc/ar/adresotaskas/AdresoTaskas?limit(2)) returned an empty `_data` array (opened). The
[national RC ZIP](https://www.registrucentras.lt/aduomenys/?byla=adr_gra_adresai_LT.zip), located through the [public importer](https://raw.githubusercontent.com/govlt/national-boundaries-api/main/create-database.sh), and
[building and parcel CSV](https://www.registrucentras.lt/aduomenys/?byla=adr_stat_lr.csv) both downloaded in full without a key. Confirm the exact ZIP's
link to the licensed release before shipping. The separate [AR2 service](https://data.gov.lt/datasets/4084/) says
*Apriboti* (restricted, opened). **Not usable as found.**

| Check | Measured result |
|---|---:|
| Point features in the ZIP, by token count | 1,134,110 |
| Parcel and building text rows, excluding header | 1,134,252 |
| Unique `AOB_KODAS` values in both | 1,134,106 |
| Point only / text only | 4 / 146 |
| Text rows with `LT-` and five digits / with leading zero | 1,133,936 / 52,434 |
| Blank postcode / blank street ID | 316 / 73,090 |
| `NR` with an ASCII letter / nonempty `KORPUSO_NR` | 152,987 / 3,763 |

These are key and field checks. Individual geometry validity and matching effective dates were **not checked**.
Join EPSG:3346 points to the text on `AOB_KODAS`, then use `GAT_KODAS`, `GYV_KODAS` and `SAV_KODAS`
for street, locality and municipality. Preserve missing fields and report both sets of unmatched IDs.
Keep [premises](https://data.gov.lt/datasets/1343/) (`PAT_KODAS`, `PATALPOS_NR`) separate under the parent
`AOB_KODAS`. Only the premises file prefix was opened.

### What the current engine does

Measured by calling [address_search.py](../engine/address_search.py) at `7abe0b4`.

| Input | Result |
|---|---|
| `Laisvės pr. 40-12, LT-04340 Vilnius` | US detection is false. `_parts_de` takes `04340` for the house and leaves the postcode empty. |
| `Laisvės pr. 40-12, 04340 Vilnius` | `_parts_de` recognizes the postcode but takes flat `12` for the house. Without `-12` it takes `40`. |
| `Savanorių pr. 18 K1` | `_parts_de` returns `None`. |
| `04340 Vilnius` | The US path takes `04340` as a house. The postcode exception in `server.py` requires a matching German index. |
| `Klaipėda Šiauliai` | Both normalizers return `klaip da iauliai`. All nine letters in `ĄČĘĖĮŠŲŪŽ` disappear. |

`find_addresses` dispatches only to `us` and `de-1` indexes. [build_addresses.py](../tools/build_addresses.py)
selects US rows, keeps two region letters and takes the first five postcode characters (`LT-04` here).
A later Lithuanian rule should parse postcode, house, block and unit before folding punctuation, keep Unicode
display names and offer accent-free matching separately from aliases.

## Licences and attribution

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derived databases.** Show
  “© OpenStreetMap contributors. Data available under the Open Database License (ODbL) 1.0.” on the map with
  [copyright information](https://www.openstreetmap.org/copyright). Retain notices, put the licence or URI in the database
  and documentation, and offer the machine-readable derivative or qualifying changes under §4.6.
  The [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) accept this credit (all opened).
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike** (opened). For the boxes here the proposed credit is
  “Valstybės įmonė Registrų centras, Lietuvos Respublikos adresų registras (AR), retrieved 2026-12-31 UTC. County bounds transformed to WGS 84 and rounded. Municipalities grouped by county. CC BY 4.0.”
  Keep the county and municipality links above, link the licence, preserve supplied notices and prior changes,
  and state actual modifications. The JSON gives proposed wording for later layers, including
  “GRPK – Georeference base cadastre © Ministry of Environment of the Republic of Lithuania” from
  [Geoportal](https://www.geoportal.lt/geoportal/en/web/en/copyright) (opened). Keep AR, hydrography and OSM data separately attributable.
- **[Copernicus WorldDEM-30, Article 6](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), no share-alike** (opened).
  For modified terrain carry both notices below. For an unchanged copy omit the leading
  “produced using Copernicus WorldDEM-30 ” from the first. Pass these duties on to distributors
  and avoid implying endorsement.

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

## Scratch trial results

From the repository root in PowerShell, with Python 3.13, `osmium==4.4.0` installed under
`D:\lastbook-builds\regions\lt\pylib`, and the [dated PBF](https://download.geofabrik.de/europe/lithuania/lithuania-261230.osm.pbf) in the scratch folder,
the command was

```powershell
$d = 'D:\lastbook-builds\regions\lt'
$env:PYTHONPATH="$d\pylib"
$env:PYTHONUTF8='1'
$env:TEMP=$d
$env:TMP=$d
python -B tools/build_places_region.py D:\lastbook-builds\regions\lt\lithuania-261230.osm.pbf --region Lithuania --out D:\lastbook-builds\regions\lt\trial
```

This used an empty target and the entire PBF, with no `--bbox`. The PBF contains 225,405,043 bytes,
SHA-256 `101a41b8…10129b4b`. [Geofabrik's MD5](https://download.geofabrik.de/europe/lithuania/lithuania-261230.osm.pbf.md5) matched.
The PBF header dates the OSM data to 2026-12-30T21:21:26Z. Check the full digest in the JSON before
repeating the trial. A later `latest` file may give different results.

Both SQLite integrity checks returned `ok`. The stored counts matched the builder's output.
`places.sqlite` held 22,741 places in 3,915,776 bytes. `national.sqlite` held 7,748 POIs, including 1,954
without a name, in 819,200 bytes. Its only tables were `poi` and `build_meta`. The sizes exclude base-map
features, addresses, terrain and all other layers.

### Help points

All 21 stored classes, counted with `SELECT cls, count(*) FROM poi GROUP BY cls`, follow.

| Class | Rows | Class | Rows | Class | Rows |
|---|---:|---|---:|---|---:|
| `ambulance_station` | 16 | `drinking_water` | 347 | `ranger_station` | 12 |
| `camp_site` | 332 | `fire_station` | 126 | `shelter` | 58 |
| `clinic` | 307 | `fuel` | 773 | `social_facility` | 99 |
| `community_centre` | 180 | `hardware` | 157 | `supermarket` | 2,620 |
| `dentist` | 310 | `hospital` | 183 | `toilets` | 1,008 |
| `doctors` | 121 | `pharmacy` | 773 | `water_point` | 5 |
| `doityourself` | 212 | `police` | 105 | `water_tank` | 4 |

**Independent raw tag subset.** The JSON's `help_points_osm_counts` counts matching nodes, ways and
relations before any builder filters. A feature can match more than one tag. Of 1,400 `amenity=shelter`
objects, 305 also had `shelter_type=public_transport`. The builder keeps weather shelters, basic huts,
named untyped shelters and certain tourism huts. Its 58 rows are unsuitable as a list of civil shelters.
It groups convenience stores with supermarkets. The 47 `emergency=defibrillator` (AED) nodes and 10
`emergency=siren` nodes have no corresponding builder class. Availability, public access and completeness
were **not checked**. Lithuania's [Emergency Response Centre](https://bpc.lrv.lt/en/about-us/about-the-centre/) gives **112**
(opened via web reader).

### Place search

I ran the [server's](../server.py) first prefix query on `place_fts` (SQLite 3.50.4, `unicode61`).
Use one double-quoted word followed by `*` per term, joined by `AND`, ordered by `p.rank, bm25(place_fts)`
with a limit of 200. The checks stop before the server re-ranks results. The installed app was **not checked**.

`Vilnius` returned two rows and `Kaunas` one, each with the city first. Each line below returned the
same ordered names, kinds and details under both spellings, with the displayed name first.

| Lithuanian | Without accents | Hits |
|---|---|---:|
| Drąsiai | Drasiai | 1 |
| Čedasai | Cedasai | 2 |
| Kęsai | Kesai | 1 |
| Klaipėda | Klaipeda | 1 |
| Įsoniai | Isoniai | 1 |
| Šiauliai | Siauliai | 5 |
| Kazlų Rūda | Kazlu Ruda | 1 |
| Jūrė | Jure | 6 |
| Panevėžys | Panevezys | 1 |

This covers `ą č ę ė į š ų ū ž`. Folding can merge distinct letters, so retain the original spelling.
The four city nodes (`27193093`, `27193090`, `27193094`, `27193269`) carry Polish and Russian names.
[The builder](../tools/build_places_region.py)
takes only the first populated alternative, starting with Chinese. The stored `detail` therefore makes
`维尔纽斯`, `考那斯`, `克莱佩达` and `希奥利艾` find Vilnius, Kaunas, Klaipėda and Šiauliai respectively.
`Wilno`, `Kowno`, `Kłajpeda`, `Szawle` and the four Russian forms in the JSON gave zero hits.
`Vilna`, the capital's `alt_name`, found only Vilnaliai by prefix. Neither `alt_name` nor `name:pl`
is in the builder's alternative-name list.

## Suggested first pilot build

Start with **one nationwide `LT` pilot for places and POIs**. Pin the dated PBF and the county GeoJSON by
the SHA-256 values in the JSON. Use the existing builder in an isolated output directory. Apply the county
polygon test to the resulting points before finalizing the database and rebuilding the FTS index. Keep the
boundary credit with the build receipt and review the combination of AR and OSM before any distribution.

The polygon test retained **22,090 places and 7,720 POIs** on these inputs. It excluded 651 place
and 28 POI rows. These totals count points outside the polygons. Both `Детское` rows
in the scratch output should disappear. Assert that the four positive controls above survive by coordinates,
since `Nida` alone matched three rows. Repeat the spelling checks and verify that the class counts sum to
the stored total. Budget roughly **4.5 MiB** for the pair from this trial. A filtered pack was **not checked**.

Leave the map renderer, Setup, publication, address parsing, additional aliases, new POI classes and the
other layers for later work. A full-pack measurement could reopen the county decision.
