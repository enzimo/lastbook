# Detailed maps for Cyprus: a proposal

This proposal asks the maintainers to consider **one Cyprus map, `CY`**, starting with the place finder and help
points. It follows [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md). The six districts in
[regions-cy-proposed.json](regions-cy-proposed.json) are alternatives for comparison. No decision has been made.
No code reads this JSON, nothing ships, and the app, engine, tools and packaging stay unchanged.

**How things were checked.** On 29 December 2026 UTC, AI assistants read publisher pages, licences and anonymous
HTTP responses. The trial used the unmodified repository at `2ec41fb`. **Opened** means the named page, response or
file was fetched and read, to the extent stated. **Search only** means only a search result was available.
**Not checked** identifies missing evidence. **Measured** marks counts or tests on the files or the code.
The JSON gives the source URLs, including the actual downloads and full SHA-256 digests for the boundary files.

Four findings shape the proposal.

- **One small trial covers the extract.** The two SQLite files total 768 KiB. Six padded district boxes would
  count most of the same places more than once.
- **The outlines disagree.** The Geofabrik extract contains the village nodes for Akrotiri and Dhekelia.
  The two Department of Lands and Surveys (DLS) outlines include those points. Both geoBoundaries files exclude them.
- **The address count is easy to misread.** DLS serves 80,934 parcel locations. Its related table has zero
  populated house-number designators. A separate postal directory gives streets and codes without coordinates.
- **A search hit can be the wrong place.** All six English city queries found something. None found its
  corresponding city node. For example, `Limassol` found only Limassol Marina.

## What a region is

