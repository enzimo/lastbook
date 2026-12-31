# Detailed maps for Israel: a proposal

This proposal is for discussion under [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). No decision has been made.
The [machine-readable proposal](regions-il-proposed.json) records the inputs and measurements. No code reads it.
Nothing here ships or changes the app, engine or build tools.

## How things were checked

An AI assistant checked the sources on **29 December 2026 UTC**, without accounts or API keys, and ran local tests
at `2ec41fb`. **Opened** means the named page, licence, response or file was read. **Search only** means the evidence
came from a search result. **Not checked** identifies missing evidence, including files a server would not supply.
**Measured** marks counts and tests on the downloaded bytes or the repository code. A web reader could read several
pages where a direct request failed. That establishes what the pages say, not whether a builder can fetch the data.
The JSON gives source titles, URLs, terms and limits. There has been no human review or installed-app test.

Five findings shape the proposal.

- **`IL` already means Illinois** in both address search and map packaging. Reserve it for US files. Use `IL-TA`
  for a Tel Aviv district test and consider `IL-ALL` as an internal map id for Israel.
- **Geofabrik supplies one [Israel and Palestine extract][geo]. Polygon clipping is mandatory.** Even the padded
  box of the six districts takes in 5,462 of the shared file's 5,478 stored places.
- **The boundary choice is open.** Israel is flagged for `boundary_policy_review` in #725. The two geoBoundaries
  levels disagree at the Old City of Jerusalem and in the Golan. The comparisons below describe files only.
- **A street list gets us part of the way.** The national street API supplies names and codes. I found no
  nationwide address-point file with verified open redistribution terms. There is a municipal lead in Tel Aviv–Yafo.
- **The finder can miss a name that is actually in the source.** The Haifa node has Hebrew, Arabic, English and
  Chinese names. The current build finds `חיפה`, misses `حيفا` and `Haifa`, and puts the Chinese name in the detail.

## What a region is

The [Central Bureau of Statistics (CBS) district dictionary][n50] and [explanatory notes][n18] (opened) distinguish
six districts, subdivided into 15 subdistricts, from a statistical area with code 7. The dictionary calls that area
“Judea and Samaria Area”. It has no seventh district entry in the ISO list used here.

**Propose one map, subject to a separate decision on coverage.** Six districts remain an alternative if roads,
buildings or terrain make the download too large. The two SQLite files for the district union occupy
1,781,760 bytes. The six separate pairs of files occupy 2,105,344 bytes. A cut by box would repeat rows.
Eleven of the 15 pairs of padded boxes overlap in area. The raw Central box
contains the entire Tel Aviv district and the raw Southern box contains the entire Jerusalem district. With the
margin, Northern contains all of Haifa. The sizes of a complete map and its archive are **not checked**.

### Codes

The [secondary ISO 3166-2:IL listing][isow] and all six `shapeISO` fields agree (opened).
The [ISO page][iso] itself returned 403 (**not checked**). The Hebrew and Arabic forms below are reference spellings.
CBS numbers 1 to 6 are separate statistical codes.

- At this revision `STATE_CODES` and the paired names in [address_search.py](../engine/address_search.py) and
  `NAMES` in [state_maps.py](../packaging/state_maps.py) both assign **`IL` to Illinois**. Do not reuse
  `Lastbook-Map-IL.zip` or `derived/geo/addresses/IL.sqlite`. The two tables were checked against the six full codes,
  `D`, `M`, `Z`, `HA`, `JM`, `TA` and `IL-ALL`. Only `IL` collides.
- Keep the entire ISO district id. `IL-ALL` is a suggested internal name, outside ISO. [Setup](../engine/setup/manifest.py)
  accepts hyphens in map ids but still requires `[A-Z]{2}` for address indexes. [Carry-over](../engine/setup/install.py)
  matches the same two capitals before `.sqlite` or `.json`. A separate index and country naming decision is needed.

### Boxes

The [geoBoundaries gbOpen ISR ADM1 record][b0] identifies a **2006** district map from Wikimedia, built on
2 November 2026 (opened). The full [GeoJSON][b1] is 111,085 bytes, SHA-256 `cab85956…1326ce21`.
Its six valid polygons each have one outer ring and no holes. Their interiors do not overlap. Their union has
one component without holes. No separate enclave, island or remote component is represented in these six features.

**Measured** from every vertex, in degrees west, south, east, north. Raw values here are displayed to six decimals.
The JSON preserves the source extrema. Apply the `map_sets.state` margin to the unrounded numbers, subtracting
0.15° west and south and adding 0.15° east and north. Round minima down and maxima up to 0.01°.

