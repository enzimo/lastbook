# Detailed maps for Serbia: a proposal

This proposal is for discussion. It makes no decision about coverage or borders. It follows [MAPS.md](MAPS.md)
and [REGIONS.md](REGIONS.md). No code reads [regions-rs-proposed.json](regions-rs-proposed.json). Nothing here
ships or changes the app, the engine or a build.

## How things were checked

On **29 December 2026 UTC**, AI assistants read the publishers’ pages, licences and anonymous responses and
tested the repository at `2ec41fb`. **Opened** means the named material was retrieved and read, including via a
web reader where stated. **Search only** means a result was visible but the page could not be read.
**Not checked** marks missing evidence. **Measured** identifies local calculations, parser calls or queries on
scratch builds. Reading a catalogue or a file header verifies only that part.

- **One place index is small.** The whole Geofabrik Serbia extract produced 9,371 places and 13,410 stored help
  points in 3,276,800 bytes. More than four fifths of the places fall in multiple padded district boxes.
- **The inputs cover different areas.** A map hosted by Serbia’s Republic Geodetic Authority (RGZ) shows
  29 districts and Belgrade. The boundary file has 24 districts and Belgrade. Geofabrik supplies two
  overlapping cuts called `serbia` and `kosovo`.
- **The address register has a reuse licence.** Its four public export links timed out before returning data.
- **A name can be in the PBF and absent from the index.** `Нови Сад` retrieved the city. Neither `Novi Sad`
  nor `Újvidék` did in the full-token test, despite both labels being on the same node.

## What a region is

Propose **one Serbia map** for the footprint the maintainers approve. Keep the existing `eu-rs` packaging key.
Start locally with the much smaller **Podunavlje** box. The district boxes below show what a split would cost in repeated rows.

For each stored row of the whole-extract build, count each padded rectangle containing its point, edges included.
This simulates 25 independent box selections over the same source, without assigning anyone a district.

| SQLite rows | In the extract build | In two or more boxes | In no box | Sum across the 25 boxes |
|---|---:|---:|---:|---:|
| Places | 9,371 | 8,044 | 8 | 26,906 |
| Help points | 13,410 | 12,659 | 0 | 39,442 |

Of the 300 pairs of padded boxes, 98 overlap in area. The boxes hold roughly three copies per row on average
and still miss eight places. A single padded ADM1 envelope covers all the rows in this trial. If the remaining
layers justify splitting, district packs could filter rows by membership after a review of the polygon gaps.
The two small databases tell us little about the size of those layers.

### Codes

