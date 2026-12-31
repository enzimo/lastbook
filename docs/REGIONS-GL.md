# Detailed maps for Greenland: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) and [REGIONS.md](REGIONS.md) for Greenland
(Kalaallit Nunaat, Grønland). The recommendation is **one `GL` place finder and set of help points**. There is no
decision on map regions yet. No code reads [regions-gl-proposed.json](regions-gl-proposed.json). Nothing here ships
or changes the app, engine or build.

**How things were checked.** On 29 December 2026 UTC, an AI assistant read the linked sources, made anonymous
downloads and ran the repository's code at `2ec41fb`. The JSON gives source titles, endpoints, credits and full
SHA-256 digests. Source marks apply to the particular item named.

- **opened** means the page, file, response or licence itself was read. An error response does not verify its data.
- **search only** means only a search result was readable. No recommendation depends on one.
- **not checked** identifies missing evidence, including data behind a failed request.
- **measured** means counted from the downloaded bytes, trial databases or calls to the code. No installed app test.

Four findings shape the proposal.

- **Places fit easily.** A 27,126,550-byte OpenStreetMap (OSM) extract yielded 5,213 place rows and 582 help points
  in two files totalling 948 KiB. Five municipal rectangles would omit 275 of those places.
- **Terrain is a separate size decision.** The padded box spans 988,880 possible terrain tiles at zooms 8–12.
  Two elevation products returned heights at 83.6° N. WorldCover ends at 82.75° N.
- **A building can have several numbers.** The same outline in Qasigiannguit carries building ID `B-652` in one
  layer and house number `2` in another. The OpenAddresses recipe maps the building ID to a unit.
- **Historical names need testing.** All ten town names tried returned the town. Of ten alternative names, only
  `Thule` returned its intended town in the trial index, alongside other results.

## What a region is

