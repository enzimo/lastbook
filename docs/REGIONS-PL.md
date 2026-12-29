# Detailed maps for Poland: a proposal

This is a proposal for discussion, dated **28 December 2026**. It follows [MAPS.md](MAPS.md),
[REGIONS.md](REGIONS.md), [REGIONS-NL.md](REGIONS-NL.md) and [REGIONS-AE.md](REGIONS-AE.md).
The proposal is **one map per voivodeship, starting with Opolskie (`PL-16`)**. The maintainers still have to
decide how to cut and offer these maps. No code reads [regions-pl-proposed.json](regions-pl-proposed.json).
Nothing here changes the app or a build, and nothing ships.

**How things were checked.** On 28 December 2026 an AI assistant read the publishers' pages and made anonymous
requests from a build machine. **Opened** means the page, licence, API response or stated part of a file was read.
**Search only** means a search result was visible but the source did not open. No recommendation relies on a
search snippet. **Not checked** marks a failed or omitted check. Counts below come from the files named or from
calling the code at `a6f85ba`. Only the existing place and help-point builder was run. There was no complete map
build, installed-app test or independent human review.

Four findings shape the proposal.

- **A small first download is practical.** The Opolskie OpenStreetMap PBF is 55.7 MB, about 2.6% of the national
  file. Geofabrik also offers 16 regional GeoPackages. Its Poland page rules out a single national GeoPackage.
- **A box alone more than doubles the place list.** Cutting the PRNG locality points by all 16 padded boxes
  would write 251,854 rows for 124,202 records. The register gives each record's own voivodeship.
- **Addresses work without a street.** Of 231,301 Opolskie address points in the official register, 53,697 have
  a locality and no street link. A street requirement would lose 23.2% of the sample.
- **Free national data still needs credit.** GUGiK publishes boundaries, addresses, names, topography and bare-earth
  elevation for reuse. The map must credit its sources. The postal operator's separate postcode directory has
  different terms.

## What a region is

