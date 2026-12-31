# Detailed maps for the Faroe Islands: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md).
It recommends **one map for the Faroe Islands (`FO`)**. [Denmark's proposal](REGIONS-DK.md) (#717) leaves
the islands out. The [machine-readable version](regions-fo-proposed.json) follows the
[UAE](REGIONS-AE.md) and [Netherlands](REGIONS-NL.md) examples. No decision has been made. No code reads
the JSON, nothing here ships and there are no changes to the app, engine or build tools.

## How things were checked

On **29 December 2026 UTC** an AI assistant read the publishers' pages and downloaded the files below without
an account or API key. **Opened** means the page, terms or file were fetched and read. **Search only** means
the underlying record could not be read. **Not checked** identifies work still outstanding. **Measured**
means counted from those downloads or tested with this repository at `2ec41fb`. Page titles, file URLs,
hashes and the distinction between source records and built rows are in the JSON.
The measurements use data from the Faroese Environment Agency, Umhvørvisstovan, and
© OpenStreetMap contributors ([ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)).

- The place finder and help points together took **496 KiB** for the archipelago. Six district maps would
  include the same address point almost three times on average.
- A land box needs its margin. Five named places south of the district polygons and one to the east would
  otherwise disappear.
- The national address file includes old house numbers. Filtering before joining gives 31,111 matched units
  and eight unresolved ones. The engine can read a three-digit postcode as a house number.
- The national mapping agency permits reuse under its own terms, including a ban on nautical navigation.
  The proposed pilot takes its place and help rows entirely from OpenStreetMap (OSM).

## What a region is

The [Faroese government](https://www.government.fo/en/foreign-relations/about-the-faroe-islands/)
describes a self-governing part of the Kingdom of Denmark in the North Atlantic. Of its 18
[volcanic islands](https://www.faroeislands.fo/nature-environment/geology), 17 are inhabited (opened).
Roads, tunnels and ferries link communities across the islands. The capital Tórshavn is on Streymoy,
Klaksvík on Borðoy and Sørvágur on Vágar. The
[administrative file](https://cdn.foroyakort.fo/geodata/vector/fyrisitingarlig/FGDB/fyrisitingarlig_fgdb.zip)
distinguishes six districts (*sýslur*), municipalities (*kommunur*) and islands. Its `kommunur` table holds
101 rows across time. The 29 rows without an end date agree with the 29 municipal rows in
[Statistics Faroe Islands' 1 October 2026 table](https://hagstova.fo/en/news/population-above-55600-1-october-16-year-year)
(opened, measured). The [general government overview](https://www.faroeislands.fo/government-politics/political-system/)
still says 30 (opened).

One download keeps nearby towns together across the sounds. To measure overlap, count every house-number
point with no end date once in **each** padded district box containing it. The six boxes give **78,456**
hits for 26,593 points. Only 1,939 occur in just one box. These are counts inside rectangles, not
populations or assignments to districts.

### Codes

- [UNSD's M49 table](https://unstats.un.org/unsd/methodology/m49/overview/) (opened) gives `FO`, `FRO` and `234`.
  Use the ISO 3166-1 alpha-2 code `FO` for *Føroyar* (Danish *Færøerne*).
  [ISO 3166-2:FO](https://en.wikipedia.org/wiki/ISO_3166-2%3AFO) lists no subdivision codes and
  [GeoNames](https://www.geonames.org/FO/administrative-division-faroe-islands.html) leaves those cells blank (both secondary, opened).
  [ISO's own record](https://www.iso.org/obp/ui/#iso:code:3166:FO) was **search only** (403 and a JavaScript shell).
  Keep district names as labels. No local codes are invented.
- Checked all 52 entries in `STATE_CODES` in [address_search.py](../engine/address_search.py) and all
  52 keys of `NAMES` in [state_maps.py](../packaging/state_maps.py). Neither contains `FO`.
  `FO` fits the address index ID test in [manifest.py](../engine/setup/manifest.py) and
  `FO.sqlite` fits the filename test in [install.py](../engine/setup/install.py).
- Map `FO` **once** to the existing `eu-fo` entry (`faroe-islands`) in
  [europe-countries.json](../packaging/europe-countries.json). [build_packs.py](../packaging/build_packs.py)
  dispatches bare `FO` to the US state path. Keep `eu-dk` (`denmark`) separate. Its envelope
  (7.7011, 54.4406, 15.6545, 58.0624) is disjoint even with both margins. A Denmark-only job would
  miss the islands. A second FO pack alongside `eu-fo` would count them twice.

### Boxes

Source (opened, measured) — Umhvørvisstovan, [Strikukort - Føroyakort](https://www.foroyakort.fo/tak-datur-nidur/tak-nidur-strikukort/),
*Fyrisitingarlig kort*, 9 October 2026. SHA-256 of the downloaded `fyrisitingarlig_fgdb.zip`
(4,908,583 bytes) is `d34de932…6c034f58`, in full in the JSON. Read `fyrisitingarlig.gdb/syslur`,
six MultiPolygons with 22 polygon parts and 20,164 coordinates. Transform **every vertex** from
ETRS89 / Faroe TM (EPSG:5316) to WGS 84 (EPSG:4326, longitude first). Take the extremes, subtract
0.15° on the west and south and add it on the east and north, then round outward to 0.01°.
The margin follows `map_sets.state`. The last rounding follows the proposals. The code itself only
adds the margin.

| Area (`sysla` in the file) | Parts | West, south, east, north (°) | With margin (°) | House points with margin |
|---|---:|---|---|---:|
| **FO** | **22** | **-7.68819168, 61.39103027, -6.25655957, 62.39388844** | **-7.84, 61.24, -6.10, 62.55** | **26,593** |
| Eysturoyar | 4 | -7.116832, 62.056501, -6.589233, 62.341607 | -7.27, 61.90, -6.43, 62.50 | 21,367 |
| Norðoya | 4 | -6.817249, 62.167445, -6.256560, 62.393888 | -6.97, 62.01, -6.10, 62.55 | 14,216 |
| Sandoyar | 3 | -6.952933, 61.681848, -6.632797, 61.914066 | -7.11, 61.53, -6.48, 62.07 | 11,623 |
| Streymoyar | 6 | -7.260528, 61.931769, -6.612317, 62.308970 | -7.42, 61.78, -6.46, 62.46 | 22,744 |
| Suðuroyar | 2 | -7.002915, 61.391030, -6.671268, 61.651306 | -7.16, 61.24, -6.52, 61.81 | 3,722 |
| Vága | 3 | -7.688192, 62.020338, -7.060191, 62.159881 | -7.84, 61.87, -6.91, 62.31 | 4,784 |

The JSON retains the unrounded extrema. The digits identify the calculation, not survey accuracy.
GEOS reported a ring self-intersection in Eysturoyar. The box used the original vertices without a repair.
Check that ring before any polygon clip. No interior rings were found in `syslur`. Separate pieces include
offshore islands. The `oyggjar` layer distinguishes 18 `Oyggj` and 16 `Hólmur` and gives the same padded box.
This proposal concerns land coverage and makes no claim about maritime limits.

**Cross-check (opened, measured).** In the [Geofabrik extract](https://download.geofabrik.de/europe/faroe-islands/index.html),
66,900 node references on 684 `natural=coastline` ways span -7.6918682, 61.3379074, -6.2535790, 62.3942991.
The west, east and north edges agree within 0.004°. The coast runs 0.0531° farther south.
The raw district box misses Flesjarnar, Móanes, Móanessund, Reyðikambur and Sumbiarfles to the south
and Balliskor to the east. All fit with the margin. The much wider
[Geofabrik clip](https://download.geofabrik.de/europe/faroe-islands/faroe-islands.geojson) includes open sea. Its envelope rounds to the
catalogue's -8.6902, 60.8663, -5.5151, 62.9052 **before** the packaging margin. Keep that distinction
when comparing a country build with this trial.

## Sources, layer by layer

All proposed data downloads below returned HTTP 200 without credentials, including the final redirect
for the PBF. **Agency** means Umhvørvisstovan, the Faroese Environment Agency, under the specific
[Føroyakort terms](https://www.foroyakort.fo/um-foeroyakort/terms-and-conditions-in-english). Vector links are zipped
File Geodatabases (FGDB) from *Strikukort*. OSM means OpenStreetMap contributors via
[Geofabrik's dedicated Faroe Islands PBF](https://download.geofabrik.de/europe/faroe-islands/faroe-islands-261228.osm.pbf),
under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Counts are for the opened snapshots.
OSM tags count objects across nodes, ways and relations, which can describe the same feature more than once.

| Layer | US source today | Proposed source and what the file contains | Publisher / licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [10 m DTM](https://cdn.foroyakort.fo/geodata/raster/DTM/FO_DTM_2009_10m.tif), 14,735 × 16,539 pixels, Float32, EPSG:5316, NoData -32767 | Agency / Føroyakort | opened, measured |
| Water (`water.sqlite`) | USGS NHD | [Lendiskort](https://cdn.foroyakort.fo/geodata/vector/lendiskort/FGDB/lendiskort_fgdb.zip) has 12,353 `air` line features and 724 `bruksoki` areas classified `Vatn`. OSM alternative has 856 `water=lake` objects. | Agency / Føroyakort and OSM / ODbL | opened, measured |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM has 48 `waterway=dam`, 16 `waterway=weir` and 24 `water=reservoir` objects. No verified national safety or flood-defence inventory in the files checked. | OSM / ODbL | opened, measured. Completeness not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | Lendiskort `bruksoki` has 1,559 `Dyrkad` and 757 `Odyrkad` areas. OSM has 3,169 `landuse=farmland` and 2,427 `landuse=meadow` objects. Keep as land use only. | Agency / Føroyakort and OSM / ODbL | opened, measured |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | [Bygningar](https://cdn.foroyakort.fo/geodata/vector/bygningar/FGDB/bygningar_fgdb.zip) has 40,790 polygon rows and 44,610 separate `bygningseindir` points. Check status and end dates before counting standing buildings. | Agency / Føroyakort | opened, measured |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM for the pilot. [Bygdir](https://cdn.foroyakort.fo/geodata/vector/bygdir/FGDB/bygdir_fgdb.zip) has 126 settlement points. [Staðarnøvn](https://cdn.foroyakort.fo/geodata/vector/stadarnovn/FGDB/stadarnovn_oki_fgdb.zip) has 14,270 name areas with alternative and historic name fields. | OSM / ODbL and Agency / Føroyakort | opened, measured |
| Roads and base map | OSM | OSM for continuity. Lendiskort `vegir` offers 11,733 line features with surface, access, toll and tunnel fields. 49 have `tunnel=1`. | OSM / ODbL and Agency / Føroyakort | opened, measured |
| Addresses (`addresses/FO.sqlite`) | Overture Maps, US filter | [Adressur](https://cdn.foroyakort.fo/geodata/vector/adressur/FGDB/adressur_fgdb.zip), house-number points and address units linked by `address_id` | Agency with municipalities / Føroyakort | opened, measured |
| Help points (`poi` in `national.sqlite`) | OSM | OSM nodes and area centroids. The local AED directory is excluded below. | OSM / ODbL | opened, measured |

- [DTM og DSM hæddarmodell - Føroyakort](https://www.foroyakort.fo/tak-datur-nidur/dtm-og-dsm-haeddarmodell) (opened)
  describes 2009 COWI photography with gaps filled from Arctic DEM. The separate DSM includes buildings.
  Individual DSM files and upstream fill rights were **not checked**. Confirm the latter before distributing
  terrain. Neither roof elevation in *Bygningar* nor a surface elevation alone gives building height.
- *Lendiskort* is a background map. Its tunnel features can be segments. The fields do not establish
  routability or current access. Its 40,938 building rows are a second snapshot, not extra buildings to
  add to *Bygningar*. Broad cultivation classes cannot identify orchards, vineyards or berries. Leave the
  US crop kinds empty unless a source supports them. A mapped stream says nothing about potability.

### Help points and emergency information

The trial kept **284** help rows, 88 unnamed. These include three hospitals, five clinics, four pharmacies,
six police stations, 20 fire stations, two ambulance stations, 24 fuel stops, one drinking-water point and
three separate `water_point` rows. The three `shelter` rows are not a list of evacuation centres. Of 16 raw
`amenity=shelter` objects, eight are tagged for public transport. The builder filters shelter types and
can also map huts to `shelter`. An area's centroid need not be an entrance.

- OSM has **66** `emergency=defibrillator` nodes and **22** `amenity=ferry_terminal` objects. Neither
  has a class in [build_places_region.py](../tools/build_places_region.py). Availability, opening hours
  and emergency capabilities were **not checked**.
- [Hjartastartari.fo](https://hjartastartari.fo/) and its [terms](https://hjartastartari.fo/um-hjartastartaranetverkid/leidreglur-og-treytir/)
  (opened) describe a user-maintained directory. No open redistribution licence or anonymous bulk
  export was verified. **Not usable as found.**
- [Medical emergencies - INE](https://www.ine.fo/live/healthcare/medical-emergencies) (opened) lists **112**
  for a life-threatening emergency and **1870** for the out-of-hours doctor. These are references for a
  separate content review. No telephone data was added to the pilot.

## How addresses are written

The [UPU sheet for the Faroe Islands](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/FROEn.pdf)
(December 2017, opened) gives street and premises, then postcode and locality, then country for international
mail. Its example reads `Óðinshædd 2` / `FO-100 Tórshavn` / `Faroe Islands`. The agency's
[address register](https://www.us.fo/kort/adressuskra/) and
[numbering guide](https://www.us.fo/wp-content/uploads/2023/08/uppiskoyti.pdf) (revision 6, opened)
also show domestic three-digit codes. Accept `100 Tórshavn` and `FO-100 Tórshavn`, likewise `970 Sumba`
and `FO-970 Sumba`. Store all three digits. Do not infer a valid locality from the numeric range alone.

- The letter belongs to the house number (`30B`). Units sharing an entrance may add a floor and door.
  In the guide's `Mórugøta 26B, 2. hm` the door is on the right on floor 2. `Heygsgøta 18, 0. 3`
  specifies door 3 on floor 0. Preserve zero and negative floors, `hm`, `mi` (middle), `vm` (left) and
  numeric doors. The guide's suffix list omits W and Y, but the point file contains one of each without
  an end date. Preserve the source text.
- Keep Faroese display text in Unicode, including **á ð í ó ú ý æ ø**. Respect word breaks such as
  `Mariugøta` and `Jónas Broncks gøta`. Distinguish `177 Syðradalur, Streymoy` from
  `795 Syðradalur, Kalsoy`. Use attested aliases such as Danish *Thorshavn* and *Klaksvig*
  ([annex 1](https://en.rigsombudsmanden.fo/media/pibjq51q/lbk-1432-2023-om-folketingsvalg-paa-faeroeerne-1.pdf), opened).
  Avoid generating translations of streets. For search, try exact NFC spelling first, then accent-folded
  aliases with explicit alternatives for `ð`, `æ` and `ø`. Test collisions before ranking them.

### Joining the address file

The `Adressur` download was dated 28 December 2026, retrieved on the 29th. These are counts of records,
not homes. The trial used `end_date IS NULL` as a reproducible working filter.

| Step | Measured result |
|---|---|
| Read `adressur_husanr` (EPSG:5316) | 27,381 point rows, including 788 with an end date. 531 address IDs occur more than once before filtering. |
| Keep rows without an end date | 26,593 distinct `address_id` values, one point each. 1,473 have `house_letter`. There are 117 distinct `zip` values. |
| Read `adressur_eindir` | 31,119 rows with distinct `eind_id` and no end date. 2,791 address IDs have multiple units, up to 82. |
| Join units to filtered points on `address_id` | 31,111 matches. All 26,593 points have a unit. The eight unmatched units also lack longitude, latitude, postcode and locality. A raw inner join would produce 31,995 rows. |

Retain `street_name`, `house_no`, `zip`, `city` and the point's longitude and latitude. Matched units agree
on both coordinates, postcode, locality and `address`. Keep `eind_id`, `floor`, `door` and `address_complete`
per unit. Report unmatched IDs separately without guessing a location. An address index must keep units
at the same point distinct.

### What the current search does

Measured by calling [address_search.py](../engine/address_search.py) at `2ec41fb`. These are parser
results, separate from a search of the place index.

| Query | Result |
|---|---|
| `Óðinshædd 2, FO-100 Tórshavn` | `_parts_de` selects house `100T`, taking the first fragment of Tórshavn as a suffix. The postcode is empty. |
| `Traðagøta 38, 165 Argir` | House `165`, with `38` left in the street. The German parser expects a five-digit postcode. |
| `Mórugøta 26B`, then `Mórugøta 26B, 2. hm` | House `26B` becomes `2` when the floor is added. |
| `100 Tórshavn` or `970 Sumba` | `is_address_query` sends the number to US-style lookup as a house number. [server.py](../server.py) only makes a postcode exception for a recognised German pair. |
| `á ð í ó ú ý æ ø` | Both `normalize` and `normalize_de` return the empty string. `Eiði` becomes `ei i` and `Tvøroyri` becomes `tv royri`. |

[build_addresses.py](../tools/build_addresses.py) filters to the US even with a box and takes five
postcode characters (`FO-100` would become `FO-10`). `find_addresses` searches only `us` and `de-1`
indexes. A future FO rule should recognise a postcode with its locality before parsing the house and
unit, and avoid deduplicating on house number, street and coordinates alone.

## Licences and attribution

**Umhvørvisstovan** — [Terms and conditions in English - Føroyakort](https://www.foroyakort.fo/um-foeroyakort/terms-and-conditions-in-english)
and [Brúksrættur og treytir - Føroyakort](https://www.foroyakort.fo/um-foeroyakort/bruksraettur-og-treytir) (June 2019, opened).
Copying, publication, adaptation, combination and commercial use are permitted. There is no stated
share-alike requirement. Comply with Faroese law and citation practice, imply no endorsement, make a
copy of the terms available to recipients and carry the conditions forward. **Use for nautical navigation
is prohibited.** Keep agency data separate from ODbL rows until compatibility has been reviewed.

Use the prescribed heading, dataset names and actual download dates, or identify web services where
used. These are the downloads measured here.

> Data from the Faroese Environment Agency, Umhvørvisstovan:
>
> Fyrisitingarlig kort, 29 December 2026
>
> Adressur, Bygdir, Bygningar, Lendiskort, Staðarnøvn, 29 December 2026
>
> DTM (FO_DTM_2009_10m.tif), 29 December 2026

The Faroese heading is `Dátur frá Umhvørvisstovuni:`. If other sources appear on the service's front page,
include `The Faroese Environment Agency, Umhvørvisstovan` there too. Credit only the datasets used in
each build. Include the terms offline. A date printed on the source file cannot stand in
for the download date.

**OpenStreetMap** — [Copyright and License](https://www.openstreetmap.org/copyright),
[OSMF attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (opened). Use **© OpenStreetMap contributors** with a visible
licence reference. Keep notices and the licence text or URL with the database and documentation.
Share-alike applies to publicly used derivative databases. Offer recipients the machine-readable
derivative database or the changes needed to recreate it under section 4.6. For the pilot, offer the
OSM-derived tables themselves under ODbL. The local AED directory has no verified grant.

## Suggested first pilot build

Build **FO places and help points only** in an empty scratch directory. Pin the
[dated PBF](https://download.geofabrik.de/europe/faroe-islands/faroe-islands-261228.osm.pbf) (7,813,956 bytes, data through 2026-12-28T21:21:02Z,
SHA-256 `19ed9930…4837a6db`) and the administrative ZIP above. Check both full hashes in the JSON
before building. The ZIP URL can change in place. Keep the downloaded bytes for reproducibility.
Use its padded envelope for the check and the PBF alone for the rows.

From the repository root, with the verified PBF in the scratch directory and osmium on the Python path,
the PowerShell command is

```powershell
$scratch = 'D:\lastbook-builds\regions\fo'
python -B tools/build_places_region.py "$scratch\faroe-islands-261228.osm.pbf" `
    --region "Faroe Islands" "--bbox=-7.84,61.24,-6.10,62.55" --out "$scratch\fo-trial"
```

Measured on Windows with Python 3.13.13, osmium 4.4.0 and SQLite 3.50.4. Both databases passed
`PRAGMA integrity_check`. Comparing `place` and `poi` each way with SQL `EXCEPT` against a separate
run without `--bbox` gave no differences. Both files were byte-identical across those runs and a
third run with the dated filename.

| File | Rows read back | Bytes |
|---|---:|---:|
| `places.sqlite` (including `place_fts`) | 2,235 places | 454,656 |
| `national.sqlite` (help points only) | 284 POIs | 53,248 |
| **Total on disk** | | **507,904** |

Check these cases in the first builder change.

1. Repeat the two builds and compare rows. Check a place point inside each of the 18 `Oyggj` polygons.
   All 18 passed, including Mykines, Fugloy and Suðuroy. This checks geographic reach only. For example,
   Streymoy contains 320 place rows, but no `island` row named Streymoy. Relation 1423026 has the name
   without a `place` tag.
2. Run FTS5 prefix searches. Tórshavn, Klaksvík, Runavík, Tvøroyri, Fuglafjørður, Vestmanna, Sørvágur,
   Eiði, Vágur and Sandavágur all returned the named town or village. `Torshavn` and `Klaksvik` worked.
   `Tvoroyri`, `Fuglafjordur`, `Sorvagur`, `Eidi` and `Thorshavn` returned no rows. The builder keeps
   `name` and at most one alternate in `detail`. Its alternate list skips `name:fo` and `name:da`.
3. Check source credits, POI classes and the remote place rows above. Do not merge a second copy of the
   POIs if a later base-map builder supplies them. The tool has `--no-poi` for that case.

Leave addresses, extra aliases, agency feature imports, AED and ferry classes, roads, terrain, rendering
and release integration out of the first change. The two files are **not a complete map**.
`national.sqlite` lacks `feat` and `feat_idx`. [Country publication](../packaging/country-publication.json)
is opt-in and empty at this revision. A detailed release needs all seven coverage checks and visible
credits. Full pack size, app behaviour and installation were **not checked**.