[Statistics Greenland](https://www.stat.gl/en/gif/Greenland%20in%20Figures%202026.pdf) gives 2,166,086 km² and
describes a population concentrated on the coast. Its [quarterly figures](https://www.stat.gl/en/statistics/inuit/BE/kvartal.html)
give 56,853 residents on 1 October 2026 (both opened). There is no through road network between towns. Boats,
planes and helicopters connect communities. [Visit Greenland](https://visitgreenland.com/plan-your-trip/travelling-around-greenland/)
notes local road links in the south (opened). A nearby pin across a fjord may be hard to reach.

The [subdivision act](https://nalunaarutit.gl/groenlandsk-lovgivning/2017/l-34-2017?sc_lang=da), §§2–5 (opened),
names five municipalities and leaves **Northeast Greenland National Park** and the **Pituffik defence area** outside
them. Include both in `GL`. The [Greenlandic text](https://nalunaarutit.gl/groenlandsk-lovgivning/2017/l-34-2017?sc_lang=kl-GL)
names the park Tunup Avannaani Nuna Allanngutsaaliugaq (opened).
The [Denmark proposal](REGIONS-DK.md) explicitly excludes Greenland and the Faroe Islands. Greenland has
self-government within the Kingdom of Denmark and its own extract and address rules.

### Codes

Use `GL` for the whole territory. As in [REGIONS-AE.md](REGIONS-AE.md), the JSON's `country` is the proposed map.
Its `regions` are possible municipal cuts. The two areas outside the municipalities have null subdivision codes.

- ISO 3166-2:GL gives `GL-AV`, `GL-KU`, `GL-QE`, **`GL-QT`** and `GL-SM`. `GL-QA` belonged to Qaasuitsup, which
  split into Avannaata and Qeqertalik in 2018. [GeoNames](https://www.geonames.org/GL/administrative-division-greenland.html),
  [pycountry](https://raw.githubusercontent.com/pycountry/pycountry/main/src/pycountry/databases/iso3166-2.json)
  and the [change history](https://en.wikipedia.org/wiki/ISO_3166-2:GL) agree (opened).
  [ISO's own record](https://www.iso.org/obp/ui/#iso:code:3166:GL) was **not checked** (403, web shell only).
- Measured against all 52 entries each in `STATE_CODES` in [address_search.py](../engine/address_search.py) and
  `NAMES` in [state_maps.py](../packaging/state_maps.py). No collision for `GL`, `DK`, the five full codes or
  `AV KU QE QT SM QA UO`. Keep the prefix on subdivision codes. `Lastbook-Map-GL.zip` and `addresses/GL.sqlite`
  would be distinct from US files. Map IDs can have hyphens, but the address-index check in
  [manifest.py](../engine/setup/manifest.py) and file carry-over in [install.py](../engine/setup/install.py)
  still require two capital letters. A free code alone does not enable Setup or address search.

### Boxes

The pilot uses the envelope of **all six features** of [geoBoundaries Natural Earth Standardized, GRL ADM1](https://www.geoboundaries.org/api/current/gbNaturalEarth/GRL/ADM1/)
(v5.1.1 at 1:10 million, 947,860 bytes, SHA-256 `971438cc…00ea3739`, opened and measured). This file still shows
Qaasuitsup and repeats `GL-UO` for the park and Pituffik. Use its overall land extent and the park reference only.

For the five current municipalities and Pituffik use [geoBoundaries OpenStreetMap Standardized, GRL OSM4](https://www.geoboundaries.org/api/current/gbOSM/GRL/ALL/)
(28 November 2026, 79,511 bytes, SHA-256 `f9d60e5c…46787e55`, opened and measured). This layer extends offshore and
has no park feature. The table mixes two sources for comparison. Its seven smaller boxes cannot reconstruct the
country boundary.

For each extent take every vertex of every ring, including islands. Apply the 0.15° margin from
[`map_sets.state`](../derived/packs/pack-spec.json) in place of using US ZIP centroids. Round west and south
down, east and north up to 0.01°. Raw values here are displayed to six decimals. The JSON retains source precision.
Pieces count polygons, excluding holes. The last two columns count trial rows inside each padded rectangle.

| Code | Area | Pieces | West, south, east, north | With 0.15° margin | Places | Help points |
|---|---|---:|---|---|---:|---:|
| `GL` | Kalaallit Nunaat | 135 | -73.057240, 59.792629, -11.376820, 83.634101 | -73.21, 59.64, -11.22, 83.79 | 5,213 | 582 |
| `GL-AV` | Avannaata Kommunia | 1 | -74.125042, 68.798778, -43.999997, 81.454983 | -74.28, 68.64, -43.84, 81.61 | 1,109 | 183 |
| `GL-KU` | Kommune Kujalleq | 1 | -49.031476, 59.515387, -41.253318, 62.758064 | -49.19, 59.36, -41.10, 62.91 | 944 | 75 |
| `GL-QE` | Qeqqata Kommunia | 1 | -54.639865, 64.370121, -43.999997, 67.785792 | -54.79, 64.22, -43.84, 67.94 | 1,058 | 94 |
| `GL-QT` | Kommune Qeqertalik | 1 | -55.613342, 67.363310, -43.999997, 70.374168 | -55.77, 67.21, -43.84, 70.53 | 1,154 | 127 |
| `GL-SM` | Kommuneqarfik Sermersooq | 1 | -52.790089, 60.850188, -20.780940, 71.942837 | -52.95, 60.70, -20.63, 72.10 | 2,727 | 376 |
| — | Pituffik | 1 | -69.056933, 76.300054, -67.663466, 76.600201 | -69.21, 76.15, -67.51, 76.76 | 13 | 1 |
| — | Northeast Greenland National Park | 33 | -61.850642, 70.999594, -11.376820, 83.634101 | -62.01, 70.84, -11.22, 83.79 | 806 | 96 |

- **Overlap.** Six of ten municipal pairs intersect after padding. Sermersooq spans both coasts and its box reaches
  all four others. The five miss 275 places and 52 help points. Adding Pituffik and the park covers all trial rows
  but counts 7,811 places and 952 help points across the seven boxes. Those are 2,598 and 370 extra copies.
  The hole in Avannaata matches the Pituffik outline. A rectangular cut loses that distinction.
- **Cross-check.** The separate OSM ADM0 geometry (one polygon, SHA-256 `6400948c…7ee7b84e`, opened) reaches
  -74.125042, 59.515387, -10.028876, 83.875172. It includes sea. The unpadded land envelope misses 16 OSM place
  rows, including northern islets. The padded one retained every trial row. Rerun this check for each extract.
- **Borders.** The box also reaches Canada and Iceland. Start from the Greenland extract. Do not select Greenland
  from worldwide data by rectangle alone. [Canada's account of the 2022 agreement](https://www.canada.ca/en/global-affairs/news/2022/06/boundary-dispute.html)
  describes a land boundary on Tartupaluk / Hans Island (opened). The exact line in these geometries and any
  access restrictions were **not checked**. The box makes no claim about either.
- **Other boundaries.** The [NunaGIS municipal polygon layer](https://kort.nunagis.gl/refserver/rest/services/Kortportal/Kortportal_AdministrativeGraenser/MapServer/1)
  opened, but its query returned an ArcGIS 400 error inside HTTP 200. No redistribution licence was verified.
  The separate [gbOpen ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/GRL/ADM1/) names CC BY-SA
  3.0 Unported while its detail points to Germany. Its eight polygons (`62e4129e…70311c96`) omit Pituffik as a
  separate unit and the padded south edge is 59.82°. Both alternatives are **not usable as found** for this cut.

## Sources, layer by layer

All OSM counts come from the same anonymous [Geofabrik Greenland download](https://download.geofabrik.de/north-america/greenland/).
Raw counts cover nodes, ways and relations with a given tag. Tags can overlap. They do not measure completeness.
The JSON lists licence and download URLs under `licences`, `country_layers` and `osm_extract`.

| Layer | US source today | Proposed for Greenland | Publisher | Licence | Checked and access |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | GLO-30 Public or ArcticDEM v4.1 mosaic | ESA / DLR / Airbus, Polar Geospatial Center (PGC) | WorldDEM-30, CC BY 4.0 respectively | opened, one anonymous S3 tile each |
| Water (`water.sqlite`) | USGS NHD | OSM (23,628 `natural=water`), settlement lakes and streams | OSM contributors, Asiaq | ODbL 1.0, Asiaq terms | opened, anonymous PBF and ZIP |
| Dams and flood defences | USACE NID | 25 `waterway=dam`, 4 `man_made=dyke`, Asiaq `DAEMNING` for comparison | OSM contributors, Asiaq | ODbL 1.0, Asiaq terms | opened, anonymous PBF and REST. National inventory not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | WorldCover 2021 v200 and local cultivated polygons | ESA WorldCover consortium, Asiaq | CC BY 4.0, Asiaq terms | opened, anonymous S3 and REST. No crop species |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | Asiaq roof outlines, OSM as supplement (22,683 `building`, 39 also with `height`) | Asiaq, OSM contributors | Asiaq terms, ODbL 1.0 | opened, anonymous ZIP, REST and PBF |
| Places (`places.sqlite`) | GNIS, Census, OSM | OSM names and areas, ADM1 envelope for the cut | OSM contributors, Natural Earth via geoBoundaries | ODbL 1.0, public domain | opened and measured, anonymous PBF and GeoJSON |
| Roads and base map | OSM | OSM (11,907 `highway` objects including paths), Asiaq street detail | OSM contributors, Asiaq | ODbL 1.0, Asiaq terms | opened, anonymous PBF and ZIP |
| Addresses (`addresses/GL.sqlite`) | Overture addresses | Audit the source CSV behind the Greenland import first. Hold GAR | Asiaq via OpenAddresses, Overture, Greenland address authorities | Asiaq terms for identified free data, GAR rights unverified | opened, anonymous CSV and Overture listing. GAR bulk not checked |
| Points of interest (`national.sqlite`, `poi`) | OSM | OSM help points including unnamed facilities | OSM contributors | ODbL 1.0 | opened and measured, anonymous PBF |

### How far north the layers go

The following checks use the same test location, 83.6° N, 32.5° W. All three tiles were read (opened, measured).
A single good cell does not establish a void-free surface.

| Product | Evidence in the north | What a builder would need |
|---|---|---|
| [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/) | AWS `N83 W033`, row 1,440 column 360, 217.09 m above EGM2008 | At 80–85° N the [COGs](https://copernicus-dem-30m.s3.amazonaws.com/readme.html) are 720 × 3,600, with 5″ longitude and 1″ latitude spacing. Read the actual grid. |
| [ArcticDEM v4.1](https://www.pgc.umn.edu/data/arcticdem/) | 32 m mosaic `34_42`, nearest cell 247.51 m above the WGS84 ellipsoid | Reproject from polar stereographic EPSG:3413. Transform heights before combining. PGC's [guide](https://www.pgc.umn.edu/guides/stereo-derived-elevation-models/pgc-dem-products-arcticdem-rema-and-earthdem/) includes Greenland. |
| [ESA WorldCover 2021](https://esa-worldcover.org/en/data-access) | NoData. Tile `N81W036` reaches 84° on paper but the first 15,000 of 36,000 rows are all zero | The first valid row starts at 84 − 15,000 / 12,000 = 82.75° N, as in the [manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf), §3.4.2. Leave the gap unknown. |

Both elevation layers are surface models. Their datums and sampling grids differ. The height difference is no
accuracy test. ArcticDEM also uses GLO-30 for alignment and water filling. For a later coastal terrain trial, start
with GLO-30. Its [public index](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) listed **796 of 796**
one-degree cells intersecting the unpadded Natural Earth polygons by area, including 23 in the 83° band (measured).
The Copernicus Data Space download requires registration and the WorldCover viewer requires login for downloads.
The S3 files tested were available anonymously.

[Web Mercator's square tile grid](https://wiki.openstreetmap.org/wiki/Slippy_map_tilenames) ends at
±85.051129° (opened), beyond the padded north edge. [map.js](../web/map.js) clamps `lat2y` to ±85° and
`pan()` to **±80°** for the map centre. The trial has 79 places and one help point north of 80° and 30 places
north of the WorldCover limit. Check panning after a search in a later UI test.

The [pack tool](../packaging/build_packs.py) takes zooms 8–12 for local terrain detail. Running its `tile_range`
on the padded `GL` box gave 3,036, 11,880, 46,814, 185,850 and 741,300 possible tile positions respectively.
Including zooms 4–7 gives 990,000. These are rectangular grid counts before dropping sea or missing cells.
[build_terrain.py](../tools/build_terrain.py) expects USGS files and clips source-cell limits at 84°. No terrain
database was built or sized. A later builder could keep low zooms across Greenland and add detail near settlements.

### Settlement data and download limits

[Asiaq's Technical Base Map](https://www.asiaq.gl/the-technical-base-map/) and
[distribution page](https://www.asiaq.gl/data-distribution/) were opened. The [file list](https://kortforsyning.asiaq.gl/files/)
had 74 locality directories, including two Aappilattoqs (`0102APL` and `1603AAP`). One
[anonymous SHP ZIP](https://kortforsyning.asiaq.gl/files/0102APL_Aappilattoq/SHP/0102APL_TekniskGrundkort_SHP.zip)
for `0102APL` was 10,887,005 bytes. Its 37 DBF tables included 97 buildings, 81 with a B-number and 16 without.
The sample tells us little about Nuuk or the interior outside the settlement maps.

Separate anonymous counts from [TekniskGrundkort on NunaGIS](https://kort.nunagis.gl/refserver/rest/services/TekniskGrundkort/TekniskGrundkort/MapServer)
and definitions from [GK24](https://www.asiaq.gl/wp-content/uploads/2026/10/V1.1_GK24-Specifikation-for-grundkortlaegning-af-bosteder-i-Gronland_2026.pdf)
(opened, pp. 13–14, 51, 56) explain what can be used.

- `BYGNING` has 27,465 roof outlines, 19,832 with a non-null, non-empty `B_nummer`. Walls may sit inside the roof.
- `DAEMNING` has 66 records. It groups impoundments, flood protection and transport causeways with no purpose
  field. Labelling all 66 as dams would be wrong.
- `OPDYRKET_AREAL` has 92 cultivated polygons. Neither that class nor WorldCover identifies orchards, vines
  or berries as [build_crops.py](../tools/build_crops.py) expects.

[Åbent Land Grønland](https://dataforsyningen.dk/data/bent-land-grnland) covers ice-free land. The page warns
that some steep summits may be displaced by over 100 m. Its [catalogue](https://datavejviser.dk/katalog/klimadatastyrelsen/51e1da1d-f556-406a-bc9a-151a697a6fb4.jsonld)
marks the web map service CC BY 4.0 (opened). Anonymous capabilities and Download API search both returned 401.
The [Download API](https://docs.dataforsyningen.dk/download-api) needs a key. The
[service schedule](https://cms.dataforsyningen.dk/api/media/file/Oversigt%20over%20tjenester%20pa%CC%8A%20Dataforsyningen.pdf?prefix=dataforsyningen)
lists `Gl_download` for Q1 2027 (opened). Bulk files and their terms are **not checked**. No live service belongs
in the offline app.

### Help points

The trial kept 582 rows in 19 classes, including 190 without names. There were 29 hospital, 5 clinic, 6 doctors,
2 pharmacy, 31 fire station, 23 police, 84 drinking water, 26 water point and 85 shelter rows (measured).
A single way tagged both fire station and ambulance station became a fire station under the builder's precedence.
The 85 shelters include huts. OSM had 14 `amenity=shelter` and 75 `tourism=wilderness_hut` objects before
filtering. Keep water points distinct from drinking water and avoid claims about access or opening hours.

- **AEDs.** The PBF had six `emergency=defibrillator` nodes, one tagged `access=customers`. The current builder
  has no AED class. [TrygFonden's Danish lookup](https://hjertestarter.dk/find-hjertestarter/) opened. Greenland
  coverage was **not checked** and no bulk licence was verified. Six tags give no count of working devices.
- **Emergency contacts.** [Peqqik's Qasigiannguit page](https://peqqik.gl/kl-gl/attavigitigut/qeqertarsuup-tunua/qasigiannguani-peqqissaavik)
  has local and after-hours instructions. [Greenland Police](https://politi.gl/en/police-stations) has a separate
  directory (both opened). No redistribution licence for either directory was verified. Do not copy Danish
  dispatch instructions or infer emergency capability from a hospital pin.
- **Connections.** The PBF has 49 ferry terminals, 39 ferry routes, 91 helipads and 23 aerodromes by tag. These
  are worth a later review. The help-point builder does not create these classes. Access and schedules are
  **not checked**.

## How addresses are written

The [address act](https://nalunaarutit.gl/groenlandsk-lovgivning/2018/l-17-2018?sc_lang=da) and
[order 38 of 2021](https://nalunaarutit.gl/groenlandsk-lovgivning/2021/bkg-38-2021?sc_lang=da)
(especially §§10, 14–17, 23–25 and 48) were opened. Municipalities assign addresses within their boundaries,
Naalakkersuisut outside them.

- **Order.** Square, road or path name or locality, then house number or, where applicable, building number,
  and an optional unit. Finish with postcode, space and delivery locality. The police directory gives
  `Imaneq 22` / `3900 Nuuk`. For mail, [UPU Greenland](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/GRLEn.pdf)
  refers to [Denmark's format](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/dnkEn.pdf)
  (both opened). Keep a `Postboks` separate from the entrance. The [Pituffik station](https://politi.gl/da/politistationer/pituffik-politistation)
  gives `Postboks 120 B-252-B` / `3970 Pituffik` (opened).
- **Numbers.** A new house number normally runs from 1 to 999 with an optional attached uppercase A–Z. It
  identifies an access point. Multiple units can share one. Unit `108` encodes first floor, door 8. Ground-floor
  units run 1–99, with separate basement forms. Preserve older strings. A building number can serve in a
  settlement without named roads. Keep it as a separate field, including prefixes, letters and leading zeros.
  The sample building file includes `B-207` and `B-1642A`.
- **Postcodes.** [Tusass](https://www.tusass.gl/da/breve/postnumre/) (opened) lists 27 four-digit entries beginning
  with 39, including `3905 Nuussuaq`, `3971 Qaanaaq` and `3992 SIRIUS`, plus the special `2412 Julemanden`.
  Many rows show a dash, including another Nuussuaq. A continuous range check would accept invented codes.
  A municipality name cannot substitute for a postal locality.

### What the address sources actually hold

[Overture's attribution page](https://docs.overturemaps.org/attribution/) lists Greenland separately from Denmark
and credits Asiaq via OpenAddresses, accessed 8 December 2026. Its December release's address object listing opened
anonymously. The Greenland Parquet rows were **not checked**.

The [OpenAddresses recipe](https://raw.githubusercontent.com/openaddresses/openaddresses/master/sources/gl/countrywide.json)
maps `BNummer` to **unit**, `Kommunenavn` to city and `Lokalitetsnavn` to region. Its
[anonymous source ZIP](https://data.openaddresses.io/cache/uploads/jeffdefacto/2026-06-03-bkap7/gl_countrywide.csv.zip)
opened (2,129,535 bytes). Of 20,342 CSV rows, 19,661 had a house number, 20,120 a building number and 19,043
both numbers and a street field. For example, `Imersuarmut 19` in Aasiaat has `B-699`. Of 5,322 distinct
building numbers, 2,335 recur in multiple locality codes. Both `ObjektStatus` values were counted. Their meaning,
currency and the coordinate transformation from the declared EPSG:32624 were **not checked**. Treat these as
source rows, with no estimate of active homes. The recipe's licence link returned 404. Overture links current
terms, but the cached CSV still needs its original product and acquisition details verified before redistribution.

The [Greenland address register (GAR)](https://digitalimik.gl/da/digitale-loesninger/grunddata/adresseregister)
describes address points. [Its guide](https://kort.nunagis.gl/portal/sharing/rest/content/items/d7b02fb4f8d9418a9faad54ad5064a56/data)
describes anonymous reads (opened). The old REST service returned no layers and its queries gave JSON 404.
The current REST and WFS links from [NunaGIS](https://nunagis.gl/en/web-services/) timed out. Separate
[house-number layer 45](https://kort.nunagis.gl/refserver/rest/services/TekniskGrundkort/TekniskGrundkort/MapServer/45)
did answer, with 8,593 GAR-derived polygons. The outline labelled `2` in `1100QAS` matched `B-652` in layer 10
to seven decimal places (one measured pair). This layer lacks streets, postcodes and units.

OSM has 8,909 `addr:housenumber` objects, 3,389 matching `B-` plus digits and an optional letter. Only 4,452 have
the four tags for street, house number, city and postcode. Some postcodes include text. Do not silently convert
these objects into conventional street addresses.

### Place names and search

Greenlandic (Kalaallisut) is the official language under [§20 of the Self-Government Act](https://english.stm.dk/media/4vgewyoh/gl-selvstyrelov-uk.pdf).
The [Language Secretariat's report](https://unstats.un.org/unsd/ungegn/sessions/2nd_session_2021/documents/GEGN.2_2021_44_CRP44_6a_Greenland_Report03b.pdf)
explains single authorization since 1996. Prefer the authorized Greenlandic form where there are alternatives.
A Danish or other form can stand where there is no Greenlandic name (both opened). Preserve local spelling,
including street names such as `Poul Ibsensvej`, and make historical forms searchable without relabelling a place.

[Greenland Travel](https://greenland-travel.airgreenland.com/inspiration/towns-and-settlements/) supplies historical
pairs for testing (opened). The trial used the full-word-set prefix query from [server.py](../server.py) directly
against `place_fts`, before dropping query words or ranking by distance. Each first-column search returned the town.
The last column counts **all** matches for the second column, including unrelated features.

| Town in the extract | Query | Tag on the town | Trial hits |
|---|---|---|---:|
| Nuuk | Godthåb | `old_name:da` | 0 |
| Sisimiut | Holsteinsborg | `old_name` spells it **Holsteinborg** | 0 |
| Ilulissat | Jakobshavn | `old_name` | 0 |
| Qaqortoq | Julianehåb | `old_name` | 0 |
| Aasiaat | Egedesminde | `old_name:da` | 0 |
| Maniitsoq | Sukkertoppen | `old_name:da` | 0 |
| Tasiilaq | Ammassalik | `old_name=Angmassalik;Ammassalik` | 2, island and archipelago |
| Kangerlussuaq | Søndre Strømfjord | `name:da` | 0 |
| Ittoqqortoormiit | Scoresbysund | `name:da`, `old_name` | 0 |
| Qaanaaq | Thule | `name:da`, `name:en`, `old_name` | 4, including Qaanaaq |

The [regional builder](../tools/build_places_region.py) indexes `name` and `detail`. It chooses one other
name for detail, starting with Chinese, then English, Russian, Spanish, French and Arabic. It skips `name:kl`,
`name:da` and historical tags. Qaanaaq happens to carry `Thule` in English too.

A second, in-memory FTS5 `unicode61` test on just these ten objects added `name:kl`, `name:da`, `old_name`,
`old_name:da` and `alt_name`. Nine alternative queries then found the town. It also found `Illoqqortoormiut`
for Ittoqqortoormiit and `Holsteinborg` for Sisimiut. `Holsteinsborg` still missed, as did `Sondre Stromfjord`
without the Danish letters. This small test measures recall only. Test alternate spellings alongside originals,
split semicolon lists, and show type and locality. [Ammassalik](https://trap.gl/en/kommunerne-og-byerne/kommuneqarfik-sermersooq/tasiilaq/)
also names an island and district. [Qaanaaq, historic Thule and Pituffik](https://trap.gl/en/kommunerne-og-byerne/avannaata-kommunia/qaanaaq/)
are distinct places (opened). Never replace either query globally.

### What the address engine does

Calling [address_search.py](../engine/address_search.py) at the base commit gave these results (measured).

| Input | Current interpretation |
|---|---|
| `Imaneq 22` | `_parts_de` finds house 22 and street `imaneq`, which would search a German index. |
| `Imaneq 22, 3900 Nuuk` | German order takes 3900 as the house, `imaneq 22` as street, and no postcode. The postcode rule expects five digits. |
| `Imaneq 22A, 108, 3900 Nuuk` (synthetic) | Same result with `22a 108` added to the street. |
| `3900 Nuuk` | `is_address_query` is true. `_parts` gives house 3900 on street `nuuk`. The five-digit German exception in the server cannot rescue this place query. |
| `B-1234`, `B-252-B` | German order gives house 1234 or 252B on a street called `b`. |
| `Godthåb`, `Søndre Strømfjord`, `Nûk` | Both normalizers return `godth b`, `s ndre str mfjord`, `n k`. |

`find_addresses` searches only `us` and `de-1` indexes. [build_addresses.py](../tools/build_addresses.py) retains
`country = 'US'` even with a box. A later Greenland rule should keep Unicode and punctuation in display strings,
index explicit variants for æ, ø, å and historical spelling, recognize four-digit postcode plus locality, and
key building references by locality. Test both a shared entrance and an address without a named road.

## Licences and attribution

The following licence texts were **opened**. Exact credits, additional notices, URLs and share-alike flags are
in the JSON. Keep source records and notices with any future offline data, including the date and changes.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike.** Use “© OpenStreetMap contributors”
  and make the ODbL status clear. Keep notices and the licence or URI with the database and documentation.
  Offer the derivative database under ODbL in machine-readable form or provide the complete changes described in
  §4.6, free online. Follow the [OSMF display guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines).
  The comparison boundaries also request “© OpenStreetMap contributors. Extracted from Layercake by OpenStreetMap US.”
- **[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain.** “Made with Natural Earth.”
  is optional. Credit [geoBoundaries](https://www.geoboundaries.org/) in help or credits with its URL.
- **[Asiaq geodata terms](https://www.asiaq.gl/wp-content/uploads/2026/04/EN_Terms_of_use_for_Asiaq_geodata.pdf).**
  Free data can be copied, adapted, combined and redistributed commercially or otherwise. Use “Contains data from
  Asiaq, Greenland Survey” or “Indeholder data fra Asiaq, Greenland Survey” or the supplied logo, plus dataset
  names and time obtained or indicate a service. For this sample use “Contains data from Asiaq, Greenland Survey,
  Technical Base Map, 2026”. Name Asiaq on the service front page if other sources appear there. Pass on the
  terms by copy or link, comply with Greenlandic law and imply no endorsement. The terms follow the data without
  express share-alike for the combined work. Historical products are excluded from this free offer.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en), no share-alike.** Credit creators,
  keep notices, link source and licence and state changes. WorldCover asks for “© ESA WorldCover project 2021 /
  Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”. For ArcticDEM use
  “DEMs provided by the Polar Geospatial Center under NSF-OPP awards 1043681, 1559691, 1542736, 1810976, and
  2129685.” Include the [PGC acknowledgements](https://www.pgc.umn.edu/guides/user-services/acknowledgement-policy/),
  mosaic citation and underlying credits as applicable. For Åbent Land link the dataset and credit both
  Klimadatastyrelsen (product page) and DMI, Kort og Grunddata (catalogue rights holder). No fixed sentence found
  in the [Danish terms](https://dataforsyningen.dk/terms).
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf),
  no share-alike.** Article 6 gives separate original and modified notices plus a liability disclaimer. For
  resampled tiles use `licences.Copernicus-WorldDEM-30.attribution` and `.disclaimer` in the JSON verbatim.
  Pass the obligations to downstream distributors and imply no endorsement.
- **Not usable as found.** No verified redistribution grant for GAR (including the separate label layer), the
  NunaGIS municipal boundaries, catchments, place-name register or health, police and AED directories. Hold the
  cached OpenAddresses CSV until its licence and provenance are established. An open map viewer or a successful
  query alone provides no licence.

## Suggested first pilot build

One builder-only change for `GL`. Pin [greenland-261228.osm.pbf](https://download.geofabrik.de/north-america/greenland/greenland-261228.osm.pbf)
(SHA-256 `4fe10656…7170119e`, header time 2026-12-28T21:21:02Z) and the Natural Earth ADM1 snapshot above by
the full digests in `osm_extract` and `bbox_source`. Retain the input bytes as dated links can rotate. Check the
box before running the existing builder in an empty scratch output directory. With the pinned PBF in the current
directory and the repository path in `$repo`, the trial can be repeated in PowerShell.

```powershell
python -B "$repo\tools\build_places_region.py" greenland-261228.osm.pbf --region GL --bbox=-73.21,59.64,-11.22,83.79 --out .\gl-trial
```

| Trial output | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite`, including `place_fts` | 5,213 | 892,928 |
| `national.sqlite`, help points only | 582 | 77,824 |
| **Total before packaging** | | **970,752** |

Both databases passed `PRAGMA integrity_check`. A separate build without `--bbox` was byte-identical on Windows
with Python 3.13.13, SQLite 3.50.4 and osmium 4.4.0. A rerun on copies preserved every place and help-point row.
The builder reports **5,221** place candidates. `INSERT OR IGNORE` skips eight duplicate keys. Of the stored rows,
3,312 are islets and 1,269 islands. Allow for changes in size when aliases are indexed.

Check the ten pairs above, ambiguous results and remote hits such as Siorapaluk, Pituffik and Station Nord.
Compare padded and unfiltered counts, test a rerun for duplicate rows and preserve ODbL credits. Stop at these
two intermediate files. The trial `national.sqlite` lacks the `feat` and `feat_idx` tables the server also queries.
A complete map set, address search, road and terrain builds, other layers, AED handling, UI, Setup and publication
all stay outside the first builder change.
