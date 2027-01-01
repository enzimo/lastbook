# A proposal for a detailed map of Zambia

This proposal is for discussion. The maintainers have yet to decide what to build. It follows
[MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and the [UAE](REGIONS-AE.md) and
[Netherlands](REGIONS-NL.md) proposals. [The companion JSON](regions-zm-proposed.json) holds the
source records, full hashes and boxes. No code reads it. Nothing here ships or changes the app.

## How things were checked

On **29 December 2026 UTC**, AI assistants read the publishers’ pages, licences and anonymous API
responses and ran local checks against `2ec41fb`. **Opened** means we read the page, file or API
response itself. **Search only** means we saw a snippet but could not read the page. **Not checked**
identifies evidence still missing. Counts marked **measured** refer to the specific files below.
There was no field survey or test in the installed app.

- **Start with one countrywide place finder, `ZM`.** Ten padded province boxes would store
  3,037 rows for the same 1,741 places. The countrywide finder and help points together took 1,863,680 bytes.
- **GRID3 is worth a separate trial.** Its service has 103,738 points. The description counts 103,517.
  The extra 221 carry an OpenStreetMap source label. Most of the file comes from 2010 census mapping.
- **A province label needs a date.** HDX puts Chirundu district in Lusaka and GRID3 puts it in Southern.
  A national finder can retain both sources’ labels without using either to exclude places.
- **Five digits are ambiguous.** ZamPost uses `10101` in a Lusaka example. The current search reads
  `10101 Lusaka` as a house number followed by a street, and a final `10101` on a numbered street as a US ZIP.

## What a region is

The [Zambia Statistics Agency’s national projections report](https://www.zamstats.gov.zm/storage/files/2026/03/National-Projections-2023-2047.pdf)
(§1.2, **opened**) lists ten provinces and 116 districts. Provinces are the first administrative level.
Keep the ten province boxes as alternatives for a future detailed map. The **`ZM` recommendation is strongest
for names and help points**. The full Geofabrik download was 252,805,253 bytes. An all-layer build would also
have to handle over five million closed building ways and large rasters. Measure those outputs before
choosing the final split.

### Codes

The [PCGN Zambia factfile](https://www.ecoi.net/en/file/local/2136787/Zambia_Toponymic_Factfile.pdf)
(p. 3), [GeoNames](https://www.geonames.org/ZM/administrative-division-zambia.html), geoBoundaries
`shapeISO` and OSM `ISO3166-2` relations agree on the ten name/code pairs below (**opened**).
[ISO itself](https://www.iso.org/obp/ui/en/#iso:code:3166:ZM) returned HTTP 403 (**not checked**).

We compared `ZM`, every `ZM-01` through `ZM-10` and the suffixes `01` through `10` with both the 52
[STATE_CODES](../engine/address_search.py) and the 52 [NAMES](../packaging/state_maps.py) keys.
No matches. Keep the prefix and leading zero. HDX’s `ZMB.005` and GRID3’s `105` refer to Lusaka,
whose ISO code is **`ZM-09`**. `ZM-05` is Northern.

Both forms fit the map ID pattern in [manifest.py](../engine/setup/manifest.py). Only `ZM` fits its
two-letter address-index rule and [install.py](../engine/setup/install.py)’s index carry-over pattern.
This does not register Zambia with Setup or the map publisher.

### Boxes

We used every coordinate in the [geoBoundaries gbOpen ZMB ADM1](https://www.geoboundaries.org/api/current/gbOpen/ZMB/ADM1/)
[full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/ZMB/ADM1/geoBoundaries-ZMB-ADM1.geojson)
(**opened**, `ZMB-ADM1-6923714`, Zambia Data Hub, represents 2020, source updated 19 January 2023,
built 2 November 2026, 9,367,596 bytes, SHA-256 `834e08c0…c50672d9`). We counted 216,554 coordinate
pairs including ring closures. The API’s vertex summary differs. Each feature is one valid polygon
without holes. The national row counts those ten input polygons before dissolving them.

Boxes run west, south, east, north in degrees. The table shows raw extrema to six decimals. The JSON
preserves the source precision. We applied the 0.15° margin from
[`map_sets.state`’s builder](../packaging/build_packs.py) to the unrounded numbers, then rounded west
and south down and east and north up to 0.01°. That last rounding step is for this proposal.

| Code | Name | Polygons | Raw box | With 0.15° margin | Places in padded box | Of those, inside polygon |
|---|---|---:|---|---|---:|---:|
| `ZM` | Zambia | 10 | 21.996207, -18.077374, 33.709698, -8.271976 | 21.84, -18.23, 33.86, -8.12 | 1,741 | 1,663 |
| `ZM-01` | Western | 1 | 21.997724, -17.638073, 25.596938, -13.714020 | 21.84, -17.79, 25.75, -13.56 | 156 | 139 |
| `ZM-02` | Central | 1 | 25.218135, -16.564482, 31.436522, -12.002326 | 25.06, -16.72, 31.59, -11.85 | 541 | 135 |
| `ZM-03` | Eastern | 1 | 29.978338, -14.997935, 33.549582, -11.575190 | 29.82, -15.15, 33.70, -11.42 | 688 | 609 |
| `ZM-04` | Luapula | 1 | 28.380006, -12.460230, 30.469145, -8.378273 | 28.23, -12.62, 30.62, -8.22 | 170 | 90 |
| `ZM-05` | Northern | 1 | 29.080049, -11.506289, 32.356412, -8.271976 | 28.93, -11.66, 32.51, -8.12 | 221 | 130 |
| `ZM-06` | North-Western | 1 | 21.996207, -14.733354, 27.628904, -10.887875 | 21.84, -14.89, 27.78, -10.73 | 185 | 104 |
| `ZM-07` | Southern | 1 | 24.971578, -18.077374, 28.856946, -15.469754 | 24.82, -18.23, 29.01, -15.31 | 322 | 138 |
| `ZM-08` | Copperbelt | 1 | 26.779438, -13.936393, 29.072643, -12.221676 | 26.62, -14.09, 29.23, -12.07 | 112 | 97 |
| `ZM-09` | Lusaka | 1 | 27.769137, -16.310610, 30.422444, -14.642745 | 27.61, -16.47, 30.58, -14.49 | 196 | 119 |
| `ZM-10` | Muchinga | 1 | 29.780194, -13.435007, 33.709698, -9.056073 | 29.63, -13.59, 33.86, -8.90 | 446 | 102 |

**Measured overlap.** Of 45 province pairs, 19 have overlapping rectangles before padding and 21
afterwards, counting only intersections with positive area. Central’s padded box contains the whole
Lusaka box. Selecting the ten padded boxes separately would repeat 1,048 distinct place
rows and 17,489 distinct help points, giving 3,037 and 52,148 copies respectively. Of the national
rows, 78 places and 33 help points fall outside all ten polygons. Review these as possible border
spill or differences between sources. Counts use the national SQLite coordinates, including the builder’s representative
points for areas. A box alone cannot assign a province.

### Where the boundaries differ

- [HDX’s Zambia COD-AB](https://data.humdata.org/dataset/cod-ab-zmb) (**opened**) gives
  `21.994958, -18.079470, 33.705700, -8.192248` from both ADM0 and all ten ADM1 geometries.
  Its northern edge extends 0.07973° farther north. The other edges differ by less than 0.004°.
  The padded national box covers both extents. GRID3’s 116 district shapes give the same outer
  limits as geoBoundaries to six decimals. These distributions may share source material.
- **Chirundu.** HDX’s November 2020 boundaries have seven Lusaka districts. The
  [GRID3 district export](https://www.arcgis.com/sharing/rest/content/items/d27357c640394f11943316e36cebaba3?f=json)
  (**opened**) has six and puts Chirundu in Southern. Lusaka’s southern edge moves from −16.31061°
  in HDX and geoBoundaries to −15.97025° in GRID3. The 0.34036° difference exceeds the margin. The
  [National Assembly](https://www.parliament.gov.zm/node/1130) lists the constituency in Southern
  (**opened**). The [province](https://www.sou.gov.zm/?page_id=1110) and
  [council](https://www.chirunducouncil.gov.zm/?page_id=1239) pages were **search only**. Keep the layer vintage with
  the label. The current legal district line was **not checked**.
- **Borders and water.** Zambia is landlocked with eight neighbours. There are no separate overseas
  pieces, exclaves or enclosed foreign polygons represented in this file. The rectangle spans part
  of the Democratic Republic of the Congo between Zambia’s western and eastern provinces. Lake Mweru,
  Lake Tanganyika and Lake Kariba cross borders (PCGN, **opened**). A rectangle can take in foreign
  points and a country extract can omit the far shore. These extents make no claim about jurisdiction.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). **OSM** means OpenStreetMap contributors via
[Geofabrik’s Zambia page](https://download.geofabrik.de/africa/zambia/index.html) (**opened**). Its
[dated PBF](https://download.geofabrik.de/africa/zambia/zambia-261228.osm.pbf) was available without
an account or key. Its header gives 28 December 2026 at 21:21:02 UTC. The tag counts below are over
the **whole extract**. They count objects, which can include several objects for one site, border
spill and incomplete features. The two SQLite trials below use the padded boxes.

| Layer | US source today | Zambia source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus GLO-30](https://registry.opendata.aws/copernicus-dem/), EU / ESA and Airbus, 2021 AWS release | WorldDEM-30 | **opened** · anonymous S3 list and Lusaka-area tile. Data Space portal requires registration |
| Water (`water.sqlite`) | USGS NHD | OSM river lines and water areas | ODbL 1.0 | **opened** · public PBF, 3,616 river and 49,759 stream tags, 11,733 `natural=water` |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dam walls, weirs and reservoirs | ODbL 1.0 | **opened** · public PBF, 1,478 `waterway=dam`, 221 weirs, 1,925 `water=reservoir` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium | CC BY 4.0 | **opened** · anonymous S3 list and tile, 10 m land cover only |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM outlines plus explicit height or levels | ODbL 1.0 | **opened** · public PBF, 5,477,079 closed `building` ways excluding `no`, 97 with `height`, 39,071 with levels |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM first, then evaluate [GRID3 settlements](https://www.arcgis.com/sharing/rest/content/items/a0293a6e84c143298227518eb3418d23?f=json) separately | ODbL 1.0 / CC BY 4.0 with OSM inputs | **opened** · public PBF and all 104 API pages, no key |
| Roads and base map | OSM | OSM roads, tracks and paths | ODbL 1.0 | **opened** · public PBF, 404,114 ways with `highway`. Routing and road condition **not checked** |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [Overture Maps Foundation](https://docs.overturemaps.org/guides/addresses/) omits Zambia. OSM tags for research only | No ZM source listed by Overture. OSM under ODbL 1.0 | **opened** · 41-country guide, [attribution](https://docs.overturemaps.org/attribution/) and PBF. Parquet rows **not checked** |
| Help points (`poi` in `national.sqlite`) | OSM | OSM plus a separate [GRID3 health](https://www.arcgis.com/sharing/rest/content/items/f523a78b0e2b4c6a8719ef05a165ab4e?f=json) comparison | ODbL 1.0 / CC BY 4.0 | **opened** · public PBF, both health API pages and Columbia archive, no key |

### Water, terrain and building limits

The [Zambezi River Authority](https://zambezira.org/hydro-electric-schemes/kariba-hes) locates Kariba on
the Zambezi. [ZESCO’s 2025 Integrated Report](https://www.zesco.co.zm/assets/documents/annual_reports/2025_ZESCO_Integrated_Report_Digital.pdf)
(PDF p. 17) describes three Kafue reservoirs (**opened**, both for context only). We found these OSM
relations in the extract. Keep the impoundment and the structure separate.

| System | Dam relation | Water-area relation |
|---|---:|---|
| Kariba | 18274317 | 318675, Lake Kariba, tagged `water=lake` |
| Itezhi-Tezhi | 11879885 | 318660, Lake Itezhi-Tezhi |
| Kafue Gorge Upper | 12559354 | 7280449, Kafue Gorge Dam |
| Kafue Gorge Lower | 12559284 | 11856931, Kafue Gorge Lower Dam |

Filtering for reservoirs alone would miss Lake Kariba. The two `man_made=dyke` and 25
`man_made=embankment` objects are no measure of flood protection. No national engineering inventory
was verified. These features say nothing about drinking water, access, structural condition or flood risk.

The [GLO-30 list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) contains all 143 one-degree
cells for the padded box. The S16 E028 sample was 38,973,243 bytes. This surface model includes roofs
and canopy. The [WorldCover listing](https://esa-worldcover.s3.eu-central-1.amazonaws.com/?list-type=2&prefix=v200/2021/map/ESA_WorldCover_10m_2021_v200_S)
covers 25 three-degree tiles, 3,255,420,831 input bytes including neighbouring land. S18 E027 was
161,671,883 bytes. Both samples were downloaded and their TIFF headers read. Other pixels were **not checked**. The [product manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf)
(table 3, **opened**) puts annual cropland in class 40 and woody perennial crops with trees or shrubs.
It cannot supply the US orchard, vineyard and berry categories. The building count also needs a geometry
check and multipolygon handling before estimating installed bytes.

### How GRID3 compares with the OSM finder

The [settlement layer](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/ArcGIS/rest/services/GRID3_Zambia_Operational_Settlement_Points_and_Names_Version01/FeatureServer/0)
belongs to a 2020 beta item. Its data were last edited on 23 March 2022 and the item on 5 June 2024. The
[public count](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/ArcGIS/rest/services/GRID3_Zambia_Operational_Settlement_Points_and_Names_Version01/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json)
and a full read ordered by `FID` agree (**opened**, 1,000 per page).

| Source and vintage in rows | Points |
|---|---:|
| ZamStats 2010 census cartography | 91,523 |
| MWDSEP sanitation programme, 2017–18 | 11,994 |
| Subtotal matching layer description | 103,517 |
| OpenStreetMap, year unknown | 221 |
| **Live total** | **103,738** |

The 103,738 distinct `GlobalID` values and point locations cover 116 province/district label pairs.
Only 66,059 rows are typed Village. Another 34,899 are Unclassified and 2,780 Traditional Leader.
Keep `Source`, `Status`, `Data_year`, `Orig_Name`, `Name`, `Alt1_Name`, `Type`, province and district
codes with the geometry. Some names derive from headmen. Trimming whitespace leaves 76,175 distinct
names. Only 1,304 rows have a nonblank alternative name, with 844 distinct values.
The item disclaims accuracy and gives no numerical
positional tolerance. The precision of `LAT` and `LONG` cannot establish it. Two hundred points fall
outside all ten polygons. All are inside the national margin. Review those cases before assigning a province.

**Measured comparison.** The OSM finder has 1,741 rows, including 1,170 villages, and 1,640 distinct
names. We matched trimmed, case-folded primary names and measured great-circle distance. Within
1 km, 183 OSM rows matched 182 GRID3 rows in 184 pairs. Removing the OSM-labelled GRID3 rows
left just 46 pairs, compared with 28 at 250 m and 68 at 5 km. A name match alone can conflate
villages. A distance threshold can miss a displaced settlement. Neither establishes identity.
Keep the 221 OSM-sourced points apart
until their provenance and licence obligations are resolved. No GRID3 points went into the OSM trials.

A separate scratch SQLite file with all 103,738 GRID3 rows took **17,698,816 bytes**. It used the
existing place schema, unique index and FTS rebuild, with type as kind and alternate name, district
and province in detail. It omitted provenance fields needed for distribution. This measures the
cost of indexing the names alone.

### Help points

The country trial kept 283 hospitals, 1,344 clinics, 137 pharmacies, 153 police, 10 fire stations,
one ambulance station, nine shelters, 428 fuel points, 625 drinking-water tags and 772 water points,
among other classes. These are mapped tags. No opening hours, current services, ambulance
availability, safe water or emergency refuge were verified. The builder drops explicitly tagged
public-transport shelters but keeps named shelters without a type. It keeps unnamed help points
and reclassifies `amenity=drinking_water` with `drinking_water=no` as `water_point`. Its classes do not include
defibrillators. A separate raw scan returned **zero** `emergency=defibrillator` objects. The actual
number of AEDs and availability of a national register are **not checked**.

**The builder drops access restrictions.** Of the 18,435 stored points, 12,769 are toilets. Matching the 11,812 toilet
nodes by exact name and coordinates to SQLite found 136 with `access=private` and 14 with
`access=customers`. Do not present the class as public facilities.
Review access before adding the POI table to a pilot.

[GRID3’s health service](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/GRID3_ZMB_HealthFac_v01beta/FeatureServer/0)
(**opened**) returned 2,798 distinct IDs with geometry. The 2020 beta draws on 416 ZamStats rows from
2010 and 2,382 Ministry of Health rows marked 2017–18, received in 2019. Data edits date to January
2022 and the item edit to September 2025. Filter by `Type` before `SubType`. There are 2,605 health
facilities, including 131 hospitals, and 193 related infrastructure points including compounds and wells.
The [August 2020 Columbia release](https://doi.org/10.7916/d8-xksb-0t02) (**opened**) has 3,098 rows.
All live IDs occur there. Its 300 extra IDs are labelled OSG. Why they differ is **not checked**.
Choose one version and retain its credits. Neither identifies verified emergency departments.

## How addresses are written

The [UPU’s Zambia sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/zmbEn.pdf)
(January 2013, **opened**) gives an addressee, optional flat or door and building, premise number
and street, sub-locality, locality with postcode, then country. Preserve the following distinctions.

- A flat such as `23A` and a building at `456 8th Street` have different numbers. Keep the letter,
  plot or stand, section and street reference such as “off” as written. Historical
  [ZamStats instructions](https://www.zamstats.gov.zm/storage/files/2023/12/Census-of-Population-and-Housing-part-2-1980.pdf)
  (§§21–23, **opened**) distinguish stand, plot, house and flat.
- Mupambe Township and Mandevu Compound are sub-localities. Rural examples include a village
  and chief. P.O. boxes, private bags and postal agencies route mail. Do not put a house pin there.
- [UPU General Addressing Issues](https://www.upu.int/UPU/media/upu/documents/PostCode/General-Addressing-Issues.pdf)
  (August 2026, printed pp. 1–2 and 11, **opened**) lists Zambia among countries requiring
  **five numeric digits**. The older sheet says to put them on the left but prints examples on
  the right and warned of pending assignments. [ZamPost](https://www.zampost.com.zm/letter-post)
  (**opened**, page module) uses `10101` for a Lusaka sender and asks for a code when known.
  [Parliament in 2013](https://www.parliament.gov.zm/node/609) described that number as a proposal at
  the time. [Zambia’s 2025 UNGEGN report](https://unstats.un.org/unsd/ungegn/sessions/4th_session_2025/documents/GEGN.2_2025_119_CRP119_item4c.pdf)
  separates premise numbering and postcode assignment (both **opened**). Accept either order and
  missing values in the data. A current allocation table was **not checked**. Do not infer location
  or give all Lusaka premises one code.

**Measured in the extract.** Of 20,784 objects with `addr:housenumber`, 16,888 also have `addr:street`
and just 241 have both plus `addr:postcode`. Among the 16,888, city is absent on 16,384. Three case
variants of “Makeni Villa” account for 3,779 street values. Avoid extrapolating from these to the whole country.
House numbers include `76/63`, `70A` and `Plot 5977`. Of 560 postcode tags, 495 say `10101`, including
323 with city exactly “Lusaka”, 13 “Chipata” and 12 “Livingstone”. These tags cannot establish an official
postal allocation.

### Languages and search

English is official. Keep Bemba, Nyanja, Tonga and Lozi spellings where supplied
([ZamStats, chapter 10](https://www.zamstats.gov.zm/storage/files/2025/08/2022-Census-National-Analytical-Report.pdf)
and PCGN, **opened**). Preserve Unicode for display and index folded forms separately.
[UNGEGN Bulletin 62](https://unstats.un.org/unsd/ungegn/pubs/Bulletin/UNGEGN_bulletin_no.62_updated.pdf)
(p. 34, **opened**) records Kapila for Rhodes Park in Lusaka and “C” for two possible avenues
in Luanshya. Keep locality with aliases. An alias need not be a translation.

[The place builder](../tools/build_places_region.py) keeps `name` and tries one secondary name from
Chinese variants, English, Russian, Spanish, French and Arabic. It skips `alt_name`, `loc_name`
and separate regional-language tags. Among 1,777 objects with both `place` and `name`, we found one
`name:ny` (Zambia itself) and no `name:bem`, `name:nya`, `name:toi` or `name:loz`. The ten OSM
province relations give English names. The JSON leaves other province translations unverified.

**Measured against [address_search.py](../engine/address_search.py) and read in
[server.py](../server.py)** at `2ec41fb`. These test strings illustrate parsing. They make no
claim about an actual US ZIP assignment.

| Input | Current result |
|---|---|
| `10101` | Stays a place query. This finder does not add a postcode gazetteer. |
| `10101 Lusaka` | US house `10101`, street `lusaka`. Even an empty address result returns early unless a German index knows the postcode and locality. |
| `Lusaka 10101` | German order sees house `10101` on street `lusaka`. Place fallback on a miss. |
| `12A Cairo Road Lusaka 10101` | US house `12A`, words `cairo rd lusaka`, final digits used as a ZIP filter. |
| `Plot 12A Cairo Road, Lusaka` or `Stand 2/6, Kanyama` | Fail the US number-first test. German parsing takes `12A` on “plot” or `6` on “stand 2”. |
| `12/4 Cairo Road` or `12A, Cairo Road` | Neither passes the US test. It requires whitespace after the initial number token. |
| `Ikoña` | US normalization splits the word into `iko a`. The place index’s Unicode tokenizer finds `Ikoña` from `Ikona`. |

Only `us` (also the default) and `de-1` index rules are searched.
[build_addresses.py](../tools/build_addresses.py) keeps `country = 'US'` even with a box,
requires both number and street, keeps two region characters and five postcode characters, and
has no unit column. A later Zambian index would need its own parsing, locality qualifiers and
country context before US ZIP matching. No open, nationwide premise file was verified.

## Licences and attribution

- **[OpenStreetMap](https://www.openstreetmap.org/copyright/en), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
  (opened, database share-alike).** Use “© OpenStreetMap contributors” and identify the ODbL.
  Follow the [OSMF attribution guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  (**opened**) on the map. Carry notices and licence text or URL with the database and documentation.
  Offer a publicly used derivative database under the ODbL, with machine-readable access to it
  or the full changes as in §§4.4–4.6.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) (opened, no share-alike).**
  Retain designated credits, copyright, source and licence links and supplied disclaimers. Mark
  adaptations and keep earlier modification notices. The JSON transcribes the dataset-specific
  credits, including the different GRID3 citations.
  - **Boxes.** The [geoBoundaries archive](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/ZMB/ADM1/geoBoundaries-ZMB-ADM1-all.zip)
    and [guidance](https://www.geoboundaries.org/#usage) (**opened**) support
    “Administrative boundaries courtesy of [geoBoundaries.org](https://www.geoboundaries.org/)”.
    Credit Zambia Data Hub and say the boxes were computed and padded. The specific archive lists CC BY 4.0.
    Its upstream [Hub page](https://zambia-nsdi-mlnr.hub.arcgis.com/datasets/6fe71ff483ab491782c8524ec3d1a3b8_0/about)
    returned a JavaScript shell and the item API reported a disabled subscription. The original grant
    is **not checked** separately. Do not substitute an unverified Hub download.
  - **GRID3.** Settlement and health items separately state “Copyright 2020. The Trustees of
    Columbia University in the City of New York.” Use the full source citation for the version chosen.
    The [settlement service credit](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/GRID3_Zambia_Operational_Settlement_Points_and_Names_Version01/FeatureServer?f=json)
    (**opened**) includes OpenStreetMap contributors. The item credit omits them and the layer’s
    DOI returned 404. Preserve the OSM credit and review those rows separately. The health item’s
    July citation differs from the August archive. The district item credits the Zambian government
    partners and GRID3. Its licence does not extend to
    [GRID3 ZMB - Province Boundary](https://www.arcgis.com/sharing/rest/content/items/46755abe43e540ffaf85c702c612425a?f=json)
    (**opened**), a story map tile layer restricted to viewing there. **Not usable as found.**

    The settlement service gives this citation for the full dataset.

    > Zambia Statistics Agency (ZamStats); Ministry of Water Development, Sanitation and Environmental
    > Protection (MWDSEP); OpenStreetMap contributors; and Center for International Earth Science
    > Information Network (CIESIN), Columbia University. 2020. NSDI Zambia Operational Settlement
    > Points and Names, Version 01 (Beta). Palisades NY: Geo-Referenced Infrastructure and Demographic
    > Data for Development (GRID3).

  - **WorldCover.** Credit [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221) (**opened**)
    and show “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021)
    processed by ESA WorldCover consortium”.
- **[HDX COD-AB](https://data.humdata.org/api/3/action/package_show?id=cod-ab-zmb),
  [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode) (opened, no share-alike).**
  Use the dataset record over the site footer. We checked the GDB, Shapefile, GeoJSON and XLSX resource
  records and files separately. All four downloaded anonymously. No resource-level override or
  fixed credit sentence was found. Name DMMU Zambia, the title and version, OCHA ROSEA and HDX.
  Link the dataset and licence and describe the calculation. The December 2026 file updates do
  not redate the 2020 boundaries.
- **[Copernicus WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf)
  (opened, no share-alike).** Article 6 requires separate notices for unchanged and modified data.
  For adapted terrain use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and
  © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For either case include “The organisations in charge of the Copernicus programme by law or by delegation
  do not incur any liability for any use of the Copernicus WorldDEM-30”. Pass on these obligations
  and avoid implying endorsement. The JSON also includes the unchanged-data notice.

The operator pages, postal examples and reports are references only. Where redistribution terms for
an input have not been verified, treat it as **not usable as found**.

## Suggested first pilot build

**Build just `ZM`’s `places.sqlite` locally.** Keep the national search even if the detailed map
eventually splits. It covers the ten provinces without having to reconcile district assignments or
duplicate the Lusaka area. A Lusaka-only finder is smaller on disk, but both runs read the same PBF.
Its padded box picks up 77 places outside the province polygon. It also retains 16,075 of
18,435 help points, including 12,623 of the 12,769 toilets. The apparent density of pins is a poor
proxy for countrywide service coverage.

**Measured** with the unchanged [regional builder](../tools/build_places_region.py) at `2ec41fb`,
Python 3.13.13, osmium 4.4.0 and SQLite 3.50.4. We used separate empty output directories, each
padded box above and `--region Zambia` or `--region Lusaka`. Both runs included POIs for sizing.
Sizes are uncompressed bytes after closing SQLite. Each file passed `PRAGMA integrity_check`.
These are partial outputs. Neither `national.sqlite` has roads or a full base map.

| Run | Places | `places.sqlite` bytes | Stored POIs | `national.sqlite` bytes | Total bytes |
|---|---:|---:|---:|---:|---:|
| `ZM` | 1,741 | 335,872 | 18,435 | 1,527,808 | 1,863,680 |
| `ZM-09` | 196 | 77,824 | 16,075 | 1,269,760 | 1,347,584 |

Use the stored counts. The national builder printed 18,436 candidate POIs and inserted 18,435
after its unique index. Lusaka stored all 16,075 candidates. The national FTS index found Lusaka, Ndola, Kitwe,
Livingstone, Kabwe, Chipata, Solwezi, Kasama, Mongu, Mansa, Choma and Chinsali. Chipata is both
a city and the name of two suburbs in these rows. Keep all three results and put the city first.
Also test that `Ikona` finds `Ikoña`. `Chimwaijila`, tagged as an alternative for Kembe, currently misses.

For the first builder change, verify these two input SHA-256 values before using any data.

| Input | SHA-256 |
|---|---|
| `zambia-261228.osm.pbf` | `6d893ce8fcbd86b673ba9a38e1f3c141b369e12f4a010f1fee0a5676d16c2463` |
| `geoBoundaries-ZMB-ADM1.geojson` | `834e08c023e9269b7e620604c45e12dfe29d26a966f72b88e2c58c77c50672d9` |

Record the source dates, licences and hashes alongside the build. If the dated extract expires,
measure a new snapshot and update the receipt explicitly. For a fresh, writable build directory
outside the checkout, we tested this invocation from the repository root.

```text
python -B tools/build_places_region.py <pbf> --region Zambia --bbox=21.84,-18.23,33.86,-8.12 --out <new-directory> --no-poi
```

**The place-only run wrote one 335,872-byte file** with 1,741 places. It passed the SQLite
integrity check. Every place row, FTS table and sampled name result matched the paired run.
The two files have different hashes because the builder inserts the same two `build_meta`
entries in opposite orders. Compare against the hash for the chosen mode in the JSON.
Keep GRID3 integration, access filtering and help points,
street addresses, other layers, runtime changes, Setup and publication outside this first change.