The [Ministry’s register](https://mduls.gov.rs/en/registers-and-databases/register-of-administrative-districts/), [Statistical Office table](https://www.stat.gov.rs/en-US/oblasti/registar-prostornih-jedinica-i-gis/administrativno-teritorijalna-podela-i-nstj-nivoi-1-2-3) and
[RGZ-hosted toponymic guide, fig. 5](https://www.rgz.gov.rs/content/images/stranice/dokumenta/2025/Standardizacija%20GI/Топонимијске%20смернице%20Републике%20Србије.pdf#page=33) were **opened**. These sources distinguish 29 administrative
districts (*upravni okruzi*) from the City of Belgrade (*Grad Beograd*). Districts group municipalities and cities
for state administration. The 30 statistical areas are a separate classification.

- [ISO 3166-2 Newsletter II-1, corrected 19 February 2010, p. 31](https://www.iso.org/files/live/sites/isoorg/files/archive/pdf/en/iso_3166-2_newsletter_ii-1_corrected_2010-02-19.pdf#page=31) was **opened** through a web reader.
  It lists `RS-00` Beograd, `RS-01`–`RS-29` districts and `RS-VO` and `RS-KM` autonomous provinces. Keep the tiers
  separate and retain leading zeros. [Current ISO record](https://www.iso.org/obp/ui/#iso:code:3166:RS) **not checked** (403).
- At `2ec41fb` the 52 codes in [STATE_CODES](../engine/address_search.py) and the 52 keys of
  [NAMES](../packaging/state_maps.py) were identical. Neither contains `RS`, `XK`, `eu-rs`, `eu-xk`, any of the
  full subdivision codes, or their suffixes `00`–`29`, `VO` or `KM`.
- [europe-countries.json](../packaging/europe-countries.json) already maps `eu-rs` to `RS` and `serbia`, and
  `eu-xk` to the user-assigned `XK` and `kosovo`. Neither key appears in
  [country-publication.json](../packaging/country-publication.json). Retain `eu-rs` for packaging.
  Map IDs allow hyphens. The address-index rule in [manifest.py](../engine/setup/manifest.py) and the
  carry-over rule in [install.py](../engine/setup/install.py) require two uppercase letters. `RS` fits,
  `RS-10` and `eu-rs` do not. That says nothing about search support.

### Boxes

The [geoBoundaries gbOpen SRB ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/SRB/ADM1/) and [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/SRB/ADM1/geoBoundaries-SRB-ADM1.geojson)
were **opened**. File `SRB-ADM1-41074048` is 1,070,901 bytes, SHA-256 `fbe67355…f6937626`.
The metadata names OpenStreetMap via Wambacher, reference year 2017, source update 19 January 2023, build
2 November 2026 and ODbL 1.0. All 25 features are Polygons. The `RS` row counts them before any dissolve.

Use every vertex of every ring, longitude first. The raw columns below show five decimals for readability.
The JSON keeps the source extrema. Subtract 0.15° from west and south, add 0.15° to east and north, then round
minima down and maxima up to 0.01°. [build_packs.py](../packaging/build_packs.py) adds the same `map_sets.state`
margin without that last rounding step. District labels follow the guide and omit *upravni okrug*.
It spells RS-02 Средњобанатски (Srednjobanatski). The local pycountry 26.2.16 list has Srednjebanatski.

| Code | Serbian Latin | Serbian Cyrillic | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---|---:|---|---|
| `RS` | Srbija | Србија | 25 | 18.81429, 42.23224, 23.00631, 46.19005 | 18.66, 42.08, 23.16, 46.35 |
| `RS-00` | Grad Beograd | Град Београд | 1 | 19.96975, 44.26317, 20.85578, 45.09568 | 19.81, 44.11, 21.01, 45.25 |
| `RS-01` | Severnobački | Севернобачки | 1 | 19.28160, 45.61107, 19.89873, 46.19005 | 19.13, 45.46, 20.05, 46.35 |
| `RS-02` | Srednjobanatski | Средњобанатски | 1 | 20.03015, 45.07429, 21.01712, 45.79745 | 19.88, 44.92, 21.17, 45.95 |
| `RS-03` | Severnobanatski | Севернобанатски | 1 | 19.78857, 45.60203, 20.66236, 46.17724 | 19.63, 45.45, 20.82, 46.33 |
| `RS-04` | Južnobanatski | Јужнобанатски | 1 | 20.41166, 44.65839, 21.56000, 45.33192 | 20.26, 44.50, 21.71, 45.49 |
| `RS-05` | Zapadnobački | Западнобачки | 1 | 18.81429, 45.41926, 19.62614, 46.03999 | 18.66, 45.26, 19.78, 46.19 |
| `RS-06` | Južnobački | Јужнобачки | 1 | 18.96947, 45.13450, 20.31236, 45.76377 | 18.81, 44.98, 20.47, 45.92 |
| `RS-07` | Sremski | Сремски | 1 | 18.98924, 44.62960, 20.36260, 45.20914 | 18.83, 44.47, 20.52, 45.36 |
| `RS-08` | Mačvanski | Мачвански | 1 | 19.10263, 44.09698, 19.99881, 44.94015 | 18.95, 43.94, 20.15, 45.10 |
| `RS-09` | Kolubarski | Колубарски | 1 | 19.43619, 44.06960, 20.43731, 44.58886 | 19.28, 43.91, 20.59, 44.74 |
| `RS-10` | Podunavski | Подунавски | 1 | 20.74551, 44.22252, 21.17740, 44.72153 | 20.59, 44.07, 21.33, 44.88 |
| `RS-11` | Braničevski | Браничевски | 1 | 21.02170, 44.08183, 22.00942, 44.82323 | 20.87, 43.93, 22.16, 44.98 |
| `RS-12` | Šumadijski | Шумадијски | 1 | 20.39930, 43.79550, 21.18320, 44.44198 | 20.24, 43.64, 21.34, 44.60 |
| `RS-13` | Pomoravski | Поморавски | 1 | 20.92776, 43.72422, 21.82306, 44.31773 | 20.77, 43.57, 21.98, 44.47 |
| `RS-14` | Borski | Борски | 1 | 21.78052, 43.89636, 22.76505, 44.71552 | 21.63, 43.74, 22.92, 44.87 |
| `RS-15` | Zaječarski | Зајечарски | 1 | 21.65509, 43.32311, 22.66775, 44.18812 | 21.50, 43.17, 22.82, 44.34 |
| `RS-16` | Zlatiborski | Златиборски | 1 | 19.22310, 43.00706, 20.30263, 44.16528 | 19.07, 42.85, 20.46, 44.32 |
| `RS-17` | Moravički | Моравички | 1 | 19.91591, 43.27421, 20.65583, 44.26622 | 19.76, 43.12, 20.81, 44.42 |
| `RS-18` | Raški | Рашки | 1 | 20.05382, 42.83219, 20.97051, 43.88105 | 19.90, 42.68, 21.13, 44.04 |
| `RS-19` | Rasinski | Расински | 1 | 20.77821, 43.14752, 21.58310, 43.85461 | 20.62, 42.99, 21.74, 44.01 |
| `RS-20` | Nišavski | Нишавски | 1 | 21.46431, 43.06057, 22.34612, 43.81873 | 21.31, 42.91, 22.50, 43.97 |
| `RS-21` | Toplički | Топлички | 1 | 20.92644, 42.86654, 21.82098, 43.40149 | 20.77, 42.71, 21.98, 43.56 |
| `RS-22` | Pirotski | Пиротски | 1 | 22.11309, 42.86282, 23.00631, 43.40266 | 21.96, 42.71, 23.16, 43.56 |
| `RS-23` | Jablanički | Јабланички | 1 | 21.39422, 42.66638, 22.51758, 43.17082 | 21.24, 42.51, 22.67, 43.33 |
| `RS-24` | Pčinjski | Пчињски | 1 | 21.52819, 42.23224, 22.55926, 42.83305 | 21.37, 42.08, 22.71, 42.99 |

**Cross-check.** [ADM0](https://www.geoboundaries.org/api/current/gbOpen/SRB/ADM0/) (opened, same source family) agrees to seven decimals.
[Natural Earth Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/) (opened, 1:10m v5.1.1) has separate SRB and KOS records.
The SRB shapefile record gives 18.84498, 42.23494, 22.98457, 46.17388. Its largest edge difference from the
ADM1 envelope is about 0.031° on the west. Agreement on extrema does not establish agreement along a boundary.

### Boundary review for RS and XK

Under [REGIONS.md, item 6](REGIONS.md#still-undecided) and #725, the following are observations about files.
They express no view on sovereignty. The maintainers decide any line, label, overlap treatment or combined
coverage. Do not infer a border from a packaging key or rectangle.

- **RGZ.** Figure 5 of the guide includes the five districts corresponding to `RS-25`–`RS-29` in the ISO list.
  Its printed numbers follow alphabetical order. The [Administrative Units Register](https://www.rgz.gov.rs/administrative-units-register) describes polygons.
  The [Boundary map](https://www.rgz.gov.rs/boundary-map) page refers to agreements and charges. Both were **opened**. No district bulk file
  was identified among the five RGZ portal records. The official digital geometry and its reuse rights remain
  **not checked**. Treat it as **not usable as found**. The printed map supports a comparison of labels only.
- **geoBoundaries.** The 25 `shapeISO` values run from `RS-00` through `RS-24`. There is no feature to
  measure for any of the other five districts. Do not invent boxes for them or substitute a province. The
  separate features have one interior ring in total, in Zlatibor. Dissolving them with Shapely 2.2.0 produces
  81 interior rings, versus two in ADM0. Gaps between source polygons need review before any precise clipping.
- **Geofabrik.** The [index](https://download.geofabrik.de/index-v1.json) and both [Serbia](https://download.geofabrik.de/europe/serbia/serbia.poly) and
  [Kosovo](https://download.geofabrik.de/europe/kosovo/kosovo.poly) cut files were **opened**. Each `.poly` matched its index geometry.
  The index uses `RS` for `serbia` and lists `RS-KM` on `kosovo`. Their envelopes are respectively
  `18.80894, 42.22979, 23.01035, 46.19207` and `20.01357, 41.85408, 21.79327, 43.27753`. Packaging stores
  older, less precise envelopes. Its `eu-rs` raw box is `18.8089, 42.2298, 23.0103, 46.1921`.
  Only the first 4,096 bytes of the [Kosovo extract](https://download.geofabrik.de/europe/kosovo/index.html) were fetched (HTTP 206).
- **Overlap.** At 21.16° E, 42.66° N only the `kosovo` cut covers the point among the two cuts and the
  ADM1 union. At 21.41053° E, 42.79352° N all three do. In the Serbia build, 33 places and nine help points
  fall inside both cut polygons. This is a geometric test. Actual duplicate rows across PBFs are **not checked**.
  Another 29 places and two help points from the Serbia PBF are outside its own cut polygon. Validate output
  points as well as input extents.
- **Other local differences.** At 19.416° E, 43.554° N the Zlatibor hole is consistent with the location of
  [Međurečje](https://ror.circle-u.eu/items/8c78c0ad-94af-4841-beb7-870409e50e72/full), a Bosnia and Herzegovina exclave near Priboj. The `serbia` cut contains that point.
  [Bickl’s Danube study](https://hrcak.srce.hr/file/408419#page=10) describes differences between cadastral lines and the navigation channel
  along the Croatia–Serbia reach (both references **opened**, the study via web reader). Neither a rectangle
  nor a silent correction resolves these differences. There are no detached overseas features in this ADM1 file.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). **Opened** here means anonymous access without an account or API key
to the part named. OSM means OpenStreetMap contributors via the [Geofabrik Serbia extract](https://download.geofabrik.de/europe/serbia/index.html).
Counts below come from that one PBF. A count of objects with a tag includes nodes, ways and relations, with no attempt
to merge segments, remove duplicates or establish whether a facility is operating.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | EU / ESA and Airbus, [Copernicus GLO-30 Public](https://registry.opendata.aws/copernicus-dem/) | WorldDEM-30 | opened, AWS tile list and N44 E020 TIFF header |
| Water (`water.sqlite`) | USGS NHD | OSM river lines and water areas | ODbL 1.0 | opened, 1,726 `waterway=river` and 5,480 `natural=water` |
| Dams and flood defences | USACE NID | OSM dams, reservoirs and dykes | ODbL 1.0 | opened, 242 `waterway=dam`, 324 `water=reservoir`, 196 `man_made=dyke` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | ESA WorldCover consortium, [2021 v200](https://esa-worldcover.org/en/data-access) for land cover. OSM for specific crops | CC BY 4.0 and separately ODbL 1.0 | opened, N42 E018 TIFF header, 14,965 OSM `landuse=orchard` and 1,542 `landuse=vineyard` |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM footprints, heights where present | ODbL 1.0 | opened, 2,169,839 objects with a `building` key. Valid outlines and heights not checked |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM named nodes and areas, with local names | ODbL 1.0 | opened, built and queried below |
| Roads (base map) | OSM | OSM roads and paths | ODbL 1.0 | opened, 714,874 objects with a `highway` key. Road lengths not checked |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps | RGZ [Адресни регистар (АР)](https://data.gov.rs/sr/datasets/adresni-registar/), OSM as a fallback to evaluate | Serbian Open Data Licence, separately ODbL 1.0 | opened, RGZ record only, files not checked after timeouts. OSM has 2,504,338 objects with `addr:housenumber` |
| Points of interest (`national.sqlite`, `poi`) | OSM | OSM amenities and emergency tags, city of Zrenjanin for comparison | ODbL 1.0, separately Serbian Open Data Licence | opened, PBF build and city GeoJSON |

**Raster checks.** GLO-30 records the surface including buildings and trees. The [AWS list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt)
has all 30 one-degree origins N42–N46 × E018–E023. For WorldCover the four 3° Map tiles starting at N42 or N45
and E018 or E021 total 329,310,523 bytes in the listings. Together they span 18–24° E, 42–48° N. Only the first
4,096 bytes of one tile per product were fetched (HTTP 206, both TIFFs). Other tile contents and pixel coverage
are **not checked**. The AWS route avoids the credentialed Copernicus Data Space bulk and Terrascope viewer routes.
The [WorldCover manual](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/docs/WorldCover_PUM_V2.0.pdf) (opened) puts annual crops in class 40. Woody perennial crops can appear
as trees or shrubs, so class 40 cannot reproduce Lastbook’s orchard, vineyard or berry categories.

### National sources to keep out of the build

These records were **opened**. No open redistribution grant for the following products was verified. They are
**not usable as found**.

- RGZ’s [Digital Terrain Model](https://www.rgz.gov.rs/digital-terrain-model) and [Basic Topographic Model](https://www.rgz.gov.rs/basic-topographic-model) refer to administrative
  fees for issuance. The latter describes about 17,000 km² of digitised data. Its [Hydrography](https://www.rgz.gov.rs/hydrography),
  [Constructions](https://www.rgz.gov.rs/constructions), [Land Cover](https://www.rgz.gov.rs/land-cover) and [Transportation Network](https://www.rgz.gov.rs/transportation-network) pages describe
  useful features including wells, roof outlines, dams, orchards and roads. No anonymous bulk file was established
  there. The [GeoSrbija overview](https://www.rgz.gov.rs/en-geo-srbija) and [RGZ service terms, §4](https://www.rgz.gov.rs/general-terms-and-conditions-for-use-of-the-electronic-services-of-the-republic-geodetic-authority) do not establish an open
  grant for the layers in the viewer. The viewer itself timed out. Check each portal dataset separately.
- [RHMZ’s water and ice report](https://www.hidmet.gov.rs/ciril/hidrologija/radio.php) gives station readings. [Srbijavode’s hazard and risk maps](https://www.srbijavode.rs/karte-ugrozenosti-i-karte-rizika-od-poplava.html)
  specify flood-risk planning use. Both Dunav 1 ZIPs answered HTTP 200 and their prefixes showed PDF members.
  The maps themselves are **not checked**. The public GIS returned a JavaScript shell. These checks did not
  produce a licensed inventory of dams or defences. A [Vode Vojvodine lead](https://www.vodevojvodine.com/o-nama/delatnosti/odbrana-od-poplava/) was **search only** (404).
  Keep dams, dykes and reservoirs distinct. A river line says nothing about potability.

### What the address portal actually served

[RGZ - Adresni registar](https://www.rgz.gov.rs/adresni-registar), the public dataset record and its [JSON API](https://data.gov.rs/api/1/datasets/adresni-registar/) were **opened**.
RGZ describes weekly updates. The resource metadata showed 22 October 2026. Neither tells us the date of the
rows behind an export. The catalogue advertises house-number geometry including x and y, streets with geometry,
street and address identifiers, settlements, municipalities and cadastral references. A number can refer to a
plot intended for construction. Keep the register’s unique identifier separate from the postal address code
(*Poštanski adresni kod*, PAK).

| Resource | CSV | GeoPackage |
|---|---|---|
| Кућни бројеви (house numbers) | [302](https://data.gov.rs/sr/datasets/r/a0243982-aed3-47fe-b5fb-ff106d982a60) → timeout | [302](https://data.gov.rs/sr/datasets/r/be7c80e3-206b-46af-b31d-4b9f6ae596f9) → timeout |
| Улице (streets) | [302](https://data.gov.rs/sr/datasets/r/7e7baa18-77b2-4c22-9c5a-5677b09e6e08) → timeout | [302](https://data.gov.rs/sr/datasets/r/35cfd3a9-7b7b-471b-b899-4db5337b98ff) → timeout |

All four redirects were **opened**. Separate anonymous GETs to the four GeoSrbija export URLs in the JSON timed
out while connecting, before any HTTP response. **Not checked** — payloads, login or key requirements, file sizes,
row counts, actual schema, CRS, postcode fields and territorial coverage. The metadata size of `1` is no basis
for sizing. Require a readable, dated archive, a digest and coordinate and field checks before building an index.
OSM house-number tags also need street linkage and deduplication before they could stand in for address points.

### Help points

The [Zrenjanin city record](https://data.gov.rs/sr/datasets/zdravstvene-ustanove-i-apoteke/) and anonymous [GeoJSON](https://data.gov.rs/s/resources/zdravstvene-ustanove-i-apoteke/20220211-174253/zrenjanin-zdravstveneustanove-tac.geojson) were **opened**. There are 67 distinct
CRS84 points, including 15 public and 14 private pharmacy rows, and no AED field. The [RFZO list](https://data.gov.rs/sr/datasets/spisak-privatnikh-apoteka-i-njikhovikh-ogranaka-sa-kojima-je-rfzo-sklopio-ugovore/)
covers contracted private pharmacies and branches. The record and API were **opened** under the same portal
licence. The XLSX connection reset twice. Coordinates, file contents and account requirements are **not checked**.

The national catalogue API returned zero datasets for each of `AED`, `defibrilator` and `дефибрилатор` (opened).
That search cannot rule out another register. The PBF has **14** `emergency=defibrillator` nodes. The current
builder has no AED class. Of 623 `amenity=shelter` objects, 120 carry `shelter_type=public_transport`.
The builder filters shelter types, also accepts certain huts, keeps ambulance stations separate and treats
`drinking_water=no` on a tap as a water point. Opening hours, public access, emergency department capability,
AED serviceability and emergency refuge status are **not checked**.

## How addresses are written

[Pošta Srbije’s instructions](https://posta.rs/eng/privreda/usluga.aspx?usluga=postal-services%2Fproper-addressing), its [PAK explanation](https://www.posta.rs/eng/privreda/usluga.aspx?usluga=postal-services%2Fpostal-address-code-pak) and the [UPU Serbia sheet, January 2025](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/srbEn.pdf)
were **opened**. For home delivery, write the recipient, then street and number with any suffix and sub-number or flat,
then the settlement, then the **five-digit delivery office number and office name**, then **PAK and six digits**.
Add the country for international mail. The office and settlement can differ. The UPU’s `Avalska 37/6` example
gives `RIBNICA`, `36103 KRALJEVO` and `PAK 563052` on separate lines. PAK identifies a street section.
P.O. boxes, poste restante and military mail have exceptions. Allow for an unnamed rural street.

Keep the house number as text. Compare `Kosmajska 2A`, `Ilije Guteše 6 stan 2` and Pošta’s [Cyrillic example](https://www.posta.rs/DocumentViewer.aspx?Dokument=uputstvo-za-pravilno-adresovanje-cir.pdf&IdDokument=1000944&Dokument=uputstvo-za-pravilno-adresovanje-cir.pdf)
`ДОСИТЕЈЕВА 2А` (opened). The Latin and Cyrillic suffixes look alike. A slash or `stan` needs separate parsing
before punctuation is stripped.

### Scripts and local names

[Article 10](https://www.srbija.gov.rs/tekst/56753/ustav-republike-srbije.php) and the RGZ-hosted guide (pp. 5–6, both **opened**) distinguish the national official use
of Serbian and Cyrillic from Latin usage and other uses provided for by law. Search needs both Serbian scripts.
The [provincial government](https://www.vojvodina.gov.rs/en/vlada) also lists Hungarian, Slovak, Croatian, Romanian and Ruthenian for Vojvodina.
The [2022 provincial gazette, p. 1095](https://www.puma.vojvodina.gov.rs/SL/2022/35/35_2022_hu.pdf) (opened via web reader) pairs `Újvidék` with `Nový Sad`.
The OSM node for Нови Сад carries both names. Вршац has Romanian `Vârșeț`.

Preserve the labelled original and index verified variants of streets and settlements. Keep `ч/č`, `ћ/ć`, `ђ/đ`,
`ш/š` and `ж/ž` distinct. Add lower-ranked ASCII aliases, including `dj` for `đ`. Treat `љ/lj`, `њ/nj` and
`џ/dž` carefully. Reverse conversion can be ambiguous, and transliteration cannot produce a Hungarian exonym.
Use municipality and settlement to disambiguate before returning an exact house.

### What the current address code does

Measured by calling [address_search.py](../engine/address_search.py) at `2ec41fb`. These are parser tests,
separate from the OSM place queries below.

| Input | Result |
|---|---|
| `Београд`, `Нови Сад`, `Ниш`, `Крагујевац` | Both `normalize` and `normalize_de` return empty strings for all four. |
| `Niš`, `Đorđa`, `Újvidék` | Both give `ni`, `or a`, `jvid k` respectively. |
| `Космајска 2А, 24341 Криваја` | Both leave `2 24341`. No German-order parse. |
| `Kosmajska 2A, 24341 Krivaja` | `_parts_de` reads house 2A and postcode 24341. Add the settlement and final `PAK 442440` as on the UPU sheet and it takes 442440 as the house. |
| `Avalska 37/6`, `Ilije Guteše 6 stan 2` | `_parts_de` takes 6 and 2 as the respective house numbers. |
| `21000 Novi Sad` | `is_address_query` takes the number-first path. `_parts` returns house 21000 and no ZIP. |

For a controlled lookup, three synthetic `RS.sqlite` indexes each held the same two rows, with street keys
`kosmajska` and `ilije gutese`. The `de-1` fixture found `Ilije Gutese 6` but missed `Ilije Guteše 6` and
`Илије Гутеше 6`. Both `us` and `de-1` found `2A Kosmajska`. The hypothetical `rs-1` index was ignored throughout.
`find_addresses` dispatches only to US and German rules. [build_addresses.py](../tools/build_addresses.py) still
requires `country = 'US'` even with a box, keeps two region characters and takes five postcode characters.
A Serbian index needs its own parser and distinct PAK field. No RGZ address lookup was measured.

## Licences and attribution

The following licence and attribution pages were **opened**. Keep the notices with the offline data.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derivative databases.** Use “© OpenStreetMap contributors. Data under the Open Database License (ODbL) 1.0.”
  with [OSM’s copyright page](https://www.openstreetmap.org/copyright/en) and the licence. Show legible map and search credits per the
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Keep notices and the licence text or URI with the database. For public use
  of a derivative database or works from it, offer the machine-readable derivative or all changes and the method,
  including additions, under ODbL. Keep separately licensed inputs independent. OSM’s Serbia credit for 2018
  does not establish terms for a fresh RGZ import.
- **[geoBoundaries](https://www.geoboundaries.org/#usage).** The SRB files name ODbL. Include geoBoundaries in credits or help
  with its full URL offline. Suggested credit “geoBoundaries (https://www.geoboundaries.org/), SRB ADM1 via Wambacher, © OpenStreetMap contributors, ODbL 1.0. Envelopes derived and padded.”
- **[Српска лиценца за отворене податке](https://data.gov.rs/sr/terms/), no share-alike.** The [licence list](https://data.gov.rs/api/1/datasets/licenses/) maps
  `sodl` to this name with a null URL. The portal terms permit commercial and non-commercial redistribution,
  adaptation and combination. Clause 6 requires the source including the public authority, actual download date,
  download address and a clear statement of all changes on every reuse. There is no prescribed sentence.
  A template for the register is “Републички геодетски завод — Адресни регистар (АР), https://data.gov.rs/sr/datasets/adresni-registar/ [resource URL], downloaded [actual date]. Changes [all edits, transformations and redesign].”
  For the municipal file substitute Град Зрењанин, its dataset and file URL, the actual date and edits.
- **[WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), no share-alike.** For modified tiles use
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”.
  For an unchanged copy use “© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.”
  In either case also carry “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30”.
  Pass these duties on and imply no endorsement.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), no share-alike.** For [WorldCover 2021](https://esa-worldcover.org/en/data-access) maps use
  “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
  Credit [Zanaga et al. (2022)](https://doi.org/10.5281/zenodo.7254221), link the licence, retain notices and identify edits such as clipping or
  reclassification.
- **[Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain.** Cross-check only. “Made with Natural Earth.” is optional.

## What the trial builds showed

The unchanged [place builder](../tools/build_places_region.py) ran on Windows with Python 3.13.13, osmium 4.4.0
and SQLite 3.50.4. Both runs used the same [dated PBF](https://download.geofabrik.de/europe/serbia/serbia-261228.osm.pbf) (opened, anonymous HTTP 200,
245,361,364 bytes, data through 28 December 2026 at 21:21:02 UTC, SHA-256 `552f56bc…56314126`). Geofabrik’s
published MD5 matched. Counts come from SQL after close, with `PRAGMA integrity_check` returning `ok` on all four files.

| Run | Places | `places.sqlite` bytes | POIs | `national.sqlite` bytes | Total bytes |
|---|---:|---:|---:|---:|---:|
| `--region Serbia`, no box | 9,371 | 1,867,776 | 13,410 | 1,409,024 | 3,276,800 |
| `--region Podunavlje`, padded RS-10 | 401 | 126,976 | 834 | 106,496 | 233,472 |

The full run printed **13,412** POIs before duplicate suppression. Its 13,410 stored rows include 236 hospitals,
550 clinics, 2,101 pharmacies, 146 fire stations, 276 police, 54 ambulance stations, 1,441 drinking-water points,
129 shelters and no AED class. Here `national.sqlite` contains POIs and builder metadata only. The sizes exclude
base-map features, address indexes, other layers and packaging.

### Lookup tests

Measured the first, all-words FTS5 query in [server.py](../server.py) against the whole-extract index.
Each word is a quoted prefix, joined by `AND`, ordered by place rank then BM25. A hit means the intended
place matched. Other rows can match a prefix. The server may relax a failed multiword query and rerank rows.
The installed app and its final ordering are **not checked**.

| Intended place and successful Cyrillic query | Latin and ASCII trials | Other aliases or matches |
|---|---|---|
| Београд | `Beograd` missed the city | Three matches, first Мали Београд. `Belgrade` also missed the city. |
| Нови Сад | `Novi Sad` returned zero | `Újvidék`, `Ujvidek` and `Nový Sad` returned zero. |
| Ниш | `Niš` and `Nis` missed the city | Three matches each, first Нишка Бања. |
| Крагујевац | `Kragujevac` hit | One matching row in each script. |
| Вршац | `Vršac` and `Vrsac` hit | `Vârșeț` returned zero. |
| Бачки Петровац | `Bački Petrovac` and `Backi Petrovac` hit | `Báčsky Petrovec` returned zero. |
| Чачак | `Čačak` and `Cacak` returned zero | Both labels need an indexed Latin spelling. |

The builder stores `name` and at most one alternate in `detail`. It tries Chinese variants first, then English,
Russian, Spanish, French and Arabic. For the first three cities the alternate was Chinese. For Крагујевац it was
`Kragujevac`. SQLite’s `unicode61` can match some accent variants of indexed Latin text. It cannot supply an
unindexed translation or transliteration.

To check how typical the examples were, match every named `place=city|town|village` node to its own stored row
by exact coordinates, kind and name. For each nonempty label, require that row to satisfy the same all-token prefix
expression, without a ranking cutoff. The ASCII test decomposed the Serbian Latin spelling, dropped combining marks,
used `Dj/dj` for `Đ/đ`, and kept only changed results that were ASCII.

| Query source | Tested nodes | Matched their own row |
|---|---:|---:|
| `name` | 4,354 | 4,354 |
| `name:sr` | 4,344 | 4,313 |
| `name:sr-Latn` | 4,337 | 3,129 |
| ASCII variant | 1,682 | 1,190 |
| `name:hu` | 443 | 43 |
| `name:sk` | 39 | 15 |
| `name:ro` | 95 | 13 |

These sets overlap. A match can come from the default label or another indexed word. The test measures
retrievability on this extract, without inferring which languages people use or whether a match ranks first.

## Suggested first pilot build

Start with **Podunavlje (`RS-10`)**, places and help points only, in a local directory. Its 0.74° × 0.81°
rectangle covers the fewest square degrees of the 25 padded boxes. It lies wholly inside the `serbia` cut
and ADM0, clear of the `kosovo` cut. It intersects seven ADM1 features including its own. Of 401 stored places only
79 are inside the Podunavlje polygon, and of 834 help points only 208. Pančevo is one example of a city brought
along. Call this a box around Podunavlje and avoid assigning all rows to the district.

Pin these inputs by content. The dated download may rotate out of the public directory.

| Input | SHA-256 |
|---|---|
| [serbia-261228.osm.pbf](https://download.geofabrik.de/europe/serbia/serbia-261228.osm.pbf) | `552f56bcd5bbbc9ff3ea517f43515c1ebdbcf024346cf564bdb0f67456314126` |
| [geoBoundaries-SRB-ADM1.geojson](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/SRB/ADM1/geoBoundaries-SRB-ADM1.geojson) | `fbe67355ac93514c587bcbe1f83284870350fc94c87f123dc0fdec1af6937626` |

Derive the box from `shapeISO=RS-10`. Save the pinned PBF as `serbia.osm.pbf` in the scratch directory.
Use Python with `osmium` 4.4.0. The trial kept its packages under the scratch directory. In a fresh PowerShell
session, run from the repository root with a new output directory.

```powershell
$work = 'D:\lastbook-builds\regions\rs'
$env:TEMP = $env:TMP = $env:TMPDIR = $work
$env:PYTHONPATH = "$work\packages"
python -B tools/build_places_region.py "$work\serbia.osm.pbf" --region Podunavlje `
    --bbox=20.59,44.07,21.33,44.88 --out "$work\pilot"
```

Expect **228 KiB** for the pair at this revision. Require all three pairs of queries to retrieve their
respective rows, as they did in the trial — `Смедерево` / `Smederevo`, `Смедеревска Паланка` / `Smederevska Palanka`
and `Велика Плана` / `Velika Plana`. Check database integrity and licence notices and record input hashes,
box, command, counts and bytes. Keep the whole-extract lookup failures as regression examples for later search work.

The first builder change should leave out border drawing, merging extracts, national address imports, new search
rules, AED classes, terrain, water, crops, buildings, road rendering, Setup and publication. A usable detailed map
and a distribution decision would require separate review.
