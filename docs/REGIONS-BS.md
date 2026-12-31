# Detailed maps for The Bahamas: a proposal

This proposal is for discussion. The recommendation is **one map, `BS`, starting with the place finder and help
points**. It follows [REGIONS.md](REGIONS.md), [REGIONS-AE.md](REGIONS-AE.md) and [REGIONS-NL.md](REGIONS-NL.md)
in answering the questions in [MAPS.md](MAPS.md). No decision has been made. No code reads
[regions-bs-proposed.json](regions-bs-proposed.json). Nothing here changes the app or a build, and nothing ships.

## How things were checked

An AI assistant checked the sources on **29 December 2026 UTC**, without accounts or API keys, and ran the existing
builder and address search at `2ec41fb`. **Opened** means the named page, API result, file or licence was fetched
and read. **Search only** means a result was visible but the source could not be read. **Not checked** identifies
a gap. **Measured** means a count, size or behaviour came from the downloaded data or from running the code.
The JSON records the download URLs, hashes and limits of each check. Human review and field checks are pending.

- **The two national databases together take 264 KiB.** The place finder reaches Cay Sal and Cay Lobos.
  Even all 32 padded subdivision boxes together miss Cay Lobos.
- **The choice of boundary matters.** The coarser country outline would lose 21 place rows even with a margin.
  The combined first-level extent keeps every place and help point in the dedicated Bahamas extract.
- **A real address file exists for part of one island.** The 61,722 rows all say Freeport or Lucaya.
  The file dates from 2017. Current search can find some of them but credits the wrong publisher.
- **A shelter pin cannot tell someone where to evacuate.** The two official lists linked by the government
  have different counts and no verified open redistribution grant. Neither tells which sites are open now.

## What a region is

