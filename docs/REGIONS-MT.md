# Detailed maps for Malta: a proposal

This is a proposal for discussion. It answers the questions in [MAPS.md](MAPS.md) for Malta, following
[REGIONS.md](REGIONS.md) and the country and subdivision example in [REGIONS-AE.md](REGIONS-AE.md).
The [proposed JSON](regions-mt-proposed.json) records the inputs, terms, boxes and measurements.
No decision has been made. No code reads that file. Nothing here changes a build or ships.

## How things were checked

On **29 December 2026 UTC**, an AI assistant read public records without an account or API key and ran the
repository's code at `2ec41fb`. **Opened** means the named content was fetched and read. **Search only**
means just a result or snippet was available. **Not checked** identifies missing verification. **Measured**
means counted from a response, file or execution here.

Direct requests to `portal.data.gov.mt` returned HTTP 403, as did the
[Planning Authority home page](https://www.pa.org.mt/) (contents **not checked**). The linked catalogue
records below were **opened** as full HTML copies through a web reader. Some copies predate this check by
months. The live origin wording is **not checked**. The portal itself warns that records need confirmation.
The JSON APIs, WFS vector services, WCS raster service and OSM download were tested **directly**. A successful
download establishes access only. Where the terms disagree, the layer stays out.

- **`MT` already means Montana** in both US tables. Keep Malta's existing `eu-mt` map key.
- **One map covers the islands.** The place finder and help points together took 324 KiB. Even the padded
  Northern Region box caught every row.
- **Street names do not locate doors.** There are 8,502 rows and 8,501 distinct street codes. The sampled
  building polygons carry no matching street key.
- **The licence on a catalogue card can be misleading.** Buildings, surface water, flood hazards and Civil
  Protection sites all have service terms that call the catalogue's CC BY 4.0 label into question.
- **A place can be present and still hard to find.** The trial found `Kemmuna`. Typing `Comino` returned
  two islets instead of the island.

## What a region is

The proposal is **one country map** for Malta, Gozo (Għawdex), Comino (Kemmuna) and the smaller islands.
The [Gozo Regional Council][gozo] dates the six-region arrangement to January 2022.
The [Address Registrar][councils] lists 68 local councils under those regions. The
[Regions Dataset][reg] returned six names in Maltese and English. The [NSO districts][nso] are a
different grouping. Ħal Qormi is in Southern Region but Northern Harbour district. NSO groups Comino
with Għajnsielem on Gozo. These pages were **opened** (Gozo and NSO via web copies, Registrar and
region API directly).

### Codes

- **Never use bare `MT` as a US-state key for Malta.** In [address_search.py](../engine/address_search.py),
  `STATE_CODES` paired with `STATE_NAMES` gives Montana. [state_maps.py](../packaging/state_maps.py)
  has `NAMES['MT'] == 'Montana'`. Both `Lastbook-Map-MT.zip` and `addresses/MT.sqlite` would collide.
  A synthetic `us` index named `MT.sqlite` answered `12 Triq il-Kbira MT`. The parser first tries
  `mt` as a street ending, then as the state. An `mt-1` index was outside both supported search schemes.
- [europe-countries.json](../packaging/europe-countries.json) already maps `eu-mt` to Malta, ISO country
  `MT` and extract `malta`. Keep `MT` in a country field. The [publication list](../packaging/country-publication.json)
  is empty. [Setup](../engine/setup/manifest.py) requires `[A-Z]{2}` for address index IDs and
  [carry-over](../engine/setup/install.py) does the same for index filenames. Neither `eu-mt` nor `MT-60`
  fits that convention.
- ISO 3166-2:MT assigns `MT-01` through `MT-68` to **local councils**. The six regional councils have no
  such codes. See [ISO Newsletter I-9, pp. 21–22][iso] (**opened**, historic PDF via web reader) and the
  [UK PCGN Malta factfile][pcgn] (**opened**, council tables and p. 5). The [current ISO browser][obp]
  was **not checked** beyond a 403 and a JavaScript shell. The crosswalk uses council names and islands.
  Valletta is `MT-60`, WFS `MT01101`, NSO key 1 and street-directory locality `0070`. Never join by suffix.

### Boxes

The Planning Authority's [Local Councils Units and Boundaries][council] WFS returned 68
`au:AdministrativeUnit` features for 68 hits. The [GeoJSON][geo] was 4,622,147 bytes, twice with SHA-256
`3519cc54…03cf6810`. Its 68 MultiPolygons contain **72 polygon parts** before dissolving. Count each
exterior once. Birgu's two interior rings are holes. Għajnsielem has five parts, including Comino.

Take extrema of every ring vertex in longitude, latitude order (EPSG:4326). Expand by 0.15° on each side as
in `map_sets.state`, then round outwards to 0.01° as in [REGIONS-NL.md](REGIONS-NL.md).
[build_packs.py](../packaging/build_packs.py) adds the margin without that rounding. Its existing `eu-mt`
box starts from the larger Geofabrik extraction envelope `14.0, 35.5198, 14.8561, 36.333`. The pilot uses
the council-derived box explicitly and leaves packaging alone.

The table rounds raw values for display. The JSON gives full precision and the SHA-256 under `bbox_source`,
one `country`, six `grouped` alternatives and 68 `regions`. The two-digit numbers below come from the
Registrar. Counts include each pilot row in every padded box that contains it, including the edges.
They measure duplication across boxes.

| Area | Councils | Parts | West, south, east, north | With margin | Places | Help points |
|---|---:|---:|---|---|---:|---:|
| **Malta** | **68** | **72** | 14.183597, 35.806390, 14.576307, 36.082434 | **14.03, 35.65, 14.73, 36.24** | **709** | **1,308** |
| 01 Northern | 9 | 9 | 14.318769, 35.881195, 14.490206, 35.998481 | 14.16, 35.73, 14.65, 36.15 | 709 | 1,308 |
| 02 Eastern | 12 | 12 | 14.433866, 35.886988, 14.515052, 35.938167 | 14.28, 35.73, 14.67, 36.09 | 649 | 1,179 |
| 03 Western | 10 | 10 | 14.327950, 35.811834, 14.516539, 35.907780 | 14.17, 35.66, 14.67, 36.06 | 692 | 1,291 |
| 04 Port | 11 | 11 | 14.495320, 35.861608, 14.564529, 35.903686 | 14.34, 35.71, 14.72, 36.06 | 605 | 1,132 |
| 05 Southern | 12 | 12 | 14.450623, 35.806390, 14.576307, 35.895225 | 14.30, 35.65, 14.73, 36.05 | 641 | 1,152 |
| 06 Gozo | 14 | 18 | 14.183597, 36.003944, 14.350337, 36.082434 | 14.03, 35.85, 14.51, 36.24 | 393 | 990 |

Adding the six boxes counts 3,689 places and 7,052 help points. Adding 68 council boxes counts
36,293 and 67,803. A split would need polygon membership or reliable identifiers. Even a single **raw**
box would drop two islets, Filfla and Filflett, south of the WFS minimum. The margin retains them.
See also [About - fpmalta][isles] (**opened**, web copy) for the island group. These are land-data
envelopes. No foreign land enclave or separate overseas pack was identified. Maritime limits and legal
status of individual holes were **not checked**.

**Cross-check.** [geoBoundaries gbOpen MLT ADM1][gb] (**opened**, 2022, built 2 November 2026, SHA-256
`5138702f…0d2e0443`) gave 68 features, 73 parts and `14.183534, 35.806052, 14.576407, 36.083023`.
All four edges differ by less than 0.0006°. The padded boxes agree. Its `shapeISO` repeats `MT-30`
for Mellieħa and Mġarr (ISO `MT-31`). The Xagħra and Xgħajra geometries also appear interchanged.
A representative point per geoBoundaries feature missed its expected WFS council in six cases, including
those three. The test cannot establish why the files differ. Use the official file for **extents**. Shapely
reported a self-intersection in Marsa (`MT-26`), the only invalid WFS geometry. No repair was applied.
Validate the topology separately before attempting any polygon clip.

## Sources, layer by layer

All OSM rows below refer to the same [Geofabrik Malta extract][gf]. OSM counts outside the pilot are
raw tag counts across the full PBF (nodes, ways and relations unless specified). They can overlap and
say nothing about completeness. The JSON gives the exact catalogue, service, metadata and sample URLs.

| Layer | US source today | Proposed source and publisher | Terms | Checked and anonymous access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | Planning Authority (PA), [Digital Terrain Model 2018][dtm] | CC BY 4.0 in catalogue, no conditions in service metadata | **opened**, WCS 2.1 description and TIFF subset. Validate first |
| Water (`water.sqlite`) | USGS NHD | OSM contributors, water areas and channels. Environment and Resources Authority [surface water bodies][water] for comparison | ODbL. Official WFS terms conflict | **opened**, PBF and WFS (19 hits, five sampled) |
| Dams and flood defences | USACE NID | OSM contributors, `waterway=dam` and reservoirs. Energy and Water Agency [Flood Hazard Areas][flood] | ODbL. Official WFS terms conflict | **opened**, PBF and WFS (192 hits, five sampled) |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | PA / Copernicus, [Copernicus Land - corine land cover 2018][clc]. OSM orchard and vineyard tags | CC BY 4.0 in catalogue plus CLMS terms. OSM under ODbL | **opened**, 160 WFS features and PBF |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM contributors for outlines. PA [Large Scale Topography Buildings][buildings] on hold | ODbL. PA terms unresolved | **opened**, PBF and WFS (hits, two GeoJSON pages and GML) |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM contributors for search. Registrar [Localities][loc] and [Regions][reg] for spelling and membership | ODbL and separate CC BY 4.0 | **opened**, built from PBF. JSON lists downloaded |
| Roads (base map) | OSM | OSM contributors via Geofabrik | ODbL | **opened**, 41,697 ways with `highway` including paths. Rendering **not checked** |
| Addresses (`addresses/`) | Overture addresses | Registrar [Streets Dataset][street] for names, OSM contributors for partial address evidence | CC BY 4.0 and separate ODbL | **opened**, [street API][streetapi] and PBF. No national door index verified |
| Help points (`national.sqlite`, `poi`) | OSM | OSM contributors. [Medicines Authority][pharm] as a separate check | ODbL and catalogue CC BY 4.0 respectively | **opened**, PBF built and pharmacy API parsed |

**Terrain.** The catalogue describes 1 m terrain from airborne lidar. [DescribeCoverage][describe] for
`dtm_1m_2018` gives EPSG:32633 with steps of about 0.150002 m and unsigned byte samples. Requesting
E 454000–454031, N 3970000–3970031 returned a 43,339-byte, 207 × 207 GeoTIFF with values 4 to 6 and
0 marked as nodata. Check vertical units, scaling, sea level and spot heights before making contours.
The apparent pixel spacing alone does not establish accuracy. A country raster was **not checked**.

**Water and land.** The PBF has 1,154 `natural=water`, 131 `waterway=stream`, 36 `waterway=dam` and
994 `water=reservoir` objects. None establishes potable water or an inspected defence. The official files
describe Water Framework Directive zones and modelled flood hazards. Neither supplies a verified NID
equivalent. CORINE returned 20 distinct class suffixes with a catalogue minimum mapping unit of 25 ha.
That misses small plots. Keep land cover separate from crop types. OSM has 89 `landuse=orchard` and
10 `landuse=vineyard` objects.

**Buildings.** The [WFS][bcap] answered `resultType=hits` with 142,681 matches. The first 100 and 100 at
`STARTINDEX=70000` were all `Polygon` with `roofEdge` horizontal reference. The five properties were
`beginLifespanVersion`, `conditionOfConstruction`, `heightAboveGround`, `inspireId` and `geometry2D`.
Heights were zero in 21 rows on the first page and none on the second. The feature ID and INSPIRE local ID
supply no documented street join. Neither page had a door number, street code or postcode. These are
two non-random pages. Other records may differ. Never infer an entrance from the nearest roof.
OSM's 38,043 ways with a `building` key are also a different counting unit.

### Help points

The [European Commission][emergency] confirms **112** for Malta (police, ambulance and fire, **opened**).
The pilot counts map features, with no check of opening hours or emergency capabilities.

| What was measured | Result |
|---|---|
| Selected `poi` classes | 158 pharmacies, 14 hospitals, 32 clinics, 66 police, 12 fire stations, 78 fuel, 14 drinking water and two water points |
| Shelters | 62 raw `amenity=shelter` objects, zero output `shelter` rows under the current filters. Do not equate transport shelters with refuges |
| Automated external defibrillators | 72 `emergency=defibrillator` nodes. 15 tagged `access=yes`, eight private, seven customers, one no. Four carried opening hours. No AED class in this builder |
| Other raw tags | 38 `amenity=ferry_terminal` and six `emergency=assembly_point` objects. No dedicated pilot classes |

The [pharmacy API][pharmapi] (**opened**) returned 261 licence rows, 260 numeric pairs in `Lattitude`
(as spelled) and `Longitude`, including all 240 `Community Pharmacies` rows. The other categories include
inpatient facilities. A comparison with 158 OSM pharmacies needs matching and deduplication before
any claim about missing sites. The [Civil Protection Department Sites][cpd] WFS (**opened**) returned nine GML members
despite `numberReturned="0"`. These include different site types. The service terms conflict with the catalogue.

[Official AED Malta Mobile App][aed] and the Malta Resuscitation Council's [Public Access Defibrillators][mrc]
(**opened**) describe registration and discovery. No licensed bulk export was verified. The
[Health Site Finder][finder] page was **opened** via a web copy (direct 403). Its interactive map and
any export were **not checked**.
All three are **not usable as found** for an offline import. Access, currency and condition of individual
devices were **not checked**.

## How addresses are written

The [Universal Postal Union's Malta sheet][upu] (January 2013, **opened**) puts the addressee first, then
the premises and street, uppercase locality, postcode on its own line and `MALTA` for international mail.
Its examples include a number and a name together. Section 2 of [MaltaPost’s posting conditions][post] (**opened**
as indexed PDF text, direct 202 with an empty body) shows a building and flat such as `Bayview Flat 24`
above a numbered street line. Keep unit, house name, door number and letter distinct. A postal box has
no implied building point.

- **Postcode.** Three capital letters, a space and four digits. The letters identify the locality,
  the first three digits the street within it and the last a delivery group. Personal codes can differ.
  `VLT 1117` and `BKR 3000` test the pattern only. Their assignment was **not checked**. Accept a compact
  input and keep all seven characters. Do not derive a postcode from a register ID.
- **Names and numbers.** The [Registrar's FAQs][faq] (**opened**) give an assigned number priority and explain that
  names may recur even on one street. [Gazette 21,754, notice 1773][gazette] (**opened**) records
  `84A` and `92A` in Triq Victor Vassallo and old forms including `Garnet` and `98, Garnet`. Of 1,776
  PBF objects carrying `addr:housename`, 897 also had a number and 879 did not. There were 4,796 with
  both number and street. These counts cannot establish national prevalence.
- **Languages.** Preserve `ċ ġ ħ ż` and the spelling of `Għ`, apostrophes, hyphens and articles.
  The Registrar lists `Triq ir-Repubblika` in Il-Belt Valletta as `00700554`. OSM ways pair that Maltese
  street name with `Republic Street`. Use attested aliases. Distinguish `Ir-Rabat (Malta)` (`RBT`)
  from `Ir-Rabat (Għawdex)`, also Victoria (`VCT`).
- **Directory quality.** The anonymous street response had exactly `street_code`, `street_name`,
  `locality`, `local_council` and `region`. All 8,502 codes were eight-digit strings starting with zero.
  `00640053` appears twice in Is-Siġġiewi with different internal spacing. There were 6,518 distinct
  names, 2,961 rows with a Maltese letter from the four above and 33 rows called `Triq San Ġużepp`.
  There is no parallel English field, point, house number or postcode. In 66 rows, all with prefix
  `0051`, all three location fields were JSON `false`. The 85 locality rows had only 84 distinct
  `locality_Code` values (`0046` occurs for both Il-Qala and In-Nadur). Avoid a prefix join.

### What the current search does

Measured by calling [address_search.py](../engine/address_search.py), including its US and German
parsers. These inputs test parsing. They do not establish deliverability.

| Input | Result at `2ec41fb` |
|---|---|
| `Ħal Qormi`, `Ħaż-Żabbar`, `Għajnsielem`, `Mellieħa` | Both normalizers return `al qormi`, `a abbar`, `g ajnsielem`, `mellie a`. `Triq San Ġużepp` becomes `triq san u epp` |
| `Rabat`, `Valletta`, `Il-Belt Valletta`, `Birkirkara`, `Victoria / Rabat (Gozo)` | `rabat`, `valletta`, `il belt valletta`, `birkirkara`, `victoria rabat gozo`. No alias resolution |
| `VLT 1117`, `BKR 3000` | `_parts_de` treats the digits as house numbers. Neither is read as a postcode. `VLT1117` matches neither address form |
| `12A Triq ir-Repubblika, Il-Belt Valletta VLT 1117` | US number `12A`, blank ZIP, `vlt 1117` left in the words. `12, Triq ir-Repubblika` fails the number-first test |
| `Villa Ċikka Triq il-Kbira` | Neither parser recognises the named premises. With `Flat 2` first, the German parser can read `2` as the house on a street called `flat` |

[build_addresses.py](../tools/build_addresses.py) keeps `country = 'US'` even with a box, requires
number and street, truncates postcodes to five characters and keeps two state characters.
`find_addresses` searches `us` and `de-1` indexes. A future Malta rule should keep the originals,
index NFC and case-folded names plus `ċ→c`, `ġ→g`, `ħ→h` and `ż→z` aliases, parse the postcode before
extracting numbers, and keep both Rabats until an island or postcode resolves them.

The **place finder** is separate. Direct prefix queries on the trial `place_fts` found two `Ir-Rabat`
rows for `Rabat` and none for `Victoria`. The Gozo city has `name:en=Victoria` but `local_name` chooses
Chinese first and stores only one alternative. It never requests `name:mt` or `alt_name`.
`Għajnsielem` worked, `Ghajnsielem` failed, and `Mellieha` found `Il-Mellieħa`. `Valletta` worked,
`Belt Valletta` failed. The SQL probes did not test the server's fallback ranking.

## Licences and attribution

The following pages and licence texts were **opened**. Keep the credit, source and licence URLs with
the offline data. The JSON includes suggested provider credits. Recheck catalogue assignments against
the live records before distribution.

- **[ODbL 1.0][odbl], share-alike.** Use **© OpenStreetMap contributors** and identify the data as
  ODbL 1.0. Follow [OSM copyright][osm] and the [OSMF attribution guidelines][credit]. Keep notices
  and licence text or URL with the database and credit visible on a map. Offer a publicly used
  derivative database in machine-readable form under ODbL, or the complete changes or method under section 4.6
  of the licence. Keep other sources separate while reuse terms are reviewed.
- **[CC BY 4.0][cc], no share-alike.** [Sections 3 and 4][law] require attribution, source and licence
  links where practicable, supplied notices, modification history and an indication of changes.
  Do not imply endorsement or add restrictions. No fixed sentence was found for the Malta records.
  Proposed boundary credit with [source][council] and [licence][cc] links attached is
  “Planning Authority Malta, Local Councils Units and Boundaries (LGD Inspire), CC BY 4.0. Council
  extents calculated and grouped by region.” The [boundary metadata][cmeta] and [terrain metadata][dtmeta]
  indicate no conditions on access and use. Retain the portal credits. Confirm the Registrar and
  pharmacy records before incorporating any names or points.
- **[Copernicus Land Monitoring Service][policy], no share-alike.** The CORINE [service terms][lcap]
  also require source acknowledgement, clear marking of changes and no implication of EU endorsement.
  For a derivative, use “Generated using European Union's Copernicus Land Monitoring Service information”
  with applicable DOI links per [citation guidance][cite]. No DOI was seen in this Malta record.
- **Not usable as found.** Despite catalogue CC BY 4.0, [building metadata][bmeta] and WFS Fees say
  “Conditions apply - contact mappingshop@pa.org.mt to inquire regarding costs and licence of use”.
  [Water][wmeta], [flood][fmeta] and [Civil Protection][cpdmeta] services specify
  [CC BY-NC-ND 4.0][nc] (noncommercial, no sharing adapted material, no share-alike).
  Resolve these discrepancies with the providers before a build. No open AED list was verified.
- **Comparison only.** geoBoundaries reports public domain based on an email (**not checked**), while
  [d-maps' general terms][dterms] require the [original map URL][dmap] and limit maps per publication.
  No geoBoundaries shapes are proposed for redistribution.

## Suggested first pilot build

Start with **one `eu-mt` places and help-points build** in an empty private output directory.
Pin the [dated Malta PBF][pbf] (9,075,389 bytes, data through 28 December 2026 21:21:02 UTC,
SHA-256 `a8a953a5…3d3802ac`) and [council GeoJSON][geo]. Verify both full hashes in
`osm_extract` and `bbox_source` before using them. Retain the inputs if the dated URL expires.
The boundary supplies the box only. The builder reads the PBF.

```powershell
python -B tools/build_places_region.py D:/lastbook-builds/regions/mt/malta-latest.osm.pbf --region Malta --bbox=14.03,35.65,14.73,36.24 --out D:/lastbook-builds/regions/mt/pilot
```

| Measured output | Rows | Bytes | Size |
|---|---:|---:|---:|
| `places.sqlite`, `place` plus `place_fts` | 709 | 172,032 | 168 KiB |
| `national.sqlite`, `poi` only plus builder metadata | 1,308 (332 unnamed) | 159,744 | 156 KiB |
| **Both files** | | **331,776** | **324 KiB** |

On Windows with Python 3.13.13, osmium 4.4.0 and SQLite 3.50.4 both files passed `PRAGMA integrity_check`.
An independent output directory without `--bbox` gave byte-identical files. These sizes are a baseline
for this input and toolchain. Check Valletta, both Rabats, Għawdex, Kemmuna and Filfla, and record
known alias misses separately.

A first builder change should reproduce those files, counts, credits and island checks. Leave out extra
datasets, AED classes, address indexes, search changes, terrain, water, crops, buildings, roads, Setup and
publication. The help file lacks `feat` and `feat_idx`. It cannot replace a full base map or satisfy
the country coverage checks. No installed app or complete map pack was tested.

[gozo]: https://regjunghawdex.gov.mt/en/about-local-council-2/
[councils]: https://address.gov.mt/local-council/
[reg]: https://portal.data.gov.mt/dataset/regions-dataset/resource/64d53d62-7a26-492b-9261-d960bb5364b7
[nso]: https://nso.gov.mt/mt/district-classification/
[iso]: https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/newsletter_i-9.pdf
[pcgn]: https://assets.publishing.service.gov.uk/media/6ab67ebafceb6fb3a6501229/Malta_Toponymic_Factfile.pdf
[obp]: https://www.iso.org/obp/ui/#iso:code:3166:MT
[council]: https://portal.data.gov.mt/dataset/local-councils-units-and-boundaries/resource/64500b38-6b3f-4ae6-9e39-0bbf08f6684e
[geo]: https://haleconnect.com/ows/services/org.1261.27899a9f-4361-4e9c-a73e-148512500919_wfs?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=au:AdministrativeUnit&COUNT=100&SRSNAME=EPSG:4326&OUTPUTFORMAT=application%2Fgeo%2Bjson
[isles]: https://fpmalta.gov.mt/about/
[gb]: https://www.geoboundaries.org/api/current/gbOpen/MLT/ADM1/
[gf]: https://download.geofabrik.de/europe/malta.html
[dtm]: https://portal.data.gov.mt/dataset/digital-terrain-model-2018/resource/ae75c703-caff-4d98-bb7e-e71e598ac706
[water]: https://portal.data.gov.mt/dataset/surface-water-bodies-for-the-maltese-catchment-area-wfd/resource/30bad295-7d2f-443d-86b2-72334ee00fc1
[flood]: https://portal.data.gov.mt/dataset/flood-hazard-areas/resource/51e317ac-a680-45a4-afcb-157bf21defb9
[clc]: https://portal.data.gov.mt/en_GB/dataset/copernicus-land-corine-land-cover-2018/resource/946a18c6-af6d-4ebc-a2c6-4475be21b061
[buildings]: https://portal.data.gov.mt/dataset/large-scale-topography-buildings/resource/b36c185f-fa58-4134-9bfc-ccda7bd8e629
[loc]: https://portal.data.gov.mt/dataset/localities-dataset/resource/4e675914-65f2-4aaf-a6fc-6dff31a71144
[street]: https://portal.data.gov.mt/dataset/streets-dataset/resource/0fa48b58-287e-46c2-808b-0c59e2c53f4b
[streetapi]: https://data.gov.mt/address-localities/streets
[describe]: https://malta.coverage.wetransform.eu/dtm_1m_2018/ows?SERVICE=WCS&VERSION=2.1.0&REQUEST=DescribeCoverage&COVERAGEID=dtm_1m_2018
[bcap]: https://haleconnect.com/ows/services/org.1261.af1f626c-3200-4fb6-8ae0-a3426b6b4a6e_wfs?SERVICE=WFS&Request=GetCapabilities
[emergency]: https://digital-strategy.ec.europa.eu/en/policies/112
[pharm]: https://portal.data.gov.mt/en_GB/dataset/licensed-pharmacies-in-malta-and-gozo/resource/d78c04b8-95cd-42fd-b540-10f18ce0cfdd
[pharmapi]: https://data.gov.mt/Pharmacy/V1/Pharmacy
[cpd]: https://portal.data.gov.mt/dataset/civil-protection-department-sites/resource/54fba04a-d847-4d3a-b132-043420d71daf
[aed]: https://www.aedmalta.eu/2025/08/official-aed-malta-mobile-app.html
[mrc]: https://www.resus.org.mt/post/aeds-save-lives
[finder]: https://myhealth.gov.mt/HealthSiteFinder
[upu]: https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/mltEn.pdf
[post]: https://www.maltapost.com/file.aspx?f=73933
[faq]: https://address.gov.mt/faqs/
[gazette]: https://address.gov.mt/wp-content/uploads/2026/11/20261120DR.pdf
[odbl]: https://opendatacommons.org/licenses/odbl/1-0/
[osm]: https://www.openstreetmap.org/copyright/en
[credit]: https://osmfoundation.org/wiki/Licence/Attribution_Guidelines
[cc]: https://creativecommons.org/licenses/by/4.0/
[law]: https://creativecommons.org/licenses/by/4.0/legalcode.en
[cmeta]: https://haleconnect.com/services/bsp/org.1261.27899a9f-4361-4e9c-a73e-148512500919/md/dataset/dataset1
[dtmeta]: https://malta.coverage.wetransform.eu/metadata/ee525322-be6d-4577-b174-1aa415b2f661.xml
[policy]: https://land.copernicus.eu/en/data-policy
[lcap]: https://haleconnect.com/ows/services/org.1261.169038a1-ffb2-47af-ba91-1ac3aa66d878_wfs?SERVICE=WFS&Request=GetCapabilities
[cite]: https://land.copernicus.eu/en/faq/data-use-terms-and-conditions/how-do-i-cite-clms-data
[bmeta]: https://haleconnect.com/services/bsp/org.1261.af1f626c-3200-4fb6-8ae0-a3426b6b4a6e/md/dataset/dataset1
[wmeta]: https://haleconnect.com/services/bsp/org.1261.d2360bd0-2c61-418b-b13b-8ec3958cee60/md/dataset/dataset1
[fmeta]: https://haleconnect.com/services/bsp/org.1261.88b609e2-a072-46e7-9ab0-8372067ca184/md/dataset/dataset1
[cpdmeta]: https://haleconnect.com/services/bsp/org.1261.d6ef3ad5-30c5-43a0-9648-a55c0931ab33/md/dataset/dataset1
[nc]: https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en
[dterms]: https://d-maps.com/conditions.php?lang=en
[dmap]: https://d-maps.com/carte.php?num_car=60336&lang=en
[pbf]: https://download.geofabrik.de/europe/malta/malta-261228.osm.pbf
