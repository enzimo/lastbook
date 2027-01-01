# Detailed maps for Latvia: a proposal

**31 December 2026 UTC.** This proposal for discussion answers the questions in [MAPS.md](MAPS.md) and
[REGIONS.md](REGIONS.md). The recommendation is **one national map for Latvia (Latvija), code `LV`**, using
the existing `eu-lv` packaging entry. The decision belongs to the maintainers. No code reads
[regions-lv-proposed.json](regions-lv-proposed.json). Nothing here changes the app or a build, and nothing ships.

**How things were checked.** An AI assistant read public pages, files and services without an account or API key
on 31 December 2026 UTC. **opened** means the named page, response, file or indicated sample was read.
**search only** means a search result alone supplied the information. **not checked** identifies a missing
verification. No recommendation relies on a search snippet. **Measured** figures come from the downloaded
files or from running code at `7abe0b4`. Dates of retrieval say when the checks ran. Source dates are separate.

- The 2021 reform created 43 units. The 2026 file has **42**. The five planning regions group those units.
- Cutting by five padded rectangles would turn 551,537 national address points into **1,064,007 rows**.
  The nationwide scratch place and help databases together occupy **14.18 MiB**.
- A national extract still needs border checks. It puts Valga, Estonia, in a result labelled Latvia.
  Conversely, the administrative polygons miss a registered lighthouse on an artificial island.
- Latvia publishes a daily national address register with points. The trial place index finds `Rīga` from
  `Riga`, while the address parser reads `LV-1010` as a house number on a street called `lv`.

## What a region is