The six districts are a possible counterpart to US state maps. DLS publishes country, district and lower-level
administrative units. Its [catalogue](https://www.data.gov.cy/en/dataset/542) and
[live service](https://eservices.dls.moi.gov.cy/inspire/rest/services/INSPIRE/AU_AdmUnits/MapServer) were opened.
Use the live layer names and IDs. Districts are currently layer 9 and the country is layer 10, one higher than
the catalogue listing. Layer 8 is third order.

I suggest a single download. Of 15 pairs of district rectangles, 9 intersect before padding and 13 afterwards.
The padded Nicosia rectangle contains the whole raw Kyrenia box. Applying the six padded boxes separately to
the same SQLite rows gives **2,760 place rows and 11,414 help points** with repetition, against 1,091 and
4,775 once. Only 153 places and 783 help points fall in just one padded box. The single padded country box
holds every trial row. These are counts of stored points, including area centroids. They say nothing about district membership.

### Codes

The table uses ISO 3166-2:CY codes from the `shapeISO` fields and the ISO column of
[Administrative Division of Cyprus](https://www.geonames.org/CY/administrative-division-cyprus.html) (opened,
secondary). The [ISO browser](https://www.iso.org/obp/ui/#iso:code:3166:CY) itself was **not checked** beyond
HTTP 403 and a JavaScript shell. Greek and Turkish labels below use the city names in the extract. They are
search examples, without a proposed display order. DLS national codes come from linking layer 9 `IFCID` to
[table 12](https://eservices.dls.moi.gov.cy/inspire/rest/services/INSPIRE/AU_AdmUnits/MapServer/12) `RID`.
For example, DLS code 2 is Keryneia (`CY-06`). Padding it to `02` would select Limassol.

- **Collision check, measured.** `STATE_CODES` in [address_search.py](../engine/address_search.py) and `NAMES` in
  [state_maps.py](../packaging/state_maps.py) have the same 52 entries. Neither contains `CY`, `CY-01` through
  `CY-06`, `01` through `06`, `eu-cy` or `EU-CY`.
- **Packaging already has a key.** [europe-countries.json](../packaging/europe-countries.json) maps `eu-cy` to
  Cyprus, ISO `CY`, extract `cyprus`. That key is in `COUNTRY_SETS` and `TITLES`. Retain it. Passing `CY` to
  `build_map` in [build_packs.py](../packaging/build_packs.py) takes the US state branch. The
  [publication list](../packaging/country-publication.json) is empty. This trial cannot pass a full map coverage check.
- **Address indexes.** The general map ID pattern permits these country and district IDs. Of the proposed IDs,
  only `CY` fits the two-capital-letter index check in [manifest.py](../engine/setup/manifest.py) and filename
  carry-over in [install.py](../engine/setup/install.py). That says nothing about whether an index can be searched.

### Boxes

The comparison uses the full [gbOpen CYP ADM1](https://www.geoboundaries.org/api/current/gbOpen/CYP/ADM1/)
GeoJSON (opened, `CYP-ADM1-96831152`, 584,270 bytes, SHA-256 `be3a09d8…e535638a`). The metadata gives
OpenStreetMap and Wambacher, reference year 2017, source update 19 January 2023, build 2 November 2026,
ODbL 1.0. The dates describe different stages of the file.

Boxes are extrema over every vertex, in degrees **west, south, east, north**. Pieces count polygon parts before
dissolving. Subtract 0.15° on the low sides and add 0.15° on the high sides, then round outward to 0.01° for
this proposal. The margin follows `map_sets.state`. The extra rounding follows the region proposals.
The current packaging functions add the margin without that rounding.

| Code | District or country | Greek | Turkish | DLS | Pieces | Raw box | With 0.15° |
|---|---|---|---|---:|---:|---|---|
| `CY` | Cyprus | Κύπρος | Kıbrıs | — | 8 | 32.2692130, 34.6289613, 34.5885402, 35.6959501 | 32.11, 34.47, 34.74, 35.85 |
| `CY-01` | Nicosia | Λευκωσία | Lefkoşa | 1 | 1 | 32.5678312, 34.8836033, 33.5946691, 35.2798216 | 32.41, 34.73, 33.75, 35.43 |
| `CY-02` | Limassol | Λεμεσός | Limasol | 5 | 1 | 32.6406672, 34.6289613, 33.2767939, 34.9597502 | 32.49, 34.47, 33.43, 35.11 |
| `CY-03` | Larnaca | Λάρνακα | Larnaka | 4 | 2 | 33.1286595, 34.7150379, 33.7498330, 35.1077378 | 32.97, 34.56, 33.90, 35.26 |
| `CY-04` | Famagusta | Αμμόχωστος | Gazimağusa | 3 | 2 | 33.5414260, 34.9560593, 34.5885402, 35.6959501 | 33.39, 34.80, 34.74, 35.85 |
| `CY-05` | Paphos | Πάφος | Baf | 6 | 1 | 32.2692130, 34.6576271, 32.7973004, 35.1759876 | 32.11, 34.50, 32.95, 35.33 |
| `CY-06` | Kyrenia | Κερύνεια | Girne | 2 | 1 | 32.9193943, 35.2284331, 33.6721034, 35.4040964 | 32.76, 35.07, 33.83, 35.56 |

**Cross-check, opened and measured.** [ADM0](https://www.geoboundaries.org/api/current/gbOpen/CYP/ADM0/)
(`CYP-ADM0-39009224`, SHA-256 `f76c74c7…1d03b2e0`) has one feature in three parts. Its envelope agrees
with ADM1 to seven decimal places. DLS GeoJSON in EPSG:4326 gives six features in 85 parts for layer 9
(`676e676d…a4b97974`), one in 78 parts for layer 10 (`c75f5c46…c0e0ca0f`). Both span about
`32.2694305, 34.5626357, 34.6063114, 35.7087058`, or `32.11, 34.41, 34.76, 35.86` padded.
DLS extends about 0.0663° farther south. A small detached polygon reaches beyond the northeast end of ADM1.

**The extract has its own box.** Geofabrik's [technical notes](https://download.geofabrik.de/technical.html)
explain its buffers and handling of crossing features. The [GeoJSON](https://download.geofabrik.de/europe/cyprus/cyprus.geojson)
(`b70cba48…a467f681`) and [.poly](https://download.geofabrik.de/europe/cyprus/cyprus.poly)
(`8e9d7805…95c9d7b9`) describe the same single buffered ring. Its extent is
`31.95244, 34.23374, 34.96147, 36.00323`. The stored `eu-cy` box is `31.9524, 34.2337, 34.9615, 36.0032`,
so `country_box` gives `31.8024, 34.0837, 35.1115, 36.1532`. None of these rectangles settles where to draw a line.

### Boundary policy remains with maintainers

[REGIONS.md](REGIONS.md), item 6, applies here (`boundary_policy_review` in #725). The
[de facto division and UN-patrolled buffer](https://www.gov.uk/government/publications/overseas-business-risk-cyprus/overseas-business-risk-cyprus),
the [Green Line](https://commission.europa.eu/about/departments-and-executive-agencies/regional-and-urban-policy/green-line-regulation_en)
and the [Akrotiri and Dhekelia Sovereign Base Areas](https://cyberandspecialistoperationscommand.blog.gov.uk/2021/02/09/overseas-bases-in-focus-cyprus/)
all matter for coverage. The [European Commission report, section 2.5](https://commission.europa.eu/document/download/7e0f3950-fcfa-49a1-913c-fe6ce245141f_en?filename=COM_2026_324_1_EN_ACT_part1_v4.pdf)
places Pyla in the buffer zone (all opened). The UNFICYP description was **search only** (403).

The PBF contains nodes on both sides, a buffer-zone relation (`13562321`) and an exclave relation at
Erenköy / Kokkina (`15957016`). The table tests which polygons cover each village or city node at its PBF
coordinates, including points on a polygon edge. Each node survived the
build. DLS names below are taken from its layer-9 crosswalk. The JSON gives IDs and longitude/latitude pairs.

| PBF node | geoBoundaries ADM0 | ADM1 district | DLS country | DLS district |
|---|---|---|---|---|
| Limassol | in | CY-02 | in | Lemesos |
| Kyrenia / Girne | in | CY-06 | in | Keryneia |
| Pyla / Pile | in | CY-03 | in | Larnaka |
| Akrotiri | out | outside all six | in | Lemesos |
| Dhekelia | out | outside all six | in | Larnaka |
| Xylotymbou | in | CY-03, detached part | in | Larnaka |
| Ormideia | in | CY-04, detached part | in | Larnaka |
| Erenköy / Kokkina | in | CY-01 | in | Lefkosia |

Across **all** stored rows, the Geofabrik ring excludes none. ADM0 excludes 46 places and 61 help points.
The six ADM1 polygons together exclude 44 and 61. The DLS country and combined district polygons each
exclude 18 and 9. These counts include coastal and islet differences and centroid effects. They cannot be
read as counts for a particular zone. A few village tests cannot establish the extent of an entire zone either.
The trial uses no administrative mask. Maintainers still need to decide coverage, boundaries, labels and
any explanatory note before publication.

## Sources, layer by layer

OSM means OpenStreetMap contributors via the [Geofabrik Cyprus extract](https://download.geofabrik.de/europe/cyprus/index.html).
Every successful download or query below worked without an account or API key. Licence checks refer to the specific
records, with the original page titles in the JSON. A successful sample does not establish complete coverage.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | DLS [Elevation](https://www.data.gov.cy/en/dataset/486), 2019 DTM | CC BY 4.0 | opened, TIFFs and tile index. REST service stopped |
| Water (`water.sqlite`) | USGS NHD | OSM streams and water areas. [Hydrography](https://www.data.gov.cy/en/dataset/532) from the Water Development Department for comparison | ODbL 1.0 / CC BY 4.0 | opened, PBF and REST GeoJSON |
| Dams (`water.sqlite`) | USACE NID | DLS [dam polygons](https://www.data.gov.cy/en/dataset/84), OSM dams and reservoirs | CC BY 4.0 / ODbL 1.0 | opened, GeoJSON layer 12 and PBF |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Department of Environment [Corine Land Cover](https://www.data.gov.cy/en/dataset/corine-land-cover), 2018 | CC BY 4.0 | opened, shapefile ZIP |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | DLS [BU3 footprints](https://www.data.gov.cy/en/dataset/536), OSM outlines and heights where available | CC BY 4.0 / ODbL 1.0 | opened, REST, GML prefix and PBF |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM names. geoBoundaries and DLS [administrative units](https://www.data.gov.cy/en/dataset/542) for extent checks | ODbL 1.0 / CC BY 4.0 for DLS | opened, PBF and four GeoJSON files |
| Roads (base map) | OSM | OSM `highway` features | ODbL 1.0 | opened, PBF. Routing and road build not checked |
| Addresses (`addresses/CY.sqlite`) | Overture addresses | DLS [Addresses](https://www.data.gov.cy/en/dataset/543), Department of Postal Services [Post Code Directory](https://www.data.gov.cy/en/dataset/385) and partial OSM `addr:*` | CC BY 4.0 / ODbL 1.0 for OSM | opened, REST pages, WFS sample, XLSX and PBF. No house index proposed yet |
| Points of interest (`poi` in `national.sqlite`) | OSM | OSM help points. Compare [Fire Service](https://www.data.gov.cy/en/dataset/1003) and DLS [Landmark Areas](https://www.data.gov.cy/en/dataset/510) separately | ODbL 1.0 / CC BY 4.0 | opened, PBF, CSV and GML sample. Landmark REST queries failed |

### Where the national files fall short

- **Terrain.** The [2019 directory](https://eservices.dls.moi.gov.cy/inspire_downloads/EL/rasters/2019_DTM/)
  lists 1,070 GeoTIFFs matching 1,070 of 1,677 cells in the DLS index. The listed cells reach about 34.09573° E
  and 35.20816° N, well short of the northeast. Sample `ETRS89_1325_3750.tif` opened for 2014 and 2019.
  The latter is a 1,802 × 2,262 float32 raster in EPSG:4258. Valid pixels across the mosaic were **not checked**.
  The REST endpoint returned HTTP 200 carrying ArcGIS error 500. Use the terrain model, keeping surface models separate.
- **Water and dams.** The Water Framework Directive river line/surface layers 1/2 returned counts of 69/15,
  lake layers 4/5 returned 161/6. Layers 1 and 5 also yielded geometry. The separate DLS dam download
  has 53 polygons, 43 populated `NAMEGR` values and no capacity or hazard field. The records give dates in
  2015 and 2016 respectively. OSM holds 103 `waterway=dam` and 391 `water=reservoir` objects. These counts
  describe different features. No complete flood-defence or safety inventory was verified.
- **Land cover.** The [2018 ZIP](https://www.data.gov.cy/sites/default/files/CLC2018_cy.zip) has 2,905 rows
  and 37 distinct `Code_18` values. Counted by the opened Copernicus definitions, 28 are
  [vineyards](https://land.copernicus.eu/content/corine-land-cover-nomenclature-guidelines/html/index-clc-221.html),
  119 [fruit tree and berry plantations](https://land.copernicus.eu/content/corine-land-cover-nomenclature-guidelines/html/index-clc-222.html)
  and 56 [olive groves](https://land.copernicus.eu/content/corine-land-cover-nomenclature-guidelines/html/index-clc-223.html).
  Class 222 cannot separate orchards from berries. The 25 ha minimum mapping unit and 100 m minimum width
  miss fine detail. The [INSPIRE record](https://www.data.gov.cy/en/dataset/529) refers to 2012, with 2,885 features.
- **Buildings.** BU3 derives from 2014 aerial photography. Layer 6 (`BU3.Building_All_Footprints`)
  reports 564,454 polygons. Its advertised extent ends near 34.089° E and 35.199° N.
  The [directory](https://eservices.dls.moi.gov.cy/inspire_downloads/BU/) lists 1,598 GML links across BU1,
  BU2 and BU3, against 1,412 advertised. Only 433 are BU3. The first 64 KiB of the Lefkosia BU3 file and
  REST samples were read. Do not combine cadastral structures, landmarks and footprints as three sets of homes.

### Help points

The trial kept 4,775 rows, including 1,702 unnamed points. Among them are 101 hospitals, 179 clinics,
656 pharmacies, 99 police, 41 fire stations, 3 ambulance stations, 409 drinking-water points and 24 shelters.
The PBF has 478 `amenity=shelter` objects, including 63 tagged `shelter_type=public_transport`.
The builder filters shelter types and can also take huts. Its shelter count cannot establish emergency capacity.

- **AEDs.** The PBF contains 21 `emergency=defibrillator` nodes. The builder has no AED class. Searches of
  [the portal](https://www.data.gov.cy/en/search?s=defibrillator) for `AED`, `defibrillator`, `απινιδωτές` and
  `απινιδωτών` returned zero results (opened). That does not establish that no register exists.
- **Cross-checks.** The Fire Service CSV has 15 geocoded rows. Its resource date is 23 April 2018 and
  the catalogue gives 1 January 2021 for temporal coverage. DLS landmark queries on layers 2, 7 and 8 returned
  ArcGIS error 400 inside HTTP 200. One [directory](https://eservices.dls.moi.gov.cy/inspire_downloads/US/)
  GML sample for Lefkosia, listed in 2016, has 165 service records with building references, including six
  `generalHospital` and two `policeService` records. Current access, hours, emergency departments and equipment
  status were **not checked**. Keep those sources out of the pilot.

## How addresses are written

The [UPU Cyprus sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/cypEn.pdf)
(March 2023, opened) puts street before number, then four digits before the municipality or village.
Its domestic example is `Sokratous 12 / 6036 Larnaka`. Inbound mail uses `Sofocleous 26 / CY-2008 Strovolos / CYPRUS`.
A P.O. Box identifies a delivery destination. Do not put it at a guessed front door.

- Keep numbers as text. A [registered-office preview](https://data.gov.cy/index.php/en/resource/2435)
  (opened for examples only) shows `6B`, `2-4`, `29Α` and `45Δ`. Keep block, floor and flat or office separate.
  [Cyprus Post](https://www.cypruspost.post/en/complaint-form) separates the number, building name and flat/office.
  Its [contact page](https://www.cypruspost.post/en/contact) also illustrates number-first order.
- [Greek and Turkish are official languages and English is widely spoken](https://publications.gov.cy/en/assets/user/publications/2026/2026_152/HTML/14/)
  (opened). Preserve spelling, tonos, final sigma, Turkish letters and the original script of suffixes.
  Index source-supplied aliases together, including English and different romanisations such as Larnaka and Larnaca.
  Accent folding alone cannot turn Λευκωσία into Lefkoşa or Nicosia.
- The [catalogue XLSX](https://www.data.gov.cy/sites/default/files/postal_codes%20%2870%29.xlsx)
  (opened, measured) has 33,541 street rows, 1,121 distinct four-digit codes from 1000 to 9639, and 866 rows
  with street limits. `1ης Απριλίου Λεωφόρος` / `1 Apriliou Leoforos` in Paralimni has ranges for 5281 and 5280.
  A leading digit can be part of the street. The workbook gives Greek and Latin names without coordinates.
  Its six postal district labels do not establish service everywhere. `1000–9999` is a test range.

### What the DLS points contain

[Layer: Addresses (ID: 0)](https://eservices.dls.moi.gov.cy/inspire/rest/services/INSPIRE/AD_Addresses/MapServer/0)
and the [DLS catalogue](https://www.data.gov.cy/en/dataset/543) were opened. The catalogue reports **4% of Cyprus**
and a temporal coverage date of 12 November 2015. It does not specify a share of households. The count query
returned 80,934 points and all 80,934 had `specification=parcel`. The queried extent in EPSG:4258 is about
`32.337819, 34.636965, 34.067180, 35.200317`. It neither spans the island nor proves coverage within the rectangle.

1. Layer 0 carries `OBJECTID`, `IFCID`, `RID`, specification and method fields and their code-list and void
   companions, `def` and geometry. Table 10 gives the relationships. Follow `8.IFCID → 0.RID` and
   `8.IFCID → 6.RID`, then `6.IFCID → 3.RID` and `6.IFCID → 5.RID`. From the matching
   row in table 5 follow `5.IFCID → 4.RID`. Joining on `OBJECTID` would be unsafe.
2. Tables 3, 4, 5, 6 and 8 have 80,934 rows each. The building, component and parcel link tables 1, 2 and 7
   are empty. All 80,934 designators in table 3 are null. No usable postcode link was found.
   All table-4 names are populated. Five ordered distinct pages yielded 4,143 strings, 4,139 ASCII
   and four with Greek `Ϊ` embedded in Latin text, such as `ANNAS MAΪMARI` (eight rows in all).
   There was no Greek-only name set. In the WFS sample, `IOANNI PSYCHARI` had no populated language or script.
3. Anonymous REST supports 1,000-row pages. Ordering by `OBJECTID` returned 1,000 at offset 1,000
   and 934 at offset 80,000. A WFS `GetFeature` request returned three joined addresses. The download details
   and metadata returned 503. No AD archive was confirmed in the download directory. The checks used counts,
   distinct names and samples, without downloading all point geometries.

For comparison, 29,839 OSM objects have both `addr:housenumber` and `addr:street`. Of those, 14,607 also have
a four-digit `addr:postcode` starting with 1–9. These are raw object counts, before checking duplicates or validity.

### What search actually matched

The trial queried `place_fts` with the quoted token prefix used by `server.py` on `name` and `detail`, before
any further ranking. Counts below include every matching row. A city hit means the corresponding `place=city`
**node** was among them, checked by coordinates. Each of the six nodes has Greek, Turkish and English tags.
`local_name` in [build_places_region.py](../tools/build_places_region.py) picks just one alternate, preferring
Chinese to English. It never requests `name:el` or `name:tr`. All six nodes have Chinese names, so these went
into `detail`. The primary `name` sometimes already contains two languages.

| Greek query | Rows | Turkish query | Rows | English query | Rows | What the English query found |
|---|---:|---|---:|---|---:|---|
| Λευκωσία | 3 | Lefkoşa | 2 | Nicosia | 1 | Kuzey Lefkoşa |
| Λεμεσός | 1 | Limasol | 0 | Limassol | 1 | Limassol Marina |
| Λάρνακα | 3 | Larnaka | 2 | Larnaca | 1 | Δήμος Λάρνακας |
| Αμμόχωστος | 0 | Gazimağusa | 1 | Famagusta | 1 | Suriçi |
| Πάφος | 2 | Baf | 1 | Paphos | 2 | Paphos Industrial area and Κάτω Πάφος |
| Κερύνεια | 0 | Girne | 5 | Kyrenia | 4 | Four neighbourhoods |

The intended node appeared for four Greek queries and for Lefkoşa, Gazimağusa and Girne. None of the English
queries reached that node. With `unicode61`, `Lefkosa` and `Gazimagusa` still had 2 and 1 hits. Removing the
tonos from the six Greek queries gave zero in each case.

Separately, calls to [address_search.py](../engine/address_search.py) showed the following.

- `normalize` and `normalize_de` both erase all six Greek names. Both give `lefko a` and `gazima usa`
  for Lefkoşa and Gazimağusa. Limasol, Girne and the six English names survive in lower case.
- None of the 9,000 bare numbers 1000 through 9999 triggered either address predicate or matched the scratch
  place index. Appending ` Larnaka` made **all 9,000** number-first queries. None passed the German postcode
  exception. `6036 Larnaka` becomes house 6036 on “larnaka”. `1000 Λευκωσία` loses every street token.
- `_parts_de` takes 6036 as the house in the UPU domestic example and 2008 in the international example.
  `Sokratous 12A` keeps the suffix in isolation. `Σωκράτους 12Α` loses the letters, leaving `12`.
  Only `us` and `de-1` indexes are searched. [build_addresses.py](../tools/build_addresses.py) retains
  `country = 'US'` even with a box, at most five postcode characters and two region characters.

A later Cyprus index needs its own parsing and spelling rule and a way to distinguish a postcode plus locality
from a house number. The trial had no address index. It tested the parser and the place database separately.

## Licences and attribution

- **ODbL 1.0, share-alike.** Use “© OpenStreetMap contributors” with the
  [OSM copyright URL](https://www.openstreetmap.org/copyright) and state that the data is available under
  the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) accept this wording.
  Include the attribution and licence text or URL with the database, retain notices, and offer the derivative
  database or qualifying changes in machine-readable form when publicly used. All three pages were opened.
  For both CYP files the metadata specifies ODbL 1.0. [geoBoundaries](https://www.geoboundaries.org/)
  (opened) asks for credit in the app credits or help and a full address where a link cannot be used.
  Suggested line for these files, alongside the licence notice, is
  “geoBoundaries (https://www.geoboundaries.org/) · OpenStreetMap, Wambacher · © OpenStreetMap contributors · ODbL 1.0”.
- **CC BY 4.0, no share-alike.** Each linked national catalogue record names
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (deed and
  [legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en) opened). Retain supplied credits,
  copyright, licence and disclaimer notices and links, identify the original and describe changes, including
  earlier changes. No fixed sentence was found. The JSON gives proposed wording for each record, for example
  “Τμήμα Περιβάλλοντος — Corine Land Cover (https://www.data.gov.cy/en/dataset/corine-land-cover),
  CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Adapted for Lastbook.” Specify the actual changes
  with the credit in a build. Keep national layers in their own tables pending review.
- **Not usable as found.** The [direct Cyprus Post workbook](https://www.cypruspost.post/postal_codes.xlsx)
  (opened) differs from the catalogue XLSX in size and SHA-256. No separate redistribution grant was verified.
  Use the licensed catalogue version for research. The Geofabrik clipping files are checks only. Their separate
  redistribution terms were **not checked**.

## Suggested first pilot build

After the boundary discussion, start with **one `CY` places and help-points build** using the existing
`eu-cy` packaging identity for any future integration. The scratch trial used the full
[dated Geofabrik PBF](https://download.geofabrik.de/europe/cyprus/cyprus-261228.osm.pbf), 38,114,487 bytes,
OSM data through 28 December 2026 at 21:21:02 UTC (header sequence 5015). Pin SHA-256
`936128e0494368c66a0f7d0e0234cde97694157cee42fa94c19450cbe2ea8b55`. Also pin the ADM1 and ADM0 files,
both DLS comparison responses and the Geofabrik ring by the full digests in the JSON. Use those as coverage
tests. The SQLite rows come solely from OSM.

Save the PBF under its dated name, set `$pbfDir` to the scratch folder and use a new output directory.
Run the command from the repository root.

```powershell
python -B tools/build_places_region.py "$pbfDir\cyprus-261228.osm.pbf" --region Cyprus --out "$pbfDir\pilot"
```

| Measured output | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite`, `place` plus `place_fts` | 1,091 places | 274,432 |
| `national.sqlite`, `poi` and builder metadata | 4,775 help points | 512,000 |
| Total on disk | | 786,432 |

Both SQLite integrity checks returned `ok`. The builder printed 4,776 POI candidates. Its unique key and
`INSERT OR IGNORE` leave 4,775 stored rows. Use the database counts for acceptance. This footprint covers
only these two files on the pinned input. It cannot predict a full map download.

The first builder change should reproduce the counts, preserve credit and source hashes, and check the eight
coverage samples and the multilingual queries above. Record missed aliases as known gaps. Ask maintainers
how to index all three language tags without changing the displayed name. Leave boundary drawing, additional
aliases, national data joins, AED classes, house search, roads, relief, buildings, water and crops for later.
There was no installed-app or Setup test. The POI file lacks the full base map tables and cannot replace a
shipped `national.sqlite` on its own.
