# Detailed maps for Malaysia: a proposal

This proposal for discussion covers all 13 states and three federal territories. It follows [REGIONS.md](REGIONS.md)
and answers the questions in [MAPS.md](MAPS.md). The [companion JSON](regions-my-proposed.json) records the inputs,
boxes and measurements. No decision has been made, no code reads the JSON and nothing here ships.

**How things were checked.** On 29 December 2026 UTC, an AI assistant read the linked sources, downloaded public data
without credentials and ran the repository's tools at `2ec41fb`. **opened** means the page, file or API response itself
was read. **search only** means only a listing or link could be read. **not checked** identifies missing evidence.
**Measured** figures come from local files or calls to the code. This study included no field verification.

- **One place finder can cover both sides of the South China Sea.** The two national SQLite files total 6,656,000
  bytes after clipping. For detailed layers, two landmass packs cut the area of the download windows by 27.5%.
- **The shared extract contains Singapore and Brunei.** A national rectangle keeps all 33,500 distinct help rows.
  Polygon filtering and holding back 11 conflicting rows leave 27,976 help points and 19,192 places.
- **The postcode file is a directory.** Its 2,932 rows include 237 leading-zero codes and two town names for
  `40160`. It supplies no coordinates. The current search treats a postcode before a town as a house number.
- **Try Putrajaya first.** A single polygon reduces 6,899 candidate rows to 105. The resulting files total
  56 KiB. Search finds `布城` but misses the Tamil and Jawi names on the same source record.

## What a region is