[Statistics Poland, *Podział administracyjny Polski*](https://statystykaregionalna.new.stat.gov.pl/jednostki-terytorialne/podzial-administracyjny-polski)
(opened) counted 16 *województwa*, 314 *powiaty* plus 66 cities with powiat rights, and 2,479 *gminy* on
1 January 2026. A voivodeship is the top tier. It matches both the regional OpenStreetMap downloads and the
division of the national address file into 16 members.

A single `PL` map would avoid seams. Someone building all sixteen would download 2,172,001,255 bytes of regional
PBFs against 2,135,090,281 bytes for Poland, only 1.73% more. Compression and extract cuts affect that comparison.
It does not measure duplicated features. For someone who needs one region, even the largest PBF (Mazowieckie)
is only 304.5 MB. Offer the regions first and keep a country build possible from the national sources.
These figures are **inputs**. The size of an installed map with all nine layers is **not checked**.

### Codes

Use the full ISO 3166-2:PL codes below, keeping the leading zero. The [ISO list on Wikipedia](https://en.wikipedia.org/wiki/ISO_3166-2:PL)
and [iso2.com](https://iso2.com/pl/) (both secondary, opened) agree on the 16 codes. The suffixes match the two-digit
TERYT `kod` values next to the Polish names in the official boundary file. [ISO itself](https://www.iso.org/obp/ui/#iso:code:3166:PL)
was **not checked** (HTTP 403). The English names in the JSON follow Geofabrik's headings.

- At `a6f85ba`, the 52 entries in [`STATE_CODES`](../engine/address_search.py) and the 52 keys in
  [`NAMES`](../packaging/state_maps.py) form the same set. Checked `PL`, each full code and every bare suffix
  (`02`, `04`, …, `32`) against both. **No collision.** Among the former letter suffixes only `MA` collides,
  with Massachusetts. Keep `PL-12` for Małopolskie. Lowercase `pl` also occurs in the US street dictionary as
  the abbreviation for *place*. That is a search token, independent of the region ID.
- [`packaging/europe-countries.json`](../packaging/europe-countries.json) already reserves `eu-pl` for Poland.
  Use `PL` here for the country comparison and keep `eu-pl` if publishing a country later. The country opt-in
  list is empty. A regional ID such as `PL-16` fits Setup's map ID syntax. The current pack builders have no such
  regional entry.
- Address IDs in [`manifest.py`](../engine/setup/manifest.py) and the index filenames carried over by
  [`install.py`](../engine/setup/install.py) still require two capital letters. A future
  `derived/geo/addresses/PL-16.sqlite` needs changes to both. The map filename `Lastbook-Map-PL-16.zip` and an
  address index are separate decisions.

### Boxes

GUGiK's [*Państwowy Rejestr Granic (PRG)*](https://www.geoportal.gov.pl/pl/dane/panstwowy-rejestr-granic-prg/),
[Granica Województwa](https://ogcapi.geoportal.gov.pl/res/ims/maps/PRG/apiFeatures/collections/GranicaWojewodztwa?f=html)
and the [GeoJSON response](https://ogcapi.geoportal.gov.pl/res/ims/maps/PRG/apiFeatures/collections/GranicaWojewodztwa/items?limit=16&f=json)
were **opened**. The response at `2026-12-28T21:07:18.223+01:00` matched and returned 16 features.
It was 13,066,803 bytes, SHA-256 `54a4f68e…932e66ef`. The JSON gives the full hash and a second digest over just
the geometries because the response includes a changing timestamp.

Take the extrema of all 424,136 coordinate pairs across every ring, grouped by `kod`. The order is **west, south,
east, north** in degrees. Raw values here are displayed to five decimals. The JSON retains the source precision.
Apply the `map_sets.state` margin from [`build_packs.py`](../packaging/build_packs.py) to the unrounded numbers.
Subtract 0.15° on the west and south and add it on the east and north. For this proposal round the first two
down and the last two up to 0.01°. Pieces count polygons before any union.

| Code | Polish name | Pieces | Raw box | Box with 0.15° margin |
|---|---|---:|---|---|
| `PL-02` | Dolnośląskie | 1 | 14.81738, 50.09633, 17.79526, 51.80475 | 14.66, 49.94, 17.95, 51.96 |
| `PL-04` | Kujawsko-Pomorskie | 1 | 17.24712, 52.33064, 19.76160, 53.78108 | 17.09, 52.18, 19.92, 53.94 |
| `PL-06` | Lubelskie | 1 | 21.61554, 50.25181, 24.14578, 52.28784 | 21.46, 50.10, 24.30, 52.44 |
| `PL-08` | Lubuskie | 1 | 14.53407, 51.36319, 16.41684, 53.12395 | 14.38, 51.21, 16.57, 53.28 |
| `PL-10` | Łódzkie | 1 | 18.07452, 50.84328, 20.65926, 52.39406 | 17.92, 50.69, 20.81, 52.55 |
| `PL-12` | Małopolskie | 1 | 19.08312, 49.17848, 21.42174, 50.52050 | 18.93, 49.02, 21.58, 50.68 |
| `PL-14` | Mazowieckie | 1 | 19.25916, 51.01311, 23.12841, 53.48181 | 19.10, 50.86, 23.28, 53.64 |
| `PL-16` | Opolskie | 1 | 16.90790, 49.97249, 18.69549, 51.19461 | 16.75, 49.82, 18.85, 51.35 |
| `PL-18` | Podkarpackie | 1 | 21.14211, 49.00204, 23.54791, 50.82055 | 20.99, 48.85, 23.70, 50.98 |
| `PL-20` | Podlaskie | 1 | 21.59284, 52.27994, 23.94626, 54.41040 | 21.44, 52.12, 24.10, 54.57 |
| `PL-22` | Pomorskie | 1 | 16.69852, 53.49097, 19.64874, 54.83642 | 16.54, 53.34, 19.80, 54.99 |
| `PL-24` | Śląskie | 4 | 18.03448, 49.39398, 19.97400, 51.09943 | 17.88, 49.24, 20.13, 51.25 |
| `PL-26` | Świętokrzyskie | 1 | 19.70430, 50.18545, 21.86912, 51.34247 | 19.55, 50.03, 22.02, 51.50 |
| `PL-28` | Warmińsko-Mazurskie | 1 | 19.12764, 53.13912, 22.80614, 54.45327 | 18.97, 52.98, 22.96, 54.61 |
| `PL-30` | Wielkopolskie | 1 | 15.77635, 51.10365, 19.10500, 53.65587 | 15.62, 50.95, 19.26, 53.81 |
| `PL-32` | Zachodniopomorskie | 1 | 14.12298, 52.62445, 16.98206, 54.57022 | 13.97, 52.47, 17.14, 54.73 |
| `PL` | Polska (all 16) | 19 | 14.12298, 49.00204, 24.14578, 54.83642 | 13.97, 48.85, 24.30, 54.99 |

- **Exclaves.** All 16 MultiPolygons passed a geometry validity check. Three small pieces of Śląskie (`PL-24`)
  match the three holes in Świętokrzyskie (`PL-26`) exactly. Their geodesic areas are about 46,108, 10,580 and
  6,625 m². Dropping small polygons or filling holes assigns them to the wrong map. There is no separate overseas
  component in this file. Keep the coastal shapes as supplied. Border boxes extend into neighbouring countries.
- **Cross-check.** [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)
  ([GeoJSON](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson),
  opened, `ADM0_A3 = POL`) gives 14.123923, 48.994013, 24.143156, 54.838324. The largest difference from PRG
  is about 0.00803°, at the south edge. The repository's `eu-pl` bounds are 13.9902, 48.9864, 24.1610,
  55.2283. Those describe the Geofabrik extract envelope, which runs farther north. Keep the two uses distinct.

### How much the boxes bring in

[Geofabrik Poland](https://download.geofabrik.de/europe/poland.html) and all 16 pages below were **opened**.
The data timestamp was `2026-12-27T21:21:36Z`. The national page explicitly says the free GeoPackage is unavailable.
For each listed PBF and regional GeoPackage ZIP the server redirected the latest link to a dated file and returned
HTTP 206 for the first 128 bytes. Sizes below are from `Content-Range`. The last 2,048 bytes of each ZIP confirmed
a `.gpkg` member. The Geofabrik databases themselves were **not checked**. The Opolskie PBF was read in full.

The last two columns use a different source, the [PRNG locality ZIP](https://opendata.geoportal.gov.pl/prng/PRNG_MIEJSCOWOSCI_GML.zip)
(opened, export of 23 December). Each of the 124,202 distinct `identyfikatorPRNG` values had one locality point
and one `wojewodztwo`. “Own” uses that field. “Other” counts points inside the padded box assigned to another
voivodeship. All own points fit their raw box. These are name records including parts of localities, not a census
of settlements.

| Code | Geofabrik extract | PBF bytes | GeoPackage ZIP bytes | Own | Other in padded box |
|---|---|---:|---:|---:|---:|
| `PL-02` | [dolnoslaskie](https://download.geofabrik.de/europe/poland/dolnoslaskie/) | 183,900,868 | 327,294,353 | 4,267 | 3,365 |
| `PL-04` | [kujawsko-pomorskie](https://download.geofabrik.de/europe/poland/kujawsko-pomorskie/) | 106,495,694 | 217,385,956 | 6,336 | 6,733 |
| `PL-06` | [lubelskie](https://download.geofabrik.de/europe/poland/lubelskie/) | 140,486,238 | 268,905,851 | 9,752 | 7,091 |
| `PL-08` | [lubuskie](https://download.geofabrik.de/europe/poland/lubuskie/) | 63,500,634 | 123,420,744 | 2,011 | 3,063 |
| `PL-10` | [lodzkie](https://download.geofabrik.de/europe/poland/lodzkie/) | 134,182,189 | 285,449,383 | 9,853 | 11,307 |
| `PL-12` | [malopolskie](https://download.geofabrik.de/europe/poland/malopolskie/) | 205,108,257 | 404,069,446 | 18,700 | 8,889 |
| `PL-14` | [mazowieckie](https://download.geofabrik.de/europe/poland/mazowieckie/) | 304,531,272 | 592,446,940 | 15,748 | 21,619 |
| `PL-16` | [opolskie](https://download.geofabrik.de/europe/poland/opolskie/) | 55,748,396 | 108,184,427 | 2,280 | 3,841 |
| `PL-18` | [podkarpackie](https://download.geofabrik.de/europe/poland/podkarpackie/) | 157,343,742 | 337,131,875 | 9,150 | 6,917 |
| `PL-20` | [podlaskie](https://download.geofabrik.de/europe/poland/podlaskie/) | 78,365,045 | 165,878,776 | 6,359 | 5,005 |
| `PL-22` | [pomorskie](https://download.geofabrik.de/europe/poland/pomorskie/) | 119,439,137 | 217,385,088 | 4,944 | 2,977 |
| `PL-24` | [slaskie](https://download.geofabrik.de/europe/poland/slaskie/) | 188,065,469 | 348,442,848 | 7,280 | 13,321 |
| `PL-26` | [swietokrzyskie](https://download.geofabrik.de/europe/poland/swietokrzyskie/) | 89,756,181 | 181,222,925 | 8,158 | 10,389 |
| `PL-28` | [warminsko-mazurskie](https://download.geofabrik.de/europe/poland/warminsko-mazurskie/) | 86,041,338 | 171,364,040 | 5,715 | 5,370 |
| `PL-30` | [wielkopolskie](https://download.geofabrik.de/europe/poland/wielkopolskie/) | 160,393,093 | 314,606,957 | 9,338 | 15,112 |
| `PL-32` | [zachodniopomorskie](https://download.geofabrik.de/europe/poland/zachodniopomorskie/) | 98,643,702 | 184,993,397 | 4,311 | 2,653 |
| | **Sum** | **2,172,001,255** | **4,248,183,006** | **124,202** | **127,652** |

Use a box to request data and to leave room for roads and relief at the edge. For a register with its own
administrative assignment, keep that assignment and flag spatial disagreements. For points without one, test
the PRG polygon, holes included. Keep a stable source ID for deduplication at seams. Each padded box intersects
between three and ten other voivodeships. Even the unpadded Opolskie box brings in 1,715 other PRNG records.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). GUGiK is *Główny Urząd Geodezji i Kartografii*. PGiK below means the
statutory terms under *Prawo geodezyjne i kartograficzne*. All successful downloads in this table worked
without an account or API key. They belong on the build machine. The app would use local files only.
The [Otwarte Dane portal](https://dane.gov.pl/) and its [catalogue search](https://api.dane.gov.pl/1.4/datasets?q=%22Pa%C5%84stwowy%20Rejestr%20Granic%22)
were **opened**. The first page of results was inconclusive for PRG. The download and reuse checks below use
GUGiK's own pages and services.

| Layer | US source today | Proposed for Poland | Publisher | Licence | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | NMT bare earth, GLO-30 fallback | GUGiK, ESA / Airbus | PGiK, WorldDEM-30 | opened, sheet range, WCS sample and one AWS tile |
| Water (`water.sqlite`) | USGS NHD | BDOT10k rivers and water areas, OSM alternative | GUGiK, OSM contributors | PGiK, ODbL 1.0 | opened, Opole GeoPackages and Opolskie PBF |
| Dams and flood defences (`water.sqlite`) | USACE NID | BDOT10k structures and embankments, OSM cross-check | GUGiK, OSM contributors | PGiK, ODbL 1.0 | opened, both samples. National inventory coverage not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | BDOT10k orchards and coarse land cover | GUGiK | PGiK | opened, Opole GeoPackages. National crop coverage not checked |
| Buildings (`buildings.sqlite`) | Microsoft footprints and OSM heights | BDOT10k outlines, optional separate OSM heights | GUGiK, OSM contributors | PGiK, ODbL 1.0 | opened, footprints. Height matches not checked |
| Places (`places.sqlite`) | GNIS, Census and OSM | PRNG names, PRG boundaries, OSM places for the pilot | GUGiK, OSM contributors | PGiK, ODbL 1.0 | opened, national GML and GeoJSON, regional PBF |
| Roads and base map (`national.sqlite`) | OSM | Geofabrik OSM PBF, BDOT10k alternative | OSM contributors, GUGiK | ODbL 1.0, PGiK | opened, regional extract and Opole road tables. No road build |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps | PRG address points and street and locality references | GUGiK | PGiK | opened, national ZIP ranges and Opolskie GML. SHP rows not checked |
| Help points (`poi` in `national.sqlite`) | OSM | OSM amenities, services and emergency tags | OSM contributors via Geofabrik | ODbL 1.0 | opened, PBF tag counts and SQLite rows below |

### Terrain

[Numeryczny model terenu (NMT)](https://www.geoportal.gov.pl/pl/dane/numeryczny-model-terenu-nmt/) (opened)
describes 1 m grids and a 5 m stereo product. Choose one vertical reference, preferably PL-EVRF2007-NH, check
each sheet's cell size and voids, then downsample for the map. Do not mix heights with PL-KRON86-NH without a
conversion. The [EVRF2007 WFS index](https://mapy.geoportal.gov.pl/wss/service/PZGIK/NumerycznyModelTerenuEVRF2007/WFS/Skorowidze?service=WFS&request=GetCapabilities)
returned a download link via GetFeature. The first 2,048 bytes of [one partial laser sheet](https://opendata.geoportal.gov.pl/NumDaneWys/NMT/84020/84020_1844089_N-33-58-A-d-1-4.asc)
actually give a **0.50 m** cell, 4,079 × 1,203 samples and `-9999` for missing data. A [WCS](https://www.geoportal.gov.pl/pl/usluga/uslugi-pobierania-wcs/)
KRON86 GeoTIFF decoded in EPSG:2180. EVRF2007 WCS attempts timed out, reset or returned an XML exception.
The 5 m files and full national coverage are **not checked**.

[Copernicus DEM on AWS](https://registry.opendata.aws/copernicus-dem/) (opened) offers a smaller-scale alternative.
GLO-30 is a surface model including trees and buildings, referenced to EGM2008. The [tile list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt)
includes all 66 names in N49–54 × E014–024. Only N50 E017, covering Opole, was downloaded and decoded
(29,088,710 bytes, 2,400 × 3,600). This tests public AWS access, not completeness. The JSON gives the sample URLs.

### What the topographic data contains

[Baza danych obiektów topograficznych (BDOT10k)](https://www.geoportal.gov.pl/pl/dane/baza-danych-obiektow-topograficznych-bdot10k/)
is the national topographic database at 1:10,000. The WMS download index, the first 2,048 bytes of the
[Opolskie ZIP](https://opendata.geoportal.gov.pl/bdot10k/schemat2021/GPKG/16/16_GPKG.ZIP) (423,433,001 bytes)
and the complete [Opole city ZIP](https://opendata.geoportal.gov.pl/bdot10k/schemat2021/GPKG/16/1661_GPKG.zip)
were **opened**. The second request for the larger file failed during TLS negotiation.
These are **rows in Opole city, powiat 1661**, from the EPSG:2180 GeoPackages. They cannot establish coverage
across a rural voivodeship.

| What to read | What the city file showed | Implication |
|---|---|---|
| `OT_SWRS_L`, `OT_PTWP_A` | 407 river and stream lines, 265 water polygons | Keep line and area geometry. A water intake alone says nothing about potability. |
| `OT_BUHD_L`, `OT_BUHD_A` | 3 *zapora*, 19 *jaz*, 5 *śluza* | Distinguish dams, weirs and locks. Multiple rows can represent one structure. |
| `OT_BUZM_L` | 214 *wał przeciwpowodziowy lub grobla* lines | A mixed flood embankment and dyke category. Keep separate from dams. No protection rating inferred. |
| `OT_PTUT_A`, `OT_PTTR_A` | 36 *sad*, 4 *plantacja*, 366 *uprawa na gruntach ornych* | Map *sad* to orchard. A plantation or arable field alone cannot establish vines or berries. |
| `OT_BUBD_A` | 29,829 building rows | Use the outlines. `LICZBAKONDYGNACJI` counts storeys, not metres. |
| `OT_SKDR_L`, `OT_SKJZ_L` | 8,058 road and 8,944 carriageway rows | Choose the representation for the scale to avoid drawing roads twice. |

In the regional PBF, `waterway=dam` occurred on 14 nodes, 20 ways and one relation, and `man_made=dyke` on
298 ways. The geography and counting units differ from the city sample. Neither set establishes a safety inventory.

### Names and addresses in the national registers

[Państwowy Rejestr Nazw Geograficznych (PRNG)](https://www.geoportal.gov.pl/pl/dane/panstwowy-rejestr-nazw-geograficznych-prng/)
and both national GML archives were **opened**. The locality file has 101,334 official and 22,868 nonstandard
records. The [physical features file](https://opendata.geoportal.gov.pl/prng/PRNG_OBIEKTY_FIZJOGRAFICZNE_GML.zip)
has 131,530 records, some with multiple representative points. Keep the ID, feature type and name status.
The locality field `wspolrzedneGeograficzne` gives latitude then longitude in EPSG:4326. Reverse for a Lastbook box.

[PRG](https://www.geoportal.gov.pl/pl/dane/panstwowy-rejestr-granic-prg/) covers addresses as well as boundaries.
The [September format notice](https://www.geoportal.gov.pl/aktualnosci/zmiany-struktury-publikowanych-danych-adresowych-2/)
and the [prgad 1.0 schema](https://opendata.geoportal.gov.pl/prg/schemas/prgad/1.0/PRGAD.xsd) were **opened**.
The lowercase schema filename returned 404. The uppercase spelling in the GML worked.

- The [GML ZIP](https://opendata.geoportal.gov.pl/prg/adresy/PRG-punkty_adresowe.zip) was 807,274,104 bytes.
  Range requests read its directory and the complete `16_opolskie_23.12.2026_12.42.12.gml` member, with CRC
  verified. The [SHP ZIP](https://opendata.geoportal.gov.pl/prg/adresy/PunktyAdresowe/POLSKA.zip) was 563,751,321
  bytes. Only the directory and address DBF header in the ZIP were read. The DBF uses Deflate64 (method 9).
  Prefer GML for a first importer. The other 15 members were **not checked**.
- Resolve `miejscowosc` and optional `ulica2` via `xlink:href` to local `gml:id`. Opolskie held 1,437
  `AD_Miejscowosc`, 10,027 `AD_UlicaPlac` and 231,301 `AD_PunktAdresowy` records. All points had a locality,
  177,604 also linked to a street or square. Preserve the source number `numerPorzadkowy` as text.
- In this GML, EPSG:2180 `gml:pos` is northing then easting. Passing the second ordinate as easting to an
  always-XY transform put all 231,301 points in the raw box. The reverse put **zero** there. Exactly two
  points lay outside the PRG polygon, both about 7 m from its edge in EPSG:2180. Flag them for review and keep
  their source assignment. An exact polygon cut would silently lose them.

### Help points

The [national emergency number is 112](https://www.gov.pl/web/numer-alarmowy-112/numeralarmowy112) (opened).
[GUGiK's AED announcement](https://www.gov.pl/web/gugik/lokalizacja-defibrylatorow-w-serwisie-wwwgeoportalgovpl)
credits OpenStreetMap Polska. The [WMS catalogue](https://mapy.geoportal.gov.pl/wss/ext/OSM/Defibrylatory?SERVICE=WMS&REQUEST=GetCapabilities)
was also **opened**. Treat the display as another view of OSM. It cannot independently validate the AEDs.

The full Opolskie PBF yielded 491 `emergency=defibrillator` nodes. Of the 481 inside PRG, 192 have
`access=yes`, 105 private, 94 customers, 30 permit and 60 no access tag. Only 161 inside have `opening_hours`.
A map should show restrictions and uncertainty. The existing regional builder has no AED class. A hospital tag
also says nothing about an emergency department. Availability on the ground is **not checked**.

Of 1,125 `amenity=shelter` nodes and ways in the full extract, 413 specify public transport and 433 picnic
shelters. Keep the existing regional builder's filter. A shelter pin is no evidence of a civil-defence refuge.

## How addresses are written

[Poczta Polska's addressing instructions](https://www.poczta-polska.pl/wp-content/uploads/2025/09/Zasady-poprawnego-adresowania-przesylek.pdf)
and the [UPU Poland sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/polEn.pdf)
were **opened**. Put the addressee first, then the street type and name, building or entrance number and optional
flat. In a locality without named streets use the locality and property number. The next line is the five-digit
PNA postcode, hyphen after two digits, then the destination locality. Add the country for mail from abroad.
The UPU example has `Ul. Kręta 15m 10` followed by `00-950 WARSZAWA`. Poczta Polska uses `00-001 Warszawa` in a
[poste restante example](https://e-nadawca.poczta-polska.pl/download/opis-zmian-w-elektronicznym-nadawcy.pdf)
(opened). The parser tests below combine example components without claiming a particular property exists.

- **Postcode.** Keep `XX-XXX` as text, including leading zeros. Allow five digits as a search alias in Polish
  context. The schema permits a missing code. 231,299 Opolskie values matched `[0-9]{2}-[0-9]{3}`. Two were
  literally `47-00`. Keep the points, flag the codes and never guess a missing digit.
- **Street types.** Match `ul.` (ulica), `al.` (aleja or aleje), `pl.` (plac) and `os.` (osiedle) with their
  expansions. Keep the type for ranking. [GUS's TERYT guidance](https://eteryt.stat.gov.pl/eTeryt/rejestr_teryt/udostepnianie_danych/zasady_implementacji_slownikow/zasady_implementacji_slownikow.aspx)
  (opened) distinguishes `ul. Zwycięstwa` from `pl. Zwycięstwa` and allows mixed rural numbering.
- **Number and flat.** The [address register rules, §§4 and 6](https://eli.gov.pl/api/acts/DU/2021/1368/text.html)
  (opened) provide for a positive integer with up to two uppercase letter suffixes, excluding I, O and Q.
  The rule for assigning numbers excludes special characters. The actual register still needs a text field.
  In Opolskie, 42,365 numbers matched digits plus one letter, including 317 instances of `12A`.
  [Poczta Polska's form](https://www.poczta-polska.pl/kontakt/) uses house/flat notation (opened), but 246
  **registered numbers** themselves contain a slash, including `20/4A`. Try the complete number first.
  For `ul. Marszałkowska 12/34`, if only building 12 matches, label the result as a building and keep flat 34
  as a qualifier. Never claim a flat coordinate.
- **Names.** Preserve Unicode for display and rank exact spelling first. A fallback key should case-fold, map
  `ł` explicitly to `l` and remove combining accents. Thus `ą ć ę ł ń ó ś ź ż` become `a c e l n o s z z`.
  Decomposition alone leaves `ł`. Keep official Polish names first and index attested additional names.
  The [names commission](https://www.gov.pl/web/ksng/nazwy-w-jezykach-mniejszosci-w-polsce) (opened) lists German,
  Kashubian, Lithuanian, Belarusian and Lemko locality names, and no registered additional street names as of
  22 September 2025. In PRNG, 350 Opolskie locality records carry `nazwaDodatkowa`, including Solec / Altzülz
  in gmina Biała (ID 126418). Preserve street aliases with their language when supplied.

Calls to [`engine/address_search.py`](../engine/address_search.py) at `a6f85ba` gave these results.

| Test input | Current interpretation |
|---|---|
| `ul. Marszałkowska 12/34, 00-001 Warszawa` | `is_address_query` is false. `_parts_de` takes `001` as the house, leaves the postcode empty and keeps `12 34 00` in the street. |
| `ul. Marszałkowska 12/34` | `_parts_de` takes `34` as the house. The street becomes `ul marsza kowska 12`. |
| `ul. 3 Maja 12A` | The German parser preserves `3` in the name and reads `12A` correctly. |
| `00-001 Warszawa` | The US path reads house `00-001`, street `warszawa`. |
| `Łódź` | Both `normalize` and `normalize_de` return `d`. |

`find_addresses` searches only `us` and `de-1` indexes. [`tools/build_addresses.py`](../tools/build_addresses.py)
keeps `country = 'US'` even with a box, requires a street and takes five postcode characters and two region
characters. That would turn `00-001` into `00-00` and `PL-16` into `PL`. A later PRG importer and a matching
`meta.norm = pl-1` reader should parse postcodes before punctuation, support locality-only numbering, preserve
digits in names like `3 Maja` and use the exact-number rule above.

## Licences and attribution

- **GUGiK, source credit, no share-alike term found.** The [free download list](https://www.gov.pl/web/gugik/dane-udostepniane-bez-platnie-do-pobrania-z-serwisu-wwwgeoportalgovpl)
  (opened) names all four datasets and requires no application. The individual pages allow reuse for any purpose.
  The [consolidated Geodetic and Cartographic Law](https://eli.gov.pl/api/acts/DU/2026/1389/text/T/D20261389L.pdf)
  (opened, Dz.U. 2026 poz. 1389) covers both boundaries and geolocated addresses in PRG under art. 7a(1)(6).
  Art. 40a(2)(1) exempts PRG (a), PRNG (b), NMT (d) and the topographic data (h) from fees.
  Art. 40c(5) removes the individual licence, while art. 40c(3) and [Geoportal §3](https://www.geoportal.gov.pl/pl/o-geoportalu/regulamin/)
  (opened) require source identification in published work. The [2020 amendment](https://eli.gov.pl/api/acts/DU/2020/782/text.html)
  (art. 1 points 28(a) and 30, [effective 31 July 2020](https://eli.gov.pl/eli/DU/2020/782/ogl), opened) changed
  the NMT provision, added the topographic exemption and introduced art. 40c(5). PRG and PRNG already appeared
  in the list. No fixed credit was found. Suggested wording, trimmed to the inputs used and dated in the pack,
  is “Źródło danych: Główny Urząd Geodezji i Kartografii, www.geoportal.gov.pl (PRG, PRNG, BDOT10k, NMT).”
- **OpenStreetMap via Geofabrik, share-alike for derivative databases.** Display “© OpenStreetMap contributors”
  and identify the data as [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Keep the notices and
  licence text or URI with the database. If publicly using a derivative database, offer it under ODbL with
  machine-readable access to the database or all changes needed to recreate it. The licence §§4.2–4.6,
  [OSM copyright page](https://www.openstreetmap.org/copyright) and [attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)
  were **opened**. Keep independent registers separate and record the origin of each layer. Review any combined
  database before release. The US list in `packaging/build_packs.py` cannot credit these inputs on its own.
- **Copernicus WorldDEM-30, no share-alike.** The [mission annex](https://s3.waw3-1.cloudferro.com/swift/v1/portal_uploads_prod/CSCDA_ESA_Mission-specific_Annex_31_Oct_22_latest.pdf)
  (opened, 15 February 2024, pp. 21–23) requires the credit for modified data already recorded in
  [REGIONS.md](REGIONS.md), “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For an unchanged copy start at “© DLR”. In either case also pass on
  “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  Pass these duties downstream and imply no endorsement.
- **Natural Earth**, [public domain](https://www.naturalearthdata.com/about/terms-of-use/) (opened). No share-alike
  or required credit. “Made with Natural Earth.” is optional. Used for the extent check only.
- **Poczta Polska's [Oficjalny Spis Pocztowych Numerów Adresowych](https://www.poczta-polska.pl/wp-content/uploads/2024/05/spispna.pdf)**,
  opened, October 2026 copy. **Not usable as found.** The first page requires written permission for reproduction,
  processing or storage in a database. Use the postcode field already in the PRG delivery. No open licence for the
  directory was verified.

## Suggested first pilot build

Start with **Opolskie (`PL-16`) places and help points**. It has the smallest regional PBF and lets us test
which side of the Czech border a place belongs to. A first builder PR could wrap [`tools/build_places_region.py`](../tools/build_places_region.py)
and test boundary handling with local inputs. Keep network access on the build machine.

1. Pin [`opolskie-261227.osm.pbf`](https://download.geofabrik.de/europe/poland/opolskie/opolskie-261227.osm.pbf)
   (55,748,396 bytes, SHA-256 `a19398aa…e6545677`, publisher MD5 matched) and the 16-feature PRG response above.
   Keep the retrieved bytes, timestamps and full hashes from the JSON. A moving `latest` URL cannot reproduce
   the run. [Geofabrik's cutline](https://download.geofabrik.de/europe/poland/opolskie/opolskie.geojson)
   (opened) extends beyond PRG in some places and misses small areas inside it. Check edge cases against a
   wider extract before claiming complete coverage.
2. Run the existing tool with `--region PL-16` on the entire PBF in an empty regional directory. The measured
   baseline below uses no box or polygon filter. Both SQLite files passed `PRAGMA integrity_check` and the
   place index returned Opole. The last column is a separate point-in-polygon test on the stored coordinates.

   | File and table | Bytes before clipping | Rows | Inside PRG |
   |---|---:|---:|---:|
   | `places.sqlite`, `place` | 487,424 | 2,618 | 2,457 |
   | `national.sqlite`, `poi` | 364,544 | 3,182 | 3,073 |

3. Budget **about 0.8 MiB** for those two outputs (851,968 bytes together before clipping). Verify the filtered
   counts, rerun without duplicates, check a place on each side of the border and carry both source notices.
   The unclipped help points include 38 hospitals, 335 pharmacies, 457 fire stations, 53 police stations and
   7 ambulance stations. A row need not have a visible layer in the current app.

The pilot would produce only these two tables and their supporting indexes and metadata. Leave roads, terrain,
water, dams, crops, buildings, PRNG enrichment, Polish address search, new AED or flood-defence classes, Setup
and publication for later work. The existing country coverage checks require substantially more detail. This
trial cannot justify enabling `eu-pl`.
