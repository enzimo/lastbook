# Detailed maps for Nigeria, a proposal

This is a proposal for discussion. No decision has been made. It takes the questions in [MAPS.md](MAPS.md)
and [REGIONS.md](REGIONS.md) and follows the [Netherlands](REGIONS-NL.md) and [UAE](REGIONS-AE.md) proposals.
No code reads [regions-ng-proposed.json](regions-ng-proposed.json). Nothing here changes the app. Neither file ships.

**How things were checked.** On 29 December 2026 UTC an AI assistant read public records without an account
or API key and ran the repository's existing place builder and search functions at `2ec41fb`. The JSON gives the
URLs, versions, notices and full hashes for the measured inputs. The findings still need review by Nigerian readers.

- **opened** means the named page, terms, API response or file was fetched and read. A sample is identified as such.
- **search only** means the lead came from a result or cached text and the live page could not be read.
- **not checked** identifies a specific gap. **Measured** figures apply to the files and code tested here.

Four findings shape the proposal.

- **Start with one place finder for Nigeria.** The Nigeria OpenStreetMap (OSM) extract yielded 23,047 places
  and 13,003 help points in 4.97 MiB together. The padded boxes would repeat 17,144 place rows.
- **GRID3 extends the list of names.** Its national file supplies 292,438 named points. Of those, 5,844 have an
  OSM place with the same spelling within 1 km under the comparison below. A name alone is a poor identifier.
  Even the exact name *Sabon Gari* occurs 439 times in the GRID3 file.
- **Health records have gaps.** Of 70,235 GRID3 health records, 11,706 have no coordinates.
  The OSM extract has zero `emergency=defibrillator` tags. Neither fact measures the presence of equipment on site.
- **Two postcode formats need attention.** Alongside the six digits on the UPU sheet, NIPOST now describes
  an 11-character building code. Five of its state prefixes differ from the ISO suffixes.

## What a region is

