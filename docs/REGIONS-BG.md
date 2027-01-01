# Detailed maps for Bulgaria: a proposal

This proposal for discussion covers all 28 Bulgarian provinces. The decision for maintainers is whether to
start with **one country map under the existing `eu-bg` key**. The first builder change could produce just
the place finder and help points. [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md) describe the US layers
and the design questions. No code reads [regions-bg-proposed.json](regions-bg-proposed.json).
Nothing here changes a build or ships with the app.

## How things were checked

An AI assistant checked the sources on **31 December 2026 UTC** without signing in and ran the repository's
unchanged place builder at `7abe0b4`. Dates of retrieval are separate from dates represented by the data.

- **opened** means the named page, response, file or indicated portion was fetched and read.
- **search only** means the evidence came from a search result and could not be read on the page itself.
- **not checked** identifies missing evidence, including failed requests. HTTP 200 alone proves little.
- **Measured** figures come from the stated files or function calls. No installed map or app was tested.

Four findings shape the proposal.

- **One national trial fits in two small files.** The scratch trial produced 10,116 places and 22,605 help points in
  4.30 MiB. Cutting the same points by the 28 padded rectangles would count 28,812 place rows.
- **The extract crosses borders.** It contains the Turkish village of Sislioba. The trial labels it
  Bulgarian. A box alone cannot assign a country.
- **Place and address search handle Cyrillic differently.** The place finder indexes one alternate name. The address normalizers discard Cyrillic.
  The two searches need separate tests.
- **Redistribution terms vary by file.** The agricultural agency supplies explicit CC BY 4.0
  terms. The two cadastral ZIPs were readable but lacked a verified redistribution grant.

## What a region is

