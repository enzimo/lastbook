# Detailed maps for New Zealand: a proposal

This proposal is for discussion. It leaves the decision to the maintainers. It answers the questions in
[MAPS.md](MAPS.md) and follows [REGIONS.md](REGIONS.md), [REGIONS-AE.md](REGIONS-AE.md) and
[REGIONS-NL.md](REGIONS-NL.md). The [companion JSON](regions-nz-proposed.json) lists the sources, exact
boxes and checksums. No code reads it. Nothing here changes the app or the build, and nothing ships.

## How things were checked

On **28 December 2026** an AI assistant read the publishers' pages and service responses without signing
in, downloaded the boundaries and the New Zealand OpenStreetMap extract, and ran the existing place
builder at `a6f85ba`. The marks apply to the particular evidence named.

- **opened** means the page, file, licence or response was fetched and read. A sample proves access to that sample.
- **search only** means a search result was readable but the page was blocked or empty.
- **not checked** identifies a gap, including pages that returned only a JavaScript shell.

Four findings shape the proposal.

- **One download needs two boxes.** Stats NZ puts the Chathams and Manawatāwhi / Three Kings Islands
  in one feature. The two polygons are on opposite sides of 180°. Each fits a normal longitude range.
- **The boxes overlap on land.** About 41% of the addresses in the padded Nelson box are in two other
  districts. The Marlborough box covers all of Nelson's raw extent.
- **A public download depends on the route.** All 468 Chatham address IDs and points came back in a
  single anonymous LINZ ArcGIS response. The LINZ Data Service (LDS) portal requires registration for
  downloads and its Web Feature Service (WFS) advertises a key.
- **Spelling changes search results.** The current normaliser turns `Taupō` into `taup`. LINZ already
  supplies ASCII variants for many address fields. Keep the originals for display.

## What a region is

