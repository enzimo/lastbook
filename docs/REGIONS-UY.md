# Detailed maps for Uruguay: a proposal

**Proposal for discussion, 28 December 2026. Verified 31 December 2026 UTC.** Start with one map, `UY`,
and keep the 19 departments as search areas and possible future maps. This follows [MAPS.md](MAPS.md)
and the [regional maps discussion](REGIONS.md). No decision has been made.
No code reads [regions-uy-proposed.json](regions-uy-proposed.json). Nothing here ships or changes a build.

## How things were checked

An AI assistant read the linked sources, downloaded the files and ran the repository's place builder at
`7abe0b4`. **Opened** means the indicated page, licence, response or file was read. A range check covers
only the bytes named. **Search only** means the listing was visible but the source could not be read.
**Not checked** marks missing evidence. The checks used no account or API key. Sources in the tables marked
**opened** have their access details and exact URLs in the JSON. Dates of retrieval say nothing about the
vintage of the data. The figures below are measurements from scratch files, without an installed-app test.

- **One map avoids a lot of duplication.** All 386,986 Montevideo address records also fit inside the
  padded Canelones box. Cutting all 19 files by rectangle would more than double the national row count.
- **There is a twentieth feature.** Both official boundary files give it the same code as Artigas and
  label it `LIMITE CONTESTADO`. Keep it separate. The two files differ over islands too.
- **Uruguay has an offline address source.** The Infraestructura de Datos Espaciales (IDE) supplies
  a CSV per department. All 1,059,256 records
  have five-digit postcode strings. They include unofficial addresses and entries without a house number.
- **The country extract crosses the border.** The place finder found the four test cities with or without
  accents. It also labelled two towns across the border as Uruguay. A country name on the input file
  cannot establish where a result belongs.

## What a region is

