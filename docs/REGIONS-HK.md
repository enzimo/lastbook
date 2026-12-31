# Detailed maps for Hong Kong: a proposal

This proposal is for discussion. It answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md),
following the [UAE](REGIONS-AE.md) and [Netherlands](REGIONS-NL.md) examples. The recommendation is **one
`HK` map for the whole Hong Kong Special Administrative Region (香港特別行政區)**. This leaves the decision to the maintainers.
No code reads [regions-hk-proposed.json](regions-hk-proposed.json). Nothing here changes a build or ships.

## How things were checked

On **29 December 2026 UTC**, AI assistants read the publishers’ records and terms, made anonymous requests and
ran local probes against `2ec41fb`. **opened** means the named content was fetched and read. A range sample
only verifies those bytes. **search only** means a result was visible but the source could not be read.
**not checked** identifies missing evidence, including blocked requests. Measurements below come from the files
or functions named. No recommendation relies on a search snippet. The JSON gives source URLs, fields and hashes.

- The official district file closes a gap in the [global screen](regions-global-overrides-proposed.json).
  All 153 pairs of district boxes overlap after padding. 436 places appear in all 18.
- Geofabrik has a separate Hong Kong extract. It still gives **14 help points outside** the district polygons.
  A complete OSM ring in that file agrees with the official test for every output point.
- The place finder and help points together took **1,511,424 bytes**. Both writing systems work for short place names.
  Joining a locality to a region without spaces can lose the match.
- The government bulk address file has **183,984 features**. Requiring a named street and house number would
  miss over half the district records. The terms allow distribution, but adapting the data for redistribution
  needs review.

## What a region is

The Home Affairs Department (HAD) publishes 18 District Council districts, grouped in its spatial service
under Hong Kong Island (4), Kowloon (5) and the New Territories (9, including Islands). Use the districts for
lookup and checks. A separate install per district would repeat neighbouring places across Victoria Harbour
and across district lines in the New Territories.

**Measured overlap.** 55 of 153 pairs of unpadded rectangles intersect. The Islands rectangle alone contains
all four Hong Kong Island districts. With the margin, all 153 intersect. Applying each padded box independently
to the retained trial rows gives 37,514 place memberships for 2,955 rows and 92,863 help-point memberships
for 6,118 rows. Of those, 436 places and 1,777 help points fall in every padded box. The size of one complete
street, terrain and address pack is **not checked**.

### Codes