[Regional Council 2025](https://www.arcgis.com/sharing/rest/content/items/e83157765acf4fca90a255888a368182?f=json) and [Territorial Authority 2025](https://www.arcgis.com/sharing/rest/content/items/d3d3d1c8fb2142f6b222a4233360be16?f=json) (Stats NZ, **opened**) describe
two levels of local government at 1 January 2025. There are 16 regions. Auckland, Gisborne, Tasman,
Nelson and Marlborough have unitary authorities. Chatham Islands Council has some regional functions
and its territory lies outside the 16. A territorial authority can cross regions, as Taupō District does.
A district name alone cannot assign every address to a region.

**Offer one `NZ` map**, built from the two windows below. This keeps cross-region roads and searches
together. The full OpenStreetMap input was 389.9 MiB compressed. The two databases built from it
for place search and help points occupied 3.54 MiB together. Cutting all 17 padded rectangles would
almost double the help-point rows. The size of an installed map with roads, buildings, addresses
and terrain is **not checked**.

### How many rows the boxes duplicate

I counted each stored point or area centroid in every padded box that contained it. “Extra” counts
copies beyond the first, including multiple copies of the same row. This is a comparison of cuts
on one extract, independent of how complete OpenStreetMap is.

| Cut | Distinct places | Extra place rows | Distinct help points | Extra help rows |
|---|---:|---:|---:|---:|
| 16 regions and Chathams | 8,286 | 7,183 | 21,130 | 19,554 |
| Two island groups and Chathams | 8,286 | 482 | 21,130 | 1,255 |
| One NZ map, two windows | 8,295 | 0 | 21,130 | 0 |

Of 136 pairs of subdivision rectangles, 34 overlap. Some points fall in four boxes. The two
national windows still leave 143 places and 16 help points in the extract outside coverage,
including place rows on Auckland Island and Antipodes Island. Neither subdivision option in
the table includes the separate Manawatāwhi polygon.

If full detail makes one download too large, group the nine northern and seven southern regions and
offer the Chathams separately. Include Manawatāwhi explicitly with the northern download. The island
rows below cover the member regions only. They are download groupings, with offshore islands and
water, and their rectangles overlap across Cook Strait. A 17-way split is possible with polygon cuts or
source membership for unique records. Keep an intentional margin for roads and other features crossing
the edge.

### Codes

Use `NZ` for the country and the full ISO 3166-2:NZ codes below for subdivisions. The
[bilingual list](https://en.wikipedia.org/wiki/ISO_3166-2:NZ) and [GeoNames table](https://www.geonames.org/NZ/administrative-division-new-zealand.html) (**opened**) agree on all 17 suffixes.
Use the former for subdivision names, including **Greater Wellington** where Stats NZ says Wellington
Region. GeoNames has older labels. The change table records the deletion of `NZ-N` and `NZ-S` in 2015.
[ISO's own register](https://www.iso.org/obp/ui/#iso:code:3166:NZ) returned 403 (**not checked**). The Māori column reproduces the forms in
the secondary list, including its capitalisation. The dash for Marlborough means that cell is blank.

- I compared `STATE_CODES` in [address_search.py](../engine/address_search.py) and the literal
  `NAMES` keys in [state_maps.py](../packaging/state_maps.py). Both have the same 52 entries.
  Neither contains `NZ`, `NI`, `SI`, a full subdivision code or a three-letter suffix. Shortening
  each suffix to its first two letters produces one collision, `CAN` → `CA` (California).
  Taking the first two characters of every full code collapses them all to `NZ`.
- Map IDs can contain a hyphen. Address-index IDs in `engine/setup/manifest.py` and carry-over
  filenames in `engine/setup/install.py` still require `[A-Z]{2}`. `NZ-CIT.sqlite` would fail that
  test. The state and `eu-*` publishing paths do not offer NZ maps.

### Boxes

The [complete Stats NZ GeoJSON](https://services2.arcgis.com/vKb0s8tBIA3bdocZ/ArcGIS/rest/services/Regional_Council_2025/FeatureServer/0/query?where=1%3D1&outFields=*&outSR=4326&f=geojson) (**opened**, CC BY 4.0) returned 17 features, 18 polygons
and 257,563 coordinate pairs in EPSG:4326. Two downloads had the same 9,478,397 bytes and SHA-256
`533edfc3…69e82ffe`. This pins the 2025 release. Newer vintages were **not checked** for equivalence.
The boundaries extend into coastal waters, so a connected polygon may contain several islands.

Take the extrema of every vertex, in **west, south, east, north** order. Subtract 0.15° from the
minima and add 0.15° to the maxima, the margin in `map_sets.state` and `packaging/build_packs.py`.
Then round the minima down and maxima up to 0.01° for this proposal. The table shows raw coordinates
to five decimal places. The JSON retains the source precision and the padding used it directly.

| Code | Stats NZ | Name | Māori | Polygons | Raw box | With 0.15° margin |
|---|---|---|---|---:|---|---|
| `NZ-NTL` | 01 | Northland | Te Tai tokerau | 1 | 172.39239, -36.55851, 174.99354, -34.19351 | 172.24, -36.71, 175.15, -34.04 |
| `NZ-AUK` | 02 | Auckland | Tāmaki-Makaurau | 1 | 173.89663, -37.36345, 175.90330, -35.69848 | 173.74, -37.52, 176.06, -35.54 |
| `NZ-WKO` | 03 | Waikato | Waikato | 1 | 174.31378, -39.30033, 176.50532, -36.25828 | 174.16, -39.46, 176.66, -36.10 |
| `NZ-BOP` | 04 | Bay of Plenty | Toi Moana | 1 | 175.80592, -39.00509, 178.10755, -36.89363 | 175.65, -39.16, 178.26, -36.74 |
| `NZ-GIS` | 05 | Gisborne | Te Tairāwhiti | 1 | 177.12217, -39.00163, 178.83621, -37.33137 | 176.97, -39.16, 178.99, -37.18 |
| `NZ-HKB` | 06 | Hawke's Bay | Te Matau-a-Māui | 1 | 176.04294, -40.49314, 178.26307, -38.58392 | 175.89, -40.65, 178.42, -38.43 |
| `NZ-TKI` | 07 | Taranaki | Taranaki | 1 | 173.49257, -40.06896, 174.99176, -38.70175 | 173.34, -40.22, 175.15, -38.55 |
| `NZ-MWT` | 08 | Manawatū-Whanganui | Manawatū Whanganui | 1 | 174.67516, -40.81111, 176.89208, -38.47033 | 174.52, -40.97, 177.05, -38.32 |
| `NZ-WGN` | 09 | Greater Wellington | Te Pane Matua Taiao | 1 | 174.38804, -41.81511, 176.56406, -40.62859 | 174.23, -41.97, 176.72, -40.47 |
| `NZ-WTC` | 12 | West Coast | Te Tai o Poutini | 1 | 167.83812, -44.49907, 172.69210, -40.62835 | 167.68, -44.65, 172.85, -40.47 |
| `NZ-CAN` | 13 | Canterbury | Waitaha | 1 | 169.54250, -45.08093, 174.26410, -41.90737 | 169.39, -45.24, 174.42, -41.75 |
| `NZ-OTA` | 14 | Otago | Ō Tākou | 1 | 168.11639, -46.83938, 171.40680, -43.95541 | 167.96, -46.99, 171.56, -43.80 |
| `NZ-STL` | 15 | Southland | Te Taiao Tonga | 1 | 166.13865, -47.72405, 169.34206, -44.12706 | 165.98, -47.88, 169.50, -43.97 |
| `NZ-TAS` | 16 | Tasman | Te tai o Aorere | 1 | 172.03070, -42.30557, 173.36103, -40.29821 | 171.88, -42.46, 173.52, -40.14 |
| `NZ-NSN` | 17 | Nelson | Whakatū | 1 | 173.17642, -41.39343, 173.59876, -40.80538 | 173.02, -41.55, 173.75, -40.65 |
| `NZ-MBH` | 18 | Marlborough | — | 1 | 172.71853, -42.48813, 174.60348, -40.46076 | 172.56, -42.64, 174.76, -40.31 |
| `NZ-CIT` | 99 | Chatham Islands Territory | Wharekauri | 1 | -177.35790, -44.60849, -175.50002, -43.34653 | -177.51, -44.76, -175.35, -43.19 |

| Window | Polygons | Raw box | With 0.15° margin |
|---|---:|---|---|
| North Island / Te Ika-a-Māui group | 9 | 172.39239, -41.81511, 178.83621, -34.19351 | 172.24, -41.97, 178.99, -34.04 |
| South Island / Te Waipounamu group | 7 | 166.13865, -47.72405, 174.60348, -40.29821 | 165.98, -47.88, 174.76, -40.14 |
| Manawatāwhi / Three Kings Islands (remainder of 99) | 1 | 171.78950, -34.39054, 172.40810, -33.95850 | 171.63, -34.55, 172.56, -33.80 |
| `NZ` positive longitudes, including Manawatāwhi | 17 | 166.13865, -47.72405, 178.83621, -33.95850 | 165.98, -47.88, 178.99, -33.80 |
| `NZ` negative longitudes, Chathams | 1 | -177.35790, -44.60849, -175.50002, -43.34653 | -177.51, -44.76, -175.35, -43.19 |

### What happens at 180°

- **Chathams.** The negative-longitude ring of `99 Area Outside Region` matches every coordinate
  of [Chatham Islands Territory, TA 067](https://services2.arcgis.com/vKb0s8tBIA3bdocZ/ArcGIS/rest/services/Territorial_Authority_2025/FeatureServer/0/query?where=TA2025_V1_00_NAME%20LIKE%20%27Chatham%25%27&outFields=*&outSR=4326&f=geojson) (**opened**, SHA-256 `5920f282…6c6efbc0`).
  Only that ring belongs in `NZ-CIT`. [Te Papa](https://www.tepapa.govt.nz/digital-museum/explore-digital-museum/rekohu-chatham-islands) (**opened**) calls Chatham Island
  Rēkohu in Moriori and Wharekauri in Māori, and Pitt Island Rangihaute and Rangiāuria respectively.
  The second ring contains the [NZGB point for Manawatāwhi / Three Kings Islands](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=1%3D1&geometry=171.63%2C-34.55%2C172.56%2C-33.8&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&outFields=name,status,feat_type&outSR=4326&f=geojson)
  (**opened**). Keep it outside the 17 subdivisions.
- **East Cape and the Kermadecs.** [NZGB points](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=name%20IN%20(%27Kermadec%20Islands%27%2C%27East%20Cape%27%2C%27North%20Island%27%2C%27South%20Island%27%2C%27Raoul%20Island%27%2C%27Aotearoa%27%2C%27Te%20Waipounamu%27%2C%27Te%20Ika-a-M%C4%81ui%27%2C%27Stewart%20Island%20%2F%20Rakiura%27)&outFields=name,status,feat_type&outSR=4326&f=geojson) (**opened**) put East Cape at
  178.54989° E inside Gisborne. Its padded eastern edge is 178.99° E. Raoul Island at 177.92201° W,
  29.27170° S is outside every Stats NZ ring. No individual ring crosses the seam. The Kermadecs and
  distant subantarctic islands need separate coverage decisions. Do not silently include them, the Cook
  Islands, Niue, Tokelau or the Ross Dependency via a gazetteer or extract envelope.
- **Builder rule.** Union the two `NZ` windows in `country.parts`. A single min/max box would span
  356.19° of longitude. The JSON leaves the single country box null. Normalise source longitudes first
  (the [LDS address metadata](https://data.linz.govt.nz/services/api/v1.x/layers/123113/) extends to 183.8000001°). If a future padded window crosses 180°,
  split it there, wrap the excess to the other side and cap tile indices at `2^z − 1`. Cut features at
  the seam and deduplicate by source ID. `build_places_region.py` accepts one ordered box within
  ±180° per run. Use separate staging directories and merge once, rebuilding the search index.
  The one-box example in MAPS.md misses the Chathams.
- **Cross-check.** [Natural Earth 1:10m countries](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson) (**opened**) gives
  `−177.95800, −52.60031, 178.84392, −8.54323` over all 26 polygons of `ADMIN=New Zealand`.
  That feature reaches well outside the Stats NZ layer. Comparing just polygons whose envelopes meet
  each raw national window gives 16 at `166.46648, −47.27760, 178.56617, −34.14425` and two at
  `−176.85497, −44.34124, −176.11388, −43.70338`. Both coastal outlines fit inside the corresponding
  marine boxes. This checks longitude signs and broad coverage. It cannot validate legal boundaries.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). Links lead to the checked records. The JSON gives exact page
titles, machine endpoints, licence URLs and sample limits. OSM means OpenStreetMap, served by Geofabrik.

| Layer | US source today | Proposed source and publisher | Licence | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [New Zealand LiDAR 1m DEM](https://nz-elevation.s3.ap-southeast-2.amazonaws.com/new-zealand/new-zealand/dem_1m/2193/collection.json) from LINZ on AWS | CC BY 4.0 | **opened** public catalogue, tile list and GeoTIFF header, no key |
| Water (`water.sqlite`) | USGS NHD | [OSM](https://download.geofabrik.de/australia-oceania/new-zealand.html) rivers and lakes, or LINZ Topo50 [river lines](https://data.linz.govt.nz/layer/50327-nz-river-centrelines-topo-150k/) and [lake polygons](https://data.linz.govt.nz/layer/50293-nz-lake-polygons-topo-150k/) | ODbL 1.0 / CC BY 4.0 | **opened** public PBF and both catalogues, one public ArcGIS lake polygon. LDS bulk needs registration |
| Dams and flood defences (`water.sqlite`) | USACE NID | LINZ Topo50 [dam lines](https://data.linz.govt.nz/layer/50260-nz-dam-centrelines-topo-150k/) and [embankments](https://data.linz.govt.nz/layer/50266-nz-embankment-centrelines-topo-150k/), OSM for gaps | CC BY 4.0 / ODbL 1.0 | **opened** public metadata and sample attributes, no-key LDS dam query 403. No safety inventory verified |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [LCDB v6.0, Mainland](https://lris.scinfo.org.nz/layer/123148-lcdb-v60-land-cover-database-version-60-mainland-new-zealand/), Landcare Research / Manaaki Whenua via LRIS | Conflicting CC BY versions | **opened** catalogue, sample and class guide, anonymous spatial query 403. **Not usable as found** |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | LINZ [NZ Building Outlines](https://data.linz.govt.nz/layer/101290-nz-building-outlines/), OSM where needed | CC BY 4.0 / ODbL 1.0 | **opened** public ArcGIS polygon and count. Full export **not checked** |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM names, LINZ [NZ Place Names (NZGB)](https://data.linz.govt.nz/layer/51681-nz-place-names-nzgb/), [Stats NZ boundaries](https://www.arcgis.com/sharing/rest/content/items/e83157765acf4fca90a255888a368182?f=json) | ODbL 1.0 / CC BY 4.0 | **opened** PBF, anonymous NZGB queries and complete Stats NZ regional file |
| Roads and base map | OSM | OSM roads, tracks and ferries. Check against LINZ [Topo50 road centrelines](https://data.linz.govt.nz/layer/50329-nz-road-centrelines-topo-150k/) | ODbL 1.0 / CC BY 4.0 | **opened** PBF and LDS metadata. Topo50 bulk export **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps, US filter | LINZ [NZ Addresses](https://data.linz.govt.nz/layer/123113-nz-addresses/), weekly address points | CC BY 4.0 | **opened** public ArcGIS counts, offset sample and Chatham points. LDS WFS needs key |
| Help points (`national.sqlite`, `poi`) | OSM | OSM amenities, huts and emergency tags. [AED Locations](https://aedlocations.co.nz/about/) as a reference only | ODbL 1.0 for OSM. No open licence verified for AED Locations | **opened** PBF and About page. AED Locations **not usable as found** |

### Which files can a builder fetch?

- **OSM.** [Geofabrik's country listing](https://download.geofabrik.de/australia-oceania/new-zealand.html) (**opened**) led to the public
  [27 December file](https://download.geofabrik.de/australia-oceania/new-zealand/new-zealand-261227.osm.pbf) and [checksum](https://download.geofabrik.de/australia-oceania/new-zealand/new-zealand-261227.osm.pbf.md5). Its 408,859,731 bytes matched the published MD5.
  The PBF timestamp is `2026-12-27T21:21:36Z`. Its [two extract rings](https://download.geofabrik.de/australia-oceania/new-zealand/new-zealand.poly) extend beyond the
  proposed windows. Filter the rows, even with a country extract.
- **LINZ.** The [LDS terms](https://data.linz.govt.nz/terms-of-use/) and [LRIS terms](https://lris.scinfo.org.nz/terms-of-use/) (section 1, **opened**) reserve portal
  downloads for registered users. [LDS service metadata](https://data.linz.govt.nz/services/api/v1.x/layers/123113/services/) lists API-key authentication for WFS
  and vector queries. [Free registration](https://www.linz.govt.nz/products-services/geodetic/geodetic-marks/geodetic-mark-data-lds) and [key creation](https://www.linz.govt.nz/guidance/data-service/linz-data-service-guide/web-services/creating-api-key) are **search only**.
  Anonymous catalogue JSON, ISO XML and attribute samples worked. A metadata response alone does
  not demonstrate access to the national file.
- **Public ArcGIS services.** These [LINZ services](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/) (**opened**) returned counts and
  individual GeoJSON features without a key. An address page at offset 2,000 also worked. The
  services advertise 2,000 records per page. Compare the counts below before choosing a snapshot.
  Save the item metadata, fetch stable ID batches, verify uniqueness and reconcile totals before
  using national data. Complete national LINZ vector exports are **not checked**.

| Layer | LDS catalogue features | ArcGIS count | Anonymous geometry check |
|---|---:|---:|---|
| NZ Addresses | 2,443,353 | [2,440,245](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Addresses/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) | [468 distinct IDs and points](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Addresses/FeatureServer/0/query?where=1%3D1&geometry=-177.51%2C-44.76%2C-175.35%2C-43.19&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&outFields=address_id%2Cterritorial_authority&outSR=4326&f=geojson) for `NZ-CIT` |
| NZ Building Outlines | 3,236,138 | [3,236,141](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Building_Outlines/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) | [One roof](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Building_Outlines/FeatureServer/0/query?where=1%3D1&outFields=*&resultRecordCount=1&outSR=4326&f=geojson) |
| NZ Place Names (NZGB) | 54,796 | [54,747](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) | [One point](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=1%3D1&outFields=*&resultRecordCount=1&outSR=4326&f=geojson) |
| NZ Lake Polygons (Topo, 1:50k) | 61,440 | [61,440](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/NZ_Lake_Polygons_Topo_1_50k/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) | [One polygon](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/NZ_Lake_Polygons_Topo_1_50k/FeatureServer/0/query?where=1%3D1&outFields=t50_fid%2Cname&outSR=4326&resultRecordCount=1&f=geojson) |

The catalogue and ArcGIS totals are separate observations. [Grouping the 41,804
Nelson-box points](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Addresses/FeatureServer/0/query?where=1%3D1&geometry=173.02%2C-41.55%2C173.75%2C-40.65&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&groupByFieldsForStatistics=territorial_authority&outStatistics=%5B%7B%22statisticType%22%3A%22count%22%2C%22onStatisticField%22%3A%22address_id%22%2C%22outStatisticFieldName%22%3A%22n%22%7D%5D&returnGeometry=false&f=json) gives 24,678 in Nelson City, 16,143 in Tasman District and 983 in
Marlborough District. In contrast all [468 Chatham points](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Addresses/FeatureServer/0/query?where=1%3D1&geometry=-177.51%2C-44.76%2C-175.35%2C-43.19&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&groupByFieldsForStatistics=territorial_authority&outStatistics=%5B%7B%22statisticType%22%3A%22count%22%2C%22onStatisticField%22%3A%22address_id%22%2C%22outStatisticFieldName%22%3A%22n%22%7D%5D&returnGeometry=false&f=json) have the same authority.
The unit counted here is an address record. [Nelson's building query](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Building_Outlines/FeatureServer/0/query?where=1%3D1&geometry=173.02%2C-41.55%2C173.75%2C-40.65&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&returnCountOnly=true&f=json) returned
56,086 intersecting features. The outlines include sheds and garages of at least 10 m², describe
roofs at the imagery date and omit areas including Stewart Island and the Chathams.

### Terrain, water and crops

- **Elevation.** [New Zealand Elevation](https://registry.opendata.aws/nz-elevation/) and [New Zealand Imagery](https://registry.opendata.aws/nz-imagery/) (**opened**) allow
  unsigned S3 reads. The [national 1 m DEM listing](https://nz-elevation.s3.ap-southeast-2.amazonaws.com/?list-type=2&prefix=new-zealand/new-zealand/dem_1m/2193/) has 424 TIFFs totalling 376,633,292,895
  bytes. Request only intersecting tiles or ranges. For scale, [Nelson's 2025 DEM](https://nz-elevation.s3.ap-southeast-2.amazonaws.com/nelson/nelson_2025/dem_1m/2193/collection.json) alone
  has 26 TIFFs totalling 793,198,337 bytes and covers only part of its padded box. The
  [8 m contour interpolation](https://nz-elevation.s3.ap-southeast-2.amazonaws.com/new-zealand/new-zealand-contour/dem_8m/2193/collection.json) is for cartography only. None of these three collection extents
  includes the Chathams. Reproject from NZTM2000 (EPSG:2193), downsample and preserve missing cells
  (`−9999`). The [Nelson aerial sample](https://nz-imagery.s3.ap-southeast-2.amazonaws.com/nelson/nelson_2026_0.2m/rgb/2193/collection.json) is imagery. All four TIFF header requests returned
  206. Pixel coverage and whole rasters are **not checked**.
- **Basemaps.** [Technical documentation and specifications](https://basemaps.linz.govt.nz/docs/user-guide/technical-documentation/) (**opened**) describes
  a free 90-day key, limits and map credits. A tile request without a key returned 400. Leave web
  tiles out of the offline build.
- **Water.** The five checked Topo50 layer extents do not establish coverage for the Chathams.
  The catalogue lists 311 dam lines and 2,952 embankment lines. Filter `embkmt_use=stopbank` using
  the [Topo data dictionary](https://docs.topo.linz.govt.nz/data-dictionary/tdd-class-embankment_cl.html) (**opened**). A road embankment is a different feature.
  The lines give no risk rating, guarantee of flood protection or right of way. A lake or a stream
  does not establish a drinking-water source.
- **Crops.** The [class guide](https://lris.scinfo.org.nz/services/api/v1.x/layers/123148/versions/431930/attachments/25903/download/) (**opened**) describes 33 mainland classes. Summer
  2023/24 class 30 includes short-rotation crops and class 33 groups orchards, vineyards and
  other perennial crops. Berries cannot be separated reliably. Even if the licence is resolved,
  retain land-cover labels or leave the US crop kinds empty.

### Help points

[New Zealand Police](https://www.police.govt.nz/call-111) (**opened**) gives **111** for Police, Fire or Ambulance.
The [place builder](../tools/build_places_region.py) keeps hospitals, clinics, police, fire, pharmacies,
fuel and drinking water, filters bus shelters, and treats alpine and wilderness huts as shelters.
A hospital pin does not establish an emergency department. Keep access restrictions and survey dates
where available.

Geofabrik Taginfo returned 429 (**not checked**). A separate scan of the pinned PBF found **421 nodes** tagged
`emergency=defibrillator`, six in the Nelson box and none in the Chatham box. The builder does
not import that tag. These are mapped objects, with availability and completeness **not checked**.
[AED Locations](https://aedlocations.co.nz/about/) warns that locations and access can change. No open permission to redistribute
that database was verified.

## How addresses are written

[NZ Post's addressing standards](https://www.nzpost.co.nz/business/shipping-in-nz/addressing-standards) and [Postcodes](https://www.nzpost.co.nz/personal/sending-in-nz/postcodes) (**opened**) put the
street line first, then the suburb, then the town or city and a **four-digit** postcode. Keep the
postcode as text, including an initial zero. A letter attaches to the number, as in `21A`.
Treat `2/45 Queen Street` as unit 2 at house 45. Accept `Flat 2, 45 Queen Street` as an input variant.

For rural delivery, `RD 1` replaces the suburb. The mailtown can differ from the physical locality.
A [RAPID number](https://www.selwyn.govt.nz/property-And-building/property-numbering/rural-rapid-numbering) (**opened**) reflects distance to the entrance in ten-metre units,
odd on the left and even on the right. In `1234 State Highway 1`, keep 1234 as the house number
and 1 in the road name. A delivery round, a highway number and a street abbreviation for Road
can coexist. The [LINZ fields](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Addresses/FeatureServer/0/query?where=1%3D1&geometry=173.02%2C-41.55%2C173.75%2C-40.65&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&outFields=*&returnGeometry=false&resultRecordCount=1&resultOffset=2000&f=json) include `unit`, `address_number`, suffix and high number,
road, suburb, town and ASCII variants. No postcode or RD field appeared. Never manufacture them.

[Ministry of Justice registry names](https://www.justice.govt.nz/courts/going-to-court/te-reo-court-names/) and [Auckland Transport's bilingual guide](https://at.govt.nz/about-us/web-style-guide/te-reo-maori-and-bilingual-content)
(**opened**) illustrate Tāmaki Makaurau / Auckland and Ōtautahi / Christchurch. Preserve original
Unicode names and their status. The [NZGB sample](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=name%20IN%20(%27T%C4%81maki%20Makaurau%27%2C%27%C5%8Ctautahi%27%2C%27Taup%C5%8D%27%2C%27Wh%C4%81ng%C4%81rei%27)&outFields=name_id,name,status,feat_type&returnGeometry=false&f=json) also has Ōtautahi as a historic site
and Taupō for more than one feature. Group variants using `feat_id` and keep `name_id` and feature
type. The [approved city](https://services.arcgis.com/xdsHIIxuCWByZiCB/arcgis/rest/services/LINZ_NZ_Place_Names/FeatureServer/0/query?where=name%3D%27Whang%C4%81rei%27&outFields=name_id,name,status,feat_type&returnGeometry=false&f=json) is **Whangārei**. Treat `Whāngārei` as a spelling to search.
For search keys only, case-fold and remove the macron from ā, ē, ī, ō and ū, including decomposed
input. Both forms then find `whangarei`. Neither folding nor `name:en` alone connects two different
names. The place builder's `local_name` list omits `name:mi`.

These synthetic queries were run against `engine/address_search.py`. They illustrate parser behaviour,
with no assumption that the example properties exist.

| Input | Result today |
|---|---|
| `21A Main Street` | `is_address_query` accepts it and `_parts` preserves `21A`. |
| `2/45 Queen Street` | The slash fails the number-first test. `_parts_de` also fails. |
| `Flat 2, 45 Queen Street` | Fails the number-first test. The German parser reads house 45 on `flat 2` with `queen street` as qualifier. |
| `1234 State Highway 1, RD 1, New Lynn 0772` | `_parts` leaves `state hwy 1 rd 1 new lynn 0772` as words. The five-digit ZIP field stays empty. |
| `Tāmaki Makaurau`, `Ōtautahi`, `Taupō`, `Whangārei` | `normalize` gives `t maki makaurau`, `tautahi`, `taup` and `whang rei`. |

`find_addresses` dispatches only to `us` and `de-1`. `tools/build_addresses.py` filters to US
records and cuts the region to two letters. A later NZ index needs a shared builder and reader rule
for units, road numbers, optional four-digit postcodes and macron folding, without US state guessing.

## Licences and attribution

This work is based on/includes Stats NZ’s data which are licensed by Stats NZ for reuse under the
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) licence.

That is [Stats NZ's collection statement](https://www.stats.govt.nz/about-us/copyright/) (**opened**). The boxes here combine polygons,
transform coordinates through the service and add a margin. Retain the Crown copyright notice.
For all CC BY 4.0 layers, carry the source and licence links, supplied notices, disclaimers and a record
of changes. There is no share-alike condition ([legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en), **opened**).

- **LINZ vectors.** The [address](https://data.linz.govt.nz/services/api/v1.x/layers/123113/versions/454817/metadata/iso/), [building](https://data.linz.govt.nz/services/api/v1.x/layers/101290/versions/451535/metadata/iso/) and five Topo50 ISO records
  (for example [dams](https://data.linz.govt.nz/services/api/v1.x/layers/50260/versions/448161/metadata/iso/), **opened**) specify
  “Sourced from the LINZ Data Service and licensed for reuse under CC BY 4.0”.
  [General guidance for adaptations and collections](https://www.linz.govt.nz/products-services/data/licensing-and-using-data/attributing-linz-data) (**search only**) gives
  “Contains data sourced from the LINZ Data Service licensed for reuse under CC BY 4.0”.
  Recheck that page before a release. Retain the applicable copyright and Topo50 disclaimers,
  including the warning about public access.
- **NZGB.** The [specific collection credit](https://data.linz.govt.nz/services/api/v1.x/layers/51681/versions/452822/metadata/iso/) (**opened**) includes one extra word,
  “Contains data sourced from the LINZ Data Service and licensed for reuse under CC BY 4.0.”
  Preserve the name status and accuracy notices. The text of the four checked ArcGIS items links
  or names CC BY 4.0 despite an older icon.
- **Elevation and imagery.** The two AWS registry pages (**opened**) require the actual access date
  and licensor from the collection. For the [Nelson DEM](https://nz-elevation.s3.ap-southeast-2.amazonaws.com/nelson/nelson_2025/dem_1m/2193/collection.json), the completed citation reads
  “New Zealand Elevation was accessed on 2026-12-28 from https://registry.opendata.aws/nz-elevation.
  Licensed by Nelson City Council for re-use under CC-BY-4.0.” The national DEM names Toitū Te Whenua
  Land Information New Zealand. Both registry templates are in the JSON.
- **OSM.** Display [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and identify the
  [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (**opened**, [credit guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)).
  **Share-alike applies to derivative databases.** Keep notices, provide the licence or its URI
  and offer the machine-readable derivative or the changes under section 4.6. Keep independently
  licensed layers separate so their provenance and terms survive redistribution.
- **Cross-check only.** [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) (**opened** via web) is public domain.
  Credit is optional. No share-alike.

**Not usable as found.** The [LRIS record](https://lris.scinfo.org.nz/services/api/v1.x/layers/123148/) says CC BY 4.0. Its [ISO resource
constraints](https://lris.scinfo.org.nz/services/api/v1.x/layers/123148/versions/431930/metadata/iso/) say [CC BY 3.0 New Zealand](https://creativecommons.org/licenses/by/3.0/nz/) and point to a mismatched
`/licenses/by/4.0/nz/` URL. The XML also credits older LINZ coastline data under 3.0 NZ
(**opened**). Confirm the applicable terms and credit before using LCDB. Exclude the AED
Locations database without redistribution rights. NZ Post limits the postcode directories
to personal use without written permission. Writing guidance is a reference only.

## Suggested first pilot build

Start with **`NZ-CIT`, Chatham Islands Territory**. It has the fewest stored places and help points
of the 17 padded choices, tests west longitudes and has a separate official boundary check. A first
builder PR could turn the following run into a repeatable fixture with input checksums and credits.
Pin the Stats NZ regional and territorial responses and the [dated Geofabrik PBF](https://download.geofabrik.de/australia-oceania/new-zealand/new-zealand-261227.osm.pbf) by the full
SHA-256 values in the JSON. With osmium installed, run from the repository root and point
`$build` at a separate directory containing the PBF.

```powershell
$build = 'D:\lastbook-builds\regions\nz'
python -B tools/build_places_region.py "$build\new-zealand-261227.osm.pbf" `
    --region "Chatham Islands Territory" --bbox=-177.51,-44.76,-175.35,-43.19 --out "$build\nz-cit"
```

Measured with osmium 4.4.0, using three fresh output directories. Counts are SQLite rows after
duplicate suppression. The unfiltered run reported 21,151 help-point candidates and stored 21,146.
`national.sqlite` here holds the help points and builder metadata only.

| Run | Places | Help points | `places.sqlite` bytes | `national.sqlite` bytes |
|---|---:|---:|---:|---:|
| Chatham box | 66 | 26 | 45,056 | 20,480 |
| Nelson box | 97 | 450 | 53,248 | 69,632 |
| Entire extract, no box | 8,438 | 21,146 | 1,552,384 | 2,162,688 |

Expect roughly **64 KiB** for the two Chatham files with these inputs. All six databases passed
`PRAGMA quick_check`. Full-text queries for `Waitangi`, `Pitt` and `Rēkohu` found a village, the
second inhabited island and the archipelago respectively. Check the village separately from
Waitangi West, ensure longitudes stay negative and exclude Manawatāwhi. Repeat the run to test
idempotence. The trial did not measure a complete map download.

Leave roads, building outlines, addresses, additional POI classes, terrain, water resources,
crops, search changes, Setup and publication for later work. Nelson makes a useful second test
for neighbour duplication and for a positive-longitude window.