The [ministry's reform account](https://www.varam.gov.lv/lv/administrativi-teritoriala-reforma) and the
[2021 GeoJSON](https://data.gov.lv/dati/dataset/7bb04db9-97ce-4a30-b93a-10ba8dafd104/resource/3ded58bd-c0dc-419a-97ff-59ba45a7b1b0/download/administrativas_teritorijas_2021.geojson)
give 36 municipalities (*novadi*) and seven separate state-city governments (*valstspilsētas*) after the reform
on 1 July 2021 (opened, counted). In 2025 Varakļānu novads joined Madonas novads when the new council first met.
The [territorial law](https://m.likumi.lv/ta/id/315654-administrativo-teritoriju-un-apdzivoto-vietu-likums), §§4–5, 8 and transitional
provision 33⁷, distinguishes local governments from settlements (opened). **35 municipalities and seven city
governments** remain. Ten settlements have state-city status. Jēkabpils, Ogre and Valmiera belong to municipalities.
The other seven are Daugavpils, Jelgava, Jūrmala, Liepāja, Rēzekne, Rīga and Ventspils.

The [EU profile](https://european-union.europa.eu/principles-countries-history/eu-countries/latvia_en) gives **64,594 km²**
(Eurostat 2026, opened). Its administrative paragraph still describes 43 units. For the map, use the Latvian law and
2026 geometry. [Cabinet Regulation 418](https://m.likumi.lv/ta/id/324290-noteikumi-par-planosanas-regionu-teritorijam)
lists the members of **Kurzeme, Latgale, Rīga, Vidzeme and Zemgale** (opened). Use those five as context for
browsing. A reader looking for Varakļāni should still find the town, now in Madonas novads in Vidzeme.

### Codes

- `LV` is the ISO 3166-1 alpha-2 country code. The [secondary ISO 3166-2:LV list](https://en.wikipedia.org/wiki/ISO_3166-2:LV)
  (opened) gives three digits for municipalities (`LV-059` Madonas novads) and three letters for city governments
  (`LV-RIX` Rīga). It still lists `LV-102` Varakļānu novads. The [ISO browser](https://www.iso.org/obp/ui/#iso:code:3166:LV)
  returned HTTP 403 directly and a JavaScript shell via the web reader. The current ISO disposition of `LV-102`
  is **not checked**. The JSON matches codes by name to the 42 polygons and gives the five groups no ISO ids.
- At `7abe0b4`, `STATE_CODES` in [address_search.py](../engine/address_search.py) and `NAMES` in
  [state_maps.py](../packaging/state_maps.py) have the same 52 keys. Neither contains `LV` (measured).
  `addresses/LV.sqlite` fits the two-capital-letter checks in `engine/setup/manifest.py` and
  `engine/setup/install.py`. Neither `LV-RIX` nor `eu-lv` fits those address checks.
- [europe-countries.json](../packaging/europe-countries.json) already maps `eu-lv` to Latvia, ISO `LV`,
  extract `latvia`. Keep that map key. [country-publication.json](../packaging/country-publication.json)
  has an empty `countries` object. Latvia has no publication opt-in.

### Boxes

Use VARAM's [Administratīvās teritorijas – 2021 / 2026](https://data.gov.lv/dati/dataset/atr),
specifically [Administratīvās teritorijas - 2026 (GeoJSON)](https://data.gov.lv/dati/dataset/atr/resource/f1fe9a47-62af-4156-84ae-b11ac029b00f)
([file](https://data.gov.lv/dati/dataset/7bb04db9-97ce-4a30-b93a-10ba8dafd104/resource/f1fe9a47-62af-4156-84ae-b11ac029b00f/download/administrativas_teritorijas_2026.geojson), opened, CC0 1.0).
The 10,730,598-byte file has SHA-256 `50ea95a8…bb5774ec`. Its explicit CRS is **EPSG:3059**, so reading the
coordinates directly as degrees would fail. Transform all 245,341 positions including closing vertices and
holes with `pyproj.Transformer.from_crs(3059, 4326, always_xy=True)` (pyproj 3.8.0, PROJ 9.8.1).
Take extrema, add 0.15° on each side as for `map_sets.state`, then round west/south down and east/north up
to 0.01°. That last rounding is for the proposal. [build_packs.py](../packaging/build_packs.py) adds the
margin without rounding. The JSON gives unrounded extrema, the full file digest and all 42 feature receipts.

| Area | Units | West, south, east, north (degrees) | With margin |
|---|---:|---|---|
| **LV** | **42** | 20.96211927, 55.67468137, 28.24149373, 58.08556880 | 20.81, 55.52, 28.40, 58.24 |
| Kurzeme | 8 | 20.96211927, 56.06920854, 23.55286116, 57.75896695 | 20.81, 55.91, 23.71, 57.91 |
| Latgale | 9 | 25.82043054, 55.67468137, 28.24149373, 57.37054396 | 25.67, 55.52, 28.40, 57.53 |
| Rīga | 9 | 23.47339237, 56.65951241, 25.15706822, 57.41006053 | 23.32, 56.50, 25.31, 57.57 |
| Vidzeme | 10 | 24.33297580, 56.53488256, 27.69308045, 58.08556880 | 24.18, 56.38, 27.85, 58.24 |
| Zemgale | 6 | 22.71057742, 56.05200236, 26.62489899, 56.89572635 | 22.56, 55.90, 26.78, 57.05 |

All 42 features have one polygon each. Daugavpils, Jelgava and Rēzekne exactly fill interior rings in
Augšdaugavas, Jelgavas and Rēzeknes novads respectively. Dissolving the projected polygons gives one polygon
with no holes or detached territory. The statistics office's
[Ģeneralizētas teritoriālo vienību robežas](https://data.gov.lv/dati/lv/dataset/robezas)
([1 January 2026 SHP, 1:1,200,000](https://data.gov.lv/dati/dataset/e3d606f2-6d38-444d-b767-119fdcc435fe/resource/52e41e8f-c102-4781-8809-a9c1fd7c128d/download/territorial_units_lv_1.2m_2026.01.01..zip), opened, CC0)
gives 20.96211927, 55.67468136, 28.24149400, 58.08556878 over 592 records. The edges agree within 0.000001°.
Both sources draw on State Land Service data, so this checks the calculation with a related source.

**Overlap, measured.** Count an active register point once for each closed box containing its longitude and
latitude. The test uses all 551,537 active building and plot points, including planned addresses. It estimates
duplication under rectangular cuts. An assignment by administrative id would give different results.

| Cut | Appearances in raw boxes | In padded boxes | Points in multiple padded boxes | Most copies of one point |
|---|---:|---:|---:|---:|
| National | 551,537 | 551,537 | 0 | 1 |
| Five planning regions | 786,696 | 1,064,007 | 384,989 | 3 |
| 42 local governments | 985,554 | 2,388,247 | 534,438 | 9 |

Of 861 possible local-government box pairs, 106 intersect before padding and 217 after. Seven of the ten
planning-region pairs intersect even before padding. One address falls outside every unpadded subdivision box.

### Where a rectangle fails

[Geofabrik's clipping polygon](https://download.geofabrik.de/europe/latvia/latvia.geojson) (opened) and the PBF header
give **19.73348, 55.66109, 28.25501, 58.09470**. That is the input envelope in `country.pilot_coverage_bbox`.
The JSON describes the administrative envelope in `country.bbox_scope`. The extract reaches farther west over the Baltic,
yet its outline misses a triangle of about 514 m² in Valmieras novads (geometric difference projected back to
EPSG:3059). The stored packaging box is 19.7335, 55.6611, 28.2550, 58.0947, or 19.5835, 55.5111, 28.4050,
58.2447 with the build margin. None of these rectangles proves ownership or completeness.

| Control (opened) | Longitude, latitude | Administrative polygon | Extract and scratch result |
|---|---|---|---|
| [Valka, node 462007984](https://www.openstreetmap.org/node/462007984) | 26.0160341, 57.7729106 | Valkas novads | Inside clip, town stored |
| [Valga, Estonia, node 29525427](https://www.openstreetmap.org/node/29525427) | 26.0315628, 57.7770340 | Outside all 42 | Inside clip, town stored with Latvia in detail |
| [Kolkas bāka](https://visittalsi.com/kurp-doties/bakas/kolkas-baka/), register `106515027` | 22.633986, 57.802390 | Outside all 42, inside national box | Inside clip, lighthouse way `995916575` has no `place` tag |

Both town nodes in the PBF matched the live OSM coordinates. The lighthouse in Talsu novads is the sole
active register exception, about 5.14 km from the polygon. [Visit Talsi](https://visittalsi.com/en/where-to-go/nature-objects/cape-kolka/)
places it on an artificial island (opened). Keep that register identity in a future address build. A blanket
polygon filter would lose it. All 551,537 points lie inside the Geofabrik outline.

## Sources, layer by layer

The [Latvian Open Data Portal](https://data.gov.lv/) and its
[guidelines](https://data.gov.lv/lv/datu-aprakstisanas-vadlinijas) (opened) point to dataset-specific terms.
The guidelines recommend CC0 where no special terms apply. The address register carries CC BY 4.0.
All successful accesses below were anonymous. The JSON gives page titles, download links, hashes for the
pinned files and details of partial reads.

| Layer | US source today | Proposed source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain | USGS 3DEP | [20 m ground model](https://www.lgia.gov.lv/lv/Digit%C4%81lais%20reljefa%20modelis), Latvian Geospatial Information Agency (LĢIA) | CC BY 4.0 on publisher page, conflict below | **opened**, 7z ranges |
| Water | USGS NHD | OpenStreetMap (OSM) contributors via [Geofabrik Latvia](https://download.geofabrik.de/europe/latvia/), or [LĢIA inland hydrography](https://www.lgia.gov.lv/lv/pakalpojums-iekszemes-hidrografijai-0) | ODbL 1.0, LĢIA CC BY 4.0 | **opened**, PBF and service counts |
| Dams and flood defences | USACE NID | [LĢIA dam or weir lines](https://wms.lgia.gov.lv/open/rest/services/INSPIRE/INSPIRE_HY_PHW/MapServer/8), OSM dams, weirs and dykes | CC BY 4.0, ODbL 1.0 | **opened**, grouped REST query, sample geometry and PBF |
| Crops | USDA Cropland Data Layer | OSM orchard and vineyard tags. [Lauku informācija](https://data.gov.lv/dati/lv/dataset/lauku-informcija1), Rural Support Service (LAD), pending clarification | ODbL 1.0, LAD terms unresolved | **opened**, PBF and Atom ZIP, two direct links timed out |
| Buildings | Microsoft footprints, OSM heights | OSM outlines and heights where present | ODbL 1.0 | **opened**, PBF. Completeness **not checked** |
| Places | GNIS, Census gazetteers, OSM | OSM names and VARAM administrative polygons | ODbL 1.0 and CC0 1.0 | **opened**, PBF trial and full GeoJSON |
| Roads and base map | OSM | OSM contributors via the same national extract | ODbL 1.0 | **opened**, PBF. Road build **not checked** |
| Addresses | Overture Maps | [Valsts adrešu reģistrs (VAR)](https://data.gov.lv/dati/dataset/varis-atvertie-dati), State Land Service (VZD) | CC BY 4.0 | **opened**, three full CSV files and national SHP ZIP |
| POIs | OSM | OSM help points. [Rīgas dome assembly sites](https://data.gov.lv/dati/dataset/evakuacijas-pulcesanas-vietas) for local comparison only | ODbL 1.0 and CC BY 4.0 respectively | **opened**, PBF trial and GeoPackage |

**Terrain and topography.** The [LĢIA index](https://www.lgia.gov.lv/lv/atvertie-dati) and
[terrain page](https://www.lgia.gov.lv/lv/Digit%C4%81lais%20reljefa%20modelis) link the agency's CC BY 4.0 licence.
The latter says LKS-2020 TM and LAS-2000,5. The [older catalogue entry](https://data.gov.lv/dati/dataset/digitlais-reljefa-modelis)
says CC0 and LKS-92 TM (opened). Use the publisher terms and confirm the projection before tiling.
The [terrain archive](https://s3.storage.pub.lvdc.gov.lv/lgia-opendata/citi/dtm/DTM_Latvija_20m.7z) yielded an XYZ sample
at 20 m spacing. The [1:50,000 topographic map, second edition](https://www.lgia.gov.lv/lv/topografiska-karte-meroga-150-000-2-izdevums)
has a [GeoJSON archive](https://s3.storage.pub.lvdc.gov.lv/lgia-opendata/citi/1_50000_v2/1_50000_v2_geojson.7z) with an
EPSG:3059 district line dated 2010 in the sample. Use VARAM for current units. Both 7z checks were limited to
the first 4,096 and last 32,768 bytes (HTTP 206). Full archives **not checked**. The separate
[state border maps](https://www.lgia.gov.lv/en/valsts-robezas-kartes) require ministry coordination.
No open redistribution licence was verified there, so they are **not usable as found**.

**Water.** The [LĢIA service](https://wms.lgia.gov.lv/open/rest/services/INSPIRE/INSPIRE_HY_PHW/MapServer)
returned 134,987 watercourse lines in layer 2. Layer 8 returned 3,202 lines. Grouping by `type_` gives
156 `Dam`, 2,601 `Embankment`, 214 `bridge` and 231 others (opened, measured). The sample is a line and
the service limits responses to 2,000 records. Page through the service and keep types separate. Line counts
cannot establish the number, condition or capacity of structures. The CC BY 4.0 basis is the agency's open
data index. The REST credit field was blank. A complete safety inventory was **not checked**.

**Crops.** The [Atom feed](https://geolatvija.lv/api/v1/atom/70be397a-8109-43bd-83f6-fdec5c31fd29/serviceatoma)
led to a [working ZIP](https://geolatvija.lv/api/v1/atom/f77afd65-69db-4836-93d5-2fbea81cabdb/file) despite
timeouts on both DPPS links. The GeoPackage has 413,566 rows in `lauki_20261013`, with 1,880 apple
(`911`), 566 strawberry (`926`) and 77 grape (`935`) declarations (measured). The portal says CC0,
the [metadata](https://geolatvija.lv/geonetwork/srv/api/records/c106788e-73d2-4861-8bb4-25d8d0e83546/formatters/xml)
gives unknown use conditions, and the feed has an all-rights-reserved notice. Its scope is unclear.
Treat the archive as **not usable as found** until LAD confirms the terms for the data. OSM offers a partial
alternative with 1,270 orchard and 22 vineyard objects in the raw extract. Farmland alone gives no berry type.

### Help points

The [State Fire and Rescue Service](https://www.vugd.gov.lv/en/when-call-112) identifies **112**
as the single emergency number (opened). Keep emergency advice separate from POI counts. The
[Rīga file](https://data.gov.lv/dati/dataset/34edc7d7-7b35-41b7-ad69-a3fac7f4ea82/resource/d5c15b0e-860e-472a-a6f6-760e553fd586/download/caoip_evakuacijas_vietas.gpkg)
has 59 features (opened, measured). The city warns that assembly locations depend on the danger. Keep them out
of the pilot. They cannot establish shelter availability.

A separate **raw tag subset** over the full PBF counted 21 `emergency=defibrillator`, 18 `emergency=siren`,
65 `emergency=assembly_point` and 1,562 `amenity=shelter` objects. These counts include nodes, ways and
relations before filtering or area processing and are independent of stored POI rows. The builder has no AED,
siren or assembly-point class. It accepts weather shelters, basic huts, named untyped shelters and certain
tourism huts. It merges convenience stores into `supermarket`. Keep water tanks separate from drinking water.
A national AED file, access hours, operational status and emergency department coverage were **not checked**.

## How addresses are written

The [address regulations](https://likumi.lv/ta/id/324387-adresacijas-noteikumi), §§15–19 and 37–43, and the
[Universal Postal Union sheet for Latvia](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/lvaEn.pdf)
(September 2023) were opened. Write street, number and optional unit, then locality and a comma before
**`LV-XXXX`**, four digits after `LV-`. International mail ends with `LATVIA`. The postcode is a string.
In villages, retain the village, parish (`pag.`) and municipality (`nov.`) where applicable. A named rural
property may replace street and number.

- Store the street type. Active street names end in `iela` (street) 18,354 times, `bulvāris` (boulevard) 30 times
  and `gatve` (avenue) 79 times across 19,331 street codes. Register examples include
  `Bruņinieku iela 56, Rīga, LV-1009`, `Kalpaka bulvāris 4, Rīga, LV-1050` and
  `Brīvības gatve 201, Rīga, LV-1039` (measured).
- Preserve attached letters (`4A`), buildings in a complex (`195 k-1`), legacy pairs (`11/13`) and the separate
  room or flat number after a hyphen. The UPU also shows `dz. 1`. Parse the block before treating a hyphen
  as a unit separator. Keep the quoted name in forms such as `"Kolkas bāka", Kolkas pag., Talsu nov., LV-3275`.
- Display the register's `STD` spelling in Latvian. For lookup, prefer exact Unicode forms, then case-fold and
  allow accent-free keys. Keep separately sourced variants such as `Riga` and `Рига` as aliases. Do not generate
  street translations or collapse same-named streets across localities.

### What the national register holds

[VZD's download guide](https://www.vzd.gov.lv/lv/VAR-atversana) says the portal updates daily.
Its [text specification](https://www.vzd.gov.lv/lv/media/9209/download?attachment=) (v7.1, p. 14)
explains the flags (both opened). The counts below use `STATUSS=EKS` for active rows in the files retrieved 2026-12-31 UTC.

| File | Measured result |
|---|---|
| `AW_IELA` | 19,331 active street codes |
| `AW_EKA` | 611,919 rows, 551,537 distinct active `KODS`. All active rows have both decimal coordinates and `ATRIB` matching `LV-[0-9]{4}`, with 693 distinct codes |
| `AW_DZIV` | 869,774 active room groups out of 966,866 rows. Every active `VKUR_CD` joins to an active `AW_EKA.KODS` |
| `AW_SHP` | 551,537 `Ekas.shp` points. All IDs match active `AW_EKA` codes. Projected SHP x and y match CSV `KOORD_Y` and `KOORD_X` respectively |

Of the active parent records, 457,250 are buildings (`FOR_BUILD=N`) and 94,287 are development plots
(`FOR_BUILD=Y`), including 5,092 planned addresses (`PLAN_ADR=Y`). Start a later address index with confirmed
buildings. A room group inherits a parent point, which gives no entrance or floor location. Keep IDs as text.
For longitude first, read `DD_E, DD_N`. The catalogue records a projection change on 7 October 2026.
The checked SHP declares LKS-2020 TM, distinct from the earlier VARAM GeoJSON's LKS-92 TM.

### What the current code does

These are calls to [engine/address_search.py](../engine/address_search.py) at `7abe0b4` (measured).

| Input | Result |
|---|---|
| `Kalpaka bulvāris 4, Rīga, LV-1050` | `is_address_query` is false. `_parts_de` takes `1050` as the number and leaves the postcode empty. |
| `Brīvības gatve 201, Rīga, LV-1039` | The same parser takes `1039` as the house. |
| `Jumaras iela 195 k-1`, `Jāņu iela 11/13` | The last numbers win, `1` and `13`. |
| `Brīvības iela 12A-5` (test input) | The unit `5` becomes the house. |
| `Rīga`, `Liepāja`, `Jūrmala` | Both normalizers return `r ga`, `liep ja`, `j rmala`. All eleven isolated Latvian accented letters disappear. |

`find_addresses` dispatches only to US and `de-1` indexes. A future `lv-1` would need explicit support,
including postcode recognition before the house-number parser. [build_addresses.py](../tools/build_addresses.py)
requires US rows with a street and number, keeps five postcode characters and cuts the state to two letters.
Use a separate VAR reader for the Latvian hierarchy and named properties.

## Licences and attribution

For an offline pack, put notices and source and licence URLs in the files as well as visible map credit.
All terms cited here were **opened**. The example changes below assume the indicated work has been done.
Adjust them to the actual build. The JSON gives proposed wording for each candidate.

| Licence | Share-alike | Credit and obligations |
|---|---|---|
| [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | Yes, for derivative databases | “© OpenStreetMap contributors. Data available under the Open Database License (ODbL) 1.0.” Include the [copyright URL](https://www.openstreetmap.org/copyright) and ODbL link or text. Keep notices and offer the derivative database or qualifying changes under §§4.2–4.6. See [OSMF display guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). |
| [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) | No | No credit required. Suggested provenance for the boxes is “VARAM, Administratīvās teritorijas - 2026 (GeoJSON), CC0 1.0. Bounds calculated by Lastbook.” |
| [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) | No | Name the provider, link source and licence, retain supplied notices, say what changed, preserve prior change notices and avoid implying endorsement. |

[VZD's terms](https://www.vzd.gov.lv/lv/par-datu-izmantosanas-noteikumiem) give an example and allow other wording.
Use “Valsts zemes dienests. Izmantoti Valsts adrešu reģistra informācijas sistēmas dati. CC BY 4.0. Lastbook filtered active records and indexed names.”
with the [dataset](https://data.gov.lv/dati/dataset/varis-atvertie-dati) and [licence](https://creativecommons.org/licenses/by/4.0/).
[LĢIA's linked licence](https://www.lgia.gov.lv/sites/lgia/files/document/Atverto%20datu%20licence%20CC%20BY_0.pdf) has no fixed sentence.
For terrain use “Latvijas Ģeotelpiskās informācijas aģentūra, Digitālais reljefa modelis. CC BY 4.0. Resampled by Lastbook.”
Keep future CC BY layers separate from OSM pending review of any database combination. The LAD field archive and
LĢIA demarcation maps remain **not usable as found** for the reasons above.

## What the scratch trial showed

The [public listing](https://download.geofabrik.de/europe/latvia/) linked to the latest PBF, which redirected to
[latvia-261230.osm.pbf](https://download.geofabrik.de/europe/latvia/latvia-261230.osm.pbf) (opened).
The header gives data through **2026-12-30T21:21:26Z**. The file is 142,396,909 bytes,
SHA-256 `42c220e21d2685865f6de3e82aa6b2ac229681a60ba27d01bd96c0f7efc315f2`.
Keep those bytes as `lv.osm.pbf` because Geofabrik rotates snapshots. Verify the digest before rerunning.

**Scratch trial results** come from the unchanged [place builder](../tools/build_places_region.py) at
`7abe0b4`, Python 3.13.13, osmium 4.4.0 installed under the scratch `lib`, SQLite 3.50.4.
Run in PowerShell from the worktree root with an initially empty `trial` directory. This uses the full
extract, without `--bbox`, so the figures include neighbouring land.

```powershell
$env:TMP = 'D:\lastbook-builds\regions\lv'
$env:TEMP = $env:TMP
$env:PYTHONPATH = "$env:TMP\lib"
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
python -B tools/build_places_region.py D:\lastbook-builds\regions\lv\lv.osm.pbf --region Latvia --out D:\lastbook-builds\regions\lv\trial
```

| Database | Builder candidates | Stored rows | Bytes | Outside administrative polygons |
|---|---:|---:|---:|---:|
| `places.sqlite`, `place` | 78,694 | 78,693 | 14,168,064 | 424 |
| `national.sqlite`, `poi` | 7,112 | 7,112 | 704,512 | 106 |

Both returned `ok` from `PRAGMA integrity_check`. The unique key on name, kind and coordinates suppresses
one place candidate. Of the places, 67,762 have kind `isolated_dwelling`. The totals count records of many
kinds, including individual dwellings. Testing stored coordinates against the Geofabrik polygon itself put
15 places and one POI outside it, with five places outside even its envelope. The builder reads nodes and
calculates centres for areas. The extract outline alone cannot constrain the output. Review outliers
individually before classifying them as foreign.

**All stored POI classes** from `SELECT cls, count(*) FROM poi GROUP BY cls ORDER BY cls`
(`trial_build.pois.by_class` in the JSON).

| Class | Rows | Class | Rows | Class | Rows |
|---|---:|---|---:|---|---:|
| `ambulance_station` | 27 | `drinking_water` | 370 | `ranger_station` | 1 |
| `camp_site` | 284 | `fire_station` | 86 | `shelter` | 40 |
| `clinic` | 109 | `fuel` | 621 | `social_facility` | 103 |
| `community_centre` | 229 | `hardware` | 200 | `supermarket` | 2,144 |
| `dentist` | 208 | `hospital` | 133 | `toilets` | 1,351 |
| `doctors` | 184 | `pharmacy` | 702 | `water_point` | 7 |
| `doityourself` | 135 | `police` | 81 | `water_tank` | 97 |

### Latvian names and aliases

A direct FTS5 `unicode61` check used the first query in `server.py` for one token, before any server
reranking. Bind a double-quoted word followed by `*`, for example `"Riga"*`.

```sql
SELECT p.name, p.kind, p.detail
FROM place_fts f JOIN place p ON p.id = f.rowid
WHERE place_fts MATCH ?
ORDER BY p.rank, bm25(place_fts)
LIMIT 200
```

| Queries | First place | Rows per query |
|---|---|---:|
| `Rīga`, `Riga`, `RĪGA` | Rīga | 4 |
| `Daugavpils` | Daugavpils | 1 |
| `Liepāja`, `Liepaja` | Liepāja | 2 |
| `Jūrmala`, `Jurmala` | Jūrmala | 2 |
| `里加` | Rīga | 2 |
| `Рига`, `Даугавпилс`, `Лиепая`, `Юрмала` | No match | 0 |

For **ā č ē ģ ī ķ ļ ņ š ū ž**, both spellings of each example returned the same place first.
The tested pairs were Liepāja/Liepaja, Strenči/Strenci, Rēzekne/Rezekne, Špoģi/Spogi, Līvāni/Livani, Ķekava/Kekava,
Viļaka/Vilaka, Grobiņa/Grobina, Ikšķile/Ikskile, Jūrmala/Jurmala and Ādaži/Adazi.
The sample includes successful matches inside the administrative polygons. They cannot estimate
recall. The four city nodes carry Russian names in the PBF, but `local_name` chooses only one alternate,
preferring Chinese. For Rīga, `detail` starts with `里加`. Accent folding explains the `Riga` result.
A later alias index could keep multiple sourced names without changing display text.

## Suggested first pilot build

Start with **one local `LV` place finder and help-point build**. Pin the dated PBF, its clipping GeoJSON and
VARAM's 2026 GeoJSON by the digests in the JSON. Expect about **14.2 MiB** for the two SQLite files before
filtering. Size of a complete detailed map is **not checked**.

1. Reproduce the unfiltered counts above in an isolated output directory. Keep the POI-only database away from
   a shared road database. If another builder supplies the same pins, use `--no-poi` for that integration.
2. Before writing national labels, test candidate points against the official polygons and record exclusions
   for review. Keep Valka and Varakļāni, reject Valga as Latvian and check the lighthouse exception separately.
   Rerun the name probes, class totals and integrity checks after filtering. Carry ODbL notices with the files.
3. Leave the address reader, runtime search changes, extra aliases, AEDs, national thematic layers, roads,
   Setup and publishing for later decisions. This trial creates no road geometry. It cannot satisfy the
   existing country coverage checks for roads, help and water points, terrain, buildings, crops and places.
   Keep `eu-lv` out of the publication list.