[UNSD — Methodology](https://unstats.un.org/unsd/methodology/m49/overview/) lists `HK` / `HKG` / `344`.
[Debian’s ISO 3166-2 list](https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/iso_3166-2.json)
has `CN-HK` and no `HK-…` entries (both opened, Debian is secondary, ISO’s own browser **not checked**,
HTTP 403). The district letters below are HAD’s `地區號碼`, also `AREA_ID`. The second column is `AREA_CODE`,
checked against the Digital Policy Office’s [English District Council. Code](https://www.digitalpolicy.gov.hk/en/our_work/data_governance/policies_standards/interoperability_framework/code_lists/district_council_code_eng/index.html)
(opened through the web reader after a direct challenge). Both columns use local codes. In this proposal the
JSON’s `country` is the install and `regions` lists its 18 members.

[STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py) have the same 52 keys.
Tested `HK`, `CN-HK`, all 18 letters and all 18 complete local codes against **both**. No collisions.
Taking just two characters turns `ILD` into Illinois (`IL`) and Southern (`STH`) into Sha Tin (`ST`).
`HK` fits the address ID and carry-over patterns in [manifest.py](../engine/setup/manifest.py) and
[install.py](../engine/setup/install.py). That does not register it for publication. In HAD’s `REGION`
field `HK` means Hong Kong Island alone, so filtering on it would lose 14 districts.

### Boxes

The [geoBoundaries catalogue](https://www.geoboundaries.org/api/current/gbOpen/ALL/ALL/) (719 records,
233 ADM0) contains no `HKG`. The [HDX package query](https://data.humdata.org/api/3/action/package_search?q=name:cod-ab-*&rows=1000)
(232 results) contains no exact `cod-ab-hkg`. Both opened. Comparing with the
[249 ISO entries](https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/main/data/iso_3166-1.json)
reproduced ten gaps including HK. Coverage inside parent files was **not checked**.

Instead use HAD’s [District boundary](https://data.gov.hk/en-data/dataset/hk-had-json1-hong-kong-administrative-boundaries)
and [District boundary (English / Traditional Chinese) (JSON)](https://www.had.gov.hk/psi/hong-kong-administrative-boundaries/hksar_18_district_boundary.json)
(opened, 796,586 bytes after HTTP decoding, Last-Modified 11 September 2026, SHA-256 `ab2123b5…b788f760`).
The [field specification](https://www.had.gov.hk/datagovhk/dataspec/en/dataspec_district_boundary_en.pdf)
and [CSDI District Boundary metadata](https://portal.csdi.gov.hk/csdi-webpage/metadata/had_rcd_1634523272907_75218/html)
were opened. The latter records a 17 July revision and links a
[versioned GeoJSON ZIP](https://static.csdi.gov.hk/csdi-webpage/download/common/3d8545d17c23ca553c32842d7801c99f0a73727237b681c039054cae5011054b)
(210,045 bytes, `3fea7fd5…4a53e565`, member `c5b28481…53dadeeb`). Its last decimals differ slightly,
but it gives the same membership on all 9,087 trial points. Full digests are in `bbox_source`.

**Measured geometry.** 18 valid single polygons, one exterior each, 18,910 coordinate pairs including closure.
Their union gives one territory-wide polygon **including water**, with 26 interior rings. The gaps are narrow and their apparent areas
depend on how long edges are interpolated. Preserve the rings and original vertices.
These gaps do not establish enclaves. The territory outline here is computed from the official districts. No separate legal SAR polygon
is assumed. The counts below refer to that particular file.

The raw bounds are the extrema of all vertices in longitude, latitude order (degrees). Apply the 0.15°
margin used in [build_packs.py](../packaging/build_packs.py) for `map_sets.state`, then round west and south
down and east and north up to 0.01° for this proposal. The builder itself just adds the margin.

| ID | Code | Name | Traditional Chinese | West, south, east, north | With 0.15° margin |
|---|---|---|---|---|---|
| — | **HK** | **Hong Kong** | **香港** | 113.8171045909, 22.1367275272, 114.5024689878, 22.5683300756 | 113.66, 21.98, 114.66, 22.72 |
| A | CW | Central and Western | 中西區 | 114.1098602267, 22.2520808983, 114.1682002544, 22.2976051419 | 113.95, 22.10, 114.32, 22.45 |
| B | WC | Wan Chai | 灣仔區 | 114.1631563161, 22.2540368616, 114.2071646131, 22.2938674082 | 114.01, 22.10, 114.36, 22.45 |
| C | EST | Eastern | 東區 | 114.1863271305, 22.2457354295, 114.2615988694, 22.3002748985 | 114.03, 22.09, 114.42, 22.46 |
| D | STH | Southern | 南區 | 114.1101052047, 22.1926441003, 114.3090686836, 22.275603753 | 113.96, 22.04, 114.46, 22.43 |
| E | YTM | Yau Tsim Mong | 油尖旺區 | 114.1495089876, 22.2880486111, 114.1868581824, 22.3267741097 | 113.99, 22.13, 114.34, 22.48 |
| F | SSP | Sham Shui Po | 深水埗區 | 114.1303343281, 22.3137530271, 114.1768595712, 22.3486221036 | 113.98, 22.16, 114.33, 22.50 |
| G | KLC | Kowloon City | 九龍城區 | 114.1727251108, 22.2941241259, 114.2193862235, 22.3493265114 | 114.02, 22.14, 114.37, 22.50 |
| H | WTS | Wong Tai Sin | 黃大仙區 | 114.1794524018, 22.3304291113, 114.2240346791, 22.3584094173 | 114.02, 22.18, 114.38, 22.51 |
| J | KT | Kwun Tong | 觀塘區 | 114.2017100489, 22.2822899639, 114.2455757037, 22.3349602813 | 114.05, 22.13, 114.40, 22.49 |
| K | TW | Tsuen Wan | 荃灣區 | 113.9945811232, 22.3125300052, 114.1691947703, 22.4175448507 | 113.84, 22.16, 114.32, 22.57 |
| L | TM | Tuen Mun | 屯門區 | 113.8658643449, 22.3243459666, 114.0661962066, 22.4333959581 | 113.71, 22.17, 114.22, 22.59 |
| M | YL | Yuen Long | 元朗區 | 113.8742174606, 22.3912210296, 114.12790925, 22.5294593886 | 113.72, 22.24, 114.28, 22.68 |
| N | NTH | North | 北區 | 114.0780580712, 22.4656806043, 114.336189552, 22.5683300756 | 113.92, 22.31, 114.49, 22.72 |
| P | TP | Tai Po | 大埔區 | 114.111939778, 22.3936001769, 114.4560373086, 22.5681287049 | 113.96, 22.24, 114.61, 22.72 |
| Q | SK | Sai Kung | 西貢區 | 114.2211204527, 22.1484582588, 114.5024689878, 22.4662263001 | 114.07, 21.99, 114.66, 22.62 |
| R | ST | Sha Tin | 沙田區 | 114.1413093698, 22.34416564, 114.2544441748, 22.4389922221 | 113.99, 22.19, 114.41, 22.59 |
| S | KC | Kwai Tsing | 葵青區 | 114.0724254784, 22.2974776618, 114.1499544213, 22.3845195294 | 113.92, 22.14, 114.30, 22.54 |
| T | ILD | Islands | 離島區 | 113.8171045909, 22.1367275272, 114.3092437251, 22.3246351133 | 113.66, 21.98, 114.46, 22.48 |

### What the outline includes

- **Extent.** The Census and Statistics Department’s [district layer](https://data.gov.hk/en-data/dataset/hk-censtatd-census_geo-table110-02001-csdi/resource/d32a542e-67c4-4d97-830d-1dc607db8765)
  (opened, `Density_2024`, `abd2d27b…0ef7ff79`) gives 113.81722842, 22.13671850, 114.50246899,
  22.56833008. Each edge agrees within 0.00013°. This is another official publication, potentially based on
  shared mapping. [Lands Department - Hong Kong Geographic Data](https://www.landsd.gov.hk/en/resources/mapping-information/hk-geographic-data.html)
  gives a coarser 113°49′–114°31′ E, 22°08′–22°35′ N and 2,754.97 km² including 1,640.40 km² of water
  (opened). The CSDI district area attributes sum to about 2,755.11 km².
- **Lok Ma Chau Loop.** LandsD’s 2023 district table excludes 0.97 km² for the Loop. The
  [2026 election notice](https://www.info.gov.hk/gia/general/202608/25/P2026082500262p.htm) describes the
  change for the 2027 election. [HAD’s record](https://portal.csdi.gov.hk/csdi-webpage/dataset/had_rcd_1634523272907_75218)
  points to the commencement provisions (both opened). The Loop place at 114.0792242, 22.5218602 falls in
  Yuen Long in this file. Using the older census polygons would lose that place and one clinic on the Loop.
  Follow the pinned geometry for coverage, without inferring the legal effective date.
- **Islands.** LandsD’s [January 2026 sheet](https://www.landsd.gov.hk/doc/en/Pamphlet/hk_geographic_data_sheet.pdf)
  counts 261 islands of at least 500 m² apart from Hong Kong Island and Lantau, hence **263 including both**
  (opened, October 2025 mapping). The district polygons run through water, so counting rings would give a different answer.
  Checked LandsD label points for Hong Kong Island, Kowloon, Sha Tin, Lantau, Lamma, Cheung Chau, Peng Chau,
  Po Toi, Crooked Island and Chek Lap Kok inside the union. Ma Wan’s point is in Tsuen Wan, Crooked Island’s
  in North. The OSM trial also retains Tung Ping Chau in Tai Po. A label tests just one point on each island or in each area.
  The other islands and any separate offshore or enclave rights were **not checked**.

## Sources, layer by layer

The JSON lists catalogue titles and the main data endpoints. **D** means DATA.GOV.HK terms, **C** means CSDI terms.
The proposed build uses only OSM under ODbL 1.0. Government sources below are comparisons or later candidates
pending the licence review below. Requests succeeded anonymously without a key unless flagged. HTTP 206 means
only a byte range was read. Counts of OSM tags here are for the unfiltered PBF, before deduplication.

| Layer | US source today | Hong Kong source and publisher | Terms | Checked |
|---|---|---|---|---|
| Terrain | USGS 3DEP | LandsD, [Digital Terrain Model (DTM)](https://data.gov.hk/en-data/dataset/hk-landsd-openmap-5m-grid-dtm) | D | opened ZIP, 28,706,079 bytes, 12,751 × 9,601 at 5 m |
| Water | USGS NHD | OSM contributors, LandsD Digital Topographic Map iB1000, Water Supplies Department Impounding Reservoirs | ODbL, C/D, C | opened 2,866 `natural=water` objects, a zipped FGDB sheet and 17 reservoir polygons with capacity |
| Dams and flood defences | USACE NID | OSM contributors, Drainage Services Department facilities, Civil Engineering and Development Department slopes | ODbL, C/D, C + GEO | opened 91 `waterway=dam` objects, 407 facility points and a slope polygon sample (206) |
| Crops | USDA Cropland Data Layer | Planning Department, Raster Grids on Land Utilization | C | opened 2025 ZIP, `BLU.tif`, 6,375 × 4,800 at 10 m. Broad land use only |
| Buildings | Microsoft US footprints, OSM heights | OSM contributors, LandsD Building and 3D Spatial Data 3D-BIT00 | ODbL, C | opened 119,240 building-tagged ways, 2D and tile index samples (206). Mesh not checked (403) |
| Places | GNIS, Census, OSM | OSM contributors, HAD districts, LandsD Geographic Name | ODbL, D/C, C | opened PBF, polygons and 2,706 name points |
| Roads and base map | OSM | OSM contributors, Transport Department Road Network (2nd Generation) | ODbL, D | opened 187,424 highway ways and a KMZ with 36,650 lines, English and Chinese street fields and `-99` placeholders |
| Addresses | Overture US | Digital Policy Office (DPO), Address Lookup Service | D | opened full bulk ZIP, schema, dictionary and two live lookup examples |
| POIs | OSM | OSM contributors, government services and Hospital Authority below | ODbL, D/C | opened PBF and public feeds. Current access and opening status not checked |

**Limits of the physical layers.** The DTM uses Hong Kong Principal Datum heights. The metadata traces it
to December 2015 orthophotos. Stated accuracy is ±5 m and vegetation, bridges and elevated roads can remain.
Check datum and resampling before using it as ground height. The iB1000 index lists tiles. Only one FGDB sheet
was fetched in full. Reservoirs and streams establish no drinking-water access.

The drainage feed has nine `ID` inflatable dams and 38 `StormPS` stormwater pumping stations. The CSV has
39 `StormPS` and longitude `1114.014858` for Long Bin SPS. Resolve differences before merging. Coverage of
all dams or flood defences is **not checked**. Registered Man-made Slopes give approximate inventory locations.
Do not infer hazard or flood protection. Land use cannot identify the US orchard, vineyard and berry classes.

The Building sample has bilingual names, base and top heights and a null storey count. Only the first 4,096
of 398,357,504 bytes were read. 3D-BIT00 yielded a tile index, then a linked 3DS ZIP returned 403. The
[3D Spatial Data API](https://portal.csdi.gov.hk/csdi-webpage/apidoc/3d-spatial-data-api) (opened) documents
a key even though a tileset JSON request returned 200 without one. A redistributable mesh is **not usable as found**.

### Names, help points and access

The [LandsD Place Name](https://portal.csdi.gov.hk/csdi-webpage/dataset/landsd_rcd_1648571595120_89752)
geometry needs a join on `GEO_NAME_ID` to table 1000. All 2,706 points matched, with 2,706 official names
(2,702 bilingual) and 120 aliases. For example, `中環` is “Central District” there and “Central” in OSM.

| Additional source | What was opened without a key | What to keep separate |
|---|---|---|
| Agriculture, Fisheries and Conservation Department, Country Parks (C) | opened 25 bilingual points | Park labels do not establish entrances or boundaries. |
| HAD, Temporary cold shelters and Temporary heat shelters (D/C) | opened 18 cold and 19 heat points and CSVs. Only 15 cold venue names agree after case and outer-space normalization, all 19 heat names agree | Check dates and sites. Never infer activation from a list or equate an OSM shelter with an open centre. |
| Fire Services Department (FSD), Fire Station and Ambulance Depot (C) | opened 95 and 45 points | Retain distinct services at shared sites. |
| Hospital Authority Hospital/Institution List (C) | opened 44 points on CSDI. Direct hospital and specialist clinic JSON not checked (403) | No dedicated A&E field. Check Hospital Authority rights separately. Blocked copies are not usable as found. |
| FSD, [Location of Automated External Defibrillator (AED)](https://data.gov.hk/en-data/dataset/hk-fsd-fsd1-fsdaedapi) (D) | opened English and Traditional Chinese CSVs, 4,830 rows each, 4,340 distinct coordinate pairs including zero | Preserve location within building, hours, access and who may operate the device. No stable row ID seen. |

Of the English AED records, 4,826 pass the district test. One is at (0,0) and three are at border facilities.
Only 3,308 have `Yes / Anyone / Anyone` for use, operation and access. These fields cannot be represented by
a single `poi` name. The OSM PBF has 233 `emergency=defibrillator` nodes, all inside, and 3,423
`amenity=shelter` objects. The current builder has no AED class. It filters shelter types, retaining weather
shelters, basic huts and named untyped shelters, and also maps some tourism huts to shelter.

## How addresses are written

[Hongkong Post’s Local Bulk Mail Service Posting Guide](https://webapp.hongkongpost.hk/filemanager/common/sending_mail/local/local_bulk/lbm_booklet_eng.pdf#page=11)
(printed p. 10, opened through the web reader, direct HTTP 403) and the
[UPU addressing sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/hkgEn.pdf)
(opened) give the order. The bilingual letterhead in [LC Paper CB(1)680/2022(01)](https://www.legco.gov.hk/yr2022/english/hc/sub_com/hs01/papers/hs01cb1-680-1-e.pdf)
(opened) illustrates both.

- **English** generally runs from the smallest unit outwards. For example, `20/F, West Wing, Central Government
  Offices, 2 Tim Mei Avenue, Tamar, Hong Kong`. Keep flat, floor, tower or block, building and estate where given,
  number before street, then locality and Hong Kong, Kowloon or New Territories.
- **Traditional Chinese** generally reverses that order. The same example is `香港添馬添美道二號政府總部西翼二十樓`.
  Street name precedes number and `號`. Allow Chinese numerals, `座` for block, `樓` for floor and `室` for flat.
  Preserve the source characters, punctuation, diacritics and paired names. Romanisation and word breaks vary.
- **No domestic postcode.** Leave it empty. The [UPU’s General Addressing Issues](https://www.upu.int/UPU/media/upu/documents/PostCode/General-Addressing-Issues.pdf#page=3)
  (opened) lists `999077` specifically for mail from CHN to HKG. It cannot identify a district or premises.

### What the address file actually contains

DPO’s [Address Lookup Service](https://data.gov.hk/en-data/dataset/hk-dpo-als_01-als) lists
[Addresses from Address Lookup Service](https://data.gov.hk/en-data/dataset/hk-dpo-als_01-als/resource/92eed8bd-9e6f-4aac-9c9a-5ea6f5dbb4b8)
(monthly, resource updated 21 November 2026). Opened the [ZIP](https://www.als.gov.hk/data/ALS-GeoJSON.zip)
(20,775,132 bytes, `44e0e24c…a419ed51`), [schema](https://www.als.gov.hk/docs/als-geojson.schema.json)
and [dictionary](https://www.als.gov.hk/docs/Data_Dictionary_for_ALS_EN.pdf). The two online lookups recorded
in the JSON returned Central Government Offices / 政府總部. Only bulk input would suit an offline builder.

- All 183,984 features have both English and Chinese premises objects and type `Point`. Three lack coordinates,
  one each in Islands, Sha Tin and Yuen Long. This leaves 183,981 rows and **154,397 distinct WGS84 pairs**.
  Do not replace missing coordinates with zero or read the parallel HK1980 grid as degrees.
- The 18 district members have 182,274 rows. All 182,271 located rows pass the union. For **212**, the district
  label and point-in-polygon assignment differ, including 71 labelled Yuen Long in North. Keep both values for
  review. The portal does not promise complete coverage.
- 83,960 rows have English street and starting number. 7,432 street starting numbers contain letters and
  6,204 rows have ranges. A further **94,738** have a village and number without a named street, such as
  `63 Heung Yuen Wai, Ta Kwu Ling` / `打鼓嶺香園圍63號`. The remaining 3,576 have neither combination.
  Preserve `14A Belcher's Street` / `卑路乍街14A號` and both ends of `405–406 Victoria Road`.
- The 19th member adds 1,710 public rental housing features. Its 1,646 distinct `CsuId` values all occur
  in the districts. 1,676 features have nested floor/unit entries. Join this detail without appending duplicate
  premises or inferring units elsewhere. In district files 159,444 distinct `CsuId` and 154,469 distinct
  `GeoAddress` values serve different purposes. Keep aliases. Hankow Centre alone has four street addresses.
- The archive has `1 Queen's Road Central` / `皇后大道中1號` at 114.15948, 22.28009. Its administrative
  district is `中西區`. A search for `香港中環皇后大道中1號` also needs the locality `中環`.

### What search does now

Called [address_search.py](../engine/address_search.py) at `2ec41fb`. These are parser tests with no
address index installed. They measure routing and normalization, not geocoding accuracy.

| Query | Measured reading |
|---|---|
| `香港中環皇后大道中1號` | `normalize` leaves `1`. Neither address order matches. `九龍尖沙咀` and `新界沙田` normalize to empty. |
| `1 皇后大道中` | Number-first test passes, but `_parts` has no street words. |
| `1 Queen’s Road Central` | Number `1`, words `queen s rd central`. `1, Queen's Road Central` fails the number-first test. `Café` becomes `caf`. |
| `1A Nathan Road, Tsim Sha Tsui` and `1-3 Nathan Road` | US parser keeps `1A` and `1-3` as single numbers. No expansion of ranges. Trailing `HK` would remain a word. |
| `Flat A, 12/F, Tower 2, 1 Queen's Road Central` | German parser takes `1` as house number, `flat a 12 f tower 2` as street and the actual street as qualifier. |

`find_addresses` dispatches to `us` and `de-1` indexes. Neither provides an HK rule.
[build_addresses.py](../tools/build_addresses.py) filters for US records with a number and street,
takes five postcode characters and shortens the state to two letters. A later HK index would need both scripts,
village and building aliases, optional units, and a way to search without guessing a ZIP or state.

**Place search is different.** The builder stores `name` plus at most one different local name in `detail`,
preferring `name:zh`, then `name:zh-Hans`, `name:zh-Hant` and `name:en` before other fallbacks.
2,607 of 2,955 stored names contain both Han and ASCII letters. The table counts matching rows in
`place_fts` (`unicode61`, quoted prefix per token joined by AND), before ranking or deduplication.
For rank, ran [server.py](../server.py)’s `places` and word grouping functions in isolation against this file,
without home bias, water, national features or address indexes. The installed app was **not checked**.

| English | Hits | Traditional Chinese | Hits | Rank of intended place, English / Chinese |
|---|---:|---|---:|---|
| Central | 8 | 中環 | 1 | 1 / 1 |
| Tsim Sha Tsui | 3 | 尖沙咀 | 3 | 1 / 1 |
| Sha Tin | 16 | 沙田 | 11 | 1 / 1 |
| Causeway Bay | 3 | 銅鑼灣 | 5 | 1 / 2 |
| Wan Chai | 10 | 灣仔 | 6 | 2 / 3 |
| Mong Kok | 1 | 旺角 | 1 | 1 / 1 |
| Tsuen Wan | 36 | 荃灣 | 6 | 1 / 1 |
| Tuen Mun | 11 | 屯門 | 11 | 1 / 1 |
| Lantau | 1 | 大嶼山 | 1 | 1 / 1 |

`Wan Chai` also matches `Chai Wan`, which came first. `灣仔` brought back two Wan Tsai entries first.
`銅鑼灣` found Tung Lo Wan before Causeway Bay. `Shatin`, `Mongkok`, `Wanchai`, `Tsimshatsui`,
`九龍尖沙咀`, `新界沙田` and both forms of the Queen’s Road address above returned no place.
`New Territories` has zero full matches but dropping one word returns unrelated “New” results.
`Hong Kong Island` has 41 candidates because every detail includes “Hong Kong”. `香港島` has one.
An alias and token-order test belongs in a later search change.

## Licences and attribution

- **[Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** (opened, §§4.2–4.6).
  [Geofabrik](https://www.geofabrik.de/en/data/download.html), [OpenStreetMap](https://www.openstreetmap.org/copyright)
  and the [OSMF attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  were opened. Use “© OpenStreetMap contributors. Data available under the Open Database License (ODbL) 1.0.”
  Make credit visible on the map. Include the copyright URL, the licence or URI in the database and documentation,
  preserve notices and offer the derivative database or sufficient changes in machine-readable form.
  **Share-alike applies to the derivative database.**
- **D — [Terms and Conditions | DATA.GOV.HK](https://data.gov.hk/en/terms-and-conditions)** (opened, v1.2,
  26 May 2025). §3 allows free download, reproduction and distribution for commercial and non-commercial use.
  Identify the source, credit the Government, relevant organisations and DATA.GOV.HK, and acknowledge ownership
  on all copies. Users indemnify them against infringement claims and associated losses. The
  [FAQ](https://data.gov.hk/en/faq) (opened, Q4–5) excludes resale of the data and says no fees or royalties
  are collected. Related sites can have additional terms. No fixed sentence, express share-alike or explicit
  general adaptation grant found. Proposed ALS credit, substituting the actual provider for other datasets,
  is “Source data from the Government of the Hong Kong Special Administrative Region and Digital Policy Office
  via DATA.GOV.HK. Intellectual property rights in the source data and copies belong to the Government and
  the relevant organisations.”
- **C — [CSDI Terms and Conditions of Use](https://portal.csdi.gov.hk/csdi-webpage/doc/TNC)** and
  [FAQ](https://portal.csdi.gov.hk/csdi-webpage/info/FAQ) (opened). Similar free commercial and non-commercial
  reproduction and distribution, source, ownership and indemnity obligations. Show “Common Spatial Data
  Infrastructure (CSDI) Portal” legibly, identify the Government and provider, acknowledge IP ownership on
  copies and link the terms. No express share-alike found. The FAQ discusses rendering. Permission to pass on
  transformed databases under another licence remains unclear.
- **[GEO terms](https://www.ginfo.cedd.gov.hk/GEOOpenData/Disclaimer_en.html)** (opened, §10) specify
  original format, source and Government ownership acknowledgement and indemnity. No express share-alike found.
  Slopes are **not usable as found** for a converted SQLite layer.

**Decision for the pilot.** Treat ALS and the other government layers as **not usable as found for a
redistributable adapted database** pending review of modification, resale, indemnity, third-party rights
and downstream compatibility. This also applies to the imagery-derived land-use layer. Keep the official
polygons as a separate verification input. Do not copy government geometry or name tables into OSM output.

## Suggested first pilot build

Build **HK places and help points only**, after the maintainers agree on coverage. Pin the
[Geofabrik Hong Kong extract](https://download.geofabrik.de/asia/china/hong-kong/)
and [dated PBF](https://download.geofabrik.de/asia/china/hong-kong/hong-kong-261228.osm.pbf)
(opened, 38,136,986 bytes, data through 28 December 2026 at 21:21:02 UTC, SHA-256 `8baa63d0…ef7e44e1`).
Keep a hash-checked copy because daily files rotate. Use the full HAD and CSDI digests in the JSON as checks.
The [China listing](https://download.geofabrik.de/asia/china/) also offers Guangdong with Hong Kong and Macau
(opened). There is no need to process that larger extract.

The unmodified [regional builder](../tools/build_places_region.py) ran with the pinned bytes under the
local filename `hk.osm.pbf`, no box, and an empty output directory, using Python 3.13.13 and pyosmium 4.4.0.
From the repository root, set `INPUT` to the PBF directory and `OUTPUT` to a new scratch directory.

```sh
python -B tools/build_places_region.py "$INPUT/hk.osm.pbf" --region "Hong Kong" --out "$OUTPUT"
```

| File | Uncut rows | Inside mask | Uncut bytes | Rebuilt bytes |
|---|---:|---:|---:|---:|
| `places.sqlite` | 2,955 | 2,955 | 700,416 | 700,416 |
| `national.sqlite` (POIs only) | 6,132 | 6,118 | 811,008 | 811,008 |

The scratch pass tested stored coordinates, including the builder’s largest-outer-ring centroids, against
all 18 HAD polygons with edges included. GEOS checked the union counts. Reinserted the retained rows in ID
order into fresh builder schemas and rebuilt FTS. Integrity checks passed. SQLite 3.50.4 still allocated
171 and 198 pages of 4,096 bytes. These are uncompressed databases, about 1.44 MiB combined. A POI-only
`national.sqlite` lacks `feat` and `feat_idx`. Do not substitute it for a full base map.

**Cut and regression checks for the builder.**

1. Assemble Hong Kong OSM relation `20044132` v8 from the pinned PBF. Its 80 outer ways close into one
   1,314-point ring. It classifies every trial row exactly as HAD does. Reject incomplete rings and compare
   membership again on refresh. Relation `913110` has the ISO tag but 33 missing way members in this PBF.
2. Reject the 14 outside POIs. Both raw and padded boxes keep all 14. Eleven cluster around Shenzhen Bay
   and three along the northern border. They include Shenzhen Bay Police Station and Fire Station. This is
   a geographic cut. Service jurisdiction is a separate question. The Transport Department’s
   [Access to Shenzhen Bay Port](https://www.td.gov.hk/en/transport_in_hong_kong/land_based_cross_boundary_transport/access_to_shenzhen_bay_port/)
   describes the Hong Kong Port Area there (opened). Retain the Loop and outlying-island controls above.
3. [Macau’s extract polygon](https://download.geofabrik.de/asia/china/macau/macau.poly) (opened) ends at
   113.6325° E, west of even the padded box. No output point reaches it. `Shenzhen`, `深圳`, `Macao` and
   `Macau` returned no place. `澳門` found `澳門村 O Mun Village` in Sai Kung. Never exclude by name.
4. Check the retained counts, including 65 hospitals, 330 clinics, 97 fire stations, 41 ambulance stations,
   124 police, 324 drinking-water points and 218 shelters. 1,728 help points have no name. Test bilingual
   hits and known misses without promising that every class is drawn or every service is available.

Leave street rendering, routing, other physical layers, official service imports, address indexes, ranking
changes, Setup and publication outside the first builder change. No network request belongs in the app.