The [Ministry of Economy and Finance](https://www.gub.uy/ministerio-economia-finanzas/institucional/uruguay/ubicacion-geografica) gives 176,215 km² of land and 19 first-level
*departamentos* (**opened**). The country's padded census envelope spans 5.56° by 5.26°. A single
57,118,147-byte OpenStreetMap extract is enough to try the whole country. The two trial databases
together occupy 1,130,496 bytes. The size of a detailed map with streets, terrain and addresses is
**not checked**.

### Codes

Use `UY` for the country and ISO 3166-2:UY for departments. The box table pairs the two-digit
`DEPTO` from the Instituto Nacional de Estadística (INE)
with the ISO code. INE's `CDEPTO_ISO` field and the [UPU sheet, p. 2](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/uryEn.pdf) use `UYMO` and so on.
The [geoBoundaries file](https://www.geoboundaries.org/api/current/gbOpen/URY/ADM1/) and a [secondary ISO list](https://en.wikipedia.org/wiki/ISO_3166-2:UY) use hyphens
(**opened**, the latter via the web reader). [ISO's own entry](https://www.iso.org/obp/ui/en/#iso:code:3166:UY) returned 403
(**not checked**). Flores is `UY-FS` and Florida is `UY-FD`.

The code check compared the 19 full codes, their suffixes and `UY` with all 52 entries in each of
[STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py). `UY` and the
full codes are free. The same seven bare suffixes collide in both lists.

| Suffix | Department | US entry |
|---|---|---|
| AR | Artigas | Arkansas |
| CA | Canelones | California |
| CO | Colonia | Colorado |
| LA | Lavalleja | Louisiana |
| MA | Maldonado | Massachusetts |
| MO | Montevideo | Missouri |
| PA | Paysandú | Pennsylvania |

The other twelve are `CL DU FD FS RN RO RV SA SJ SO TA TT`. Packaging needs a separate change.
[build_packs.py](../packaging/build_packs.py) sends `UY` down its two-uppercase-letter US state path.
[europe-countries.json](../packaging/europe-countries.json) has 47 `eu-*` keys, including `eu-bg`,
`eu-lt` and `eu-lv`, with no Uruguay entry. [country-publication.json](../packaging/country-publication.json)
has an empty `countries` object. Map manifest ids allow a hyphen. Address index ids
([manifest.py](../engine/setup/manifest.py)) and carry-over filenames ([install.py](../engine/setup/install.py))
require two uppercase letters. `addresses/UY.sqlite` fits that rule. `UY-MO.sqlite` fails it and
`MO.sqlite` is Missouri.

### Boxes

Use [INE, Cartografía estadística](https://www.gub.uy/instituto-nacional-estadistica/politicas-y-gestion/cartografia-estadistica), Censo 2023, May 2026 update
([ZIP](https://www5.ine.gub.uy/documents/CENSO%202023/Cartografia/Mayo2026/gpck.zip), **opened**, SHA-256 `bb35e10e…db114acb`).
The member `gpck/depto_23_pg.gpkg` is 7,798,784 bytes, SHA-256 `81e614b8…a15440d8`.
Both full hashes are in `bbox_source`. The 1:50,000 census geography is statistical. INE flags weighting and
territorial counts for further checks. [IDE's diagnostic](https://www.gub.uy/infraestructura-datos-espaciales/comunicacion/publicaciones/limites-departamentales-del-uruguay) (**opened**) describes differences
even between official sources.

The boxes use every EPSG:4326 vertex in `depto_23_pg.geom`, including ring closures. The GeoPackage
catalogue rounds the bounds. Shapely 2.2.0 found all 20 geometries valid. There are 476,948 coordinate pairs
and 24 polygons. The 19 rows named for departments account for 22 polygons. The country includes all 24.
Including the two extra pieces leaves all four extremes unchanged.

Boxes are **west, south, east, north**. Raw values display to eight decimals here and retain source precision
in JSON. Apply the `map_sets.state` margin of 0.15° to the unrounded bounds, then round west and south
down and east and north up to 0.01°. That last rounding is for this proposal. `build_packs.py` adds the
margin without rounding. The last column counts rows by IDE file, without any spatial cut.

| Code | INE | Name | fid | Polygons | Box | Box with 0.15° margin | IDE addresses |
|---|---|---|---:|---:|---|---|---:|
| `UY` | — | Uruguay | all | 24 | -58.43910382, -35.03164607, -53.18316251, -30.08554303 | -58.59, -35.19, -53.03, -29.93 | 1,059,256 |
| `UY-AR` | 02 | Artigas | 6 | 1 | -57.88274484, -31.08209144, -55.98957349, -30.08554303 | -58.04, -31.24, -55.83, -29.93 | 24,787 |
| `UY-CA` | 03 | Canelones | 2 | 1 | -56.49395065, -34.87972159, -55.39317075, -34.20705795 | -56.65, -35.03, -55.24, -34.05 | 171,140 |
| `UY-CL` | 04 | Cerro Largo | 7 | 1 | -55.35585718, -33.02957364, -53.18316251, -31.65119222 | -55.51, -33.18, -53.03, -31.50 | 28,670 |
| `UY-CO` | 05 | Colonia | 3 | 1 | -58.42259393, -34.47505797, -56.98284233, -33.76463334 | -58.58, -34.63, -56.83, -33.61 | 49,161 |
| `UY-DU` | 06 | Durazno | 4 | 1 | -57.20034658, -33.50735199, -55.00564017, -32.40903591 | -57.36, -33.66, -54.85, -32.25 | 19,291 |
| `UY-FS` | 07 | Flores | 18 | 1 | -57.36201496, -33.98508009, -56.39652174, -33.10831055 | -57.52, -34.14, -56.24, -32.95 | 10,102 |
| `UY-FD` | 08 | Florida | 19 | 1 | -56.53620511, -34.42641144, -55.09817533, -33.10170183 | -56.69, -34.58, -54.94, -32.95 | 23,606 |
| `UY-LA` | 09 | Lavalleja | 20 | 1 | -55.62464019, -34.63563910, -54.12891018, -33.31877339 | -55.78, -34.79, -53.97, -33.16 | 21,609 |
| `UY-MA` | 10 | Maldonado | 8 | 3 | -55.48448182, -35.03164607, -54.46659681, -33.92869143 | -55.64, -35.19, -54.31, -33.77 | 57,656 |
| `UY-MO` | 01 | Montevideo | 1 | 2 | -56.43147738, -34.94687553, -55.91880733, -34.70184903 | -56.59, -35.10, -55.76, -34.55 | 386,986 |
| `UY-PA` | 11 | Paysandú | 9 | 1 | -58.19575784, -32.59557801, -56.23854429, -31.45237546 | -58.35, -32.75, -56.08, -31.30 | 37,708 |
| `UY-RN` | 12 | Río Negro | 10 | 1 | -58.42274008, -33.40547822, -56.54657298, -32.34257710 | -58.58, -33.56, -56.39, -32.19 | 18,535 |
| `UY-RV` | 13 | Rivera | 11 | 1 | -56.18518645, -32.11030412, -54.45168731, -30.83279450 | -56.34, -32.27, -54.30, -30.68 | 35,451 |
| `UY-RO` | 14 | Rocha | 12 | 1 | -54.57235585, -34.80351578, -53.37005505, -33.15179770 | -54.73, -34.96, -53.22, -33.00 | 32,149 |
| `UY-SA` | 15 | Salto | 13 | 1 | -58.07917472, -31.87124117, -56.00982627, -30.74571703 | -58.23, -32.03, -55.85, -30.59 | 33,557 |
| `UY-SJ` | 16 | San José | 14 | 1 | -57.15282751, -34.78515872, -56.34281823, -33.83306935 | -57.31, -34.94, -56.19, -33.68 | 35,967 |
| `UY-SO` | 17 | Soriano | 15 | 1 | -58.43910382, -33.95558523, -57.08934071, -32.99977780 | -58.59, -34.11, -56.93, -32.84 | 27,053 |
| `UY-TA` | 18 | Tacuarembó | 16 | 1 | -56.68473966, -32.86629996, -54.66735367, -31.23038634 | -56.84, -33.02, -54.51, -31.08 | 29,927 |
| `UY-TT` | 19 | Treinta y Tres | 17 | 1 | -55.15896998, -33.46319308, -53.29218749, -32.69708596 | -55.31, -33.62, -53.14, -32.54 | 15,901 |

### What would overlap

Of 171 department pairs, 46 raw box pairs and 60 padded pairs overlap in positive area. Testing each
longitude and latitude against all 19 padded boxes, edges included, gives the following scratch results.
Each row counts once for each box it falls in.

| Input | Rows | Outside every padded box | Rows summed over the boxes | Inside both Montevideo and Canelones |
|---|---:|---:|---:|---:|
| IDE address CSVs | 1,059,256 | 0 | 2,330,674 | 512,772 |
| Stored places | 3,055 | 70 | 6,611 | 516 |
| Stored help points | 4,973 | 0 | 10,381 | 2,592 |

All addresses fit their own padded box. The Montevideo box holds 117,313 Canelones and 8,473 San José records
besides all of Montevideo. The Canelones box holds 609,618 rows from all files combined. For separate editions,
use the department recorded by IDE and a point-in-polygon check for other data. Keep the margins for
drawing roads across a seam.

### Which side of the line

INE's `Metadato_depto_23_pg.pdf` excludes the Antarctic base and uninhabited islands from the completeness
requirement. Some islands nevertheless have polygons. There is no separate overseas or enclave map in this
proposal. The [Instituto Geográfico Militar (IGM) description of the Argentine boundary](https://igm.gub.uy/limites-con-argentina/) distinguishes the channels used for
waters and islands along part of the Río Uruguay. Its [Brazilian boundary table](https://igm.gub.uy/limites-con-brasil/) describes
the urban line at Rivera and marks a stretch of Arroyo de la Invernada *Contestado* (both **opened**).

- **Keep the name as well as the code.** INE feature 5, `LIMITE CONTESTADO`, contains two polygons with
  `02` / `UYAR`. The table uses only `ARTIGAS` (feature 6) for the Artigas row. Grouping both by code would
  extend the box to −57.88274484, −31.08726912, −55.81742151, −30.08554303 and its padded box to
  −58.04, −31.24, −55.66, −29.93. Neither treatment decides sovereignty. The trial's *Ilha Brasileira*
  point falls in feature 5. The IDE service places it in its named Artigas feature.
- **Check the islands.** The stored points for Isla de Flores, Isla Gorriti and the offshore Isla de Lobos
  (−54.88387236, −35.02710949) fall in INE polygons and outside IDE's. Nearby Islote de Lobos
  (−54.87067225, −35.02843526) falls outside both. The detached Maldonado polygon explains why INE
  extends south of [IGM's Punta de la Salina extreme](https://igm.gub.uy/puntos-extremos/) (**opened**).
- **Check the service.** IDE provides [Departamentos del Uruguay metadata](https://visualizador.ide.uy/geonetwork/srv/api/records/878419d3-d09d-4ace-a9d7-cc54dd40e6d8/formatters/xml) and
  [WFS GetFeature](https://mapas.ide.uy/geoserver-vectorial/INE_NO_SEGURO/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=INE_NO_SEGURO:ine_depto&srsName=EPSG:4326&outputFormat=application/json) (**opened**). The service returned 20 features, 35 polygons and 169,344 vertices.
  The actual extent is −58.43934898, −34.97405430, −53.18105094, −30.08550243. Use the vertices,
  since the XML advertises a different extent. Shapely flagged invalid geometry in features 8, 10,
  12 and 19. The JSON gives both response hashes, their common `canonical_features_sha256` and
  20 receipts. To repeat, hash the UTF-8 bytes of
  `json.dumps(features, sort_keys=True, separators=(',', ':'))` in returned order.
- **Check a static copy.** [geoBoundaries gbOpen URY ADM1](https://www.geoboundaries.org/data/snapshots/64c2d8ecd0fe8481558ab931dbeeb8a5f74353ee79406e3b10576d22fb4e03ed/gbOpen/URY/ADM1/geoBoundaries-URY-ADM1.geojson), built 15 December 2026
  (**opened**, `8e373171…62686c45`), agrees with the WFS to eight decimals on all 20 feature boxes.
  It derives from IDE, so the two share a source. The geoBoundaries API says
  “Open Government Licence v1.0” while linking Uruguay's own terms. **Not usable as found** for
  redistribution until that discrepancy is resolved.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). DAG below means the Uruguayan licence linked by the individual
catalogue records. OSM means OpenStreetMap contributors via the [Geofabrik Uruguay extract](https://download.geofabrik.de/south-america/uruguay/index.html).
All successful downloads below were anonymous. A sample verifies access to that sample only.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | IDE [national terrain](https://catalogodatos.gub.uy/dataset/ide-ortoimagen-mdt-de-cobertura-nacional), [urban terrain](https://catalogodatos.gub.uy/dataset/ide-ortofotos-urbano) and [contours](https://catalogodatos.gub.uy/dataset/ide-curvas-de-nivel). ESA / Airbus [Copernicus GLO-30](https://registry.opendata.aws/copernicus-dem/) as fallback | DAG, WorldDEM-30 | **opened** grids, indexes and sample file headers |
| Water (`water.sqlite`) | USGS NHD | IDE [Hidrografía nacional y urbana](https://catalogodatos.gub.uy/dataset/ide-hidrografia-nacional-y-urbana), OSM lines and areas | DAG, ODbL 1.0 | **opened** two indexes, two ZIPs and PBF |
| Dams and flood defences | USACE NID | OSM dams and weirs. Compare DINAGUA and MVOT below | ODbL 1.0 for OSM only | **opened** PBF and services. Complete inventory **not checked** |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover consortium, 2021 v200](https://zenodo.org/records/7254221) for land cover, OSM for orchard and vineyard tags | CC BY 4.0, ODbL 1.0 | **opened** catalogue, manual, sample TIFF header and PBF |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM outlines, levels and heights where mapped | ODbL 1.0 | **opened** PBF. 50,435 `building=*` and 5,868 `building:levels=*` tags |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM names and areas. Check against [INE census localities](https://www.gub.uy/instituto-nacional-estadistica/politicas-y-gestion/cartografia-estadistica) | ODbL 1.0, INE credit | **opened** PBF and `loc_23_pt`, 652 point records |
| Roads and base map | OSM | OSM, with IDE [Ejes de vías de circulación](https://catalogodatos.gub.uy/dataset/ide-ejes-vias-circulacion) to check names | ODbL 1.0, DAG | **opened** PBF, data dictionary and Artigas CSV. Nationwide roads GeoPackage **not checked** |
| Addresses (`addresses/UY.sqlite`) | Overture, US filter | IDE from Correo Uruguayo, [Direcciones Geográficas del Uruguay](https://catalogodatos.gub.uy/dataset/ide-direcciones-geograficas-del-uruguay) | DAG | **opened** CKAN record, dictionary and all 19 CSVs |
| Help points (`national.sqlite`, `poi`) | OSM | OSM, [ASSE facilities](https://catalogodatos.gub.uy/dataset/unidades-asistenciales-de-asse) and [MSP defibrillator registrations](https://catalogodatos.gub.uy/dataset/ministerio-de-salud-publica-registro-de-instalacion-de-desfibriladores-externos-automaticos-dea) as separate checks | ODbL 1.0, DAG | **opened** PBF and both CSVs |

### Terrain and land cover

IDE's national digital terrain model (DTM) has **2.5 m** pixels on roughly 5 km tiles from the
2017–18 survey. Its urban DTM has **1 m** pixels
in 86 surveyed population centres. The grids have 6,597 and 2,753 entries respectively. The 1:10,000
topographic product has intermediate contours every 2.5 m, index contours every 12.5 m and spot heights
(EGM2008). The checks read the grids and the first 4 KiB of a GeoTIFF and LAS from each grid and one
contour ZIP (HTTP 206). Resample before tiling. The catalogue does not support a national 2 m / 10 m pair.

[GLO-30 Public](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) models the surface, including trees and buildings. The [AWS index](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt)
lists S31–S35 × W054–W059 and S36 W055 for Isla de Lobos. Only a header at S35 W057 was sampled.
The [WorldCover manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) describes class 40 as annual cropland. Woody crops can appear as
trees or shrubs. Leave the US berry, vineyard and orchard classes empty unless separately supported.
The raw PBF has 611 `landuse=orchard` and 406 `landuse=vineyard` tags. Their completeness is **not checked**.

The WorldCover [access page](https://esa-worldcover.org/en/data-access) was **search only** (503). Its manual, Zenodo record and
a 4 KiB S36 W057 sample were **opened**. The Ministry of Environment's [Cobertura del Suelo](https://www.ambiente.gub.uy/oan/cobertura-del-suelo-y-humedales/)
(**opened**) describes 10 m annual mapping for 2017–22. The Earth Engine link led to sign-in. Its
[portal terms](https://www.ambiente.gub.uy/oan/wp-content/uploads/2017/06/T%C3%A9rminos-y-condiciones-de-uso-del-Observatorio-Ambiental-Nacional.pdf) did not establish the external raster's licence. **Not usable as found.**

### Water, flood risk and help points

- The IDE hydrography grids cover 69 national basin entries at 1:10,000 and 86 urban localities at
  1:1,000. [Arroyo de Pelotas](https://visualizador.ide.uy/descargas/datos/Hidrografia/Nacional/ARROYO_DE_PELOTAS.zip) and [Colonia del Sacramento](https://visualizador.ide.uy/descargas/datos/Hidrografia/Urbana/48_Ciudad_CDS.zip) ZIPs passed CRC
  checks. The former has 428 `embalse_tajamar` records. Those describe impoundments. They cannot
  supply a count of dam structures.
- On MVOT's ArcGIS service, DINAGUA's [Espejos de Agua](https://sit.mvot.gub.uy/arcgis/rest/services/07_EXTERNO/AMBIENTE_Y_RECURSOS_NATURALES/MapServer/18) returned 261,493 polygons.
  A different service's [Represas o embalses](https://sit.mvot.gub.uy/arcgis/rest/services/06_PROY/VIABILIDAD_TERRITORIAL_DVT/MapServer/6) returned just five. Counts and one feature
  from each were **opened**. Neither had a verified layer licence, so both are **not usable as found**.
  The Ministry of Environment's [Mapa de riesgo](https://www.gub.uy/ministerio-ambiente/politicas-y-gestion/mapa-riesgo) (**opened**) describes flood risk
  planning. It cannot stand in for a defence inventory. The PBF has 122 `waterway=dam` and nine
  `waterway=weir` tags. Capacity, condition and protective function remain **not checked**.
- [ASSE's CSV](https://catalogodatos.gub.uy/dataset/221eb86a-e895-4eec-8e88-b01e36ca7c13/resource/814596ba-c820-4d19-84dd-55f3f4de61ef/download/unidades_asistenciales_2026-12-01.csv) has 948 rows across the 19 departments. 101 flag *Puerta Emergencia*,
  39 *Puerta Urgencia*, and 12 both. Coordinates are present but the OID column is blank throughout.
  This covers ASSE's network. An OSM hospital tag alone says nothing about an emergency entrance.
- [MSP's DEA CSV](https://catalogodatos.gub.uy/dataset/7b3298be-45a0-413a-b397-9a0ae731d3ab/resource/36adf4bf-ffaa-42d5-8b05-932e6750eec0/download/registro-de-instalacion-dea-202504.csv) contains 488 registrations from July 2021 through April 2025.
  Decimal-comma conversion gives 480 numeric coordinate pairs, only 331 distinct. Eight are `S/N`.
  Check access hours, internal location and expiry before proposing a pin. The raw PBF has 22
  `emergency=defibrillator` tags and the builder has no AED class. Neither file establishes live
  availability. [SINAE](https://www.gub.uy/sistema-nacional-emergencias/recomendaciones-ante-emergencias) (**opened**) gives **9-1-1** for emergencies.

## How addresses are written

The [UPU Uruguay sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/uryEn.pdf) (**opened**, June 2018) puts the street before the premises,
followed by building, floor and apartment if given. Supplementary directions and the barrio come next.
Write the five-digit postcode before the locality and department, for example `70200 – ROSARIO, COLONIA`.
Collapse a repeated name. Put the country last on international mail. The Post's own address,
`Buenos Aires 451`, `11000 MONTEVIDEO`, occurs in the IDE file too. There are 4,704 records with
`11000`. Montevideo also uses other postcodes, including `11200` at `Avenida 18 de Julio 1360`.

- Match `Av.` with *avenida*, `Bvar.` with *bulevar* and retain *Rambla* as a street word.
  `esq.` means *esquina*, a crossing or supplementary locator. A corner alone does not give a house
  number. See the [municipal usage](https://montevideo.gub.uy/noticias/movilidad-y-transporte/nuevo-semaforo-en-bvar-espana-y-roque-graseras) (**opened** through the web reader, direct GET 403)
  and the [AGESIC model](https://www.gub.uy/agencia-gobierno-electronico-sociedad-informacion-conocimiento/sites/agencia-gobierno-electronico-sociedad-informacion-conocimiento/files/documentos/publicaciones/modelo_de_direcciones_geograficas_del_uruguay_ed01_00.pdf) (**opened**, section 4.1.14). Treat `BIS`, letters and other recorded
  additions as text. Keep `apto.`, `piso`, `s/n`, `ruta` plus kilometre, and `manzana` plus `solar`
  distinct. Preserve a date or numeral in the street name.
- Display *Paysandú*, *Tacuarembó*, *Río Negro* and *España* as given. Search accentless forms too,
  with a preference for exact spellings including `ñ`. Keep verified Portuguese aliases near Brazil
  separate from Spanish labels. Do not equate Rivera and Sant'Ana do Livramento. The builder chooses
  just one secondary name, starting with `name:zh` and omitting `name:pt`. Montevideo's detail starts
  with `蒙得維的亞` in this trial.

### What the address files contain

The [catalogue API](https://catalogodatos.gub.uy/api/3/action/package_show?id=ide-direcciones-geograficas-del-uruguay) and [dictionary](https://catalogodatos.gub.uy/dataset/85ca8574-3bb3-4329-b005-aed19883e19a/resource/e16361e4-93dd-461d-83da-71b0228cad44/download/metadatos_datos_ide.json) (**opened**) describe a monthly series.
Seven CSVs have a resource modification date of 1 December 2026 and twelve of 1 October. These are file
dates. The 19 downloads total 173,940,378 bytes. Canelones and Montevideo needed resumed requests.
The JSON records the URL, modification time, digest and row count per department.

All files failed strict UTF-8 decoding and were read as Latin-1. The 15 columns give a road code and
name, number, suffix, kilometre, block, plot, property name, locality and code, department, postcode and
three location fields. There is no apartment column. Use `longitud, latitud` in that order. The
`punto_wkb` values carry EWKB SRID 32721 despite the catalogue's EPSG:4326 description. Reprojecting
the first record and every 10,000th thereafter per file agreed with the decimal columns to within
10⁻¹⁰ degrees.

Count CSV rows after headers, skipping blanks. Rows can repeat and do not establish deliverability.
All postcode strings match five digits. 1,504 door numbers are `N/A` and 667 are `0`. Excluding empty
and `N/A` values, 30,104 records have a door suffix (9,962 `BIS`), 1,361 a kilometre and 504,260
both a block and a plot. These categories overlap.

### What today's engine does

Called [address_search.py](../engine/address_search.py) at `7abe0b4`. The following are parser tests,
including synthetic inputs. They do not use the place FTS index.

| Input | Result |
|---|---|
| `Av. 18 de Julio 1360, 11200 Montevideo` | `_parts_de` can split house 1360 and postcode 11200, but that path only reads `de-1` indexes. US `normalize` turns `Av.` into `ave` and leaves `avenida` distinct. |
| `18 de Julio 1360` | Passes the US number-first test. `_parts` reads 18 as the house. |
| `11000 Montevideo` | Also passes, with house 11000. A bare `11000` stays a place query. |
| `Chaná 1215 apto. 152` | The German reading takes apartment 152 as the house. |
| `Bvar. Artigas esq. Rivera` | Neither house parser finds a number. |
| `Paysandú`, `Tacuarembó`, `Bvar. España` | `normalize` gives `paysand`, `tacuaremb` and `bvar espa a`. |

[build_addresses.py](../tools/build_addresses.py) keeps `country = 'US'` even with a box and truncates
postcodes to five characters and region names to two. The postcode length happens to fit. A future index
needs a Uruguay rule for both build and lookup, because `find_addresses` dispatches only to `us` and
`de-1` today. Keep a place match distinct from a verified address or intersection.

## Licences and attribution

- **[INE](https://www5.ine.gub.uy/documents/CENSO%202023/Cartografia/Mayo2026/gpck.zip), opened, no share-alike stated.** Page 1 of both `Metadato_depto_23_pg.pdf`
  and `Metadato_loc_23_pt.pdf` says “El uso es libre, citando como fuente al INE.” For these boxes use “Fuente: INE Uruguay, Censo 2023, depto_23_pg. Cálculo de envolventes y márgenes por Lastbook.”
  Add “Fuente: INE Uruguay, Censo 2023, loc_23_pt.” if using the locality layer.
- **[Licencia de Datos Abiertos – Uruguay, v0.1](https://www.gub.uy/agencia-gobierno-electronico-sociedad-informacion-conocimiento/sites/agencia-gobierno-electronico-sociedad-informacion-conocimiento/files/documentos/publicaciones/licencia_de_datos_abiertos_0.pdf), opened, no share-alike.**
  The catalogue label is *Licencia de DAG de Uruguay*. The *Nota de Origen* requires the provider,
  the dataset, the exact reference “Licencia de Datos Abiertos – Uruguay” and any changes. The licence
  permits commercial reuse, modification, combination and redistribution. An example for a future
  normalised index is “IDE (basada en información del Correo Uruguayo) — Direcciones Geográficas del Uruguay — Licencia de Datos Abiertos – Uruguay. Se normalizaron los nombres para la búsqueda sin conexión.”
  Apply this separately to the IDE, ASSE and MSP datasets above with their actual titles and edits.
  Do not assume the same licence for other government layers.
- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), opened, database share-alike.** Show
  “[© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)” and identify the licence. Keep notices and the
  copyright and licence URLs in the offline credits. Under sections 4.2–4.6 offer a publicly used
  derivative database or the qualifying changes in machine-readable form under ODbL. Keep separately
  licensed layers and their provenance distinct. See the [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) (**opened**).
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), opened, no share-alike.** For WorldCover maps the manual gives
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Cite [Zanaga et al., ESA WorldCover 10 m 2021 v200](https://zenodo.org/records/7254221), link the licence, preserve notices
  and state modifications.
- **[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf), opened, pp. 22–24, no share-alike.**
  Article 6 credits modified data with “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  Also carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  For unmodified data the source notice starts at “© DLR” above. Pass the duties on to recipients and
  avoid any implication of endorsement.

## Scratch trial results

The [dated PBF](https://download.geofabrik.de/south-america/uruguay/uruguay-261230.osm.pbf) has header replication time `2026-12-30T21:21:26Z`.
Its [published MD5](https://download.geofabrik.de/south-america/uruguay/uruguay-261230.osm.pbf.md5) matched.
SHA-256 is `8e7a7b954d51540f155a6835699d81e6f1601cdf2ac61f07ea83fef2285ba818`.
Run from the worktree root at `7abe0b4`, with the verified input at the path shown and a new output
directory. Python 3.13.13, osmium 4.4.0 under `pilot\lib` and SQLite 3.50.4 were used. The command
reads the entire extract. There was no `--bbox` or post-build deletion.

```powershell
$d = 'D:\lastbook-builds\regions\uy\pilot'
$env:TEMP = $d
$env:TMP = $d
$env:PYTHONUTF8 = '1'
$env:PYTHONPATH = "$d\lib"
python -B tools/build_places_region.py D:\lastbook-builds\regions\uy\pilot\uruguay-261230.osm.pbf --region Uruguay --out D:\lastbook-builds\regions\uy\pilot\result
```

Both `PRAGMA integrity_check` results were `ok`. `places.sqlite` has 3,055 places and 3,055 FTS rows
in 610,304 bytes. `national.sqlite` has 4,973 POIs (1,076 unnamed) in 520,192 bytes. It has no road
build. The full stored `by_class` breakdown follows.

| Class | Rows | Class | Rows | Class | Rows |
|---|---:|---|---:|---|---:|
| `ambulance_station` | 13 | `drinking_water` | 56 | `ranger_station` | 7 |
| `camp_site` | 105 | `fire_station` | 40 | `shelter` | 6 |
| `clinic` | 278 | `fuel` | 498 | `social_facility` | 79 |
| `community_centre` | 163 | `hardware` | 371 | `supermarket` | 1,967 |
| `dentist` | 93 | `hospital` | 138 | `toilets` | 156 |
| `doctors` | 51 | `pharmacy` | 589 | `water_point` | 24 |
| `doityourself` | 30 | `police` | 304 | `water_tank` | 5 |

The builder includes convenience shops in `supermarket` and filters out bus shelters. The JSON's `help_points_osm_counts`
is a **separate raw tag subset**. Each matching PBF node, way or relation counts once per matching tag,
before geometry, shelter or class filters. For instance, 82 of 114 `amenity=shelter` objects have
`shelter_type=public_transport`. Only six `shelter` rows are stored. The 15 raw ambulance-station tags
likewise differ from 13 stored rows. Do not add the two sets of figures.

### Place searches

The trial ran the [server's prefix query](../server.py) directly on `place_fts`, joining `place.id` to
`rowid`, ordering by `p.rank, bm25(place_fts)`, limit 200. Bind a quoted word followed by `*`,
for example `"Paysandu"*`. Each first result was a rank-1 city.

| Query | Hits per query | First name |
|---|---:|---|
| Montevideo | 3 | Montevideo |
| Paysandú, Paysandu | 4 | Paysandú |
| Salto | 2 | Salto |
| Tacuarembó, Tacuarembo | 3 | Tacuarembó |

### What the extract includes

The PBF header box is −58.5258870, −36.2486990, −52.7723000, −30.0735500. It is
`country.pilot_coverage_bbox` in the JSON, separate from the census envelope and `country.bbox_scope`.
The [extraction outline](https://download.geofabrik.de/south-america/uruguay/uruguay.poly) (**opened**) was fetched separately on 31 December.
Stored positions extend beyond it. A point test against that polygon left 93 place rows
and one POI outside. The northernmost stored place latitude was −27.10183535.

All four named nodes below were **opened** in the OSM API, present in the PBF, inside the outline and
found in `places.sqlite`. The two foreign towns both received `Uruguay (OpenStreetMap)` in their detail.
They are inside even the unpadded country rectangle. Match on coordinates as well as names, since
there are other places called Colón.

| Control | OSM node | Longitude, latitude | INE polygon result |
|---|---|---|---|
| Rivera | [886601234](https://api.openstreetmap.org/api/0.6/node/886601234.json) | −55.5408151, −30.9000580 | UY-RV |
| Sant'Ana do Livramento, Brazil | [415523677](https://api.openstreetmap.org/api/0.6/node/415523677.json) | −55.5317694, −30.8894097 | outside |
| Paysandú | [302608039](https://api.openstreetmap.org/api/0.6/node/302608039.json) | −58.0892136, −32.3217257 | UY-PA |
| Colón, Entre Ríos, Argentina | [198444706](https://api.openstreetmap.org/api/0.6/node/198444706.json) | −58.1356171, −32.2182804 | outside |

Testing `covers` against the 19 named INE features leaves 306 places and 115 POIs outside. Of these,
13 places fall in feature 5. The remaining 293 places and 115 POIs need review. Some are islets or
representative points of areas. An outside point alone does not establish nationality.

## Suggested first pilot build

Start with **one local `UY` place finder and help-point build**. Pin the dated PBF and the May INE ZIP
and member by the hashes above. Budget about 116 MB for the two compressed inputs together and about
1.1 MiB for the two unfiltered SQLite outputs, plus working space. Recheck sizes after filtering.

1. Reproduce the full-extract counts. Apply the 19 named polygons before attaching a country label.
   Keep contested and unmatched records in a separate review report with source ids. Test the islands
   explicitly so a census omission cannot silently drop a place.
2. Keep Rivera and Paysandú, exclude the two foreign controls from Uruguay results and rerun all six
   searches. Check the FTS index after filtering and include the INE and OSM notices.
3. Leave detailed streets, terrain, water, crops, buildings, address parsing, government POI merges,
   app changes and publication for later. This pair of databases cannot pass the full detailed-map
   coverage check. No online lookup belongs in the app.
