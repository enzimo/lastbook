# Detailed maps for Switzerland: a proposal

**Start with one map for Switzerland (`CH`) and a place finder that works in all four national languages.**
This is a proposal for discussion, subject to the maintainers’ decision. It follows [MAPS.md](MAPS.md),
[REGIONS.md](REGIONS.md) and the [UAE](REGIONS-AE.md) and [Netherlands](REGIONS-NL.md) proposals.
No code reads [regions-ch-proposed.json](regions-ch-proposed.json). Nothing here ships or changes the app,
engine, map builder or publication list.

## How things were checked

On **28 December 2026**, AI assistants read the publishers’ pages, licences and data without an account or
API key, inspected this checkout at `a6f85ba` and ran local probes. No human review or complete map build
has taken place. The JSON gives source URLs, request scope and checksums.

- **opened** means the named page, API response, file or stated byte range was fetched and read.
- **search only** means only a search result was readable. No proposed layer depends on such a result.
- **not checked** identifies missing evidence, including content behind a block or beyond a sampled range.

Four findings shape the proposal.

- **Canton boxes repeat most addresses.** A cut by the 26 padded boxes would turn 3.26 million existing
  entrance records into 12.92 million rows in total. Even before padding, the total is 6.07 million.
- **The country extract includes foreign places.** Geofabrik’s PBF contains both Büsingen am Hochrhein and
  Campione d’Italia. The official Swiss outline has two holes, one for each.
- **Names and languages cross boundaries.** The national names file links Zürich with Zurich and Turitg.
  It also records Biel/Bienne as one official name pair. Searching each half should find the same place.
- **The download and the reuse terms need separate checks.** All 26 crop ZIPs appear in a public listing.
  One canton’s file and rights were verified. The surface runoff map has separate terms for Lucerne.

## What a region is