Bulgaria has 28 provinces (*области*, *oblasti*) and 265 municipalities (*общини*, *obshtini*) in the
[NSI register](https://www.nsi.bg/nrnm/ekatte/index) (opened, counted). A province is the closest analogue of a state.
Keep those identities for labels and a possible later split. With the current extract a national search
index takes one builder run and avoids shipping the same towns repeatedly. Revisit the split
once there are actual sizes for detailed streets, buildings and relief.

### Codes

Use `BG` for Bulgaria and retain the two digits in `BG-01` through `BG-28` (ISO 3166-2:BG).
The [UK PCGN factfile](https://assets.publishing.service.gov.uk/media/69b173d924c6431b84f0e46d/Bulgaria_Toponymic_factfile.pdf) p. 3 (opened), [ISO newsletter II-3](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-3_2011-12-13.pdf) p. 15
(historical, opened via the web reader) and the file's `shapeISO` fields support the assignments.
The current [ISO browsing page](https://www.iso.org/obp/ui/#iso:code:3166:BG) was **not checked** (403).
The labels below are for display. `SOF` is the capital province `BG-22` (Sofia-Grad), `SFO` is
`BG-23`. Both use seat code `68134`. The three-letter EKATTE codes belong to a separate namespace.

- **Collision check.** Neither `BG` nor any of the 28 full codes occurs in the 52 `STATE_CODES` in
  [address_search.py](../engine/address_search.py) or the 52 keys of `NAMES` in
  [state_maps.py](../packaging/state_maps.py). Numeric suffixes alone are unsuitable identifiers.
- **Packaging.** [europe-countries.json](../packaging/europe-countries.json) already maps `eu-bg` to
  `Bulgaria`, ISO `BG`, extract `bulgaria`. [country-publication.json](../packaging/country-publication.json)
  has an empty `countries` object. Keep it empty for this pilot. Address IDs in `engine/setup/manifest.py`
  and carry-over filenames in `engine/setup/install.py` require two capital letters. `BG` fits that pattern.
  `eu-bg` and the province codes do not.

### Boxes

The [geoBoundaries gbOpen BGR ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/BGR/ADM1/) identifies
`BGR-ADM1-22928101`, representing 2019, built 15 December 2026. Its
[full GeoJSON snapshot](https://www.geoboundaries.org/data/snapshots/64c2d8ecd0fe8481558ab931dbeeb8a5f74353ee79406e3b10576d22fb4e03ed/gbOpen/BGR/ADM1/geoBoundaries-BGR-ADM1.geojson) (opened, 365,371 bytes, SHA-256
`3dbc92aa…7d527940`) has 28 single polygons with 9,180 positions including ring closures. It is
a static file. The JSON gives its full digest, feature IDs, position counts and unrounded extrema.

Take every vertex in longitude/latitude degrees. Use the same 0.15° margin as `map_sets.state`,
then round the western and southern limits down and the eastern and northern limits up to 0.01°
for this proposal. Compute from full precision. The raw display below uses five decimals.
Pieces count polygons in this snapshot. All box columns run **west, south, east, north**.

| Code | Name | Български | EKATTE | Pieces | Raw box | With 0.15° margin |
|---|---|---|---|---:|---|---|
| `BG` | Bulgaria | България | — | 28 | 22.34820, 41.23384, 28.60972, 44.21032 | 22.19, 41.08, 28.76, 44.37 |
| `BG-01` | Blagoevgrad | Благоевград | BLG | 1 | 22.87276, 41.31442, 24.11330, 42.18568 | 22.72, 41.16, 24.27, 42.34 |
| `BG-02` | Burgas | Бургас | BGS | 1 | 26.56092, 41.90254, 28.03459, 42.96599 | 26.41, 41.75, 28.19, 43.12 |
| `BG-03` | Varna | Варна | VAR | 1 | 27.07034, 42.82506, 28.05088, 43.59706 | 26.92, 42.67, 28.21, 43.75 |
| `BG-04` | Veliko Tarnovo | Велико Търново | VTR | 1 | 25.06824, 42.76279, 26.17185, 43.64850 | 24.91, 42.61, 26.33, 43.80 |
| `BG-05` | Vidin | Видин | VID | 1 | 22.34820, 43.39239, 23.05184, 44.21032 | 22.19, 43.24, 23.21, 44.37 |
| `BG-06` | Vratsa | Враца | VRC | 1 | 23.31485, 43.00024, 24.30382, 43.80136 | 23.16, 42.85, 24.46, 43.96 |
| `BG-07` | Gabrovo | Габрово | GAB | 1 | 24.84940, 42.73922, 25.63027, 43.21043 | 24.69, 42.58, 25.79, 43.37 |
| `BG-08` | Dobrich | Добрич | DOB | 1 | 27.20872, 43.31166, 28.60972, 44.01273 | 27.05, 43.16, 28.76, 44.17 |
| `BG-09` | Kardzhali | Кърджали | KRZ | 1 | 24.97864, 41.23384, 25.94638, 41.90974 | 24.82, 41.08, 26.10, 42.06 |
| `BG-10` | Kyustendil | Кюстендил | KNL | 1 | 22.35749, 42.01733, 23.51821, 42.63923 | 22.20, 41.86, 23.67, 42.79 |
| `BG-11` | Lovech | Ловеч | LOV | 1 | 23.95623, 42.71949, 25.13150, 43.38071 | 23.80, 42.56, 25.29, 43.54 |
| `BG-12` | Montana | Монтана | MON | 1 | 22.73797, 43.11499, 23.63339, 43.85318 | 22.58, 42.96, 23.79, 44.01 |
| `BG-13` | Pazardzhik | Пазарджик | PAZ | 1 | 23.76003, 41.67637, 24.51777, 42.62654 | 23.61, 41.52, 24.67, 42.78 |
| `BG-14` | Pernik | Перник | PER | 1 | 22.43406, 42.35665, 23.28049, 42.89565 | 22.28, 42.20, 23.44, 43.05 |
| `BG-15` | Pleven | Плевен | PVN | 1 | 23.94807, 43.22157, 25.23046, 43.75592 | 23.79, 43.07, 25.39, 43.91 |
| `BG-16` | Plovdiv | Пловдив | PDV | 1 | 24.33434, 41.69606, 25.32843, 42.79838 | 24.18, 41.54, 25.48, 42.95 |
| `BG-17` | Razgrad | Разград | RAZ | 1 | 26.04403, 43.33682, 27.00676, 43.94647 | 25.89, 43.18, 27.16, 44.10 |
| `BG-18` | Ruse | Русе | RSE | 1 | 25.45408, 43.31642, 26.53213, 44.02326 | 25.30, 43.16, 26.69, 44.18 |
| `BG-19` | Silistra | Силистра | SLS | 1 | 26.33982, 43.66551, 27.69652, 44.13833 | 26.18, 43.51, 27.85, 44.29 |
| `BG-20` | Sliven | Сливен | SLV | 1 | 25.79551, 42.24453, 26.70059, 43.03831 | 25.64, 42.09, 26.86, 43.19 |
| `BG-21` | Smolyan | Смолян | SML | 1 | 24.07510, 41.30745, 25.17867, 41.92695 | 23.92, 41.15, 25.33, 42.08 |
| `BG-22` | Sofia City | София (столица) | SOF | 1 | 23.03112, 42.41506, 23.65182, 42.89241 | 22.88, 42.26, 23.81, 43.05 |
| `BG-23` | Sofia | София | SFO | 1 | 22.73957, 42.09479, 24.47826, 43.20651 | 22.58, 41.94, 24.63, 43.36 |
| `BG-24` | Stara Zagora | Стара Загора | SZR | 1 | 24.97548, 42.02387, 26.17365, 42.79485 | 24.82, 41.87, 26.33, 42.95 |
| `BG-25` | Targovishte | Търговище | TGV | 1 | 25.93360, 42.94897, 26.78343, 43.56185 | 25.78, 42.79, 26.94, 43.72 |
| `BG-26` | Haskovo | Хасково | HKV | 1 | 25.22837, 41.31529, 26.57209, 42.22058 | 25.07, 41.16, 26.73, 42.38 |
| `BG-27` | Shumen | Шумен | SHU | 1 | 26.52029, 42.89844, 27.42817, 43.72741 | 26.37, 42.74, 27.58, 43.88 |
| `BG-28` | Yambol | Ямбол | JAM | 1 | 26.15613, 41.93422, 27.04474, 42.71028 | 26.00, 41.78, 27.20, 42.87 |

### Where the outlines disagree

- **Official comparison, opened.** [NSI spatial files](https://www.nsi.bg/nrnm/spatial-data-files), [2024.1 archive](https://www.nsi.bg/nrnm/download/3/spatial-data-files),
  reference date 31 December 2024. Transform all 596,640 positions in `Oblasti_Regioni` where
  `UnitLevel=NUTS3` from EPSG:9391 to EPSG:4326 with longitude first. The envelope is
  `22.35715549, 41.23536778, 28.60758966, 44.21543997`. Each edge is within 0.009° of the country
  box. At province level none of the 28 raw boxes fully encloses its corresponding NSI shape. All 28
  padded boxes do. The largest edge difference is about 0.1093° on Razgrad's west side.
- **Detached land.** NSI has 32 polygons. Burgas has two additional offshore parts, Ruse a detached
  piece adjoining Veliko Tarnovo and Targovishte, and Stara Zagora one adjoining Lovech and Gabrovo.
  The simpler file has no separate parts for these. Sofia City also touches Pernik even though its
  padded rectangle fits entirely inside Sofia Province's raw box. These observations describe file
  geometry only. No overseas region is proposed.
- **Independent comparison, opened.** [Natural Earth 1:10m Admin 0](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson),
  `ADM0_A3=BGR`, gives `22.345023, 41.238104, 28.603526, 44.228435`. Use it to compare extent only.
- **Extract and packaging.** The dated PBF header and the 278 positions of the
  [Geofabrik mask](https://download.geofabrik.de/europe/bulgaria/bulgaria.poly) give `22.34875, 41.22681, 29.18819, 44.21777`.
  This is `country.pilot_coverage_bbox`. It extends east into the Black Sea. `country.bbox` describes
  the 28 ADM1 shapes. The repository's November extract box `22.3487, 41.2268, 29.1882, 44.2178`
  becomes `22.1987, 41.0768, 29.3382, 44.3678` under `build_packs.country_box`, which adds the
  margin directly. None of these rectangles guarantees coverage of a specific island or street.
- **Border test, opened.** [OSM node 1495059787](https://www.openstreetmap.org/node/1495059787)
  ([v6 JSON](https://api.openstreetmap.org/api/0.6/node/1495059787.json)), Sislioba / Блаца, is in
  [Demirköy, Türkiye](https://www.wikidata.org/wiki/Q3624092). At `27.9135250 E, 41.9671900 N` it falls inside the
  Geofabrik mask and outside all 28 ADM1 polygons by point-in-polygon testing. The node is in the PBF.
  The trial retains it as a village with detail `Bulgaria (OpenStreetMap)`. A Bulgaria-only index should exclude it. A map retaining border context should
  identify it separately.

### Cost of using rectangles

Of 378 pairs of province boxes, 68 intersect with positive area before padding and 107 after.
Counting each stored trial coordinate once in every rectangle containing it, edges included, gives
the following results. This measures duplication in a hypothetical split, without building 28 packs.

| Rows | Input | Copies in raw boxes | Copies in padded boxes | In multiple padded boxes | In no padded box | In both Sofia boxes, padded |
|---|---:|---:|---:|---:|---:|---:|
| Places | 10,116 | 17,427 | 28,812 | 9,020 | 0 | 1,482 |
| POIs | 22,605 | 37,587 | 64,927 | 19,194 | 0 | 5,840 |

The same stored points tested against the actual polygons give different counts. Using Shapely
`covers` on any component gives 10,104 places and 22,602 POIs in the Geofabrik mask, 9,938 and
22,232 in geoBoundaries, and 9,993 and 22,512 in NSI. A mismatch alone cannot determine nationality.
For example, the trial's **остров Свети Иван** (Saint Ivan Island) islet centroid at
`27.6916064 E, 42.4385180 N` is in the extract mask and NSI Burgas but outside every gbOpen
polygon. A strict cut there would discard it. Sislioba lies outside the NSI polygons too.

Use boxes to fetch candidates. For assignment use a trustworthy region code or a checked outline
that retains detached parts, and review the boundary cases before dropping rows.

## Sources, layer by layer

The [Geofabrik Bulgaria listing](https://download.geofabrik.de/europe/bulgaria/index.html) (opened) supplies the PBF for all OSM rows.
The JSON records the download and service URLs. **Not usable as found** means hold
the dataset out of distributed maps until the missing permission or access is resolved.

| Layer | US source today | Proposed source and publisher | Licence and anonymous access | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | Copernicus GLO-30, ESA / Airbus | WorldDEM-30, unsigned S3 | opened, one TIFF header |
| Water (`water.sqlite`) | USGS NHD | OSM contributors, waterways and water polygons. Executive Environment Agency WFS for comparison | ODbL 1.0, PBF. WFS anonymous, reuse unresolved | opened |
| Dams and flood defences | USACE NID | OSM contributors, dams, weirs and dykes. Military Geographic Service inventory candidate | ODbL 1.0, PBF. Military download unresolved | opened metadata, military service not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | State Fund Agriculture, 2025 declared agricultural parcels | CC BY 4.0, public ZIP | opened, sampled |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OSM contributors, footprints and tagged heights. AGKK as a later candidate | ODbL 1.0, PBF. KAIS ZIPs anonymous, rights unresolved | opened |
| Places (`places.sqlite`) | USGS GNIS, Census and OSM | OSM contributors, named nodes and areas. NSI EKATTE for checks | ODbL 1.0, PBF. NSI ZIP and point archive anonymous, reuse unresolved | opened, OSM built |
| Roads and base map | OSM | OSM contributors, highway features | ODbL 1.0, PBF | opened, road build not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps | Defer. OSM address tags, GRAO classifier and AGKK fields investigated | ODbL 1.0 for OSM. No verified open national address index | opened descriptions and samples, GRAO export not checked |
| POIs (`national.sqlite`) | OSM | OSM contributors, health, water, supplies and other help points | ODbL 1.0, PBF | opened, built |

### What the national portals actually provide

**Open data.** The ministry's [Отворени данни](https://midt.gov.bg/bg/digital-transformation/data/opendata) and [Данни с висока стойност](https://midt.gov.bg/bg/digital-transformation/data/hvd)
were opened. [data.egov.bg](https://data.egov.bg/), its `/api` and `/api/listDatasets` returned 403,
including an anonymous listing POST. Portal terms, datasets and credential requirements are **not checked**.
[Commission Implementing Regulation (EU) 2023/138](https://eur-lex.europa.eu/legal-content/BG/TXT/?uri=CELEX%3A32023R0138) Article 4(3) and Annex 1
(opened in Bulgarian and in the [English PDF](https://publications.europa.eu/resource/cellar/a278a3e0-9864-11ed-b508-01aa75ed71a1.0006.01/DOC_1)) set reuse conditions for
specified high-value datasets. They allow CC0, CC BY 4.0 or equivalent or less restrictive terms.
This does not identify a particular file's licence or attribution. Check the publisher's record.

**Crops.** [Споделяне на данни с висока стойност](https://seu.dfz.bg/drupal/opendata) expressly names CC BY 4.0.
The [2025 metadata](https://seu.dfz.bg/drupal/system/files/doc/ds_prc_2025_public_shp_xml.zip) confirms it. Anonymous ranges of the
[479,791,600-byte ZIP](https://seu.dfz.bg/drupal/system/files/doc/ds_prc_2025_public_shp.zip) returned the central directory, a polygon Shapefile header
and a DBF header reporting 1,122,752 records. The first record was pasture, claim year 2025.
The file uses EPSG:32635. Inspect `CROP_CODE` and `CROP_NAME` before mapping them to Lastbook's orchard,
vineyard and berry classes. These are declarations for aid, with no assurance of completeness or
ground truth. Full geometry, code mapping and coverage outside the scheme are **not checked**.

**Buildings.** [AGKK](https://www.cadastre.bg/) and [КАИС Портал — Отворени данни](https://kais.cadastre.bg/bg/OpenData) were opened.
The page's public session and form token let `POST /bg/OpenData/Read` list 28 provincial folders
without a key. Two anonymous `сгради.zip` downloads in Bansko municipality contained BGS2005 polygons.
In Осеново (54136) none of 37 records had both `strename` and `strnum`. In Банско (02676) 7,499 of
9,218 had both, but only 2,485 distinct trimmed pairs. Buildings can share an address. This local
comparison gives no national coverage rate. Neither archive supplied a licence file.
The [AGKK site terms](https://www.cadastre.bg/obshti-usloviya-za-polzvane-na-saita) cover personal, non-commercial site use. The
[KAIS service terms](https://kais.cadastre.bg/bg/Terms) restrict third-party provision and require registration for services.
The exact scope over open downloads is unresolved. [Buildings - GCCA](https://inspireportal.egov.bg/geonetwork/srv/api/records/602ad10f-cdd5-49cc-b919-50dc45825bb3/formatters/xml) cites Tariff № 14
and links a view service whose capabilities opened. The ZIPs and service are **not usable as found**.

**Water and topography.** The [INSPIRE Geoportal](https://inspire.egov.bg/en) and its catalogue opened. These are
independent service checks, all **not usable as found** for redistribution.

- Executive Environment Agency WFS 2.0 returned one projected line for
  [Watercourse](https://inspire.eea.government.bg/geoserver/inspire/ows?service=wfs&version=2.0.0&request=GetFeature&typeNames=inspire:HY.PhysicalWaters.Waterbodies.Watercourse&count=1&outputFormat=application/json) (804 matches) and one polygon for [StandingWater](https://inspire.eea.government.bg/geoserver/inspire/ows?service=wfs&version=2.0.0&request=GetFeature&typeNames=inspire:HY.PhysicalWaters.Waterbodies.StandingWater&count=1&outputFormat=application/json)
  (37 matches), both EPSG:32635. These are server match counts. The metadata says “No conditions
  apply to access and use”. No named open licence or specific redistribution terms were identified.
  A mapped water body gives no assurance of drinkability.
- [Dam Or Weir](https://inspireportal.egov.bg/geonetwork/srv/api/records/9715ccb2-654f-4bb2-abcf-8d1b0c0e4448/formatters/xml) and [Watercourse](https://inspireportal.egov.bg/geonetwork/srv/api/records/ac581863-2d73-4bc0-a20c-d7cbc360edbc/formatters/xml) metadata opened. Military WFS and WMS
  capabilities timed out. The environment ministry's [flood WFS](https://isurn.moew.government.bg/arcgis/services/ISURN_Inspire/ISURN_Inspire/MapServer/WFSServer?service=WFS&version=2.0.0&request=GetFeature&typeNames=ISURN_Inspire_ISURN_Inspire:nzHazardAreaS&count=1) returned one modelled
  hazard area. A hazard zone is unsuitable as an inventory of physical defences.
- [Digital Elevation Model](https://inspireportal.egov.bg/geonetwork/srv/api/records/ac4118bf-b7b8-460b-822e-06757790a54e/formatters/xml) lists access limits and charges. The military service
  timed out. [Border-zone elevation](https://inspireportal.egov.bg/geonetwork/srv/api/records/a5f5b3c3-0376-4d0f-9358-a1fd5fdeab14/formatters/xml) describes copyrighted contours. One advertised
  route returned 404 and the alternate WMS capabilities opened. Neither establishes open terrain tiles.

**Terrain alternative.** The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) and [AWS registry](https://registry.opendata.aws/copernicus-dem/) describe
a surface model that includes trees and buildings. The [public list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) includes all
28 one-degree cells of the ADM1 box and 30 of 32 across the unpadded PBF envelope. `N42 E029` and
`N43 E029` are absent. An unsigned range GET for the Sofia cell `N42 E023` returned HTTP 206 and a
TIFF header, 16,384 of 41,776,099 bytes. Other tile contents and seam quality are **not checked**.

### Settlements and addresses

[ЕКАТТЕ – НРНМ](https://www.nsi.bg/nrnm/ekatte/index) and the [NSI JSON ZIP](https://www.nsi.bg/nrnm/ekatte/zip/download?files_type=json)
opened anonymously. Ignoring the timestamp object in `ek_atte.json` leaves 5,256 distinct coded records
(4,997 `с.`, 257 `гр.`, two `ман.`), marked current to **15 May 2026**. They have Bulgarian and Latin
names, settlement, province and municipality IDs, with no point fields. Keep leading zeros such as
`07079` for Burgas. [Абланица / Ablanitsa](https://www.nsi.bg/nrnm/ekatte/territorial-units) occurs as `00014` in
`BLG52` and `00028` in `LOV18`. A name alone makes a poor join key. The separate
[developer service](https://www.nsi.bg/nrnm/pages/za-razrabotchitsi) requires requested credentials.

**NSI also publishes settlement points.** The anonymous [NSI 2025.1 archive](https://www.nsi.bg/nrnm/download/4/spatial-data-files)
(opened, reference date 31 December 2025) includes 5,256 EPSG:4326 points in `Naseleni_mesta`.
The set of `Identifier` values matched all 5,256 EKATTE codes in the later JSON. The GeoPackage
has `Name`, `NameLatin`, municipality and province fields. It is a useful candidate for a future
gazetteer. The archive asks for NSI credit and refers to the same licence discussed below.
Matching identifiers establish neither unchanged names nor permission to redistribute a derivative.

[GRAO](https://www.grao.bg/esgraon.html) maintains the national classifier of current and permanent
addresses (НКНПА). [Articles 121–124](https://grao.bg/normact/NaredbaFunkcESGR.pdf) describe municipal inputs,
settlement and location codes, building number and entrance. They list no coordinate fields. Floor and
apartment data on personal records are outside this proposal. The [RegiX listing](https://info-regix.egov.bg/public/administrations/MRRB/registries)
is **search only** (JavaScript shell). The [access process](https://iaieu.web.egov.bg/agency-iaieu/horizontalni-sistemi/regix) requires a
signed application. An anonymous licensed classifier export is **not checked**. The opened
[Overture attribution list](https://docs.overturemaps.org/attribution/) has no Bulgaria entry in Addresses. Actual release rows
were **not checked**. None of those sources establishes a national address point layer usable as found.

## How addresses are written

[Bulgarian Posts, ОБЩИ УСЛОВИЯ](https://www.bgpost.bg/cms/static/%D0%9E%D0%A3_2023.pdf) §31.4 and the
[UPU sheet, Bulgaria (Rep.)](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/bgrEn.pdf) (May 2017) were opened.
Write the recipient, then street and number or housing estate and block, with any entrance, floor and
apartment. Include the province where needed, then **four digits before the locality**, for example
`1000 София`. Put the country last for international mail. Domestic addresses normally use Cyrillic,
international addresses Latin letters and Arabic numerals. Keep the postcode as text.

| Part | Meaning | Example or rule |
|---|---|---|
| `ул.` улица, `бул.` булевард, `пл.` площад | Street, boulevard, square | `ул. „Иван Денкоглу“ № 22В`, `пл. „Мегдана“ № 2а` |
| `ж.к.` жилищен комплекс, `бл.` блок | Housing estate and block | In `ж.к. Младост 1, бл. 23` the 1 belongs to the estate |
| `вх.` вход, `ет.` етаж, `ап.` апартамент | Entrance, floor, apartment | `вх. Б, ет. 2, ап. 4` qualifies a building |

The [Novi Iskar contact page](https://novi-iskar.sofia.bg/kontakti.html) supplies the lettered numbers
(opened). The estate and unit examples illustrate parsing. Keep suffixes, ranges and blocks intact,
accept optional `№`, periods and quotation marks, and never turn a unit number into a different building.
Store the original spelling, normalize a separate search form to NFC and casefold it. Retain `й`, `ъ`,
`ь` and accents in the source. Accept supplied alternate street and settlement names, including
Latin spellings with diacritics such as the UPU's `Aleksandŭr`. The published
[Transliteration Act](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=16943) arts. 4–6 (opened) includes `ж → zh`,
`щ → sht`, `ъ → a` and final `ия → ia` as in `София → Sofia`. The mapping loses distinctions.
Index aliases alongside the Cyrillic form instead of guessing the original from a Latin query.

### What the current code does

Measured by calling [engine/address_search.py](../engine/address_search.py) at `7abe0b4`.

| Input | Result |
|---|---|
| `ул. Шипка 12А, 1000 София` | Both normalizers return `12 1000`. `is_address_query` is false and `_parts_de` returns `None`. |
| `ul. Shipka 12A, 1000 Sofia` | `_parts_de` takes `1000` as house number, puts `12a` in the street and finds no postcode. |
| `1000 София` | The US number-first test passes. `_parts` returns house `1000`, no street and no ZIP. The five-digit German postcode exception in `server.places` cannot rescue this form. |
| `ж.к. Младост 1, бл. 23, вх. Б, ап. 4` | Both normalizers leave `1 23 4`. The entrance letter disappears. |

`find_addresses` selects `us` or `de-1` indexes. [build_addresses.py](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, takes the first five postcode characters and only two region
characters. All `BG-xx` would collapse to `BG`. A Bulgarian rule needs explicit postcode, locality,
street and block parsing shared by the index and search, with tests for repeated settlement names.

## Licences and attribution

- **OpenStreetMap, ODbL 1.0, database share-alike.** Use
  [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) with a visible credit and the
  [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) URL in the offline documentation and database. Preserve notices.
  Public use of a derivative database requires the corresponding offer of a machine-readable
  database or qualifying alterations. See the [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  and licence §§4.2–4.6 (opened). Keep sources with different conditions separable.
- **Province boxes, no share-alike identified.** The country record and its
  [Wikimedia source](https://commons.wikimedia.org/wiki/File:Bulgaria_municipalities.svg) say public domain. Follow
  [geoBoundaries' credit requirement](https://www.geoboundaries.org/#usage) (opened) in credits or help.
  Proposed offline line — “geoBoundaries — https://www.geoboundaries.org/ (gbOpen BGR ADM1, 2019, Wikimedia Commons, Bulgaria municipalities.svg). Province envelopes calculated and padded by Lastbook.” Natural Earth, used for comparison, is
  [public domain](https://www.naturalearthdata.com/about/terms-of-use/) (opened via web reader).
- **Agricultural parcels, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Proposed credit for a
  reprojected and grouped layer — “ДФЗ-РА (State Fund Agriculture, Paying Agency), Декларирани земеделски парцели за кампания 2025, https://seu.dfz.bg/drupal/opendata, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Lastbook reprojected and grouped the declared crops.” Retain supplied rights and modification notices,
  including the agency's disclaimer of completeness, accuracy and fitness for the user's purpose.
- **NSI, GRAO, KAIS and the national INSPIRE candidates are not usable as found for a derived pack.**
  NSI's spatial archive permits free access and use with credit to “National Statistical Institute of
  Bulgaria (NSI)” and identifies cadastral agency geometry. The [English version of the linked v2.0 licence](https://www.nsi.bg/en/file/download/89d7b6548eacd55beb93af211dbcdf596ad2b5fd)
  (opened, 11 August 2022, §§2.1–2.2) limits redistribution of derivative or collective works
  and excludes third-party information from its grant. Its scope over EKATTE and this geometry is
  unclear. Use the records for comparison only pending clarification. Both NSI archives carry the same source-credit condition.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), no share-alike.** The GLO-30-F section,
  Article 6 (opened), specifies source notices. For unchanged data use “© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.”
  For modified terrain use “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. In either case include the following liability notice, avoid
  implied endorsement and pass the obligations on to subsequent distributors.

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

## Scratch trial results

The [dated extract](https://download.geofabrik.de/europe/bulgaria/bulgaria-261230.osm.pbf) holds OSM data up to **2026-12-30T21:21:26Z**. It was retrieved
2026-12-31 UTC, 181,357,241 bytes. The [publisher MD5](https://download.geofabrik.de/europe/bulgaria/bulgaria-261230.osm.pbf.md5) matched
`eff11779a01c9feb577cc1113a400825`. Pin SHA-256
`4209fafda158258722844dcc20723589ea0f910919f3efc162d6ff35150b3290`. Retain the dated bytes if the file rolls off the server.

Run from the worktree root on Windows with Python 3.13.13, SQLite 3.50.4 with FTS5 and
`osmium==4.4.0`. Put the verified input and dependencies under the paths below. Use an
empty output folder. The last line is the exact builder invocation. No `--bbox` or second extract.

```powershell
$D = 'D:\lastbook-builds\regions\bg\trial'
$env:TMP = $D
$env:TEMP = $D
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PYTHONUTF8 = '1'
$env:PYTHONPATH = "$D\lib"
python -B tools/build_places_region.py D:\lastbook-builds\regions\bg\trial\bulgaria-261230.osm.pbf --region Bulgaria --out D:\lastbook-builds\regions\bg\trial\build
```

[build_places_region.py](../tools/build_places_region.py) printed 10,117 place and 22,606 POI
candidates. `INSERT OR IGNORE` and the unique keys left **10,116 places** (including 33 city rows)
and **22,605 POIs**, 11,050 unnamed. Both files passed `PRAGMA quick_check`.
`places.sqlite` took 2,125,824 bytes and `national.sqlite` 2,379,776 bytes,
**4,505,600 bytes (4.30 MiB)** combined. This `national.sqlite` contains POIs and build metadata only.

### All stored POI classes

Measured with `SELECT cls, count(*) FROM poi GROUP BY cls ORDER BY cls`. These are all the nonempty
`by_class` entries. Class counts add up to 22,605.

| Class | Rows | Class | Rows |
|---|---:|---|---:|
| `ambulance_station` | 13 | `hardware` | 544 |
| `camp_site` | 249 | `hospital` | 571 |
| `clinic` | 457 | `pharmacy` | 1,731 |
| `community_centre` | 923 | `police` | 324 |
| `dentist` | 810 | `shelter` | 695 |
| `doctors` | 406 | `social_facility` | 218 |
| `doityourself` | 247 | `supermarket` | 5,761 |
| `drinking_water` | 6,536 | `toilets` | 925 |
| `fire_station` | 158 | `water_point` | 51 |
| `fuel` | 1,976 | `water_tank` | 10 |

### Raw tag subset and emergency coverage

`help_points_osm_counts` in the JSON is an **independent raw tag subset**. A separate pyosmium pass
tested exact key/value pairs on 23,742,343 nodes, 2,191,637 ways and
44,547 relations. Each matching object counts once per tag, without clipping or
deduplication. The raw node extrema extend well beyond the extract mask. Counts describe the file.

- 16 `emergency=defibrillator` nodes, 1,638 `emergency=fire_hydrant` objects and zero
  `emergency=siren` tags produced no dedicated classes. Neither absence nor accessibility of an AED
  can be inferred. No separate national AED register was checked.
- There were 2,045 `amenity=shelter` objects. The builder filters bus shelters, accepts certain
  named or typed shelters and includes alpine and wilderness huts. Its 695 shelter rows are not
  verified evacuation sites. `drinking_water=no` on a drinking-water point maps to `water_point`.
- There were 760 `waterway=dam` and 18 `man_made=dyke` objects. These counts do not measure asset
  condition, completeness or flood safety. For addresses, 186,566 objects carried `addr:housenumber`,
  170,385 also had `addr:street` and 43,853 had all three including `addr:postcode`. Presence alone
  says nothing about validity or uniqueness.

### Cyrillic and Latin place searches

The test used the single-token prefix stage of `server.places` directly against the scratch database.
Bind a quoted prefix such as `"Sofia"*`. Results precede server reranking, proximity and deduplication.

```sql
SELECT p.name, p.kind, p.detail, p.lat, p.lon, p.rank, p.source
FROM place_fts f JOIN place p ON p.id = f.rowid
WHERE place_fts MATCH ?
ORDER BY p.rank, bm25(place_fts) LIMIT 200
```

| Query | Target OSM node | Rows | City rows | Same node by name, kind and coordinates | First result |
|---|---:|---:|---:|---|---|
| София | 1700083447 | 5 | 1 | yes | София (city) |
| Sofia | 1700083447 | 3 | 0 | no | ТЕЦ София (neighbourhood) |
| Пловдив | 1698668366 | 3 | 1 | yes | Пловдив (city) |
| Plovdiv | 1698668366 | 2 | 0 | no | Пловдивци (village) |
| Варна | 31058194 | 3 | 1 | yes | Варна (city) |
| Varna | 31058194 | 0 | 0 | no | — |
| Бургас | 31058172 | 2 | 2 | yes | Бургас (city) |
| Burgas | 31058172 | 2 | 1 | no | Бургас (city) |

`Burgas` found the separate city area (relation `18971477`), about 5.79 km from the node.
Both have EKATTE `07079`. All four city nodes carry `name:en`, but `local_name()` picks Chinese
first, and only that alternate is included in `detail`. For example, София retains 索菲亞.
Across **all 27 `place=city` nodes** in the PBF, the same test with quoted word prefixes joined by
`AND` matched the original city node 27 times by local name and 19 times by English name.
These are city-node results. Town searches, an address index and the installed interface were not tested.

## Suggested first pilot build

Start with **one local `eu-bg` place finder and help-point build**, using only the pinned OSM extract
for content. Budget about **4.30 MiB uncompressed** for the measured baseline and remeasure after
alias changes. Pin the ADM1 snapshot and Geofabrik mask digests in the test receipt. Neither outline
is safe as a final country filter without reviewing detached land and border cases.

1. Reproduce the two databases, keep the ODbL notices, check the stored classes and explain changes
   from the baseline. Use a neutral extract label for unassigned border context. Do not assign Sislioba
   to Bulgaria. Preserve Saint Ivan Island when evaluating a stricter cut.
2. Keep the native display name and existing alternate, index distinct `name:en` too, and require
   both scripts to find the same city node in all four pairs. Check all 27 city nodes and the separate
   Burgas area before extending the rule.
3. Leave detailed roads, buildings, terrain, water, crops, new emergency classes, house lookup,
   runtime and Setup changes out of this PR. No archive or publication change. Publication requires
   actual roads, help and water points, terrain, buildings, crops and OSM places in the country box,
   plus visible attribution. A successful place trial meets only part of that test.