The Bahamas has more than 700 islands and a further 2,000-plus cays, islets and rocks across about
100,000 square miles of ocean ([The Bahamas National Energy Policy 2025 – 2030, §4.7](https://laws.bahamas.gov.bs/cms/images/LEGISLATION/GAZETTES/2025/2025-0027/2025-0027.pdf#page=23),
opened). The [2022 census, table 1.6](https://cdn.bahamas.gov.bs/tenant/tenantbnsi/documents/2022-Census-Report-1st-Release-12-February-2025-FINAL-20250526040559.pdf#page=38) gives 5,382 square miles of land and 398,165 residents,
296,732 on New Providence, where Nassau lies, and 46,740 on Grand Bahama, home to Freeport (opened).

There are two different lists to keep apart. ISO 3166-2:BS has **31 districts and one island**, New Providence,
which the national government administers directly. The Second and Third Schedules of the
[Local Government Act, 2024](https://laws.bahamas.gov.bs/cms/images/LEGISLATION/PRINCIPAL/2024/2024-0059/2024-0059_1.pdf#page=51) list **13 and 20 districts** outside New Providence. The Act
[took effect on 18 December 2024](https://laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2024/2024-0100/2024-0100_1.pdf)
(opened). Its names include Exuma Cays and Great Abaco Cays where the ISO list has Black Point and Hope Town.
It lists Green Turtle Cay and Sweeting’s Cay separately. Section 7 allows changes. Later orders were **not checked**.
The boundaries used below predate the Act. Matching a name does not establish a current legal boundary.

### Codes

The Slovak geodesy authority’s [Bahamy](https://www.skgeodesy.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/bahamy.pdf) and [Wikipedia’s ISO table](https://en.wikipedia.org/wiki/ISO_3166-2:BS)
(opened) agree on the 32 code and name pairs. All codes occur in the downloaded `shapeISO` field.
The [ISO browser](https://www.iso.org/obp/ui/#iso:code:3166:BS) itself was **not checked** beyond a 403 and a
JavaScript shell. ISO’s [2011 newsletter](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf#page=17)
(opened via web reader) is historical. Keep `BS-NP` for New Providence. Do not assign new codes to the Act’s districts.

[STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py) have the same 52 US keys
(measured). **`BS` and all 32 full codes are clear.** Seven bare suffixes collide in both tables.

| Bahamas | Existing US key |
|---|---|
| `BS-AK` Acklins | `AK` Alaska |
| `BS-CO` Central Abaco | `CO` Colorado |
| `BS-HI` Harbour Island | `HI` Hawaii |
| `BS-IN` Inagua | `IN` Indiana |
| `BS-MI` Moore's Island | `MI` Michigan |
| `BS-NE` North Eleuthera | `NE` Nebraska |
| `BS-RI` Ragged Island | `RI` Rhode Island |

`EX` and `NO` are clear too. Keep the prefix consistently. `Lastbook-Map-BS.zip` and `addresses/BS.sqlite` would
avoid US collisions. [Manifest validation](../engine/setup/manifest.py) allows hyphens in map ids, while address
index ids and [installer carry-over](../engine/setup/install.py) still require two capitals. `BS` fits that shape.
The US and opt-in European publishing lists do not offer it.

### Boxes

Use [geoBoundaries gbOpen BHS ADM1](https://www.geoboundaries.org/api/current/gbOpen/BHS/ADM1/), boundary `BHS-ADM1-57655419`, from Haiti GeoPortal.
The metadata gives 9 September 2017 to 24 August 2020, source update 19 January 2023 and build 2 November 2026.
The [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/BHS/ADM1/geoBoundaries-BHS-ADM1.geojson) was 12,184,667 bytes, SHA-256 `e569e9d3…1eb1518e`.
The same file in the release ZIP matched byte for byte (opened). The 32 features contain 1,273 polygons.
Each part counts once, including separate pieces of the same island. Holes do not count as parts.

Take the minimum and maximum of every CRS84 vertex in **west, south, east, north** order. Longitudes are negative.
Apply the 0.15° margin of [`map_sets.state`](../packaging/build_packs.py), then round the west and south
down and east and north up to 0.01°. Raw values below display five decimals. The JSON retains source precision.
The polygons sum to about 13,388 km² by WGS 84 geodesic area, about 2.2% of the padded four-corner box
(606,347 km² by the same calculation). The empty sea costs little in a point index. A blanket raster build would
have a different cost.

These are possible island groupings for comparison. Multi-district groups have no proposed code. The membership
column uses the suffixes of the full codes below. Counts are rows inside rectangles, including neighbours.

| Area | Members | Parts | Raw box | With margin | Places | Help points |
|---|---|---:|---|---|---:|---:|
| The Bahamas | all 32 | 1,273 | -80.47598, 20.91208, -72.71208, 27.27139 | -80.63, 20.76, -72.56, 27.43 | 810 | 672 |
| New Providence | NP | 21 | -77.57320, 24.97403, -76.96709, 25.20569 | -77.73, 24.82, -76.81, 25.36 | 59 | 312 |
| Grand Bahama | EG, FP, WG | 149 | -79.01958, 26.42292, -77.74403, 27.03333 | -79.17, 26.27, -77.59, 27.19 | 131 | 152 |
| Abaco | CO, GC, HT, MI, NO, SO | 334 | -78.41805, 25.84403, -76.95514, 27.27139 | -78.57, 25.69, -76.80, 27.43 | 193 | 61 |
| Andros | CS, MC, NS, SA | 229 | -78.52708, 23.59709, -76.88625, 25.33097 | -78.68, 23.44, -76.73, 25.49 | 166 | 338 |
| Eleuthera | CE, HI, NE, SE, SW | 36 | -76.90430, 24.61264, -76.10902, 25.56292 | -77.06, 24.46, -75.95, 25.72 | 66 | 61 |
| Exuma | BP, EX | 243 | -76.84125, 23.38597, -75.43153, 25.12958 | -77.00, 23.23, -75.28, 25.28 | 183 | 81 |
| Long Island | LI | 35 | -75.34708, 22.84958, -74.82653, 23.68653 | -75.50, 22.69, -74.67, 23.84 | 66 | 8 |
| Inagua | IN | 5 | -73.70264, 20.91208, -72.91292, 21.56069 | -73.86, 20.76, -72.76, 21.72 | 8 | 3 |
| Bimini | BI | 47 | -80.47598, 22.74847, -78.11375, 26.03319 | -80.63, 22.59, -77.96, 26.19 | 54 | 34 |

**Overlap measured on the national result.** Of 496 pairs of padded subdivision boxes, 69 overlap in area.
Counting each rectangle separately gives 1,544 place rows and 1,004 help points. Of the 810 places, 520 fall
in multiple boxes and one in none. Of 672 help points, 285 fall in multiple boxes. Even the combined Andros
box takes in Nassau. Splitting by rectangle would duplicate data and still leave a gap.

<details>
<summary>All 32 ISO subdivisions, with source polygon counts and boxes</summary>

| Code | Local English name | Parts | Raw box | With margin |
|---|---|---:|---|---|
| `BS-AK` | Acklins | 23 | -74.53542, 21.69097, -73.46986, 22.73792 | -74.69, 21.54, -73.31, 22.89 |
| `BS-BI` | Bimini | 47 | -80.47598, 22.74847, -78.11375, 26.03319 | -80.63, 22.59, -77.96, 26.19 |
| `BS-BP` | Black Point | 66 | -76.59514, 23.79764, -76.13819, 24.34042 | -76.75, 23.64, -75.98, 24.50 |
| `BS-BY` | Berry Islands | 46 | -78.03375, 25.39014, -77.71069, 25.82820 | -78.19, 25.24, -77.56, 25.98 |
| `BS-CE` | Central Eleuthera | 4 | -76.25236, 24.99298, -76.10902, 25.21514 | -76.41, 24.84, -75.95, 25.37 |
| `BS-CI` | Cat Island | 6 | -75.97320, 24.11403, -75.29320, 24.69653 | -76.13, 23.96, -75.14, 24.85 |
| `BS-CK` | Crooked Island and Long Cay | 18 | -74.38181, 22.40653, -73.60042, 23.10375 | -74.54, 22.25, -73.45, 23.26 |
| `BS-CO` | Central Abaco | 188 | -77.44431, 26.25703, -76.99236, 26.70486 | -77.60, 26.10, -76.84, 26.86 |
| `BS-CS` | Central Andros | 42 | -78.18153, 24.14570, -77.67486, 24.60449 | -78.34, 23.99, -77.52, 24.76 |
| `BS-EG` | East Grand Bahama | 39 | -78.45660, 26.42292, -77.74403, 27.03333 | -78.61, 26.27, -77.59, 27.19 |
| `BS-EX` | Exuma | 177 | -76.84125, 23.38597, -75.43153, 25.12958 | -77.00, 23.23, -75.28, 25.28 |
| `BS-FP` | City of Freeport | 1 | -78.69008, 26.49042, -78.59070, 26.54416 | -78.85, 26.34, -78.44, 26.70 |
| `BS-GC` | Grand Cay | 10 | -78.41805, 27.18667, -78.24445, 27.27139 | -78.57, 27.03, -78.09, 27.43 |
| `BS-HI` | Harbour Island | 2 | -76.81097, 25.53736, -76.74181, 25.55986 | -76.97, 25.38, -76.59, 25.71 |
| `BS-HT` | Hope Town | 67 | -78.21528, 26.34319, -76.95514, 27.17583 | -78.37, 26.19, -76.80, 27.33 |
| `BS-IN` | Inagua | 5 | -73.70264, 20.91208, -72.91292, 21.56069 | -73.86, 20.76, -72.76, 21.72 |
| `BS-LI` | Long Island | 35 | -75.34708, 22.84958, -74.82653, 23.68653 | -75.50, 22.69, -74.67, 23.84 |
| `BS-MC` | Mangrove Cay | 15 | -77.93069, 23.99931, -77.62097, 24.31236 | -78.09, 23.84, -77.47, 24.47 |
| `BS-MG` | Mayaguana | 8 | -73.17125, 21.99986, -72.71208, 22.46875 | -73.33, 21.84, -72.56, 22.62 |
| `BS-MI` | Moore's Island | 7 | -77.58292, 26.22264, -77.53403, 26.33319 | -77.74, 26.07, -77.38, 26.49 |
| `BS-NE` | North Eleuthera | 21 | -76.90430, 25.20181, -76.24495, 25.56292 | -77.06, 25.05, -76.09, 25.72 |
| `BS-NO` | North Abaco | 47 | -77.95736, 26.64764, -77.31064, 26.93903 | -78.11, 26.49, -77.16, 27.09 |
| `BS-NP` | New Providence | 21 | -77.57320, 24.97403, -76.96709, 25.20569 | -77.73, 24.82, -76.81, 25.36 |
| `BS-NS` | North Andros | 56 | -78.52708, 24.43375, -77.69236, 25.33097 | -78.68, 24.28, -77.54, 25.49 |
| `BS-RC` | Rum Cay | 5 | -75.12986, 23.63486, -74.79120, 23.85687 | -75.28, 23.48, -74.64, 24.01 |
| `BS-RI` | Ragged Island | 62 | -75.91153, 21.71764, -75.18236, 23.14319 | -76.07, 21.56, -75.03, 23.30 |
| `BS-SA` | South Andros | 116 | -77.88764, 23.59709, -76.88625, 24.22347 | -78.04, 23.44, -76.73, 24.38 |
| `BS-SE` | South Eleuthera | 5 | -76.39514, 24.61264, -76.13347, 24.99632 | -76.55, 24.46, -75.98, 25.15 |
| `BS-SO` | South Abaco | 15 | -77.55625, 25.84403, -77.11574, 26.28271 | -77.71, 25.69, -76.96, 26.44 |
| `BS-SS` | San Salvador | 6 | -74.56986, 23.93486, -74.42792, 24.16181 | -74.72, 23.78, -74.27, 24.32 |
| `BS-SW` | Spanish Wells | 4 | -76.88986, 25.48319, -76.80681, 25.53125 | -77.04, 25.33, -76.65, 25.69 |
| `BS-WG` | West Grand Bahama | 109 | -79.01958, 26.48792, -78.40125, 26.92125 | -79.17, 26.33, -78.25, 27.08 |

The source calls Bimini “Biminis” and Crooked Island and Long Cay “Crooked Island”. The JSON keeps both spellings.

</details>

### Cross-checks and outlying cays

- [gbOpen ADM0](https://www.geoboundaries.org/api/current/gbOpen/BHS/ADM0/) (`BHS-ADM0-55510642`, Natural Earth 2021, opened) has only 42 parts,
  SHA-256 `afae03e3…2ee541a7`. Its extent is −79.59435, 20.91240, −72.74616, 26.92841.
  [Natural Earth 1:10m Admin 0 – Countries](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip) (opened, 44 parts for BHS) gives the same extremes.
  These share a source. The padded ADM0 box misses Cay Sal to the west and Grand Cay to the north.
  The census groups Cay Sal and Cay Lobos with Bimini. In the trial, Cay Lobos (−77.58671, 22.37985)
  is south of the padded Bimini box and outside every other subdivision box too.
- [Bahamas - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-bhs) (OCHA FISS, COD-AB v01, opened) gives
  −80.475974, 20.912083, −72.712083, 27.271389 for both levels. Each edge is within 0.000002° of the
  ADM1 aggregate. The GeoJSON holds 1,264 parts at level 0 and 1,272 across 32 features at level 1.
  The two sources may share ancestry. Their subdivisions differ. Mayaguana’s south edge is 22.282639° in HDX
  against 21.999861° in gbOpen. HDX gives a 1996 source date, a 2020 edit and a 2026 update field.
- Natural Earth polygons for **Cuba and the United States** intersect the national rectangle (measured).
  Start with the dedicated Bahamas extract. The box is a filter, with no implication for maritime limits
  or sovereignty. No separate overseas pack is proposed. Enclave status and maritime claims
  were **not checked**.

## Sources, layer by layer

All proposed build files below answered anonymous requests. A successful download establishes access only.
US sources follow [MAPS.md](MAPS.md). The licence section distinguishes the copies and editions checked.

| Layer | US source today | Bahamas source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), ESA / Airbus | WorldDEM-30 Full, Free & Open | opened, [AWS](https://registry.opendata.aws/copernicus-dem/) tile without login. Copernicus portal requires registration |
| Water (`water.sqlite`) | USGS NHD | [Bahamas PBF](https://download.geofabrik.de/central-america/bahamas.html), OpenStreetMap contributors via Geofabrik | ODbL 1.0 | opened, full file. 3,781 `natural=water` and 46 `waterway=canal` |
| Dams and flood defences | USACE NID | Same OSM extract, structures for context | ODbL 1.0 | opened, 0 `waterway=dam`, 3 `man_made=dyke` and 351 `man_made=breakwater` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium | CC BY 4.0 | opened, AWS tile without login. Terrascope download needs login |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM nationwide, [GBPA export](https://github.com/GBPA/gis-datafiles) locally | ODbL 1.0 and separately CC BY 4.0 | opened, 132,144 OSM `building` tags. GBPA outlines downloaded |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM names and areas via Geofabrik, geoBoundaries for boxes | ODbL 1.0, CC BY 4.0 for ADM1 | opened, 810 rows with full-text index |
| Roads and base map | OSM | OSM via Geofabrik | ODbL 1.0 | opened, 40,832 `highway` and 8,163 `natural=coastline` tags. No road build |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [Grand Bahama Port Authority CSV](https://github.com/GBPA/gis-datafiles/blob/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/CSV/addresses.csv) locally, OSM elsewhere where present | CC BY 4.0, ODbL 1.0 separately | opened, 61,722 CSV rows. 6,325 OSM objects have both `addr:housenumber` and `addr:street` |
| Help points (`poi` in `national.sqlite`) | OSM | OSM contributors via Geofabrik. Exclude government shelter lists | ODbL 1.0 for OSM only | opened, 672 rows. Official PDFs opened, no open grant verified |

OSM counts of tags cover every original node, way and relation in the PBF before filtering. Several tags may be on
one object. A tag count does not measure completeness, usable geometries, drinking water quality or protection
from flooding. No openly redistributable national dam or flood defence inventory was verified.

**Terrain and crops.** The [GLO-30 sample](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N25_00_W078_00_DEM/Copernicus_DSM_COG_10_N25_00_W078_00_DEM.tif) containing Nassau has 3,600 × 3,600 samples at one
arc-second. The AWS release is labelled 2021. It measures the surface, including buildings and trees, in
orthometric metres above EGM2008, with WGS 84 horizontal coordinates. The [product handbook](https://dataspace.copernicus.eu/sites/default/files/media/files/2026-10/geo1988-copernicusdem-spe-002_producthandbook_i6.1.pdf)
gives global absolute vertical accuracy below 4 m at 90% confidence (LE90) and cautions that local accuracy varies.
Of 473,870 positive samples in that tile, 220,091 were under 4 m. That comparison illustrates the scale of the
uncertainty. It gives no local error estimate. Edited shorelines, small cays and the difference between a geoid
and a tidal datum matter here. Use it for relief only. Flood depths, surge limits and safe routes cannot be
inferred from it.

The [10 m WorldCover sample](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N24W078_Map.tif) spans 3° × 3°. The [manual, table 3](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) assigns annual cropland
to 40 and mangroves to 95. Woody perennial crops can fall under trees or shrubs (10 and 20). That cannot
identify the orchards, vineyards and berries kept by [build_crops.py](../tools/build_crops.py).
Both raster samples were opened. Coverage of every cay and local accuracy were **not checked**.

### Local data on Grand Bahama

The [repository](https://github.com/GBPA/gis-datafiles) and [pinned readme.md](https://raw.githubusercontent.com/GBPA/gis-datafiles/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/readme.md) (opened) describe a December 2017 export.
The pinned commit `c6948ec529edba90f3d6cf8680fd7dfe7ac360b8` dates to 16 January 2018.
The [CSV file history](https://github.com/GBPA/gis-datafiles/commits/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/CSV/addresses.csv) shows 9 December 2017. Current occupancy, building condition and
post-storm changes were **not checked**.

- The [address CSV](https://raw.githubusercontent.com/GBPA/gis-datafiles/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/CSV/addresses.csv) (opened) has 61,722 data rows, 61,722 distinct `AddID` values and 61,717 distinct
  coordinate pairs. Every `Island` is Grand Bahama. `City` is Lucaya on 45,796 rows and Freeport on 15,926.
  The header starts `Y,X`. Use **X as longitude and Y as latitude**. The CSV supplies no CRS declaration.
  All pairs in that order matched the [companion GeoJSON](https://raw.githubusercontent.com/GBPA/gis-datafiles/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/GeoJSON/addresses.geojson) in row order (CRS84, WGS 84).
  The extent is −78.77476, 26.49211, −78.38001, 26.68130. The padded Freeport box holds 56,814 rows,
  missing 4,908. The Grand Bahama box holds all of them. There is no basis for extrapolating to Nassau.
- The [building file](https://raw.githubusercontent.com/GBPA/gis-datafiles/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/GeoJSON/building_footprint.geojson) has 14,768 features and the [parcel file](https://raw.githubusercontent.com/GBPA/gis-datafiles/c6948ec529edba90f3d6cf8680fd7dfe7ac360b8/GeoJSON/parcels.geojson) has 67,100 (opened).
  Keep parcels separate from building outlines and address points. The zipped shapefiles for all three use
  WGS 84 / UTM zone 17N in metres. Latitude and longitude cannot be read directly from those geometries.
- The [ArcGIS item](https://www.arcgis.com/sharing/rest/content/items/0249ebefed134a4793560a0782669d45?f=json) is a **separate service**. Its [layer](https://services5.arcgis.com/2A67EqGJx1Goyk7B/arcgis/rest/services/Address_points_Freeport_WGS84_LatLong/FeatureServer/0?f=json) and [count query](https://services5.arcgis.com/2A67EqGJx1Goyk7B/arcgis/rest/services/Address_points_Freeport_WGS84_LatLong/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json)
  answered anonymously (66,475 records). The service declares WKID 32617. The item’s licence field points to
  the repository and the layer’s copyright field is empty. No independent open grant was verified.
  **Not usable as found.** The two older GIS links in the README failed certificate hostname checks.

### Emergency and help points

The [DRM Authority’s history](https://drm.gov.bs/who-we-are/our-history/disaster-history/) (opened)
records the 2024 merger of NEMA and the Disaster Reconstruction Authority. Its [Know Your Shelters](https://getready.gov.bs/know-your-shelters/)
page links an [October 2026 list](https://getready.gov.bs/wp-content/uploads/2026/10/Official-2026-Shelter-List-Completion-02102026.pdf) with 124 numbered entries.
[Get Resources](https://getready.gov.bs/get-resources/) still links a [July list](https://getready.gov.bs/wp-content/uploads/2026/07/Official-2026-Shelter-List-Completion-15072026.pdf) with 121
(both seven-page PDFs opened). They include island, address and capacity. Some sites are reserved for special
needs or the aftermath. Neither file supplies coordinates or live activation. The [site terms](https://getready.gov.bs/about-us/term-of-use/)
cover downloads, describe limited uses and require written permission for commercial use. No open onward
redistribution grant was verified. Both editions are **not usable as found**.

The trial kept 15 hospital, 48 clinic, 32 pharmacy, 39 police, 8 fire station, 95 fuel, 14 drinking water
and 5 water point rows among the 672. Of all help points, 206 lack a name. The JSON gives every class.
The PBF has 53 `amenity=shelter` objects, including 18 sun shelters, 12 picnic shelters and 8 public transport
shelters. [The builder](../tools/build_places_region.py) admits named untyped shelters and certain refuge types.
Its three `shelter` rows have **no verified hurricane designation**. Keep them out of any public hurricane
guidance. The PBF also contains 13 `emergency=defibrillator` and 44 `amenity=ferry_terminal` objects.
This builder does not create either class. No openly licensed national AED register was verified.
Device access, operability, service availability and ferry schedules were **not checked**.

## How addresses are written

**Mail.** The [UPU Bahamas sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/bhsEn.pdf) (October 2025, opened) specifies no national postcode or home
delivery system. Use a P.O. Box or Poste Restante. A box address runs addressee / `P.O. Box GT 2001` /
`Nassau` / `BAHAMAS`. An island or abbreviation such as `N.P.` or `G.B.` may follow the locality after a comma.
Preserve the office prefix and number together, with a space or hyphen. The UPU list includes single letters
as well as pairs. [GBPA](https://gbpa.com/help/office-locations/) gives `F-42666` for its Freeport box. Leave the postcode
empty. A postal box gives no premises coordinate. The six `addr:postcode` tags in this PBF do not establish
a national system.

**Premises.** [Government form A, items 10–11](https://laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2010/2010-0025/2010-0025.pdf#page=6)
and [investment authority guidance](https://help.gov.bs/bahamas-investment-authority/submitting-an-ipla-permit/)
(opened) distinguish physical location, street, direction, unit or apartment, lot, subdivision or settlement and
island from mail. Retain the house or block and parcel number as written, then street, locality and island,
with the unit separate. In `8-29 Seagull Drive`, GBPA gives block 8 and parcel 29. Of the 61,722 numbers,
53,076 contain a hyphen, 3,425 contain letters and 15 are blank. The first two groups overlap.
The address export has no dedicated apartment or postcode field.

**Names.** All GBPA `Address` values were ASCII. Keep original names, punctuation, accents and language tags
for display and use aliases for lookup. The PBF includes 69 `name:es`, 25 `name:fr` and 6 `name:ht` tags
across all object types. The place builder indexes only its first preferred alternate name. Its full-text
search found Nassau for `拿骚`. A search for Matthew Town returned both a town point and an area centre,
a reminder that row counts can include the same settlement twice.

**What the engine did.** A separate scratch `BS.sqlite` held every CSV row, with trimmed `AddressNum`,
`FullStName`, [engine normalization](../engine/address_search.py), `City`, state `BS`, blank ZIP, Y and X,
`(norm, num)` index and metadata `norm=us`, `source=GBPA`. It took 5,910,528 bytes and passed
`integrity_check`. `is_address_query` accepted 59,154 of 61,722 original `Address` strings. That measures the
initial syntax test alone. Selected `find_addresses` calls gave the following results.

| Input | Measured result |
|---|---|
| `8-29 Seagull Dr Freeport` and `8-19B Jewel Box Lane Freeport` | One hit each. The US path hard-codes “Overture Maps” despite the GBPA source metadata. |
| `8-29 Seagull Drive, Freeport, Grand Bahama` or ending in `Freeport, BS` | Zero hits. The island and country are not understood as qualifiers. |
| `8 29 Seagull Drive` or `8-29 Seagull Drive Suite 3` | Zero hits. Splitting the block and parcel changes the number. No unit parsing. |
| `H-8 Woodes Rogers Drive` | Fails the leading digit test. 2,551 numbers begin with letters. |
| `P.O. Box F-42666 Freeport` | No civic result, as desired. |
| `8-29 Seagull Drive 12345` | The trailing five digits become a US ZIP. No result. |

Additional parser and synthetic checks showed that `_parts` reads a final `BS-IN` as Indiana with `bs` left
in the street words, though `_readings` can try another interpretation. `normalize` turns `Governor’s Harbour`
into `governor s harbour` and `Café Road` into `caf rd`. A synthetic `7 Coral Court Freeport` matched `Ct`
but missed `Crt`, an abbreviation on the [UPU list, p. 12](https://www.upu.int/UPU/media/upu/documents/PostCode/Thorougfare-Types-and-Abbreviations.pdf#page=12)
(opened). [build_addresses.py](../tools/build_addresses.py) filters for the US and truncates region codes
to two letters. The lookup paths recognize `us` and `de-1`. A later address build needs its own country-aware
parsing, island and unit fields, and source credit before these records are offered.

## Licences and attribution

The pages and texts below were **opened**. Exact links, including the sample data files, are in the JSON.

- **OpenStreetMap via Geofabrik.** [Geofabrik](https://www.geofabrik.de/en/data/download.html),
  [OSM](https://www.openstreetmap.org/copyright) and the [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  support **“© OpenStreetMap contributors”**. Show it with [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) and identify the data as licensed
  under it. Keep notices and the licence or URI with the database and documentation. Share-alike applies to
  derivative databases. Offer the machine-readable derivative under ODbL. Keep separate CC BY datasets identifiable.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** has no share-alike requirement.
  Keep supplied credits and notices, link to source and licence and describe changes. The three sources differ.
  - **GBPA.** The pinned repository tree has no separate licence file. The Licensing section of `readme.md`
    requests **“Data Provided by The Grand Bahama Port Authority”** in source and UI where possible.
    Its separate OSM import permission covers that use of the repository export.
  - **geoBoundaries.** The [usage guidance](https://www.geoboundaries.org/) and [archive](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/BHS/ADM1/geoBoundaries-BHS-ADM1-all.zip) ask for the
    linked name in credits or help and the underlying source. Suggested line for these boxes is
    “geoBoundaries — https://www.geoboundaries.org (Haiti GeoPortal, BHS ADM1, CC BY 4.0, boxes calculated and padded)”.
    ADM1 metadata names CC BY 4.0 but duplicates `https:` in `licenseSource`. The [source page](https://haiti.caribbeangeoportal.com/datasets/caribgeoportal::bhs-adm1-pop/about)
    is titled “Tropical Cyclone IRMA-17 : Population Exposure estimates”. Its [item](https://www.arcgis.com/sharing/rest/content/items/b89594d525e541ca8cdd893c7c55719a?f=json) says CC BY
    International without a version. [Layer 15](https://services8.arcgis.com/tPY1NaqA2ETpJ86A/arcgis/rest/services/Tropical_Cyclone_IRMA17__Population_Exposure_estimates/FeatureServer/15?f=json) is `BHS_adm1_pop` with 32 records. The version
    here comes from geoBoundaries. [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) lists its underlying ADM0 data as public domain
    (web reader). Credit geoBoundaries if using its copy.
  - **WorldCover.** “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”. Also cite
    [Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221).
- **[Copernicus WorldDEM-30, Article 6](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf).** For modified data the required notice is
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. For unchanged data begin with “© DLR”.
  Include “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”. Pass Article 6 duties to redistributors and avoid implying endorsement.
  No share-alike condition.
- **HDX is a comparison only.** The [package API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-bhs) labels COD-AB
  [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode) (attribution, no share-alike).
  All four files downloaded anonymously. The geodatabase ZIP, shapefile ZIP, GeoJSON ZIP and XLSX each lack a
  separate licence field in their resource metadata. No standalone licence was found in the archives.
  The package credits GADM boundaries matched to FAO GAUL. [GADM](https://gadm.org/license.html) requires
  permission for redistribution. No exception for this copy was verified. **Not usable as found.**
  Keep the separate ArcGIS address service and both government shelter lists out for the reasons above.

## Suggested first pilot build

Start with **`BS` places and help points only**. [Central America](https://download.geofabrik.de/central-america.html)
lists a [dedicated Bahamas download](https://download.geofabrik.de/central-america/bahamas.html) (opened). The publisher’s index lists `bahamas` under
`central-america` with ISO `BS`. Pin the [28 December PBF](https://download.geofabrik.de/central-america/bahamas/bahamas-261228.osm.pbf) (14,454,219 bytes, header
`2026-12-28T21:21:02Z`, SHA-256 `3ba67207…c890abbe`) and the ADM1 snapshot above by the full digests
in `osm_extract` and `bbox_source`. The publisher’s MD5 matched. Daily links can change and dated links
can expire. Refuse a different digest pending a new measurement.

The trial used Python 3.13.13, osmium 4.4.0 and SQLite 3.50.4 with a separate empty output directory per run.
To repeat the national trial from the repository root, use the pinned file saved as `bs.osm.pbf` and an
empty output directory. This example assumes osmium is on Python’s import path.

~~~sh
python -B tools/build_places_region.py D:/lastbook-builds/regions/bs/bs.osm.pbf --region BS --bbox=-80.63,20.76,-72.56,27.43 --out D:/lastbook-builds/regions/bs/replay
~~~

| Trial | Place rows | `places.sqlite` bytes | Help rows | `national.sqlite` bytes | Total |
|---|---:|---:|---:|---:|---:|
| `BS` | 810 | 180,224 | 672 | 90,112 | 264 KiB |
| `BS-NP` | 59 | 45,056 | 312 | 57,344 | 100 KiB |
| `Grand Bahama` | 131 | 69,632 | 152 | 36,864 | 104 KiB |

The island trials used the padded boxes above and the exact labels shown. All six SQLite integrity checks passed.
A fourth run with `--region BS` and no box produced byte-identical databases. These sizes cover the indexed place
table and the help-point database with builder metadata only. They do not predict the size of a detailed map pack.

A first builder change could check input hashes, row counts, database integrity and full-text results for Nassau,
Freeport, Marsh Harbour, Matthew Town, Grand Cay, Cay Sal and Cay Lobos. Keep the 672-row result as a test
baseline. Suppress unverified shelters before any public release and carry the OSM credit and licence.
Leave roads, terrain, water, crops, buildings, addresses, additional POI classes, official shelter imports,
routing, Setup and publication for later decisions. The installed app was **not checked**.