Switzerland has [26 cantons](https://www.swisstopo.admin.ch/de/grenzen) (swisstopo, **opened**), the first level below the country.
The country is the proposed download. Keep the cantons as filters and possible smaller maps. The padded
country box spans 4.85° by 2.30°. The pilot uses a 554,333,256-byte OSM extract. The national
topographic ZIP alone is 4.80 GB. Measure the installed sizes of roads, addresses and terrain before
choosing a final split.

A language split would make someone choose a language to get their neighbours’ streets. Bern, Fribourg
and Valais are bilingual. Graubünden uses German, Romansh and Italian. Biel/Bienne has bilingual street
names within one city ([Multilingualism](https://www.aboutswitzerland.eda.admin.ch/en/multilingualism), FDFA, **opened**).
If the full map gets too large, try canton polygons and one shared place index before dividing by language.

### Codes

Use `CH` for Switzerland (Schweiz, Suisse, Svizzera, Svizra) and the full ISO 3166-2:CH codes in the table.
[ISO 3166-2:CH](https://en.wikipedia.org/wiki/ISO_3166-2:CH) and [GeoNames’ ISO column](https://www.geonames.org/CH/administrative-division-switzerland.html)
were **opened**. All 26 suffixes agree with the 26 `ISO3166-2` tags on administrative level 4 relations in
the PBF. [ISO’s own table](https://www.iso.org/obp/ui/#iso:code:3166:CH) was **not checked** successfully (HTTP 403 on direct access,
a JavaScript shell on web access). The JSON records the Swiss boundary names and the four OSM language
labels separately. Exonyms are search aids. The table shows local names.

- Intersecting the 26 suffixes with both `STATE_CODES` in [address_search.py](../engine/address_search.py)
  and `NAMES` in [state_maps.py](../packaging/state_maps.py) gave exactly **two collisions** in each list of
  52. `CH-AR` (Appenzell Ausserrhoden) would become Arkansas and `CH-NE` (Neuchâtel) Nebraska.
  Neither list contains `CH`.
- Packaging already calls the country [`eu-ch`](../packaging/europe-countries.json). Reuse that mapping
  if a detailed map is eventually published. The `countries` object in
  [country-publication.json](../packaging/country-publication.json) is empty.
- Map IDs can have hyphens. [manifest.py](../engine/setup/manifest.py) restricts address IDs to
  `[A-Z]{2}` and [install.py](../engine/setup/install.py) carries over only matching two-letter
  `.sqlite` and `.json` files. `addresses/CH.sqlite` fits. `CH-ZH.sqlite` would need a change.

### Boxes

Derived from **©swisstopo**, [swissBOUNDARIES3D](https://www.swisstopo.admin.ch/en/landscape-model-swissboundaries3d), [January 2026 edition](https://www.swisstopo.admin.ch/en/landscape-model-swissboundaries3d-update-20260101)
(**opened**). The [STAC items](https://data.geo.admin.ch/api/stac/v0.9/collections/ch.swisstopo.swissboundaries3d/items) already list January 2027. The latest edition effective
on the check date is 2026-01. It places Moutier in Jura (canton 26), following its transfer from Bern.

The complete [GeoPackage ZIP](https://data.geo.admin.ch/ch.swisstopo.swissboundaries3d/swissboundaries3d_2026-01/swissboundaries3d_2026-01_2056_5728.gpkg.zip) is 37,361,779 bytes (SHA-256 `68e92235…b0f8999f`,
matched to STAC). Its single member is 74,231,808 bytes (`1f122cb7…2984e6fc`). The JSON gives both hashes
in full. In `tlm_kantonsgebiet`, `icc = 'CH'` yields 26 features, 50 polygons and 194,880 vertices including
ring closures. Twelve cantons have multiple pieces. Count each polygon once, excluding holes.

Transform every vertex from LV95 (EPSG:2056) to WGS 84 (EPSG:4326, longitude first, PROJ 9.8.1).
Take the minimum and maximum of each coordinate. Apply the `map_sets.state` margin from
[pack-spec.json](../derived/packs/pack-spec.json) to those unrounded values, then round the lower edges
down and the upper edges up to 0.01°. [build_packs.py](../packaging/build_packs.py) supplies the margin.
The outward rounding follows the other proposals. Both columns run **west, south, east, north**. Raw values
here are displayed to six decimals. Retain the full computed values in the JSON for reproducibility.

| Code | Local name | Pieces | Box | Box with 0.15° margin |
|---|---|---:|---|---|
| `CH` | Switzerland | 1 | 5.955902, 45.817958, 10.492171, 47.808454 | 5.80, 45.66, 10.65, 47.96 |
| `CH-AG` | Aargau | 2 | 7.713528, 47.137478, 8.455111, 47.621082 | 7.56, 46.98, 8.61, 47.78 |
| `CH-AI` | Appenzell Innerrhoden | 5 | 9.309722, 47.233993, 9.618403, 47.443690 | 9.15, 47.08, 9.77, 47.60 |
| `CH-AR` | Appenzell Ausserrhoden | 1 | 9.191098, 47.247022, 9.630967, 47.469041 | 9.04, 47.09, 9.79, 47.62 |
| `CH-BE` | Bern / Berne | 3 | 6.861491, 46.326471, 8.455163, 47.345313 | 6.71, 46.17, 8.61, 47.50 |
| `CH-BL` | Basel-Landschaft | 2 | 7.325192, 47.337884, 7.961840, 47.564367 | 7.17, 47.18, 8.12, 47.72 |
| `CH-BS` | Basel-Stadt | 1 | 7.554660, 47.519297, 7.693802, 47.600918 | 7.40, 47.36, 7.85, 47.76 |
| `CH-FR` | Fribourg / Freiburg | 6 | 6.741869, 46.437909, 7.380210, 47.006806 | 6.59, 46.28, 7.54, 47.16 |
| `CH-GE` | Genève | 3 | 5.955902, 46.128550, 6.310282, 46.364578 | 5.80, 45.97, 6.47, 46.52 |
| `CH-GL` | Glarus | 1 | 8.871236, 46.796467, 9.252585, 47.173987 | 8.72, 46.64, 9.41, 47.33 |
| `CH-GR` | Graubünden / Grischun / Grigioni | 1 | 8.651067, 46.169149, 10.492171, 47.065146 | 8.50, 46.01, 10.65, 47.22 |
| `CH-JU` | Jura | 1 | 6.840730, 47.150409, 7.558346, 47.504468 | 6.69, 47.00, 7.71, 47.66 |
| `CH-LU` | Luzern | 1 | 7.836420, 46.774989, 8.514062, 47.287194 | 7.68, 46.62, 8.67, 47.44 |
| `CH-NE` | Neuchâtel | 1 | 6.432690, 46.846593, 7.087654, 47.165741 | 6.28, 46.69, 7.24, 47.32 |
| `CH-NW` | Nidwalden | 1 | 8.218102, 46.771514, 8.574954, 47.019954 | 8.06, 46.62, 8.73, 47.17 |
| `CH-OW` | Obwalden | 2 | 8.042202, 46.753169, 8.506886, 46.980364 | 7.89, 46.60, 8.66, 47.14 |
| `CH-SG` | St. Gallen | 2 | 8.795622, 46.872883, 9.674140, 47.549739 | 8.64, 46.72, 9.83, 47.70 |
| `CH-SH` | Schaffhausen | 3 | 8.404645, 47.552361, 8.876232, 47.808454 | 8.25, 47.40, 9.03, 47.96 |
| `CH-SO` | Solothurn | 4 | 7.340417, 47.074344, 8.031376, 47.502701 | 7.19, 46.92, 8.19, 47.66 |
| `CH-SZ` | Schwyz | 1 | 8.388752, 46.885283, 9.004725, 47.222563 | 8.23, 46.73, 9.16, 47.38 |
| `CH-TG` | Thurgau | 2 | 8.667988, 47.375915, 9.506947, 47.695405 | 8.51, 47.22, 9.66, 47.85 |
| `CH-TI` | Ticino | 1 | 8.382190, 45.817958, 9.159685, 46.632484 | 8.23, 45.66, 9.31, 46.79 |
| `CH-UR` | Uri | 1 | 8.397363, 46.527614, 8.957810, 46.993407 | 8.24, 46.37, 9.11, 47.15 |
| `CH-VD` | Vaud | 2 | 6.063857, 46.187072, 7.249185, 46.986909 | 5.91, 46.03, 7.40, 47.14 |
| `CH-VS` | Valais / Wallis | 1 | 6.770579, 45.858185, 8.478519, 46.654047 | 6.62, 45.70, 8.63, 46.81 |
| `CH-ZG` | Zug | 1 | 8.394846, 47.081030, 8.701169, 47.248375 | 8.24, 46.93, 8.86, 47.40 |
| `CH-ZH` | Zürich | 1 | 8.357693, 47.159436, 8.984951, 47.694470 | 8.20, 47.00, 9.14, 47.85 |

The country row counts the single polygon in `tlm_landesgebiet` for CH. Its bounds equal the combined
canton extent. Three checks matter when cutting data.

- [Natural Earth, Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) (**opened**, 1:10m, `ADM0_A3 = CHE`) gives
  5.954809, 45.820718, 10.466627, 47.801166. The largest difference is about 0.02554°, at the east edge.
  The [Geofabrik polygon](https://download.geofabrik.de/europe/switzerland/switzerland.poly) (**opened**) gives 5.954418, 45.816420, 10.495840, 47.811260.
  Its four edges agree with the repository’s `eu-ch` extract box to four decimals.
- [Landesgrenze der Schweiz](https://www.swisstopo.admin.ch/de/landesgrenze) (**opened**) identifies the German and Italian enclaves
  and all five neighbours. The two holes match the DE and IT features in the GeoPackage. Liechtenstein
  (`LI`) is adjacent, entirely within the rectangle and a separate polygon. The rectangle also reaches
  into France and Austria. Preserve the holes and test actual geometry or source membership before
  labelling records Swiss. Geofabrik’s one-ring mask cannot make that distinction.
- On Lake Constance, swisstopo describes the line as technical ([Landesgrenzen: Künstliche und natürliche
  Grenzen](https://www.swisstopo.admin.ch/de/kuenstliche-und-natuerliche-grenzen), **opened**). These are file extents for a build, with no position on legal boundaries.

### What the boxes would duplicate

Count each `ADR_STATUS=real` row of the Swiss address file once per containing box, edges included. Use
`COM_CANTON` for the home canton, and the same transformation as above for entrance coordinates.
This tests what rectangular cuts would do. It measures rows, not compressed file size.

| Rows from the CH file (©swisstopo) | Once nationally | Sum over raw boxes | Sum over padded boxes | In at least two padded boxes |
|---|---:|---:|---:|---:|
| All existing entrances | 3,262,383 | 6,070,066 | 12,918,893 | 3,091,265 |
| Of those, `ADR_OFFICIAL=true` | 2,437,519 | 4,676,859 | 10,155,284 | 2,354,105 |

That is **3.96 copies** on average for all existing entrances, or **4.17** for the official subset.
Zürich’s padded box alone adds 461,954 other-canton rows to its own 380,590. Bern’s contains all of
Fribourg, Luzern, Nidwalden and Obwalden. The two Appenzell boxes each contain the other canton.
Ticino is a counterexample with only 46,252 extra rows beside 197,020 of its own.

One Basel-Stadt record falls outside its own raw box. All existing records fit their home padded boxes,
but four points fall outside the national polygon. Flag these for review and keep the directory’s
membership fields. The coordinates alone do not explain the discrepancy.

## Sources, layer by layer

All checked downloads and samples below worked without credentials. A range proves access to those
bytes only. The JSON names the files and licence URLs. The US column follows [MAPS.md](MAPS.md).

| Layer (file) | US source today | Proposed for Switzerland | Publisher | Licence or terms | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d), 2 m bare-earth grid | swisstopo | swisstopo OGD | **opened** STAC and one complete GeoTIFF |
| Water (`water.sqlite`) | USGS NHD | [swissTLM3D](https://www.swisstopo.admin.ch/en/landscape-model-swisstlm3d) streams and lake contours, [River Typology for Switzerland](https://data.geo.admin.ch/api/stac/v0.9/collections/ch.bafu.typisierung-fliessgewaesser) as a check | swisstopo, FOEN (BAFU) | swisstopo OGD, `terms_by` | **opened** both catalogue entries and file prefixes |
| Dams (`water.sqlite`) | USACE NID | [Stauanlagen unter Bundesaufsicht](https://opendata.swiss/de/dataset/stauanlagen-unter-bundesaufsicht) with swissTLM3D structure polygons as a possible supplement | Swiss Federal Office of Energy (BFE), swisstopo | `terms_by`, swisstopo OGD | **opened** full BFE GeoPackage and TLM prefix |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [Landwirtschaftliche Nutzungsflächen Schweiz](https://opendata.swiss/de/dataset/landwirtschaftliche-nutzungsflachen-schweiz), canton parcels. TLM land cover as a fallback | Federal Office for Agriculture (BLW), cantons, swisstopo | Catalogue `terms_by`, SH `terms_open`, TLM OGD | **opened** metadata, STAC list and SH ZIP. Other 25 files **not checked** |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | swissTLM3D footprint polygons | swisstopo | swisstopo OGD | **opened** schema in ZIP prefix. Heights **not checked** |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM first, then [swissNAMES3D](https://www.swisstopo.admin.ch/en/landscape-model-swissnames3d) and swissBOUNDARIES3D | OSM contributors, swisstopo | ODbL 1.0, swisstopo OGD | **opened** full PBF, names CSVs and boundaries |
| Roads (base map) | OSM | [Geofabrik Switzerland](https://download.geofabrik.de/europe/switzerland.html) PBF. TLM roads and tracks as an alternative | OSM contributors via Geofabrik, swisstopo | ODbL 1.0, swisstopo OGD | **opened** PBF and TLM product page. Road import **not checked** |
| Addresses (`addresses/CH.sqlite`) | Overture Maps | [Official directory of building addresses](https://www.swisstopo.admin.ch/en/official-directory-of-building-addresses), Swiss item. Public GWR for checks | swisstopo, Federal Statistical Office (BFS) | swisstopo OGD, GWR level A terms | **opened** full CH directory and one canton’s GWR ZIP |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, rescue services and huts. Audit AEDs separately | OSM contributors via Geofabrik | ODbL 1.0 | **opened** full PBF. Device availability **not checked** |

### National topography and water

- **Terrain.** The product offers 0.5 m and 2 m grids in 1 km² tiles. The [2 m sample](https://data.geo.admin.ch/ch.swisstopo.swissalti3d/swissalti3d_2019_2485-1109/swissalti3d_2019_2485-1109_2_2056_5728.tif)
  is 177,030 bytes, dated 2019. It tests the download path only. For relief, record each tile’s vintage,
  reproject and downsample. Nationwide tile dates, coverage and output size are **not checked**.
- **Vector data.** The February 2026 swissTLM3D 2.4 [GeoPackage ZIP](https://data.geo.admin.ch/ch.swisstopo.swisstlm3d/swisstlm3d_2026-02/swisstlm3d_2026-02_2056_5728.gpkg.zip)
  totals 4,795,840,706 bytes. Inflating its first 512 KiB exposed geometry metadata.
  `tlm_bauten_gebaeude_footprint`, `tlm_bauten_staubaute` and `tlm_bb_bodenbedeckung` are polygons.
  Both `tlm_gewaesser_fliessgewaesser` and `tlm_gewaesser_stehendes_gewaesser` are lines.
  Check the surface classes before filling lakes. A Z coordinate alone gives no height above ground.
- **Water and dams.** The first 4,096 bytes of the FOEN file contained a SQLite header. The 2013 typology
  describes rivers, with no evidence of drinkability. The complete [BFE file](https://data.geo.admin.ch/ch.bfe.stauanlagen-bundesaufsicht/stauanlagen-bundesaufsicht/stauanlagen-bundesaufsicht_2056.gpkg)
  has 225 `Dam` points, 203 `Facility` rows and 203 `Reservoir` rows. Count those separately.
  Only directly federally supervised installations are covered.
- **Flooding.** [Surface runoff hazard map](https://www.bafu.admin.ch/en/surface-runoff) (**opened**) describes modelled flow for rare events.
  It omits flooding from rivers and lakes and ignores protection structures. The STAC list has 25 Swiss
  cantons and Liechtenstein (asset code FL), with no LU item. Only a ZIP prefix from Aargau was sampled. The
  [catalogue](https://opendata.swiss/de/dataset/gefahrdungskarte-oberflachenabfluss) says `terms_open`, but the [product rights sheet](https://www.bafu.admin.ch/dam/en/sd-web/Wlfmwz4tg9TC/datenherren-und-datennutzung-oberflaechenabfluss.pdf) requires
  credit outside Lucerne and names separate Lucerne owners. The [Lucerne viewer](https://map.geo.lu.ch/naturgefahren/oberflaechenabfluss/)
  returned a JavaScript shell. Lucerne reuse terms are **not checked**. The nationwide layer is
  **not usable as found**. No national defence inventory was verified.

### Crop parcels

The [Nutzungsflächen service](https://www.geodienste.ch/services/lwb_nutzungsflaechen) and [operating rules](https://www.geodienste.ch/terms-of-use) (**opened**)
distinguish canton terms from the federal catalogue. The WFS lists 21 free cantons, registration for
NE and TI and approval for NW, OW and VD. Those are WFS conditions. For offline use, use the download
service. Its [STAC listing](https://www.geodienste.ch/stac/collections/lwb_nutzungsflaechen/items) shows 26 GeoPackage ZIPs totalling 769,877,864 bytes.
A listing alone establishes neither anonymous download nor redistribution rights for each file.

The [Schaffhausen ZIP](https://www.geodienste.ch/downloads/geopackage/lwb_nutzungsflaechen/SH/deu/lwb_nutzungsflaechen_v3_0_SH_gpkg_lv95.zip) (**opened**, 7,668,904 bytes) includes
`README_de.txt` with open terms. Its 25,500 `nutzungsflaechen` rows all have `bezugsjahr=2026`.
Examples for `tools/build_crops.py` include 768 vineyard rows (701), 26 apple, 15 pear and 20 stone fruit
rows (702–704), and 5 annual and 17 perennial berry rows (551 and 705). There are also 846 rows for
vineyards with biodiversity measures (717). Test all codes before aggregation. These figures describe
one canton and count rows, not acreage. A nationwide crop layer is **not usable as found**.

### OpenStreetMap and help points

[Download OpenStreetMap for Switzerland | Geofabrik Download Server](https://download.geofabrik.de/europe/switzerland/index.html) (**opened**)
lists a country extract. Both latest links resolved to data through **2026-12-27 21:21:36 UTC**.

| File on 28 December | Bytes | Last modified (UTC) | What was read |
|---|---:|---|---|
| [switzerland-261227.osm.pbf](https://download.geofabrik.de/europe/switzerland/switzerland-261227.osm.pbf) | 554,333,256 | 2026-12-28 00:24:46 | **opened** in full, publisher MD5 matched, SHA-256 in JSON |
| [switzerland-261227-free.gpkg.zip](https://download.geofabrik.de/europe/switzerland/switzerland-261227-free.gpkg.zip) | 968,409,486 | 2026-12-28 00:33:10 | **opened** bytes 0–2047, including the compressed README. Total from Content-Range, tables **not checked** |

Use the PBF for access tags. A pass over nodes, ways and relations found 18,162 `emergency=defibrillator`
nodes. Of these, 18,115 intersect the Swiss polygon and 47 fall outside. Inside, 9,893 say `access=yes`,
862 say `no`, 791 say `private` and 4,274 have no access tag. Other values account for the remainder.
Separately, 5,155 lack `opening_hours`. These counts describe mapping, with no guarantee of a working
or reachable AED. A separate official AED registry was **not checked**.

[build_places_region.py](../tools/build_places_region.py) has no AED class. It keeps ambulance stations
and water tanks distinct, handles `drinking_water=no` as a water point and excludes typed bus shelters.
It groups alpine and wilderness huts with shelters. In the uncut extract, 670 objects carry
`tourism=alpine_hut` and 252 carry `tourism=wilderness_hut`. Neither tag establishes public access or
opening times. Keep emergency departments distinct from general hospitals if better data becomes available.

## How addresses are written

[Addressing letters correctly](https://www.post.ch/en/sending-letters/addressing-and-designing/addressing-consignments-correctly) (Swiss Post, **opened**) gives this example after the addressee.

```text
Bahnhofstrasse 4a/8
8001 Zurich
```

The street precedes the house number. Here `a` is an addition and `8` an apartment or floor number.
The last line gives the four-digit postcode and full postal locality. A P.O. Box belongs on the penultimate
line and gives no entrance point.

### Which address file to use

The Federal Statistical Office compiles the **Eidg. Gebäude- und Wohnungsregister** (GWR). swisstopo
supplements it with cadastral data and publishes the daily **Official directory of building addresses**.
Use the [CH item](https://data.geo.admin.ch/api/stac/v1/collections/ch.swisstopo.amtliches-gebaeudeadressverzeichnis/items) of `ch.swisstopo.amtliches-gebaeudeadressverzeichnis`.
The same STAC collection offers LI separately. The [CH ZIP](https://data.geo.admin.ch/ch.swisstopo.amtliches-gebaeudeadressverzeichnis/amtliches-gebaeudeadressverzeichnis_ch/amtliches-gebaeudeadressverzeichnis_ch_2056.csv.zip) (**opened**) is 143,748,624 bytes.
Its hash matched STAC. Read it with a CSV parser that handles quoting, semicolons and a UTF-8 BOM.

- **Entrances.** Of 3,313,545 records on 28 December, 3,262,383 were `real` and 51,162 `planned`.
  Preserve the official flag. Filtering to `real` and `true` leaves 2,437,519 distinct `ADR_EGAID` values
  with coordinates. This subset includes only 5,986 of 211,321 existing records in Valais. An official-only
  filter would severely reduce coverage there. Keep planned entries out of ordinary results and decide
  separately how to label non-official ones.
- **Postcodes.** Across all rows, the first token of `ZIP_LABEL` has 3,177 distinct four-digit values,
  ranging from `1000` to `9658`. These are observed endpoints, not a rule for accepting every number in
  between. Keep the rest of the label intact, including `1000 Lausanne 25`. The real, official subset has
  3,134 postcodes and 158 span cantons, including `4052 Basel` in BS and BL. A postcode cannot select a canton.
- **Numbers.** In that subset, 479,494 numbers are digits plus one letter, 352,584 contain a dot and 49
  contain a slash. Try the entire string first. `Pintenmatte 33/7` and `Markgräflerstrasse 20.2` have
  those literal numbers. Of 6,266 rows without a number, 1,775 have a building name. Never invent a number.
- **Locality and street.** `Gassa Cascharia 2b, 7157 Siat` belongs to the municipality Ilanz/Glion.
  `Weidstrasse / Rue du Pâturage 39, 2503 Biel/Bienne` has two street labels and a paired locality.
  Keep both fields as written and index the individual names. See the [product specification](https://www.swisstopo.admin.ch/dam/en/sd-web/fb0eJ1WiRYrq/Geb%C3%A4udeadressen%20Technical%20Documentation.pdf)
  (**opened**, pp. 6–7). Transform `ADR_EASTING` and `ADR_NORTHING` from LV95 as for the boxes.
- **GWR check.** The [public documentation](https://www.gwr.admin.ch/de/data/supply/public_content.html), [Appenzell Innerrhoden ZIP](https://public.madd.bfs.admin.ch/ai.zip)
  and a [MADD example](https://madd.bfs.admin.ch/eCH-0206?egid=20) were **opened**. Level A distinguishes building and entrance
  coordinates. Retain the entrance and its address identifier. The national GWR archive was **not checked**.

### Names and current search behaviour

The complete [swissNAMES3D CSV ZIP](https://data.geo.admin.ch/ch.swisstopo.swissnames3d/swissnames3d_2026/swissnames3d_2026_2056.csv.zip) (**opened**, 2026) has 391,582 point,
12,639 line and 95,501 polygon name rows for Switzerland and Liechtenstein combined. These are names,
with some repeated between geometry types. `NAMENGRUPPE_UUID` groups Zürich with Zurich and Turitg,
Genève with Genf, and Chur with Cuira. Use `STATUS`, `SPRACHCODE` and `NAMEN_TYP` to distinguish a
local name from an alias. Biel/Bienne is marked `Namenspaar`. In OSM, preserve `name` and all distinct
`name:de`, `name:fr`, `name:it` and `name:rm` forms. The present `local_name()` picks at most one
additional label and considers only French of those four. In the trial, Zürich’s extra label was Chinese.

These results come from calling [engine/address_search.py](../engine/address_search.py) directly.
The street examples below are from Swiss Post or the CH file, except for the final synthetic collision test.

| Query | Current result |
|---|---|
| `Bahnhofstrasse 4a/8, 8001 Zurich` | `_parts_de` takes 8001 for the house and puts 4a and 8 into the street. |
| `Mittelstrasse 24a` | German order works without the postcode, returning `24A` and `mittelstr`. |
| `Rue de la Navigation 27, 1201 Genève` | House 1201, qualifier `gen ve`. Both normalizers split Genève. |
| `Via Gemmo 7, 6900 Lugano` and `Gassa Cascharia 2b, 7157 Siat` | Houses 6900 and 7157. German postcode handling requires five digits. |
| `8001 Zürich` | `is_address_query` accepts it. US `_parts` reads house 8001 on `z rich`. |
| `Pintenmatte 33/7` and `Markgräflerstrasse 20.2` | German parsing returns houses 7 and 2. |
| `12 Rue de la Gare NE` | US `_parts` reads NE as Nebraska. |

`find_addresses` dispatches only to US and `de-1` indexes. In [server.py](../server.py), `places()`
returns even an empty address result for `8001 Zürich`. Its German postcode fallback needs five digits.
`normalize_de` already maps Straße and Strasse
to `str`, and Zürich to `zuerich`. The US normalizer splits Zürich. A future `ch-1` rule should keep the
original spelling for display, index accent-folded and German transliterated variants, recognize four
digits before the locality and keep postcode-only searches with places. Preserve French `Rue`, Italian
`Via` and Romansh `Gassa`. [build_addresses.py](../tools/build_addresses.py) filters to US rows, takes
the first five postcode characters and truncates region strings to two. Use a Swiss importer and test
the same rules at build and query time.

## Licences and attribution

- **swisstopo OGD**, **opened**. [Terms of use for free geodata and geoservices (OGD) from swisstopo](https://www.swisstopo.admin.ch/en/terms-of-use-free-geodata-and-geoservices)
  (version 1.3.2021) allows processing, redistribution and commercial use. No share-alike. Print
  **©swisstopo** exactly, or use **Federal Office of Topography swisstopo**, another prescribed form.
  This covers the five swisstopo products here. The exceptions swissALTI Regio and swissEO are outside
  this proposal. Several STAC records say `proprietary`. The product pages link the OGD terms.
  [Attribution](https://www.swisstopo.admin.ch/en/source-reference-ogd-swisstopo) covers derived data too. Put the credit on the map and in the offline
  database documentation. [Conditions for Geodata](https://www.swisstopo.admin.ch/en/conditions-geodata) and the [federal operating rules](https://www.geo.admin.ch/de/allgemeine-nutzungsbedingungen-bgdi/)
  cover free anonymous downloads, fair use and using the download service for offline work.
- **OSM**, **opened**. Show **© OpenStreetMap contributors** and identify the data as
  [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (ODbL). Retain notices and include the licence text or URL
  with the data. Share-alike applies to publicly used derivative databases. Offer the derivative database
  or qualifying changes under ODbL. See [Copyright and License](https://www.openstreetmap.org/copyright) and the
  [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Keep independently sourced tables and credits traceable.
  Review any combined database before distribution.
- **[opendata.swiss terms](https://opendata.swiss/en/terms-of-use#terms_by)**, **opened**. `terms_by` requires author, title and
  dataset link. Use **Bundesamt für Energie BFE — [Stauanlagen unter Bundesaufsicht](https://opendata.swiss/de/dataset/stauanlagen-unter-bundesaufsicht)**
  and **Federal Office for the Environment FOEN — [River Typology for Switzerland](https://data.geo.admin.ch/api/stac/v0.9/collections/ch.bafu.typisierung-fliessgewaesser)**.
  These are proposed renderings of the required fields. Under [`terms_open`](https://opendata.swiss/en/terms-of-use#terms_open) the credit
  is recommended, e.g. **Kanton Schaffhausen — [Nutzungsflächen](https://www.geodienste.ch/downloads/geopackage/lwb_nutzungsflaechen/SH/deu/lwb_nutzungsflaechen_v3_0_SH_gpkg_lv95.zip)**.
  Both allow commercial use and have no share-alike. The nationwide crop and runoff caveats above apply.
- **[GWR](https://www.bfs.admin.ch/de/administrative-daten-gwr)**, **opened**. If using the public level A files directly, reproduce the
  bundled credit **[Bundesamt für Statistik; Eidg. Gebäude- und Wohnungsregister](https://www.gwr.admin.ch/de/data/supply/public.html)**
  including a dataset link. Commercial use allowed, no share-alike. Restricted level B requires a
  justified application and is **not usable as found**.
- **[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/)**, **opened**. Public domain, no share-alike. Optional credit
  “Made with Natural Earth.” Used only to compare extents. No Geofabrik extraction mask is proposed
  for redistribution. Separate rights for that mask were **not checked**.

## Suggested first pilot build

**Build `CH` places and help points only.** Pin the 27 December Geofabrik PBF
(`f94bc789…28be7d63`) and January 2026 swissBOUNDARIES3D ZIP (`68e92235…b0f8999f`).
Record the data cutoff, licence notices and full SHA-256 values from the JSON. The latest links rotate.
Both inputs together take 591,695,035 bytes.

A local run of the existing builder at `a6f85ba` used Python 3.13.13, pyosmium 4.4.0 and SQLite 3.50.4
with no box. Run in an isolated output directory on a build machine.

```sh
python -B tools/build_places_region.py switzerland-261227.osm.pbf --region CH --out /path/to/empty/ch
```

Both files passed `PRAGMA quick_check`. The table counts stored rows. The last three columns come from
testing their points or area centroids after the run. The two files themselves were left unfiltered.

| Output | Bytes | Rows | Inside CH, including edge | Outside CH | Inside rows summed over padded canton boxes |
|---|---:|---:|---:|---:|---:|
| `places.sqlite` | 13,463,552 | 76,740 | 76,346 | 394 | 309,219 |
| `national.sqlite` (POIs only) | 4,665,344 | 47,445 | 47,144 | 301 | 190,480 |

The two files total **17.29 MiB**. Allow roughly **18–25 MiB** for a pilot with extra aliases, an estimate
to replace with a measurement. The padded national rectangle retained all 695 outside rows. The 26 padded
rectangles would store the 123,490 inside rows 499,699 times in aggregate. The inside points include
293 hospital, 1,646 pharmacy and 133 ambulance-station rows. These are stored records, not distinct
facilities. Even Zürich occurs twice as a city.

In direct `place_fts` prefix searches, `Zurich` found Zürich, and `Biel` and `Bienne` both found
Biel/Bienne. `Zuerich`, `Turitg`, `Genf` and `Cuira` returned no rows. Test the indexes in isolation.
The pilot’s `national.sqlite` lacks the `feat` and `feat_idx` tables that `server.py` can query for
ranking. Keep it separate from an installed map.

For the first builder PR, keep the current file formats and make three checks repeatable.

1. Apply the CH country polygon, with holes, to the same point and centroid choices before insertion.
   On the pinned inputs, reproduce the inside counts before any change to deduplication. Test the two
   enclave villages as negatives and Moutier in Jura as a positive. A centroid is only a proxy for an area.
2. Keep the display name and index the four languages’ distinct aliases in the place finder. Try
   Zürich/Zurich/Turitg, Genève/Genf, Biel and Bienne, and Chur/Cuira. Check for duplicate city hits.
3. Rebuild in isolation, check SQLite integrity and stable row counts, record the two output sizes and
   credits, and ensure the US builder’s existing tests still pass. No app-time network requests.

Leave roads, terrain, water, dams, crops, buildings, an address importer and `ch-1` search for later work.
Defer AED display until access and hours can be represented. Keep the pilot local. It does not satisfy
the detailed country coverage checks in `packaging/state_maps.py`. Setup, publishing and an installed-app
test are out of scope.