[Sections 2–3 of the constitution](https://sccr.gov.ng/?p=121) (opened) give 36 states and the Federal Capital Territory
(FCT), Abuja. They distinguish 768 local government areas (LGAs) and six FCT area councils. That explains the 774
second-level records in the humanitarian boundaries. Abuja city and the entire FCT are different search targets.
The [High Commission](https://canberra.foreignaffairs.gov.ng/about-nigeria.html) gives about 923,768 km² (opened).
[World Development Indicators, The World Bank](https://api.worldbank.org/v2/country/NGA/indicator/SP.POP.TOTL?format=json&per_page=5) estimates 237,527,782 people at midyear 2025
(opened, indicator SP.POP.TOTL, [licence and supplementary terms](https://datacatalog.worldbank.org/public-licenses?fragment=cc)).

**Use `NG` once for names and help points. Keep 37 possible detail regions.** Geofabrik's compressed input
alone is 722,469,380 bytes. Its 1,811,218 highway ways and 19,751,594 building ways illustrate the difference
between a small searchable index and a detailed map. The latter would also need elevation and land-cover tiles.
Test one detailed state or territory before deciding on a country download. No complete pack size was measured.

### Codes

The 37 `shapeISO` values match the ISO 3166-2:NG keys in [Unicode CLDR 49](https://unicode.org/Public/cldr/49/core.zip) and the keys checked
against [UN/LOCODE Country Subdivisions](https://vocabulary.uncefact.org/unlocode-subdivisions)
([JSON-LD](https://vocabulary.uncefact.org/unlocode-subdivisions.jsonld), [field documentation](https://unlocode.unece.org/docs/web-vocabulary/), opened).
For the latter, select country `unlcdc:NG` and insert the hyphen after `NG` in `rdf:value`. Use the UN list
only to check identifiers under its [terms](https://vocabulary.uncefact.org/terms). ISO's own register
returned 403 (**not checked** directly). The 2010 ISO newsletter was available through **search only**.

- Compared `NG`, all 37 full codes and all suffixes with both `STATE_CODES` in
  [address_search.py](../engine/address_search.py) and `NAMES` in [state_maps.py](../packaging/state_maps.py).
  The two 52-key sets agree. Neither `NG` nor a full `NG-xx` occurs. Dropping the prefix gives **four collisions**.
  `AK` is Akwa Ibom / Alaska, `DE` Delta / Delaware, `LA` Lagos / Louisiana and `RI` Rivers / Rhode Island.
  Cross River is `NG-CR`. There is no `NG-CO` in these 37.
- GRID3's two direct files agree with one another, but their `statecode` fields also need a crosswalk.
  The operational boundary and settlement exports both use `BR` for Borno (`NG-BO`) and `KB` for Kebbi
  (`NG-KE`). The other 35 codes agree with ISO. NIPOST has its own set of differences below.
- Keep the hyphen for map IDs. [Setup](../engine/setup/manifest.py) accepts it in map IDs. Address-index IDs and
  [carry-over filenames](../engine/setup/install.py) still require two capitals. A bare `LA.sqlite` belongs to Louisiana.
- The JSON preserves the boundary names and adds English, Hausa, Yoruba and Igbo labels from CLDR 49.
  All 111 non-English subdivision entries are marked provisional (opened, archive XML). Some are in English. Use them as candidates
  for local review. The [Unicode data notice](https://www.unicode.org/license.txt) accompanies them in the JSON.

### Boxes

The [geoBoundaries gbOpen NGA ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/NGA/ADM1/) names GRID3, reference year 2022 and CC BY 4.0.
The [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/NGA/ADM1/geoBoundaries-NGA-ADM1.geojson) built on 2 November 2026 has 37 features, one polygon each, no holes and
53,761 coordinate pairs counting ring closures. File size 2,301,348 bytes, SHA-256 `8ee6ff53…4b4fc8d7`
(opened and measured). No detached or overseas unit is encoded. The single rings give no evidence of an
enclave or exclave at this resolution. Do not infer the status of lagoon islands or Niger Delta channels from that.

Take the extrema of **all vertices** in CRS84, longitude first. Subtract 0.15° west and south and add 0.15°
east and north, the `map_sets.state` margin. [build_packs.py](../packaging/build_packs.py) takes the US
extrema from ZIP centres. Here the extra step is outward rounding to hundredths, applied to the original
decimals. Raw boxes below are for reading, rounded to five decimals. The JSON preserves the source precision.
Both boxes run **west, south, east, north**. The last two columns count GRID3 named points in the polygon
and in the padded box, including edges.

| Code | State or territory | Raw box | With margin | In polygon | In padded box |
|---|---|---|---|---:|---:|
| `NG` | Nigeria | 2.69261, 4.27020, 14.67797, 13.88571 | 2.54, 4.12, 14.83, 14.04 | 292,438 | 292,438 |
| `NG-AB` | Abia | 7.14164, 4.82180, 7.98750, 6.04215 | 6.99, 4.67, 8.14, 6.20 | 2,675 | 13,849 |
| `NG-AD` | Adamawa | 11.34152, 7.39122, 13.75067, 10.94946 | 11.19, 7.24, 13.91, 11.10 | 12,722 | 21,418 |
| `NG-AK` | Akwa Ibom | 7.46028, 4.46863, 8.34400, 5.51935 | 7.31, 4.31, 8.50, 5.67 | 1,939 | 6,028 |
| `NG-AN` | Anambra | 6.60063, 5.68161, 7.33906, 6.75343 | 6.45, 5.53, 7.49, 6.91 | 2,717 | 7,746 |
| `NG-BA` | Bauchi | 8.74507, 9.44732, 11.00853, 12.53247 | 8.59, 9.29, 11.16, 12.69 | 25,102 | 51,585 |
| `NG-BE` | Benue | 7.53051, 6.40127, 9.88861, 8.15817 | 7.38, 6.25, 10.04, 8.31 | 7,475 | 16,070 |
| `NG-BO` | Borno | 11.52934, 10.02470, 14.67797, 13.72144 | 11.37, 9.87, 14.83, 13.88 | 22,069 | 31,181 |
| `NG-BY` | Bayelsa | 5.37517, 4.27020, 6.60724, 5.38057 | 5.22, 4.12, 6.76, 5.54 | 1,916 | 2,835 |
| `NG-CR` | Cross River | 7.84087, 4.68874, 9.47441, 6.89641 | 7.69, 4.53, 9.63, 7.05 | 7,462 | 19,036 |
| `NG-DE` | Delta | 4.97678, 5.01178, 6.76940, 6.50123 | 4.82, 4.86, 6.92, 6.66 | 1,986 | 6,369 |
| `NG-EB` | Ebonyi | 7.50350, 5.68480, 8.45683, 6.80013 | 7.35, 5.53, 8.61, 6.96 | 7,721 | 13,451 |
| `NG-ED` | Edo | 5.01290, 5.74639, 6.71577, 7.59142 | 4.86, 5.59, 6.87, 7.75 | 2,063 | 9,050 |
| `NG-EK` | Ekiti | 4.86386, 7.28319, 5.79162, 8.11125 | 4.71, 7.13, 5.95, 8.27 | 2,188 | 5,041 |
| `NG-EN` | Enugu | 6.86097, 5.92464, 7.90340, 7.10155 | 6.71, 5.77, 8.06, 7.26 | 1,500 | 12,225 |
| `NG-FC` | Abuja Federal Capital Territory | 6.77996, 8.41934, 7.72408, 9.40868 | 6.62, 8.26, 7.88, 9.56 | 1,161 | 3,568 |
| `NG-GO` | Gombe | 10.49428, 9.52560, 11.85454, 11.28672 | 10.34, 9.37, 12.01, 11.44 | 3,389 | 11,513 |
| `NG-IM` | Imo | 6.63908, 5.19455, 7.43229, 5.93893 | 6.48, 5.04, 7.59, 6.09 | 3,751 | 7,622 |
| `NG-JI` | Jigawa | 8.12784, 10.94221, 10.60563, 13.01482 | 7.97, 10.79, 10.76, 13.17 | 12,446 | 55,121 |
| `NG-KD` | Kaduna | 6.09224, 9.00064, 8.81832, 11.52399 | 5.94, 8.85, 8.97, 11.68 | 26,833 | 46,935 |
| `NG-KE` | Kebbi | 3.47500, 10.10017, 6.20443, 13.26443 | 3.32, 9.95, 6.36, 13.42 | 14,086 | 29,136 |
| `NG-KN` | Kano | 7.67517, 10.54336, 9.36031, 12.60460 | 7.52, 10.39, 9.52, 12.76 | 24,983 | 48,781 |
| `NG-KO` | Kogi | 5.32150, 6.55793, 7.80261, 8.73879 | 5.17, 6.40, 7.96, 8.89 | 3,460 | 12,508 |
| `NG-KT` | Katsina | 6.85200, 11.12884, 9.04734, 13.35227 | 6.70, 10.97, 9.20, 13.51 | 17,170 | 55,195 |
| `NG-KW` | Kwara | 2.74296, 8.00767, 6.20854, 10.15667 | 2.59, 7.85, 6.36, 10.31 | 5,226 | 18,400 |
| `NG-LA` | Lagos | 2.69883, 6.36783, 4.36863, 6.70044 | 2.54, 6.21, 4.52, 6.86 | 1,795 | 4,415 |
| `NG-NA` | Nasarawa | 6.93463, 7.76618, 9.61753, 9.32925 | 6.78, 7.61, 9.77, 9.48 | 2,863 | 11,179 |
| `NG-NI` | Niger | 3.58194, 8.18301, 7.37865, 11.39063 | 3.43, 8.03, 7.53, 11.55 | 8,939 | 37,167 |
| `NG-OG` | Ogun | 2.70032, 6.29728, 4.60959, 7.95230 | 2.55, 6.14, 4.76, 8.11 | 7,244 | 20,242 |
| `NG-ON` | Ondo | 4.37612, 5.88774, 6.00413, 7.75025 | 4.22, 5.73, 6.16, 7.91 | 2,987 | 10,913 |
| `NG-OS` | Osun | 4.05293, 6.98073, 5.05763, 8.09550 | 3.90, 6.83, 5.21, 8.25 | 5,310 | 11,214 |
| `NG-OY` | Oyo | 2.69261, 7.08010, 4.56900, 9.18831 | 2.54, 6.93, 4.72, 9.34 | 11,557 | 22,992 |
| `NG-PL` | Plateau | 8.55365, 8.36691, 10.64004, 10.38045 | 8.40, 8.21, 10.80, 10.54 | 5,383 | 19,161 |
| `NG-RI` | Rivers | 6.39839, 4.31195, 7.59061, 5.68993 | 6.24, 4.16, 7.75, 5.84 | 1,149 | 8,593 |
| `NG-SO` | Sokoto | 4.12489, 11.53031, 6.79277, 13.88571 | 3.97, 11.38, 6.95, 14.04 | 9,722 | 27,879 |
| `NG-TA` | Taraba | 9.11572, 6.43305, 11.88250, 9.61535 | 8.96, 6.28, 12.04, 9.77 | 3,380 | 15,871 |
| `NG-YO` | Yobe | 9.66199, 10.56763, 12.50392, 13.38912 | 9.51, 10.41, 12.66, 13.54 | 9,814 | 37,848 |
| `NG-ZA` | Zamfara | 4.86075, 10.96345, 7.24657, 13.18245 | 4.71, 10.81, 7.40, 13.34 | 10,255 | 28,166 |

### What crosses the edges

- **Independent check.** [Nigeria - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-nga) (OCHA Nigeria via HDX,
  COD-AB v01, OSGOF, Ehealth and UNCS) gives `2.668430, 4.271484, 14.678083, 13.901025` for both
  ADM0 and the combined ADM1. The largest edge difference is 0.02418° on the west. The package says
  valid from April 2019, reviewed October 2025. The 18 December 2026 resource update is a file date.
  The GeoJSON has 37 ADM1 and 774 ADM2 features. Filtering `nga_admin3.geojson` by `level` matters.
  Its 1,423 features include 709 level-2 records and only 714 wards, with partial coverage.
- **Licence check by resource.** The [HDX package](https://data.humdata.org/api/3/action/package_show?id=cod-ab-nga) specifies [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/).
  All four individual resource records and downloads opened anonymously. The geodatabase, Shapefile,
  GeoJSON and XLSX showed no separate licence field or standalone notice in their file listings.
  Apply the package evidence to this check only. Geometry was read from the GeoJSON.
- **Shared source.** [GRID3 NGA - Operational State Boundaries](https://www.arcgis.com/sharing/rest/content/items/c41532b720504f4799fe20438b7e3b7f?f=json) (September 2020, service data
  edited December 2022, CC BY 4.0) gives the same national edges to 12 decimal places.
  All 148 state box edges agree to within 10⁻¹²° after matching names. Its [export](https://data.grid3.org/api/download/v1/items/c41532b720504f4799fe20438b7e3b7f/geojson?layers=0)
  returned 202 while preparing, then 200. This is the same lineage. The older Hub link in geoBoundaries
  now serves a JavaScript shell pointing to [another item](https://www.arcgis.com/sharing/rest/content/items/79e43c8690554924af994161e13bc654?f=json) without clear rights.
  That copy is **not usable as found**.
- **Borders.** The [Geofabrik cut](https://download.geofabrik.de/africa/nigeria/nigeria.geojson) extends south to 2.674022° N over the Gulf of Guinea.
  Use this outline only to describe the download. The country rectangle includes parts of Benin, Niger, Chad
  and Cameroon. The [UN Secretary-General's letter S/2025/864](https://digitallibrary.un.org/record/4098671/files/S_2025_864-EN.pdf) records transfers of authority
  to Cameroon in the Lake Chad area and Bakassi and work on demarcation (opened). Two UNOWAS pages
  returned 403 (**search only**). These boxes follow the stated data version and express no boundary claim.

Of 666 pairs of rectangles, 107 have positive-area overlap before padding and 146 after. Ogun's padded
box contains **the whole Lagos polygon**. Even the compact FCT goes from 1,161 GRID3 points inside the
boundary to 1,832 in the raw box and 3,568 with padding. Lagos goes from 1,795 to 2,959 to 4,415.

| Input | Rows | Sum over raw boxes | Sum over padded boxes | In ≥2 padded boxes | Outside every polygon |
|---|---:|---:|---:|---:|---:|
| GRID3 names | 292,438 | 597,561 | 760,303 | 252,455 | 0 |
| OSM places | 23,047 | 43,591 | 54,263 | 17,144 | 410 |
| OSM help points | 13,003 | 26,401 | 33,543 | 11,457 | 26 |

These are repeated tests of each stored point against all 37 regions. The sums count a row once per matching
box. Each GRID3 point intersected exactly one polygon. Its state label agreed in all 292,438 cases after
matching `Fct` to `NG-FC`. Padded cuts would store 2.60 copies per GRID3 point on average, up to six.
Five OSM places would fall outside every padded state box. The single padded country box retains all places and POIs.
OSM points outside the polygons need review against the extract edge and source vintage.
For detail, use the polygon or a reliable state field to assign features. Keep the extra margin for context.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). The checks below used anonymous downloads or public metadata.
The addresses row distinguishes the restricted API. No runtime requests are proposed. A range request tests a sample only.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | EU / ESA and Airbus, [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/) | WorldDEM-30 | opened, AWS list and Lagos TIFF header |
| Water (`water.sqlite`) | USGS NHD | OSM contributors, [Geofabrik Nigeria](https://download.geofabrik.de/africa/nigeria.html) | ODbL 1.0 | opened, full PBF |
| Dams and flood defences | USACE NID | OSM structures, [Global Dam Watch v1.0](https://www.globaldamwatch.org/database) separately | ODbL, CC BY 4.0 respectively | opened, PBF and full GDW ZIP |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | ESA WorldCover consortium, [2021 v200](https://esa-worldcover.org/en/data-access) | CC BY 4.0 | opened, AWS grid and Lagos TIFF header |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Microsoft Global ML Building Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints), [Overture buildings](https://stac.overturemaps.org/2026-12-16.0/buildings/building/collection.json) as alternative | Direct CDLA Permissive 2.0, Overture ODbL | opened, index, compressed sample and Parquet footer |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM contributors and a separate [GRID3 NGA - Settlement Names](https://www.arcgis.com/sharing/rest/content/items/73d8522d1c4d4c75be6c10fa790c685c/info/metadata/metadata.xml?format=default&output=html) index | ODbL and CC BY 4.0 respectively | opened, both national files measured |
| Roads and base map | OSM | OSM contributors, [Nigeria PBF](https://download.geofabrik.de/africa/nigeria.html) | ODbL | opened, tags measured, network not built |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [OSM](https://download.geofabrik.de/africa/nigeria.html) for an audit only. [NIPOST](https://postcode.gov.ng/) has no verified open bulk grant | ODbL for OSM, NIPOST restricted | opened, PBF and postal terms, API not checked |
| Help points (`poi` in `national.sqlite`) | OSM | OSM contributors, [GRID3 NGA - Health Facilities v4.0](https://doi.org/10.7916/pjpv-9q55) separately | ODbL and CC BY 4.0 respectively | opened, full PBF and CSV |

### Terrain, crops and buildings

Intersecting the unpadded state geometries with the two grids gave 100 one-degree cells, all listed in
the [AWS 2021 DEM index](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt), and 17 three-degree cells, all in the [WorldCover grid](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/esa_worldcover_grid.geojson).
The N06E003 header checks read 65,536 bytes each (HTTP 206). Full pixels and gaps within tiles were **not checked**.
The 3,600 × 3,600 elevation tile is a 30 m surface model, including vegetation and roofs. The 36,000 × 36,000
WorldCover tile is 10 m. [Class 40](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) covers annual cropland. Perennial woody crops can fall in
tree or shrub cover. Keep the US orchard, vine and berry categories out of this conversion.

The [12 November 2026 Microsoft index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) lists 188 Nigeria quadkeys. The first polygon decoded from
a gzip sample of `122220320` had null height and confidence. The [Overture 2026-12-16.0 item](https://stac.overturemaps.org/2026-12-16.0/buildings/building/00161/00161.json)
spans Lagos and beyond. Of 128 row groups, 41 have bounding rectangles wholly within the Lagos polygon,
accounting for 1,546,306 of that file's 4,908,516 rows. This is a lower bound from one footer. Full building
geometries, national counts and record-level credits were **not checked**.

### Water, structures and streets

A separate pass counted tags on all nodes, ways and relations in the pinned extract. An object can contribute
to several counts. Raw tags can count both a relation and its members.

- 38,998 `waterway=*` objects include 6,649 marked intermittent. There are 9,898 `natural=water`,
  431 `water=reservoir`, 144 `waterway=dam`, 50 `waterway=weir` and two `man_made=dyke`.
  Neither a mapped channel nor a well certifies drinking water. [NIHSA](https://www.nihsa.gov.ng/request-data) asks for contact details
  and purpose, with possible fees. No open file verified, **not usable as found**.
- [Global Dam Watch](https://ndownloader.figshare.com/files/47913754) gives 102 barriers under `COUNTRY=Nigeria` (97 dams, four low-permeability
  dams and one lock), plus 94 reservoir records. In 93 barrier rows `LONG_DAM` and `LAT_DAM` both read
  zero. Use the approximate river-snapped geometry. The [ministry's 2021 brief](https://waterresources.gov.ng/download/100/publication-and-reports/11178/brief-launching-of-dam-compedium.pdf) mentions
  408 dams under its own definitions. No licensed register was verified there, **not usable as found**.
  None of these counts establishes complete flood protection.
- [GRID3 NGA - Roads v1.0](https://www.arcgis.com/sharing/rest/content/items/11f0f007bf68404dab4ecb96a535e52b?f=json) gives 6,274,965 service rows and CC BY-SA 4.0. A sample cites
  Overture / OSM. Hold until the upstream terms are reconciled. The first street trial can use the PBF.

### What the national place files contain

The [Geofabrik listing](https://download.geofabrik.de/africa/nigeria.html) and PBF header agree on 28 December 2026 at 21:21:02 UTC.
The [existing builder](../tools/build_places_region.py) ran with `--region Nigeria`, no `--bbox` and
a new output directory. It takes named nodes and the centre of the largest outer ring of a mapped area,
checks for a place before a POI, then deduplicates by the SQLite keys. Counts below are from the resulting
tables. The console counts candidates before deduplication (23,057 places and 13,005 POIs). The unique
indexes excluded ten place rows and two POIs. The size of `national.sqlite` here covers the help table and its supporting structures only.

| Build input | File | Rows | Bytes | MiB |
|---|---|---:|---:|---:|
| OSM | `places.sqlite` | 23,047 | 3,837,952 | 3.66 |
| OSM | `national.sqlite` | 13,003 | 1,372,160 | 1.31 |
| OSM, both | | | 5,210,112 | 4.97 |
| GRID3, separate sizing test | `places-grid3-memory.sqlite` | 292,438 | 54,112,256 | 51.61 |

For comparison, filtering the national rows by the padded boxes gave smaller files. These are in-memory
SQLite rebuilds with the same schema, indexes, country label and row order. Repeating the test with all
rows reproduced both national byte sizes. No second PBF extraction was needed.

| Padded box | Places | Place bytes | POIs | POI bytes | Places inside actual polygon |
|---|---:|---:|---:|---:|---:|
| `NG-FC` | 199 | 77,824 | 494 | 73,728 | 101 |
| `NG-LA` | 617 | 147,456 | 1,356 | 176,128 | 369 |

The FCT subset is the smaller of the two. Nearly half its place rows fall outside the territory. At under
5 MiB for both national files, the pilot can avoid that assignment problem altogether.

**GRID3 NGA - Settlement Names** (opened). The [metadata](https://www.arcgis.com/sharing/rest/content/items/73d8522d1c4d4c75be6c10fa790c685c/info/metadata/metadata.xml?format=default&output=html) credits 2020 work released in March
2021. The service reports a data edit on 30 April 2024 and a schema edit on 4 September 2025.
The [point layer](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/Settlements_in_Nigeria/FeatureServer/0) caps a page at 2,000. Its [count](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/Settlements_in_Nigeria/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) and the
[anonymous CSV](https://data.grid3.org/api/download/v1/items/73d8522d1c4d4c75be6c10fa790c685c/csv?layers=0) agree on 292,438 rows (58,422,034 bytes, SHA-256 `e5350651…3e3a0320`).
The metadata's zero bounds are unusable. The point layer spans 2.69903–14.67432° E and 4.27695–13.87818° N.

- All trimmed `set_id` values are distinct. All trimmed `set_name` values are nonblank, with 236,291
  distinct strings before case folding. Only 6,042 alternate-name fields are nonblank and some look like
  placeholders. Nineteen coordinate pairs have more than one name. Keep the ID and the original spelling.
- A separate sizing test used CSV order, trimmed names, kind `settlement`, ward, LGA and state in `detail`,
  `y` as latitude, `x` as longitude, placeholder rank 4 and source `GRID3`. It reproduced the unique place
  key and external-content FTS5 index with `unicode61`, rebuilt in memory then serialized. It excluded editor
  fields and alternate names. The database and FTS integrity checks passed.
- **A search example.** The 439 exact `Sabon Gari` names span 18 state or territory labels and 219 distinct
  state–LGA pairs. FTS phrase search found 1,464 rows in `name` alone and 3,839 across `name` and `detail`,
  including longer names and administrative matches. Rank whole-name matches first and show the qualifiers.
- **Comparison.** Trim, normalize to NFC, then case-fold the primary name on each side. Of 20,232 distinct
  OSM strings and 236,278 GRID3 strings, 8,699 occur in both. For each row, look for at least one
  same-name row in the other file within 1 km (haversine, radius 6,371 km). 5,818 OSM rows and
  5,844 GRID3 rows pass. Without distance, 29,427 GRID3 rows share a name with OSM. Count each row once even with many matches. This is a spelling and proximity
  test. It misses variants and can match homonyms. The two sources cover different feature types and dates.
  No unique-settlement total, completeness percentage or merged database follows from it.
- [GRID3 NGA - Settlement Extents v4.1](https://doi.org/10.7916/73v5-mq06) (July 2026) has 2,546,560 **block polygons** per
  service count. Its terms are CC BY-SA 4.0. Keep it separate from the named points. The full GeoPackage
  was **not checked**.

### Rural Electrification Agency

[Data downloads](https://nea.rea.gov.ng/data), [Data licence](https://nea.rea.gov.ng/licence) and
[Terms of service](https://nea.rea.gov.ng/terms) for the Nigeria Electrification Atlas all opened.
The public WFS answered without credentials. Preserve the download's `copyright.txt` credits, which raw
GeoJSON lacks. The JSON records the exact layer credits, download-date template, URLs and response
hashes. The server timestamp can change on a repeat request. Check the volume terms before regular fetching.

| Layer | Result | Terms and relevance |
|---|---|---|
| Surveyed settlements | 769 named points in 20 state labels, 23 in FCT and none in Lagos | ODbL 1.0. Survey dates 2019–2026, 702 in 2022. Facility counts cannot locate a clinic. |
| General settlements | 17,532 points in 37 state labels, no community-name field | ODbL 1.0. HRSL and OSM-derived. No gazetteer role. |
| Mini-grids | 66 records | ODbL 1.0. Exclude from the pilot. |
| HV transmission | 386 matched, one sampled | ODbL 1.0. Exclude. |
| MV distribution | 63,240 matched, one sampled | CC BY 4.0 in Katsina, Kano, Jigawa, Sokoto, Kebbi, Zamfara and Kaduna, with two credit groups. ODbL elsewhere. Exclude. |

### Help points

| Class | Raw OSM objects | Stored POI rows |
|---|---:|---:|
| `amenity=hospital` | 4,291 | 4,291 |
| `amenity=clinic` | 649 | 649 |
| `amenity=pharmacy` | 1,477 | 1,476 |
| `amenity=police` | 301 | 300 |
| `amenity=fire_station` | 31 | 31 |
| `amenity=drinking_water` | 168 | 168 |
| `amenity=shelter` | 97 | 76 |
| `emergency=water_tank` | 10 | 10 |
| `emergency=ambulance_station` | 0 | 0 |
| `emergency=defibrillator` | 0 | 0 |

The builder kept 5,603 unnamed help points. It filters out shelters tagged for public transport,
distinguishes fire water tanks from drinking water and has no AED class. Of 4,291 raw hospital objects, 76 also have `emergency=yes`.
Hospital tags cannot establish clinical capability, availability or safe access.

[GRID3 NGA - Health Facilities v4.0](https://doi.org/10.7916/pjpv-9q55) was dated 22 October 2026 in the metadata and posted on 6 November by Columbia. Its
[CSV](https://data.grid3.org/api/download/v1/items/9df52e12d0b5422f8f73c44d0dc91f8b/csv?layers=0) has 58,529 rows with coordinates out of 70,235, including 24,134 marked
`Functional`, 29,635 `Unknown`, 4,508 blank, 250 `Not-Functional` and two `Partially Functional`.
Another 11,300 marked `Functional` lack coordinates. Check row length and location before importing.
The publisher warns of omissions and incomplete validation. Keep any future health layer independently credited.

[GRID3 ambulances](https://www.arcgis.com/sharing/rest/content/items/96ec917c946a4a00958ff9a03d59b5de?f=json) (34) and [water points](https://www.arcgis.com/sharing/rest/content/items/1506e7ea8d98413a80fd6788b70ad2a4?f=json) (28,967) are incomplete 2020
sources with item-specific terms. Defer both. [NALTF's installation report](https://naltf.gov.ng/reps-mandate-life-saving-defibrillators-in-public-buildings-following-string-of-sudden-deaths/) supplies no licensed
AED locations, **not usable as found**. Other AED registers were **not checked**.
The [Nigerian Communications Commission numbering plan](https://www.ncc.gov.ng/sites/default/files/2024-11/Documents/numbering/PRESENTATION%20OF%20EMERGENCY%20SERVICES%20NUMBER%20TO%20ITU%20ACCORDING%20TO%20NIGERIA%E2%80%99S%20NATIONAL%20NUMBERING%20PLAN%20%28NNP%29.pdf) allocates **112** nationally for
emergencies including police, fire and ambulance. Reachability and response were **not checked**.

## How addresses are written

The [NIPOST standard](https://nipost.gov.ng/wp-content/uploads/2024/09/NIGERIAN-NATIONAL-ADDRESSING-STANDARD-AND-GUIDELINES.pdf) (July 2017, §§4–6 and 8, tables 1 and 3) and [UPU Nigeria sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/ngaEn.pdf)
(October 2022) were opened. Keep the recipient and postal destination apart from the searchable location.

- A street address starts with the number, street name and type. A flat or other subunit can follow on its
  own line. Then come the locality or district with postcode, town and optional LGA or council, full state
  or FCT, and `NIGERIA` last for international mail. For example, `34 Alayande Cl / Flat 6 / Mokola 200212 / Ibadan / Ibadan North / Oyo State`.
  A P.O. Box or private mail bag is a postal destination.
- Store six digits as text. The first three describe despatch (zone, group of districts, division), the last
  three delivery. Fourth-digit examples are 0 for a postal facility, 1 for rural and 2 for urban. The standard
  also describes a two-digit extension. Its use was **not checked**.
- Preserve `1A`, `1 ½`, `4-7`, `20/24` and the UPU's rural `A/33`. Distinguish plot, compound, estate,
  block, building and flat. [NIPOST discusses community and landmark names](https://nipost.gov.ng/9-things-people-get-wrong-about-the-new-postcode/). For an informal
  settlement or a road without numbers, show the matching locality and qualifiers. Never guess a doorstep.
- [NIPOST's October 2026 explanation](https://nipost.gov.ng/what-is-the-new-alphanumeric-postcode/) gives `Plot 15, Example Street, Wuse 2, Abuja`
  with `FC 02 A09 DB 09`. The [digital system](https://postcode.gov.ng/) groups eleven characters by state or territory,
  LGA, district, area and building. Its [state chart](https://nipost.gov.ng/wp-content/uploads/2026/10/4067a288-cb62-493a-9ee5-37516a2e07eb.png) uses `BR` for Borno (ISO `BO`),
  `GM` for Gombe (`GO`), `KG` for Kogi (`KO`), `SK` for Sokoto (`SO`) and `YB` for Yobe (`YO`).
  Never manufacture region IDs by prefixing a postal code.
- [Individual lookup](https://postcode.gov.ng/find) advertises no sign-in. Integration needs a developer account and key.
  [Terms §§6–7 and 10](https://postcode.gov.ng/terms) and [acceptable use §§3.3–3.4](https://postcode.gov.ng/acceptable-use) restrict bulk
  extraction, derivatives and redistribution without permission. **Not usable as found** for an offline index.
  No lookup was submitted. Building coverage was **not checked**.
- [Overture's attribution list](https://docs.overturemaps.org/attribution/) has no Nigeria heading among 41 address entries. The
  [December collection](https://stac.overturemaps.org/2026-12-16.0/addresses/address/collection.json) says `other` for licence. Excluding its worldwide envelope, none of the
  64 listed sub-extents intersects the padded country box. No country row scan was made. OSM has 8,460
  `addr:housenumber` objects (711 with ASCII letters), 13,249 `addr:street` and 7,635 with both.
  Of 2,022 `addr:postcode` values, 1,624 are exactly six ASCII digits. Only 607 objects combine a number,
  street and such a code. Do not equate tags with verified addresses.

### What the current search does

English is the official language. Preserve local names for streets, settlements and towns. Hausa has
`ɓ ɗ ƙ`, Yoruba `ẹ ọ ṣ` and combining tone marks, and Igbo `ị ọ ụ ṅ`. Match Unicode NFC first, keep
the display form and rank accent-insensitive aliases lower. Hausa hooked letters need explicit handling.
Use the LGA and state to distinguish repeated names.

Measured by calling [address_search.py](../engine/address_search.py) at `2ec41fb`. Some examples below
are synthetic probes. US number-first parsing takes precedence. On a miss it tries German number-first matching.
Other queries go to `_parts_de`, which can read the last number before a place as the house.

| Input | Result |
|---|---|
| `34 Alayande Cl, Mokola 200212, Ibadan, OYO STATE` | House `34`, empty state and postcode. The six digits and state stay among the words. |
| `A/33 Afin Street Adewole, Aisegba Ekiti 370104, EKITI STATE` | Fails the US gate. `_parts_de` takes `370104` as the house. |
| `200212` and `200212 Mokola` | Alone, no address. With Mokola it becomes house `200212`. |
| `Plot 15, Example Street, Wuse 2, Abuja` | `_parts_de` takes `2` as the house. |
| `FC 02 A09 DB 09` and `FC02A09DB09` | German house `09` when spaced. Neither parser recognizes the compact form. |
| `12A Example Road NG-LA` | First US reading takes `LA` as Louisiana and retains `ng` in the street. |
| `12, Example Road` and `Flat 2, Block B, Example Estate` | Neither parser accepts the first. The second becomes German house `2` on `flat`. |
| `Ƙofar`, `Èkó`, `Ọnịcha` | `normalize()` gives `ofar`, `k`, `n cha`. Decomposed `Èkó` gives `e ko`. |

Two synthetic `NG-LA.sqlite` fixtures contained the same single `12A Example Road` row in Lagos.
`find_addresses` skipped `norm=ng-1`. With `norm=us` the bare query and the query with Lagos matched,
but adding `100001` or `NG-LA` failed. Only `us` and `de-1` are searched. [build_addresses.py](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, five postcode characters and two region characters.
The place builder can retain a Unicode `name`, but `local_name()` ignores `name:ha`, `name:yo` and
`name:ig`. Only 32 raw `place=*` objects have any of those three tags in this extract.
In the OSM place index, FTS5 `MATCH` on `Èkó` found six rows including *Eko Atlantic*. None was Lagos city.
The city row has `拉哥斯` as its one alternate. Include multiple language tags in a future index and test
the returned place, since a nonempty result can still miss the intended city.

## Licences and attribution

The licence texts and dataset records below were **opened**. Quoted credits reproduce the supplied
wording or identify the wording proposed here. Keep source links, dates, copyright and disclaimer notices
with the files and mark changes. A public download alone gives no reuse permission.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** has database share-alike. Display “© OpenStreetMap contributors” under the
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines), link [copyright](https://www.openstreetmap.org/copyright) and include the licence or link in the data.
  Offer the derivative database or all changes in machine-readable form under §4.6. For Overture buildings
  the example is “© OpenStreetMap contributors, Overture Maps Foundation”. Retain applicable upstream
  notices. REA's layer-specific credits and download date travel with its data. Keep separate databases.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** has no share-alike. For the boxes, credit “[geoBoundaries](https://www.geoboundaries.org/),
  gbOpen NGA ADM1, GRID3, 2022. Extents calculated and margins added.” Include the [website in credits or help](https://www.geoboundaries.org/#usage).
  The operational boundary release and the names file have separate citations.
  - “eHealth Africa and Proxy Logics. 2020. Nigeria Operational State Boundaries. Geo-Referenced Infrastructure and Demographic Data for Development (GRID3). https://grid3.gov.ng/.”
  - “eHealth Africa, Proxy Logics, and Oak Ridge National Laboratory (ORNL). 2020. Settlement Points in Nigeria. Geo-Referenced Infrastructure and Demographic Data for Development (GRID3). https://grid3.gov.ng/.” The GRID3 credit site timed out. The item and licence opened.
  - “Center for Integrated Earth System Information (CIESIN), Columbia University 2026. GRID3 NGA - Health Facilities v4.0. New York: Columbia University. https://doi.org/10.7916/pjpv-9q55. Accessed 29 December 2026.” Copyright 2026. The Trustees of Columbia University in the City of New York.
  - WorldCover map credit “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”. Cite [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221).
  - “This product incorporates data from the GDW database © Global Dam Watch (2024).” Cite Lehner et al., *Scientific Data* 11, 1069 (2024). The
    [included documentation](https://ndownloader.figshare.com/files/47913739) confirms the licence despite a null Figshare API field.
- **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)** carries share-alike for adaptations. Settlement Extents requires separate
  treatment. “Center for Integrated Earth System Information (CIESIN), Columbia University. 2026. GRID3 NGA - Settlement Extents v4.1. New York: Columbia University. https://doi.org/10.7916/73v5-mq06. Accessed 29 December 2026.” Copyright 2026. The Trustees of Columbia University in the City of New York.
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/)** has no share-alike. Proposed HDX credit “Nigeria - Subnational Administrative Boundaries, COD-AB v01, OCHA Nigeria via HDX. Office for the Surveyor General of the Federation of Nigeria (OSGOF), Ehealth, United Nations Cartographic Section (UNCS). Extents and counts calculated. CC BY 3.0 IGO.”
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/)** for Microsoft's direct data requires the agreement text with shared
  data, no fixed credit or share-alike. Microsoft's README links CDLA despite a transposition in LICENSE.
  Overture lists its Microsoft input under ODbL. Keep the release and its own notices together.
- **[WorldDEM-30, article 6](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf)** has no database share-alike. For modified terrain use
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. Carry forward the obligations and the notice
  “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”. The JSON also records the unmodified credit.

## Suggested first pilot build

**Build `NG` places and help points only.** The existing builder can do this unchanged. One anonymous input,
one licence and no state filter give both files for 4.97 MiB on disk. Neither GRID3 nor a boundary
file is needed to reproduce this run. Keep the [dated PBF](https://download.geofabrik.de/africa/nigeria/nigeria-261228.osm.pbf) locally because dated files can rotate.
Require SHA-256 `c4e079da0705d0e17c0781b47f6a2c486d8ea1ce82fbaac59b387a189fa729b6` before building. Use an empty output directory outside the library.

```sh
python -B tools/build_places_region.py /path/to/nigeria-261228.osm.pbf --region Nigeria --out /path/to/scratch/NG
```

At this revision, compare the SQLite row counts and class totals in the JSON, run `PRAGMA integrity_check`
and check the FTS queries `Abuja`, `Lagos` and `"Sabon Gari"` (10, 6 and 93 matches respectively). Both
integrity checks passed in the scratch run. Keep OSM credits and the database offer with any future distribution. No network access in the app.

Leave roads, terrain, buildings, land cover, addresses, local-source merges, AED claims, Setup, packaging
and distribution for later work. The next comparison worth making is a separately credited GRID3 name
index, with review of near matches by local speakers. For a first **detailed** map, try the compact FCT
(`NG-FC`) and check the neighbouring settlements that its box brings in. No installed app or full map was tested.