| Code | CBS | District | Hebrew | Arabic | Polygons | Raw box | With margin |
|---|---:|---|---|---|---:|---|---|
| District union | — | Six combined | ישראל | إسرائيل | 1 | 34.266394, 29.493186, 35.684246, 33.289623 | 34.11, 29.34, 35.84, 33.44 |
| IL-JM | 1 | Jerusalem | ירושלים | القدس | 1 | 34.829316, 31.600935, 35.230346, 31.854033 | 34.67, 31.45, 35.39, 32.01 |
| IL-Z | 2 | Northern | הצפון | الشمالي | 1 | 35.029740, 32.386651, 35.684246, 33.289623 | 34.87, 32.23, 35.84, 33.44 |
| IL-HA | 3 | Haifa | חיפה | حيفا | 1 | 34.871221, 32.370076, 35.212162, 32.887958 | 34.72, 32.22, 35.37, 33.04 |
| IL-M | 4 | Central | המרכז | الأوسط | 1 | 34.674398, 31.755053, 35.056487, 32.410830 | 34.52, 31.60, 35.21, 32.57 |
| IL-TA | 5 | Tel Aviv | תל אביב | تل أبيب | 1 | 34.736771, 31.988156, 34.877413, 32.198905 | 34.58, 31.83, 35.03, 32.35 |
| IL-D | 6 | Southern | הדרום | الجنوبي | 1 | 34.266394, 29.493186, 35.476224, 31.882668 | 34.11, 29.34, 35.63, 32.04 |

### Which outline a reader would get