The [MyGovernment Portal for Non-Citizen](https://rai.malaysia.gov.my/visit) lists the states and federal territories
(**opened**). Peninsular Malaysia comprises eleven states, Kuala Lumpur and Putrajaya. East Malaysia comprises
Sabah and Sarawak on Borneo and the offshore federal territory of Labuan.

**Propose one national `MY` place finder and two detailed maps**, one for each group above. Keep the 16
administrative codes for filtering and smaller builds. The groups have no ISO subdivision codes. Their eventual
pack IDs and whether a shared finder can be installed independently are setup decisions.

### Codes

The [State Codes](https://sdk.myinvois.hasil.gov.my/codes/state-codes/) and [JSON list](https://sdk.myinvois.hasil.gov.my/files/StateCodes.json)
from LHDN's MyInvois, the [EKI ISO 3166-2 table](https://teatmik.eki.ee/teatmik/iso-3166-2-aasia-3-k-o/) and all 16
`shapeISO` fields agree on the numeric assignments (**opened**). MyInvois also has `17` for “Not Applicable”.
[ISO's own table](https://www.iso.org/obp/ui/#iso:code:3166:MY) was **not checked** (403 and a JavaScript shell).

At this commit the 52 US keys in [`STATE_CODES`](../engine/address_search.py) and [`NAMES`](../packaging/state_maps.py)
are identical. **No collision** for `MY`, any of `MY-01` through `MY-16`, or even the bare numeric suffixes.
Keep both digits and the prefix. `Lastbook-Map-MY-16.zip` is unambiguous. Map IDs fit
[`NAME`](../engine/setup/manifest.py), but address-index IDs still require `[A-Z]{2}` and
[carry-over](../engine/setup/install.py) only keeps two-capital-letter `.sqlite` and `.json` names.
`MY` fits those checks. `MY-16` does not. This says nothing about whether an index is searchable.

### Boxes

The working outline is [geoBoundaries gbOpen MYS ADM1](https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM1/),
`MYS-ADM1-15666254` from OpenStreetMap / Wambacher, ODbL 1.0 (**opened**). The
[full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/MYS/ADM1/geoBoundaries-MYS-ADM1.geojson)
represents 2017, with source update 19 January 2023 and build date 2 November 2026. Its 3,334,942 bytes have
SHA-256 `39d49890…d28c33c1`. All 16 features were valid and no pair overlapped in positive area.

Take every vertex including detached polygons, in longitude, latitude order. Subtract 0.15° west and south
and add 0.15° east and north, the `map_sets.state` margin in [build_packs.py](../packaging/build_packs.py).
Then round **out** to hundredths for the proposed fetch windows. The raw display below uses seven decimals.
The JSON keeps the source precision and full SHA-256. Parts count source polygons before union, excluding holes.

| Code or group | Malay name | Parts | West, south, east, north | With 0.15° margin |
|---|---|---:|---|---|
| `MY` | Malaysia | 109 | 99.6404969, 0.8538210, 119.2691247, 7.3628175 | 99.49, 0.70, 119.42, 7.52 |
| Peninsular Malaysia | Semenanjung Malaysia | 56 | 99.6404969, 1.2659043, 104.5409774, 6.7260820 | 99.49, 1.11, 104.70, 6.88 |
| East Malaysia | Malaysia Timur | 53 | 109.5380030, 0.8538210, 119.2691247, 7.3628175 | 109.38, 0.70, 119.42, 7.52 |
| `MY-01` | Johor | 16 | 102.4708831, 1.2659043, 104.5409774, 2.9199904 | 102.32, 1.11, 104.70, 3.07 |
| `MY-02` | Kedah | 10 | 99.6404969, 5.0755401, 101.1279390, 6.5451115 | 99.49, 4.92, 101.28, 6.70 |
| `MY-03` | Kelantan | 1 | 101.3339797, 4.5590019, 102.6632630, 6.2442093 | 101.18, 4.40, 102.82, 6.40 |
| `MY-04` | Melaka | 2 | 101.9701107, 2.0991106, 102.5929129, 2.4980802 | 101.82, 1.94, 102.75, 2.65 |
| `MY-05` | Negeri Sembilan | 1 | 101.7024271, 2.3899271, 102.7010171, 3.2877773 | 101.55, 2.23, 102.86, 3.44 |
| `MY-06` | Pahang | 1 | 101.3346334, 2.4579410, 103.6385046, 4.7923097 | 101.18, 2.30, 103.79, 4.95 |
| `MY-07` | Pulau Pinang | 3 | 100.1751148, 5.1219713, 100.5506172, 5.5856779 | 100.02, 4.97, 100.71, 5.74 |
| `MY-08` | Perak | 4 | 100.3607428, 3.6676160, 101.7522762, 5.9343890 | 100.21, 3.51, 101.91, 6.09 |
| `MY-09` | Perlis | 1 | 100.1203879, 6.2532452, 100.3781475, 6.7260820 | 99.97, 6.10, 100.53, 6.88 |
| `MY-10` | Selangor | 7 | 100.8095906, 2.5941311, 101.9711583, 3.8701848 | 100.65, 2.44, 102.13, 4.03 |
| `MY-11` | Terengganu | 8 | 102.3755855, 3.9328394, 103.6909976, 5.9383682 | 102.22, 3.78, 103.85, 6.09 |
| `MY-12` | Sabah | 46 | 115.3392304, 4.1148790, 119.2691247, 7.3628175 | 115.18, 3.96, 119.42, 7.52 |
| `MY-13` | Sarawak | 4 | 109.5380030, 0.8538210, 115.6780310, 4.9900891 | 109.38, 0.70, 115.83, 5.15 |
| `MY-14` | W.P. Kuala Lumpur | 1 | 101.6150810, 3.0335542, 101.7591999, 3.2443252 | 101.46, 2.88, 101.91, 3.40 |
| `MY-15` | W.P. Labuan | 3 | 115.1209621, 5.2162270, 115.3293338, 5.3933023 | 114.97, 5.06, 115.48, 5.55 |
| `MY-16` | W.P. Putrajaya | 1 | 101.6596875, 2.8768326, 101.7326821, 2.9824445 | 101.50, 2.72, 101.89, 3.14 |

### Where the outlines disagree

- **Independent check.** The Department of Statistics Malaysia (DOSM) publishes
  [administrative_1_state.geojson](https://raw.githubusercontent.com/dosm-malaysia/data-open/21a78e98efd4cd9b022a27a1bf67d167076b7591/datasets/geodata/administrative_1_state.geojson)
  in `dosm-malaysia/data-open` (**opened**, SHA-256 `538f9301…ff748587`). Its 16 features have 302 parts and span
  99.64090, 0.85539, 119.26899, 7.36098. Every national edge differs by less than 0.002°. The
  [geoBoundaries ADM0](https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM0/) extent agrees with ADM1 to seven decimals
  but shares OSM ancestry. DOSM's Sarawak self-intersects near 111.28362, 2.42540 and several state pairs overlap in
  slivers. For a sensitivity check only, Shapely `make_valid` repaired Sarawak. National membership then differed
  from ADM1 on 255 place and 205 help rows before border review.
- **Enclaves and islands.** Selangor has two holes matching Kuala Lumpur and Putrajaya. Penang includes island
  and mainland pieces. Labuan has three polygons here and seven in DOSM. The DOSM cut adds five places, including
  both Patau-Patau water villages and Pulau Papan. The Pulau Tioman island centroid falls in Johor in this ADM1
  file and Pahang in DOSM. Keep it in the western group and resolve the state assignment before separate releases.
- **National borders.** The windows cross Thailand, Indonesia, Singapore and Brunei, including the two parts
  of Brunei beside Sarawak. Use polygon membership even for islands and keep holes. Resolve complete ways and
  relations before clipping roads, water and buildings. The tests below check output points only. These outlines
  describe source coverage and imply no position on sovereignty or maritime limits.

### One country, two groups or sixteen packs

The national padded box includes a 4.68° gap in longitude between the two padded groups. Their combined area is
98.5345 square degrees against 135.9226 nationally. The 16 padded boxes sum to 76.2101, with a union of 62.4519.
Of 120 possible box pairs, 31 intersect. Kedah's window contains all of Penang and Selangor's contains both
enclosed territories. Square degrees measure rectangular grid work, not physical land area or compressed bytes.

| Layout | Padded area (deg²) | Candidate places / help rows | Screened places / help rows | places.sqlite bytes | national.sqlite bytes |
|---|---:|---:|---:|---:|---:|
| National | 135.9226 | 21,465 / 33,500 | 19,192 / 27,976 | 3,678,208 | 2,977,792 |
| Peninsula | 30.0617 | 15,750 / 29,052 | 14,240 / 24,343 | 2,801,664 | 2,576,384 |
| East | 68.4728 | 5,715 / 4,448 | 4,952 / 3,633 | 942,080 | 421,888 |
| Two groups combined | 98.5345 | 21,465 / 33,500 | 19,192 / 27,976 | 3,743,744 | 2,998,272 |
| Sixteen combined | 76.2101 | 41,071 / 77,641 | 19,192 / 27,976 | 4,358,144 | 3,293,184 |

Candidate counts include neighbours and repeated rows across windows. The western and eastern windows together
pick up the same number of points as the national window. Splitting the finder saves no rows and costs 86,016
bytes in the two-file totals. Raster work behaves differently. A 1° grid over the padded windows touches 168 cells
nationally versus 124 in two groups. Select tiles by polygon and cache across packs.

A single state could be a smaller download. Two detailed maps avoid the 31 overlapping window pairs and keep
Kuala Lumpur, Putrajaya and surrounding Selangor together. Putrajaya's padded box alone picks up 1,522 places
and 3,552 help points from Selangor. A full detailed pack size remains **not checked**.

## Sources, layer by layer

For every OSM row below the source is
[Download OpenStreetMap for Malaysia, Singapore, and Brunei | Geofabrik Download Server](https://download.geofabrik.de/asia/malaysia-singapore-brunei/index.html)
(**opened**). The common input is an anonymous PBF download. There is no runtime network dependency.

| Layer | US source today | Proposed source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), EU / ESA, DLR and Airbus | WorldDEM-30 | opened, [unsigned AWS](https://registry.opendata.aws/copernicus-dem/), sample tiles |
| Water (`water.sqlite`) | USGS NHD | Streams, rivers and water areas, OSM contributors | ODbL 1.0 | opened, PBF, way counts below |
| Dams and flood defences | USACE NID | Dams, reservoirs and dykes, OSM contributors | ODbL 1.0 | opened, PBF, no authoritative inventory verified |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium | CC BY 4.0 | opened, [unsigned AWS](https://registry.opendata.aws/esa-worldcover-vito/index.html), sample tiles |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | Building outlines and tagged heights, OSM contributors | ODbL 1.0 | opened, PBF, height coverage sparse |
| Places (`places.sqlite`) | USGS GNIS, Census and OSM | Named nodes and areas, OSM contributors, with geoBoundaries ADM1 for clipping | ODbL 1.0 | opened, both files anonymous, SQLite measured |
| Roads and base map | OSM | Road network, OSM contributors | ODbL 1.0 | opened, PBF, base map build not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [Postcode Dataset](https://data.gov.my/data-catalogue/poskod), Malaysian Communications and Multimedia Commission (MCMC), plus separate OSM address candidates | CC BY 4.0 and ODbL 1.0 respectively | opened, anonymous CSV, API and PBF. No complete point index verified |
| POIs (`national.sqlite`, `poi`) | OSM | Help points, OSM contributors | ODbL 1.0 | opened, PBF, SQLite measured. AEDs counted separately |

**Raster checks.** GLO-30 is a 30 m surface model including canopy and buildings. WorldCover's 10 m Map layer
has 11 land-cover classes. It cannot identify the orchard, vineyard and berry kinds used by
[`build_crops.py`](../tools/build_crops.py). Keep a distinct legend. Both the
[DEM index](https://copernicus-dem-30m.s3.eu-central-1.amazonaws.com/tileList.txt) and [WorldCover listing](https://esa-worldcover.s3.eu-central-1.amazonaws.com/?list-type=2&prefix=v200/2021/map/ESA_WorldCover_10m_2021_v200_N0) were **opened**.
All 58 one-degree DEM and 14 three-degree WorldCover cells intersecting the unpadded ADM1 polygons were listed.
The 14 WorldCover objects total 279,714,031 bytes in the listing. Independent state requests would fetch 86 DEM
and 34 WorldCover tiles before deduplication. Two sample tiles per product, at Penang and Labuan, returned
TIFF headers (HTTP 206, bytes 0–16,383) without a key. Full transfers and pixel coverage were **not checked**.
The Copernicus Data Space and Terrascope download routes use registration.

**Vector checks.** In a separate scan of ways whose first vertex lay in Malaysian ADM1, 1,691,066 carried
`highway`. Of 1,546,972 closed ways with `building` other than `no`, 7,991 had `height`. There were 23,397
`natural=water`, 15,149 `waterway=river`, 17,334 streams, 137 dams, 1,008 reservoirs (`water` or `landuse`)
and four `man_made=dyke` ways. These are tag counts before border review. A first vertex cannot establish
the extent of a feature. Ways can be segments of one object, and the scan excludes relations.

### Help points and other Malaysian sources

The screened national files contain 485 hospital, 3,054 clinic, 1,410 pharmacy, 351 fire station, 1,017 police,
13 ambulance station, 415 drinking water and 842 shelter rows. They say nothing about operating hours, water
quality or current evacuation capacity. [MyGovernment Portal for Non-Citizen](https://rai.malaysia.gov.my/live)
gives **999** for emergencies (**opened**, context only).

A separate node scan inside the Malaysian polygons found 1,934 `amenity=shelter`, including 344 marked
`shelter_type=public_transport`, and 17 `emergency=defibrillator` before border review.
[`build_places_region.py`](../tools/build_places_region.py) keeps weather shelters, basic huts and named
shelters with no type. It also reads areas and some tourism huts. It emits no AED class. A weather shelter is
no evidence of an official relief centre. AED accessibility and a licensed national register remain **not checked**.

The following candidates are **not usable as found** for offline redistribution.

| Source | Checked | Reason to leave out |
|---|---|---|
| MyGeoportal [The Copyright Notice](https://www.mygeoportal.gov.my/en/copyright-notice) and [FAQ](https://www.mygeoportal.gov.my/en/faq-0) | opened | The government reserves copyright and requires prior written consent for commercial use. Fundamental Geospatial Data sharing is restricted to registered government users. |
| JUPEM [Laman Web Rasmi JUPEM](https://www.jupem.gov.my/en/carian/papar/post/756) and [FAQ](https://www.jupem.gov.my/en/faq) | opened | The cadastral database is sold and digital data require a copyright licence application. The [open listings](https://www.jupem.gov.my/en/carian/papar/post/104) link to a blocked state map list and missing legacy terms. No open geometry verified there. |
| NADMA [Portal Bencana - Home](https://portalbencana.nadma.gov.my/en/) and [embedded map](https://portalbencana.nadma.gov.my/map/map_main.php) | opened | Public dashboard with district temporary evacuation centre (PPS) totals. No open redistribution grant verified. |
| Department of Irrigation and Drainage (JPS), [Main – Laman Web Rasmi Public Infobanjir](https://publicinfobanjir.water.gov.my/main/) | opened | Anonymous [station](https://publicinfobanjir.water.gov.my/wp-content/themes/enlighten/data/newrtureadings.json) and [announcement](https://publicinfobanjir.water.gov.my/wp-content/themes/enlighten/data/floodalertannouncement.json) responses had 239 and 2 entries at retrieval. Live status expires and the [site terms](https://www.water.gov.my/index.php/pages/view/342) require consent. |
| Social Welfare Department (JKM) [evacuation centres](https://infobencanajkmv2.jkm.gov.my/landing/) | search only | Links from NADMA. Both JKM endpoints timed out. Contents, authentication and licence not checked. |

The federal [List of Datasets on data.gov.my](https://data.gov.my/data-catalogue/datasets) and its 369-row
[CSV](https://storage.data.gov.my/metrics/dataset_list.csv) were **opened**. A metadata search for boundaries, floods,
shelters and defibrillators yielded no direct match. That search cannot rule out separately published sources.
DOSM's licensed state geometry above is an example.

## How addresses are written

The Universal Postal Union's [Malaysia](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/mysEn.pdf) (February 2010) and
[STANDARDIZED ADDRESS FORMAT DESCRIPTION (SAFD) MALAYSIA](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/s42/mysEn.pdf) (2012-2)
were **opened** for format only. Write the recipient, unit or floor and building where applicable, house or lot
and road, neighbourhood or village, then **five digits before the postal locality**, followed by state and
country for international mail. The first two digits indicate the delivery area and the last three the main
delivery office. Preserve leading zeroes, letters, ranges, hyphens and slashes. For example, `A1-7-5` can
identify a block, floor and door and `SS 14/2` can be part of a street name. Keep a postal box distinct from
a physical entrance.

### What the directory knows

[Postcode Dataset | data.gov.my](https://data.gov.my/data-catalogue/poskod) (**opened**, MCMC, June 2026,
updated 2 August) has [CSV](https://storage.data.gov.my/dictionaries/postcodes.csv) and [API](https://api.data.gov.my/data-catalogue/?id=poskod&limit=3)
access without an account. The 75,450-byte CSV (`18e653d7…c3e54bb7`) contains only `state,city,postcode`.
All 2,932 rows have five ASCII digits. There are 2,930 distinct codes and 2,931 distinct triples after trimming.
One `71000` Port Dickson record has two extra spaces after Negeri Sembilan. Trimming reduces 17 state strings
to 16. Keep **both** Shah Alam and Sungai Buloh for `40160` in Selangor. Postal towns need not match map names.

| Postcode | Directory city | State or territory |
|---|---|---|
| `01000` | Kangar | Perlis |
| `05000` | Alor Setar | Kedah |
| `50050` | Kuala Lumpur | W.P. Kuala Lumpur |
| `10200` | Pulau Pinang | Pulau Pinang |
| `88000` | Kota Kinabalu | Sabah |
| `93000` | Kuching | Sarawak |

The [Overture addresses guide](https://docs.overturemaps.org/guides/addresses/) (**opened**, December 2026 coverage)
does not list `MY` in its country table. Bulk data and individual licences were **not checked**, so Overture is
**not usable as found** for a Malaysian index. The Malaysian polygon scan found
26,614 OSM nodes with a house number, of which 22,018 also had a street, before border review. This excludes
building ways and relations and gives no completeness estimate.

### What the current searches return

Measured by calling [address_search.py](../engine/address_search.py) and querying the screened place index.
[server.py](../server.py) routes number-first requests to address search and returns even an empty result,
except for postcode and locality pairs recognised by an installed German index. The following tests isolate
that routing from full-text matching.

| Input | Address parser at `2ec41fb` |
|---|---|
| `01000` alone | Stays a place query. The OSM-only index has no match. |
| `01000 Kangar`, `05000 Alor Setar`, `50050 Kuala Lumpur`, `10200 George Town`, `88000 Kota Kinabalu`, `93000 Kuching` | Each passes `is_address_query`. The US parser takes the first token as the house number and leaves the ZIP empty. |
| `No. 12`, `12, Jalan Merdeka`, `B-12-3 Jalan Ampang` | Fail the US number-first test. The German parser reads `No. 12` as street `no` and number `12`. |
| `12A Lorong Bunga`, `12-3 Jalan Ampang` | Keep `12A` and `12-3` as a single number token without unit semantics. |
| `12 Jln 1/2 01000` | Final ZIP preserved. Street words become `jln 1 2`. Adding `Kangar` after the code leaves the digits among the words. |
| `Jalan`, `Lorong`, `Persiaran`, `Taman`, `Kampung` | Survive lowercased without Malay expansion or locality handling. `Beach Street` becomes `beach st`, `Café` becomes `caf`. |
| `12 Jalan Ampang MY-14` | The suffix becomes `my 14`, with no state recognised. |

`normalize()` drops Chinese, Tamil and Jawi text. Place search is different. The builder indexes the primary
name and at most one alternate in `detail`, preferring `name:zh`, then Hans and Hant variants, English, Russian,
Spanish, French and Arabic. It skips `name:ms`, `name:ms-Arab`, `name:ta`, `alt_name` and `old_name` as alternate
keys. These are **all** FTS5 rows matching the AND of quoted word prefixes in `name` and `detail`, before
server limits, ranking, fallback or deduplication. Counts are search hits, not unique towns.

| Queries | Hits in the same order | What to check |
|---|---|---|
| Kuala Lumpur / 吉隆坡 | 2 / 2 | Includes the city and Kuala Lumpur City Centre. |
| George Town / 喬治市 / 乔治市 | 1 / 0 / 1 | Only the simplified form was indexed. |
| Penang / Pulau Pinang | 0 / 2 | Both hits for the latter are islands. Keep the state, island, postal label and George Town distinct. |
| Malacca / Melaka / 马六甲 / 馬六甲 | 0 / 16 / 1 / 0 | The city is Bandaraya Melaka, with 马六甲市. |
| Johor Bahru / 新山 | 1 / 2 | 新山 also matches Pangkalan Tebang. |
| Ipoh / Kuching / Kota Kinabalu | 21 / 8 / 1 | Each includes the city. |
| கோலாலம்பூர் / کوالا لومڤور | 0 / 0 | Kuala Lumpur node 1889910974 has Tamil and Jawi tags. The full Jawi tag also returned zero. |
| Jalan / Lorong / Persiaran / Taman / Kampung | 43 / 1 / 1 / 4,969 / 6,393 | Place words only. `No. 12` and the six postcode-plus-town probes above returned zero in direct FTS. |

A future index needs explicit aliases for Malay, English, both Chinese forms, Tamil and Jawi. Preserve Unicode
display names, offer accent-insensitive matching and retain distinctions between estates (`Taman`), villages
(`Kampung`) and streets. Resolve postcode and locality together before house-number parsing. Today's
[`build_addresses.py`](../tools/build_addresses.py) keeps `country = 'US'` even with a box, takes five postcode
characters and truncates regions to two. The engine only searches `us` and `de-1` indexes.

## Licences and attribution

These terms were **opened**. Keep the source, revision, licence and actual changes with each file.
Store the postcode lookup separately from the OSM database.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derivative databases.**
  Use “[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)” with a visible ODbL link, as allowed by the
  [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Include the licence or its URL in the
  database and documentation, keep notices and offer the derivative database or all changes in machine-readable
  form. Also credit “[geoBoundaries](https://www.geoboundaries.org/)” in credits or help, with the full URL offline.
  The per-file ODbL entry governs this ADM1 input.
- **[DOSM Open Data License](https://raw.githubusercontent.com/dosm-malaysia/data-open/21a78e98efd4cd9b022a27a1bf67d167076b7591/LICENSE.md), no share-alike.**
  Allows commercial copying, distribution, combination and adaptation. No prescribed wording. Suggested credit
  “Department of Statistics Malaysia (DOSM), administrative_1_state.geojson, revision 21a78e9.” No implied official
  status or endorsement. Personal data and third-party rights are excluded. This file was a cross-check.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Keep supplied credits and notices, link
  the source and licence and mark changes. MCMC supplies no fixed sentence. For a reformatted lookup use
  “Postcode Dataset (June 2026), Malaysian Communications and Multimedia Commission via data.gov.my, https://data.gov.my/data-catalogue/poskod. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Reformatted for offline lookup.”
  For [WorldCover](https://esa-worldcover.org/en/data-access) cite
  [Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221) and display
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[Copernicus WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), no share-alike.**
  Articles 4 and 6 permit adaptation and distribution. Pass on the Article 6 obligations and avoid implied endorsement.
  For modified tiles use the following notice and liability statement, also recorded in [REGIONS.md](REGIONS.md).

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

## What the trial measured

1. Downloaded the [dated Geofabrik PBF](https://download.geofabrik.de/asia/malaysia-singapore-brunei/malaysia-singapore-brunei-261228.osm.pbf),
   255,702,924 bytes, OSM timestamp `2026-12-28T21:21:02Z`. The MD5 matched the [published digest](https://download.geofabrik.de/asia/malaysia-singapore-brunei/malaysia-singapore-brunei-261228.osm.pbf.md5).
   The older Singapore cache differed and was left untouched.
2. Ran the unmodified [region builder](../tools/build_places_region.py) once over the shared file with
   `--region Malaysia` and an isolated `--out`. It reported 21,466 places and 33,508 help points. SQLite's unique
   keys left 21,466 and 33,500. Only this first pass was the CLI. Its `--bbox` option cannot enforce membership.
3. In scratch space, tested each stored longitude and latitude (node or largest-outer-ring area centroid) with
   Shapely 2.2.0 `intersects_xy` against the full ADM1 polygons. Interior rings exclude their interiors. No row matched multiple states.
   This retained 19,202 places and 27,977 help points. A centroid can fall outside its feature.
4. Compared against [Singapore](https://www.geoboundaries.org/api/current/gbOpen/SGP/ADM0/), [Brunei](https://www.geoboundaries.org/api/current/gbOpen/BRN/ADM0/),
   [Thailand](https://www.geoboundaries.org/api/current/gbOpen/THA/ADM0/) and [Indonesia](https://www.geoboundaries.org/api/current/gbOpen/IDN/ADM0/)
   gbOpen ADM0 files (**opened**, quality checks only). The original shared rows intersected those outlines
   5,853, 1,138, 11 and 63 times respectively. After ADM1 clipping only Brunei's coarse 2015 outline overlapped,
   on ten places and one police point in the Sarawak cut. Both Malaysian outlines also contain those rows.
   Withhold them for review. The screen may omit Malaysian places, and zero remaining intersections does not
   prove a perfect border. Singapore's upstream dataset link returned “Dataset not found”, so its licence chain
   remains **not checked**. Do not redistribute that comparison file.
5. Wrote the surviving rows in input ID order to new databases using the builder's `open_dbs`, retaining
   `Malaysia` in the detail field and rebuilding `place_fts`. All measured databases passed
   `PRAGMA integrity_check`. Python 3.13.13, pyosmium 4.4.0 and SQLite 3.50.4 were used. The sizes are
   uncompressed files. `national.sqlite` here carries POIs and builder metadata only. No installed map, road
   rendering or setup flow was tested.

## Suggested first pilot build

**Putrajaya (`MY-16`), places and help points only.** Pin the two files above by SHA-256 and reject changed
bytes. Keep attribution with the output. The JSON also records the complete digests.

| Input | SHA-256 |
|---|---|
| `malaysia-singapore-brunei-261228.osm.pbf` | `d43de2c993edbbc75254873e2bc282db4c764c665286e2eb1b0756603cb2f18b` |
| `geoBoundaries-MYS-ADM1.geojson` | `39d49890fe8999e7b8a84cce8e5383b3bc100279655d0260b4a8b562d28c33c1` |

| Cut | Padded candidates (places / POIs) | Screened places / POIs | places.sqlite bytes | national.sqlite bytes |
|---|---:|---:|---:|---:|
| Putrajaya | 1,768 / 5,131 | 20 / 85 | 36,864 | 20,480 |
| Labuan | 48 / 51 | 33 / 50 | 36,864 | 20,480 |
| Penang | 1,774 / 2,648 | 1,130 / 1,917 | 274,432 | 225,280 |
| Kuala Lumpur | 2,222 / 8,158 | 319 / 3,165 | 106,496 | 360,448 |

Putrajaya ties Labuan for smallest size and uses one polygon with no international border. DOSM adds just one
place here, Taman Desa Timah Langat. Use the padded box only to reduce candidates, then require membership in the
unpadded `MY-16` polygon **before** indexing. Check all 105 coordinates, the 20 place rows (one city, one island,
18 quarters) and 85 POIs. Require `布城` and `Presint 9` to match, and Kuala Lumpur, Singapore and Bandar Seri Begawan
to be absent. Record the current misses for `புத்ராஜாயா` and `ڤوتراجاي`. Recheck counts on rerun.
The measured 57,344 bytes are a baseline for this SQLite version and region label.

Keep the first builder change local and limited to these two SQLite outputs. Defer national border reconciliation,
pack IDs, installation, address and alias changes, postcode ingestion, detailed layers, AED display, live feeds
and publication.