[REGIONS.md, item 6](REGIONS.md#still-undecided) leaves boundary display to maintainers. These are point and
geometry tests, **not** statements about sovereignty. “In” means that the file covers the stated longitude and
latitude. A single point cannot describe a whole area. All five columns were **opened** and measured.

| Test point (longitude, latitude) | Six ISR districts | ISR ADM0 | Natural Earth ISR | OSM relation 1473946 | Geofabrik extent |
|---|---|---|---|---|---|
| Tel Aviv city node (34.7818064, 32.0852997) | In | In | In¹ | In | In |
| West Jerusalem (35.21, 31.78) | In | In | In | In | In |
| Old City (35.233, 31.778) | Out | In | In | In | In |
| East Jerusalem (35.25, 31.79) | Out | In | In | In | In |
| Golan, near Katzrin (35.69, 32.99) | Out | In | In | In | In |
| Ramallah (35.20, 31.90), Ariel (35.17, 32.10), Gaza City (34.46, 31.50) | Out | Out | Out | Out | In |

¹ The Natural Earth test used the nearby point (34.78, 32.08).

- [ISR ADM0][b2] is a different source, a 2017 OSM/Wambacher [polygon][b3] (`638456fa…ca79fbbe`).
  Its extent is 34.267499, 29.490620, 35.895023, 33.335632. [Natural Earth][b21] 1:10m Admin 0 – Countries
  v5.1.1, [default file][b20], gives 34.248351, 29.489691, 35.888073, 33.406722. Both extend farther east
  and north than the districts. About 207 km² of the district union falls outside ISR ADM0 and about 1,366 km²
  of ISR ADM0 falls outside the union. Neither level can simply stand in for the other.
- The [PSE ADM0 record][b4] describes 2021 Sentinel-2 land-cover processing with water removed. Its [file][b5]
  has 10 polygons and 63 holes. The Ramallah, Ariel and Gaza City samples fall inside it. The district union
  overlaps it by about 62 km², including **11 places and 78 help points** in this test. ISR ADM0 has no measured
  area overlap with it. Holes and gaps in these files cannot establish jurisdiction. Areas are approximate,
  from cylindrical equal-area projection of the vertices on a sphere of radius 6,371.0088 km.
- [Geofabrik's extent][gextent.geojson] spans 33.99994, 29.43960, 35.91531, 33.45436. The PBF itself includes
  a Gaza city node and a Ramallah city way. Assembling OSM boundary relations from the same file put the three
  Jerusalem samples in relation `1384720` and the Golan sample in `1375620`. Ramallah, Ariel and Gaza City
  were covered respectively by `1613659`, `1803010` and `1473938`. These ids and the table above refer to this
  snapshot. The download polygon and the OSM administrative boundaries serve different purposes.
- The [CBS 2020 map][n60] (opened) colours Golan subdistrict 29 with Northern and labels “Judea and Samaria” and
  “Gaza Strip” separately from the six district colours. CBS's 2023 [localities file][n48] includes Qazrin and
  148 rows in area 7, including Ari'el. The [Survey of Israel centres][n64] include Jerusalem, Katzrin, Ariel,
  Ramallah and Gaza. These are records of localities. The [GovMap viewer terms][n41] (opened via web reader)
  disclaim boundary authority. The Survey's precise district polygon coverage is **not checked**.

Before building, maintainers should choose and version a polygon, decide how to handle overlaps and gaps with
neighbouring packs, and decide which lines and names appear on the map. Reject a missing or mismatched mask.
Use boxes only to fetch candidates. Test points against the polygon, including holes, and clip assembled lines,
areas and raster cells separately. A postal route, language or dataset country field cannot make this decision.

## Sources, layer by layer

“PBF” below means the same [anonymous Geofabrik download][pbf] throughout, published by OpenStreetMap contributors
under [ODbL 1.0][odbl]. Counts in this table cover **both parts of the shared extract before clipping**.
They count tagged objects, including ways and relations unless stated otherwise. They do not measure unique facilities.

| Layer | US source today | Candidate and publisher | Terms and access | Checked |
|---|---|---|---|---|
| Terrain | USGS 3DEP | [Copernicus DEM GLO-30 Public][demesa], ESA / Airbus via [AWS][dem] | WorldDEM-30, anonymous | opened · [tile list][demtiles] and nine TIFF headers |
| Water | USGS NHD | OSM water areas and waterways, Survey of Israel [streams][n46] as a lead | ODbL PBF, Survey file blocked | opened · 4,371 `natural=water` objects and 19,224 `waterway=stream` objects |
| Dams and flood defences | USACE NID | OSM dams, weirs, dykes and reservoirs | ODbL PBF | opened · 88 `waterway=dam`, 43 `waterway=weir`, one `man_made=dyke` |
| Crops | USDA Cropland Data Layer | [ESA WorldCover 2021 v200][wc] at 10 m, plus OSM land use | CC BY 4.0, anonymous [AWS][wcdata]. ODbL PBF separately | opened · three TIFF headers, 6,811 orchard and 534 vineyard tags |
| Buildings | Microsoft US footprints and OSM heights | OSM closed ways with `building` other than `no` | ODbL PBF | opened · 1,028,553 ways, 6,013 with `height` |
| Places | GNIS, Census and OSM | OSM named nodes and areas, [CBS][n28] and [multilingual names][n68] for comparison | ODbL PBF and separate government terms | opened · SQLite test below, anonymous JSON |
| Roads and base | OSM | OSM ways and relations | ODbL PBF | opened · 546,317 ways with `highway`, including paths |
| Addresses | Overture addresses | Partial OSM pairs, [national names][n25], [Tel Aviv–Yafo points][m0] | ODbL PBF, government terms for lists, municipal scope unresolved | opened · tags, JSON and municipal schema. Municipal rows not checked |
| POIs | OSM | OSM help points, separate city records below | ODbL PBF, city terms vary | opened · SQLite and Jerusalem files. Other cities' payloads not checked |

[Copernicus][dreadme] measures surfaces, including roofs and trees. The [2021 WorldCover map][wcdoi] shows general
land cover. Cropland does not identify a particular crop. Both services returned HTTP 206 and TIFF signatures for
bytes 0–4095 at the URLs in the JSON. Pixels, voids, crop accuracy, building height units, road connectivity and
flood protection are **not checked**. A mapped watercourse gives no evidence that water flows year-round or is potable.

### National files and their limits

[Data.gov.il terms][n17] opened through the web reader. Direct portal pages and several bulk files returned 403,
but anonymous CKAN metadata and DataStore calls worked. The following records and API replies were **opened**.

- The Population and Immigration Authority's [street register][n25] reported 64,191 rows. A [two-row sample][n33]
  has locality and street codes and names. The [synonym register][n30] adds status and official code
  ([sample][n37]). Neither schema gives houses, points or postcodes. The [settlement list][n27] returned
  [1,331 rows][n49] without coordinates.
- [CBS 2023][n48] returned 1,484 rows, 33 without packed coordinates. [Survey of Israel][n55] returned 1,746
  centres from a 2017 resource. The National Digital Agency's [1,256-row file][n71] includes Hebrew, Arabic,
  English and Russian, including `TEL AVIV - YAFO`, `ELAT` and `BE'ER SHEVA`. It describes mixed, unofficial
  sources. Use these lists to check spellings, keeping their provenance separate from OSM.
- The [Survey catalogue][n47] and [remaining entries][n54] totalled 117 records. The [stream ZIP][n52] returned
  403. The [other stream record][n45] and the [roads record][n65] led to a landing page in place of XML.
  Contents **not checked**, **not usable as found**. No open national dam inventory was verified.
- The [2024 Survey price list][n61], pp. 33–36 and 39–40, lists addresses, buildings and elevation products.
  The [institutional licence][n44] restricts transfer. [BNTAL][n40] was **search only** (JavaScript shell).
  [GovMap JavaScript functions][n57] require a registered domain token. The viewer restricts scraping and
  redistribution. These products are **not usable as found**. Their conditions cannot be inferred from CKAN.
- [Overture's address credits][overture] (opened) have no Israel heading. The underlying release was **not checked**.
  In the PBF, 171,020 objects carry both `addr:street` and `addr:housenumber`, only 1,723 of them also a seven-digit
  `addr:postcode`. These pairs are a possible partial source, with no national completeness claim.

### Municipal addresses, public shelters and AEDs

- **Tel Aviv–Yafo.** The [inventory][m2] (p. 3), [address layer][m0] and [shelter layer][m18] opened through
  the web reader. Inventory 527 maps to ArcGIS layer 1 in the linked service. Its point schema includes
  `t_rechov`, `t_rechov_eng`, `ms_bayit`, `knisa`, `t_bayit_veknisa`, `t_ktovet_melea`, longitude and latitude.
  It supports pagination with a 2,000-record cap. There is no explicit Arabic street, unit or postcode field.
  Layer 592 distinguishes types, including garages, schools and stations, and has status and opening fields.
  Direct [address count][m20], [sample][m27] and [shelter count][m19] requests returned 571 with an overseas
  access notice. Row contents and key requirements remain **not checked**. Both layers are **not usable as found**
  until the portal terms are tied to each feed and the files can be verified.
- **Jerusalem.** The [public shelters][m22] and [defibrillators][m25] records and two files opened anonymously
  under ODbL. The [GeoJSON][m24] has 215 points and 206 distinct shelter number values. The catalogue describes
  June 2025. The [English AED workbook][m33] has 58 rows with distinct coordinate pairs. X is around 31 and Y
  around 35, suggesting latitude first. Check axis order before plotting. Both uploads date to 27 July 2025.
- **Haifa.** [מיגון בעיר][m4] opened via the web reader and names ODbL. It groups shelters, portable shelters,
  underground parking and stations. All eight file requests returned 482 and the GIS service timed out.
  Payloads and key requirements **not checked**, **not usable as found**.
- **OSM.** The shared PBF has 99 `emergency=defibrillator` nodes and 364 `amenity=shelter` objects tagged
  `shelter_type=bomb_shelter`. The [regional builder](../tools/build_places_region.py) has no AED class and
  excludes that shelter type. It keeps weather shelters, basic huts, named untyped shelters and certain tourist
  huts under `shelter`. Never describe that class as public bomb shelters (מקלטים ציבוריים).

Current public access, operating status and safety are **not checked**. Keep emergency records out of the pilot.
A later layer would need a source date, separate types, coordinate checks and a way to show uncertain access.

## What a trial build showed

The [dated extract][pbf] was 123,120,816 bytes, SHA-256 `76f612bd…d7c54285`, data through
2026-12-28T21:21:02Z. The [publisher checksum][geo.md5] matched. Pin the dated bytes or a checked local copy.
The `latest` link moves.

The unchanged builder ran with `--region Shared` and an explicit, empty scratch `--out`. It printed 5,484 places and
17,877 POIs **before** unique indexes removed duplicates. A separate local test filtered the stored rows by whether
each polygon covered the emitted point, including its edge, changed the region suffix in `detail`, wrote fresh
files with the builder's schema and rebuilt `place_fts`. For an area the tool uses the largest outer ring's centroid.
These are point tests only. No roads or other geometry were clipped or built.

| Footprint | Places in padded box | POIs in padded box | Places kept | POIs kept | `places.sqlite` bytes | `national.sqlite` bytes |
|---|---:|---:|---:|---:|---:|---:|
| Shared extract, uncut | — | — | 5,478 | 17,876 | 1,155,072 | 2,064,384 |
| IL-JM | 1,537 | 5,539 | 281 | 856 | 106,496 | 106,496 |
| IL-Z | 1,954 | 4,529 | 956 | 1,304 | 237,568 | 147,456 |
| IL-HA | 1,351 | 4,065 | 378 | 1,132 | 126,976 | 143,360 |
| IL-M | 2,443 | 9,160 | 810 | 2,671 | 212,992 | 290,816 |
| IL-TA | 1,071 | 4,977 | 333 | 1,776 | 114,688 | 204,800 |
| IL-D | 2,625 | 9,172 | 941 | 1,480 | 237,568 | 176,128 |
| Six-district union | 5,462 | 17,872 | 3,699 | 9,219 | 815,104 | 966,656 |
| ISR ADM0 comparison | 5,478 | 17,876 | 3,874 | 10,054 | 827,392 | 1,052,672 |

The last column holds the POI table, its index and builder metadata only. The six padded cuts would copy 10,981
place rows and 37,442 POI rows in total, counting repeat hits and rows outside the polygons. Inside the district
union the test kept 97 hospital, 596 clinic, 412 pharmacy, 152 police, 75 fire station, 47 ambulance station,
2,353 drinking water and 51 generic shelter rows, among others. A hospital tag alone says nothing about an
emergency department.

### What the finder returns

The counts below are raw FTS5 rows for **all** query words as prefixes on the six-district test union.
The first result is from `places()` in [server.py](../server.py) run in isolation against that file, without
proximity, address indexes, water or a base map. It can drop one word and de-duplicates near-identical results.
All requested queries also ran against the shared, ISR ADM0 and Tel Aviv test files.

| Hebrew query | Rows | Arabic query | Rows | English query | Rows | Result to check |
|---|---:|---|---:|---|---:|---|
| `תל אביב-יפו` | 2 | `تل أبيب` | 0 | `Tel Aviv` | 5 | Hebrew and English lead to the city. Arabic falls back to the village `ابو تلول الشهبي`. |
| `ירושלים` | 4 | `القدس` | 1 | `Jerusalem` | 2 | All three return city rows. One name contains both scripts. |
| `חיפה` | 1 | `حيفا` | 0 | `Haifa` | 0 | Only Hebrew finds the city. |
| `באר שבע` | 3 | — | — | `Beersheba` | 1 | Hebrew finds the city. English finds the industrial suburb. `Be’er Sheva` finds the city. |
| `אילת` | 2 | — | — | `Eilat` | 1 | Both find the city. |
| `נצרת` | 0 | `الناصرة` | 3 | `Nazareth` | 0 | Arabic returns the town. |

The builder stores a main name plus **one** alternate in `detail`. It tries Chinese variants before English,
Russian, Spanish, French and Arabic. There is no `name:he` fallback. For example, node `1656107649` has
`name:en=Haifa` and `name:ar=حيفا`, but the chosen alternate is `海法`. Mixed `תל Aviv` matched three rows
in the union and four in the shared extract. `تل Aviv` matched none with both terms, yet the relaxed result looked correct. Pointed Hebrew
`תֵּל אָבִיב` and vocalised Arabic `حَيْفَا` had no matches. Check the target and matched terms in tests,
not just whether the result list is nonempty.

## How addresses are written

The [UPU Israel sheet][upu.pdf] (October 2022, opened) shows an international address with the recipient,
`16 Yafo Street`, then `9414219 JERUSALEM`, then `ISRAEL`. The seven digits go to the left of the locality.
[Israel Post][postguide] also specifies seven digits (opened via web reader, direct 403). Its
[domestic description][sguide], [postcode finder][ispost] and [address form][addrform] were **search only**
(403). They distinguish street, house, entrance and apartment. Support local street-first input as well as the
UPU order. A P.O. box is separate from a street location. Postal routing does not determine a map boundary.

Keep the postcode as text, the original house number including letters, and separate entrance and apartment fields.
In the shared PBF, 7,130 house-number values contained a Hebrew letter and 146 a Latin letter. Preserve both scripts,
including original punctuation, in logical order. Build separate search aliases for Hebrew, Arabic and Latin names.
Test normalised Unicode, optional vowel marks, apostrophes, maqaf and dash variants. Keep numeric runs readable in
right-to-left labels. Display behaviour was **not checked**.

Calling [address_search.py](../engine/address_search.py) gave the following results. The mixed examples are
synthetic parsing tests. No address file was installed in the scratch folders.

| Query | Measured reading |
|---|---|
| All five requested Hebrew and four Arabic names | Both `normalize()` and `normalize_de()` reduce each to the empty string. All six English names survive in lower case. |
| `9414219` | Neither address parser accepts it. The places index has no matching row. |
| `9414219 JERUSALEM` | Number-first search takes the postcode as the house number. The five-digit German postcode exception cannot rescue it. |
| `16 Yafo Street 9414219 JERUSALEM` | US house `16`, words `yafo st 9414219 jerusalem`, no postcode. |
| `יפו 16, ירושלים 9414219` | The German-order parser loses the street letters. No address parse. |
| `12א דיזנגוף Tel Aviv 6100001` | US number `12א` survives the initial split. Street text disappears, leaving `tel aviv 6100001`. |
| `דיזנגוף 12A Tel Aviv 6100001` and `شارع يافا 16 Jerusalem 9414219` | German order takes the last seven digits as the house number. |
| `12 Yafo IL` | First US reading selects Illinois. |

[build_addresses.py](../tools/build_addresses.py) filters `country = 'US'`, keeps five postcode characters and
truncates the region to two letters. The reader searches only its `us` and `de-1` schemes. A future index needs a
country-aware parser, a separate normalisation scheme and tests for unit, script and postcode preservation.

## Licences and attribution

- **OSM and municipal ODbL, share-alike.** [OSM copyright][osm], [attribution guidance][credit] and
  [ODbL 1.0 §§4.2–4.6][odbl] opened. Display **© OpenStreetMap contributors** and make the ODbL and its URL clear.
  Keep notices and the licence or URI with the database and documentation. Offer the derivative database or the
  qualifying changes in machine-readable form. Credit each municipal database separately. The JSON gives the
  section 4.3 example notice. Include the dataset and licence URIs in offline credits.
- **[geoBoundaries][b8] (opened)** requires “geoBoundaries” and a link or the full offline URL
  `https://www.geoboundaries.org/`. The [underlying ADM1 image][b10] was released into the public domain by
  Ynhockey, without share-alike. ISR ADM0 also requires OSM credit and ODbL. [Natural Earth][b22] is public
  domain, with optional “Made with Natural Earth.” PSE ADM0 metadata says CC BY 4.0, but its original notice
  link failed and the upstream [image service][b13] returned 500. The [alternate Sentinel notice][b24] alone
  does not verify the intermediate product. Comparison only, **not usable as found**.
- **[Government portal][n17] (opened)** permits redistribution and adaptation by default, without share-alike.
  “בשימוש במידע, עליך לציין את מקור המידע.” Cite the source, with an exception where original selection and
  arrangement are lost. There is no fixed byline. Check overrides, privacy and third-party rights before use.
  The street records have blank licence fields and the locality registers say “Other (Open)”. The separate
  [CBS website terms][n66] (opened) prescribe a credit for retained arrangements and say to omit acknowledgement
  for extracts losing the original selection or arrangement. The JSON records the template. No CBS layer is proposed.
- **[Tel Aviv English][m1] and [Hebrew terms][m21] (opened)** allow sharing and adaptation for any purpose with
  “appropriate credit”. No fixed wording or express share-alike was found. Review the indemnity and jurisdiction
  clauses and the scope for the ArcGIS services before use.
- **[WorldCover][wc] and [CC BY 4.0][ccby] (opened)** require credit, the licence, source and an indication of
  changes. No share-alike. Cite [Zanaga et al. (2022)][wcdoi]. The map credit is “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[Copernicus WorldDEM-30][demlic.pdf] (opened)** allows redistribution and adaptation under the free and open
  GLO-30 terms. Article 6 passes duties on to recipients without general share-alike. Do not imply endorsement.
  The JSON records the original and modified notices. For adapted terrain use both lines below.

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

## Suggested first pilot build

Start with **`IL-TA`, places only**, once maintainers approve a test polygon. It is the smallest district by area
(about 175 km²), entirely inside this ISR ADM0, with no overlap with this PSE ADM0. Jerusalem has fewer stored rows
but its two boundaries disagree at the sample points. Tel Aviv also has useful mixed-script and punctuation cases.

1. Pin the [dated PBF][pbf] and [ISR ADM1 GeoJSON][b1] by their full SHA-256s in the JSON. Select exactly one
   `IL-TA` feature, `shapeID=19161824B77983365125372`. This is a reproducible historical fixture. OSM relation
   `1400916` would give a different cut. Of the places, 328 are common to both, five only in ADM1 and eleven
   only in OSM.
2. Use `--no-poi` and a private output directory. Apply the polygon to nodes and emitted area centres before
   insertion. `--bbox` alone cannot do this. Even the raw box takes 401 places. Of the 1,071 in the padded box,
   49 also fall within the PSE comparison geometry. The padded box overlaps about 151 km² of that geometry.
   The district test kept **333 places, 114,688 bytes**.
   A second run using a scratch subclass of `Extract` to check the polygon during extraction returned the same
   333 rows and byte size with POIs disabled. It reported 335 candidates before de-duplication. Only the
   two pages for `build_meta` and its index differ. The two builder paths insert the metadata in opposite orders.
3. Check every retained point against the mask. Verify `תל אביב-יפו`, `Tel Aviv`, `תל Aviv` and `רמת גן`.
   Keep the missing `تل أبيب` alias as an explicit regression case. Check that the actual Jerusalem and Haifa
   city rows stay out and that Illinois files are unchanged. Keep OSM and geoBoundaries notices with the receipt.
4. Defer national coverage, boundary display, alias and address runtime changes, municipal records, emergency
   classes, other layers, Setup, packaging and publication. The 1,776 help points (204,800 bytes) were measured
   separately for scale and are outside the first change.

[geo]: https://download.geofabrik.de/asia/israel-and-palestine.html
[n50]: https://api.cbs.gov.il/Dictionary/geo/districts?expand=false&format=json
[n18]: https://www.cbs.gov.il/he/publications/doclib/2021/atlas18_70/%D7%90%D7%98%D7%9C%D7%A1_70_164.pdf
[isow]: https://en.wikipedia.org/wiki/ISO_3166-2:IL
[iso]: https://www.iso.org/obp/ui/en/#iso:code:3166:IL
[b0]: https://www.geoboundaries.org/api/current/gbOpen/ISR/ADM1/
[b1]: https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/ISR/ADM1/geoBoundaries-ISR-ADM1.geojson
[b2]: https://www.geoboundaries.org/api/current/gbOpen/ISR/ADM0/
[b3]: https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/ISR/ADM0/geoBoundaries-ISR-ADM0.geojson
[b21]: https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/
[b20]: https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip
[b4]: https://www.geoboundaries.org/api/current/gbOpen/PSE/ADM0/
[b5]: https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/PSE/ADM0/geoBoundaries-PSE-ADM0.geojson
[gextent.geojson]: https://download.geofabrik.de/asia/israel-and-palestine/israel-and-palestine.geojson
[n60]: https://www.cbs.gov.il/he/publications/DocLib/2021/1.ShnatonGeography/01_01e_2021.pdf
[n48]: https://data.gov.il/api/3/action/datastore_search?resource_id=d47a54ff-87f0-44b3-b33a-f284c0c38e5a&limit=2000
[n64]: https://data.gov.il/api/3/action/datastore_search?resource_id=70ba1705-3b25-416f-939c-985999f87f35&limit=2000
[n41]: https://www.govmap.gov.il/sites/emergency-services/index.html
[pbf]: https://download.geofabrik.de/asia/israel-and-palestine/israel-and-palestine-261228.osm.pbf
[odbl]: https://opendatacommons.org/licenses/odbl/1-0/
[demesa]: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
[dem]: https://registry.opendata.aws/copernicus-dem/
[demtiles]: https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt
[n46]: https://data.gov.il/api/3/action/package_show?id=rivers
[wc]: https://esa-worldcover.org/en/data-access
[wcdata]: https://registry.opendata.aws/esa-worldcover-vito/
[n28]: https://data.gov.il/api/3/action/package_show?id=localities-in-israel
[n68]: https://data.gov.il/api/3/action/package_show?id=unified
[n25]: https://data.gov.il/api/3/action/package_show?id=321
[m0]: https://gisn.tel-aviv.gov.il/arcgis/rest/services/WM/IView2MapHebWM/MapServer/1
[dreadme]: https://copernicus-dem-30m.s3.amazonaws.com/readme.html
[wcdoi]: https://doi.org/10.5281/zenodo.7254221
[n17]: https://data.gov.il/he/terms-of-use
[n33]: https://data.gov.il/api/3/action/datastore_search?resource_id=9ad3862c-8391-4b2f-84a4-2d4c68625f4b&limit=2
[n30]: https://data.gov.il/api/3/action/package_show?id=israel-streets-synom
[n37]: https://data.gov.il/api/3/action/datastore_search?resource_id=bf185c7f-1a4e-4662-88c5-fa118a244bda&limit=2
[n27]: https://data.gov.il/api/3/action/package_show?id=citiesandsettelments
[n49]: https://data.gov.il/api/3/action/datastore_search?resource_id=5c78e9fa-c2e2-4771-93ff-7f400a12f7ba&limit=2000
[n55]: https://data.gov.il/api/3/action/package_show?id=setl-mid-point
[n71]: https://data.gov.il/api/3/action/datastore_search?resource_id=e9701dcb-9f1c-43bb-bd44-eb380ade542f&limit=2000
[n47]: https://data.gov.il/api/3/action/package_search?fq=organization:israel_mapping_center&rows=100
[n54]: https://data.gov.il/api/3/action/package_search?fq=organization:israel_mapping_center&rows=100&start=100
[n52]: https://e.data.gov.il/dataset/1fa94390-b665-4317-a8f9-84795ae7fd2f/resource/2c86e008-7503-42ca-a99b-d79aaac82bb9/download/rivers.zip
[n45]: https://data.gov.il/api/3/action/package_show?id=933
[n65]: https://data.gov.il/api/3/action/package_show?id=931
[n61]: https://www.gov.il/BlobFolder/generalpage/links-shop/he/mehiron2024.pdf
[n44]: https://www.gov.il/BlobFolder/generalpage/license-use/he/Termsofuse.pdf
[n40]: https://www.gov.il/en/pages/bntal
[n57]: https://api.govmap.gov.il/docs/intro/javascript-functions
[overture]: https://docs.overturemaps.org/attribution/
[m2]: https://opendatasource.tel-aviv.gov.il/OpenData_Ducaments/Accessible/TelAvivInfo.pdf
[m18]: https://gisn.tel-aviv.gov.il/arcgis/rest/services/IView2/MapServer/592
[m20]: https://gisn.tel-aviv.gov.il/arcgis/rest/services/WM/IView2MapHebWM/MapServer/1/query?where=1%3D1&returnCountOnly=true&f=json
[m27]: https://gisn.tel-aviv.gov.il/arcgis/rest/services/WM/IView2MapHebWM/MapServer/1/query?where=1%3D1&outFields=t_rechov,t_rechov_eng,ms_bayit,knisa&returnGeometry=false&resultRecordCount=1&f=json
[m19]: https://gisn.tel-aviv.gov.il/arcgis/rest/services/IView2/MapServer/592/query?where=1%3D1&returnCountOnly=true&f=json
[m22]: https://jerusalem.datacity.org.il/dataset/public-shelters
[m25]: https://jerusalem.datacity.org.il/dataset/defibrillators
[m24]: https://jerusalem.datacity.org.il/dataset/3e97d0fc-4268-4aea-844d-12588f55d809/resource/d8a3f5c9-c123-4ed7-88f4-62e1e2504032/download/data.geojson
[m33]: https://jerusalem.datacity.org.il/dataset/cf0a64c1-c5a7-47c9-bd11-7f57f708e3f8/resource/94391cbe-de5b-4a9a-aff6-6122dec8642a/download/defibrillator-locations-in-jerusalem-1.xlsx
[m4]: https://opendata.haifa.muni.il/dataset/migun
[geo.md5]: https://download.geofabrik.de/asia/israel-and-palestine-latest.osm.pbf.md5
[upu.pdf]: https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/isrEn.pdf
[postguide]: https://israelpost.co.il/pages/receiving_parcels
[sguide]: https://israelpost.co.il/דואר-בארץ/תיבות-דואר-24-בסניפי-הדואר/?Click=&OpenDocument=
[ispost]: https://doar.israelpost.co.il/locatezip
[addrform]: https://israelpost.co.il/שירותים/עדכון-כתובת/
[osm]: https://www.openstreetmap.org/copyright/en
[credit]: https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
[b8]: https://www.geoboundaries.org/
[b10]: https://commons.wikimedia.org/wiki/File:Israel_districts.png
[b22]: https://www.naturalearthdata.com/about/terms-of-use/
[b13]: https://env1.arcgis.com/arcgis/rest/services/Sentinel2_10m_LandCover/ImageServer
[b24]: https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice
[n66]: https://www.cbs.gov.il/en/Pages/Enduser-license.aspx
[m1]: https://opendatasource.tel-aviv.gov.il/en/Pages/FAQ.aspx
[m21]: https://opendatasource.tel-aviv.gov.il/he/Pages/FAQ.aspx
[ccby]: https://creativecommons.org/licenses/by/4.0/legalcode.en
[demlic.pdf]: https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf
