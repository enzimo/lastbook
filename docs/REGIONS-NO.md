# Detailed maps for Norway

**Proposal for discussion, 28 December 2026.** The suggestion is to offer a map for each of Norway’s 15 mainland
counties (*fylker*), starting with a small address builder for Oslo. The choice is still open. This follows
[MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and the [Dutch](REGIONS-NL.md) and [UAE](REGIONS-AE.md) proposals.
No code reads [regions-no-proposed.json](regions-no-proposed.json). Nothing here ships or changes the app or builds.

## How things were checked

An AI assistant read the publishers’ records and licences and made anonymous HTTP requests on 28 December 2026.
The JSON gives the source URLs, sample requests and file digests. Counts below come from the specified responses.
No complete map was built.

- **opened** means the named page, record, file or indicated portion of a response was fetched and read. HTTP 206
  means only a byte range was read. A working header says nothing about feature coverage.
- **search only** means a listing was seen in search results but its page could not be read. No recommendation
  below depends on a snippet alone.
- **not checked** marks a specific missing check, including a failed request or a JavaScript shell without the data.

Four findings shape the proposal.

- **The county register has changed.** The ISO list available for comparison still groups seven current counties
  into three. Use Norway’s county numbers and keep the status of each ISO match explicit.
- **Boxes make poor address filters.** Oslo’s padded box contains all 106,399 Oslo addresses and 173,336 more from
  Akershus alone. One of those has Oslo as its urban area and Lillestrøm as its postal town.
- **The national files can be used offline.** The county address and place-name archives downloaded without a key.
  The latter link Norwegian, Sámi and Kven spellings to the same place.
- **A product name is too little to identify the licence.** Even historical 10 m terrain grids from the same
  publisher carry different terms by projection. Pin the catalogue record with the file.

## What a region is

[Kartverket’s list](https://kartverket.no/til-lands/fakta-om-norge/norske-fylke-og-kommunar) gives 15 counties and 357 municipalities (*kommuner*) from 1 January 2024.
Its [live county API](https://api.kartverket.no/kommuneinfo/v1/fylker) returned those 15 names and numbers. The
[Norwegian report to the UN Group of Experts on Geographical Names](https://unstats.un.org/unsd/ungegn/sessions/4th_session_2025/documents/GEGN.2_2025_12_item7d_e.pdf) confirms the splits
(all **opened**).

**Offer counties individually.** The padded mainland rectangle spans 27.99° by 13.94°. Oslo’s spans just
0.78° by 0.64°, and even Finnmark’s spans 11.60° by 3.14°. An Oslo address builder needs only the 5.75 MB county
ZIP plus the boundary file. Oslo is also one municipality, `0301`.
Geofabrik’s national PBF alone is 1.38 GB and includes the Arctic. Its Østlandet extract covers Oslo at
458 MB. Those are source sizes. The installed size of a national map is **not checked**.

One national map would avoid repeated border detail for people installing every county. To keep that option,
build each address once by municipality, preserve source IDs and use the margin for streets and other map context.
The 15 raw rectangles intersect in 31 of 105 pairs, rising to 40 when both rectangles are padded (positive area).
Akershus’s raw box contains Oslo’s entire raw box. Even Innlandet’s padded box contains all of Oslo’s raw box.

### Codes

Use `NO-` plus the two-digit `fylkesnummer`, preserving the zero in `NO-03`. The
[secondary ISO 3166-2:NO table](https://en.wikipedia.org/wiki/ISO_3166-2:NO) (**opened**) agrees for `NO-03`, `NO-11`, `NO-15`,
`NO-18`, `NO-34`, `NO-42`, `NO-46` and `NO-50`. The [ISO register](https://www.iso.org/obp/ui/#iso:code:3166:NO) itself was **not checked**
successfully (403 directly, JavaScript shell through the web reader). The seven IDs in the second column are
**proposed Lastbook IDs**. The JSON leaves their `iso_3166_2` fields null pending direct confirmation.

| Former grouping in the ISO copy | Counties since 1 January 2024 |
|---|---|
| `NO-30` Viken | `NO-31` Østfold, `NO-32` Akershus, `NO-33` Buskerud |
| `NO-38` Vestfold og Telemark | `NO-39` Vestfold, `NO-40` Telemark |
| `NO-54` Troms og Finnmark | `NO-55` Troms, `NO-56` Finnmark |

- **Collisions.** Compared `STATE_CODES` in [address_search.py](../engine/address_search.py) and the keys of
  `NAMES` in [state_maps.py](../packaging/state_maps.py) at `a6f85ba`. Both have the same 52 codes. Neither
  contains `NO`, `SJ`, a full county ID or a numeric suffix.
- **Setup.** [manifest.py](../engine/setup/manifest.py) accepts `NO-03` as a map ID. Address-index IDs must still
  match `[A-Z]{2}`. [install.py](../engine/setup/install.py) carries over only matching `.sqlite` and `.json`
  files. Keep the pilot in a separate folder. Country publication is opt-in and its list is empty at this revision.
- **Arctic coverage.** The ISO copy lists Svalbard (`NO-21`) and Jan Mayen (`NO-22`) separately under the joint
  country code `SJ`. Neither is a mainland county. Keep separate extents if they are mapped later.
  The existing `eu-no` in [europe-countries.json](../packaging/europe-countries.json) follows the
  [Geofabrik clip](https://download.geofabrik.de/europe/norway/norway.geojson) (**opened**), reaching 11.37° W and 81.05° N. It stays unchanged.
  The `NO` row below is for comparison only.

### Boxes

The source is Kartverket’s [Administrative enheter fylker](https://kartkatalog.geonorge.no/no/metadata/6093c8a8-fa80-11e6-bc64-92361f002671) ([metadata](https://kartkatalog.geonorge.no/api/getdata/6093c8a8-fa80-11e6-bc64-92361f002671),
[Atom](https://nedlasting.geonorge.no/geonorge/ATOM-feeds/AdministrativeEnheterFylker_AtomFeedGEOJSON.xml), [national GeoJSON ZIP](https://nedlasting.geonorge.no/geonorge/Basisdata/Fylker/GeoJSON/Basisdata_0000_Norge_4258_Fylker_GeoJSON.zip), all **opened**). The 1,670,834-byte
ZIP has SHA-256 `88f3e496…f35e6c57`. Its sole GeoJSON member has SHA-256 `3d0c2890…010d9664`. Both are in full
in the JSON. The feed dates this file 17 December 2026.

**The catalogue already gives 1 January 2027 as its reference date.** Only Nordland and Trøndelag have
`gyldigFra = 20270101`, covering the Valen/Bogen adjustment between Bindal and Nærøysund. The table describes
the delivered geometry. For a legal boundary on 28 December use a dated release in force that day. The
[historical series](https://kartkatalog.geonorge.no/no/metadata/9bc064e3-6c34-4c3a-8421-00290052e9c0) was **opened**, but the 2026 archive file was **not checked** because the
download lookup failed. The live area API for [Nordland](https://api.kartverket.no/kommuneinfo/v1/fylker/18/omrade), [Trøndelag](https://api.kartverket.no/kommuneinfo/v1/fylker/50/omrade) and
[Oslo](https://api.kartverket.no/kommuneinfo/v1/fylker/03/omrade) (**opened**) gives the same extents to six decimals.

Read all vertices of the 15 `Fylke` polygons in EPSG:4258 (ETRS89, file order longitude then latitude).
Skip the 4,722 `Grense` lines. Keep the original precision without a datum transformation. Apply the
`map_sets.state` margin from [pack-spec.json](../derived/packs/pack-spec.json) to each unrounded edge.
Subtract 0.15° and round down to hundredths for west and south. Add 0.15° and round up for east and north.
The outward rounding follows the other proposals. [build_packs.py](../packaging/build_packs.py) itself
applies just the margin.

| ID | Names in the file | Municipalities | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---:|---:|---|---|
| `NO-03` | Oslo | 1 | 1 | 10.489165, 59.809311, 10.951389, 60.135106 | 10.33, 59.65, 11.11, 60.29 |
| `NO-11` | Rogaland | 23 | 1 | 4.454272, 58.027855, 7.214667, 59.844574 | 4.30, 57.87, 7.37, 60.00 |
| `NO-15` | Møre og Romsdal | 27 | 1 | 4.816611, 61.923344, 9.364831, 63.768162 | 4.66, 61.77, 9.52, 63.92 |
| `NO-18` | Nordland / Nordlánnda / Nordlánda / Nordlaante | 41 | 1 | 10.578061, 64.939497, 18.151355, 69.596703 | 10.42, 64.78, 18.31, 69.75 |
| `NO-31` | Østfold | 12 | 1 | 10.536679, 58.760960, 11.829796, 59.770266 | 10.38, 58.61, 11.98, 59.93 |
| `NO-32` | Akershus | 21 | 1 | 10.194273, 59.457327, 11.946004, 60.605148 | 10.04, 59.30, 12.10, 60.76 |
| `NO-33` | Buskerud | 18 | 1 | 7.438842, 59.407871, 10.601538, 61.091720 | 7.28, 59.25, 10.76, 61.25 |
| `NO-34` | Innlandet / Sisdajve | 46 | 1 | 7.342530, 59.840785, 12.870849, 62.696928 | 7.19, 59.69, 13.03, 62.85 |
| `NO-39` | Vestfold | 6 | 1 | 9.755336, 58.720455, 10.675020, 59.674011 | 9.60, 58.57, 10.83, 59.83 |
| `NO-40` | Telemark | 17 | 1 | 7.096287, 58.603304, 9.969765, 60.188272 | 6.94, 58.45, 10.12, 60.34 |
| `NO-42` | Agder | 25 | 1 | 6.149708, 57.759005, 9.668878, 59.672687 | 5.99, 57.60, 9.82, 59.83 |
| `NO-46` | Vestland | 43 | 1 | 4.087524, 59.475421, 8.322053, 62.382396 | 3.93, 59.32, 8.48, 62.54 |
| `NO-50` | Trøndelag / Trööndelage | 38 | 1 | 7.648111, 62.255727, 14.325986, 65.470175 | 7.49, 62.10, 14.48, 65.63 |
| `NO-55` | Troms / Romsa / Tromssa | 21 | 1 | 15.592542, 68.356014, 22.894466, 70.703616 | 15.44, 68.20, 23.05, 70.86 |
| `NO-56` | Finnmark / Finnmárku / Finmarkku | 18 | 1 | 20.479733, 68.554592, 31.761593, 71.384879 | 20.32, 68.40, 31.92, 71.54 |
| `NO` | Mainland total | 357 | 15 | 4.087524, 57.759005, 31.761593, 71.384879 | 3.93, 57.60, 31.92, 71.54 |

- [Grensedata](https://www.kartverket.no/api-og-data/grensedata) (**opened**) explains the maritime limits. Each county has one polygon with no
  holes in this file. Coastal islands and intervening waters can share a polygon. These counts do not measure
  dry land or rule out municipal exclaves. A rectangular cut can also bring in Sweden, Finland or Russia.
- **Same-publisher check.** Grouping the [357 municipality features](https://nedlasting.geonorge.no/geonorge/Basisdata/Kommuner/GeoJSON/Basisdata_0000_Norge_4258_Kommuner_GeoJSON.zip) by the first
  two digits of `kommunenummer` reproduced all 15 raw boxes exactly (350 polygons, seven multipolygons,
  [record](https://kartkatalog.geonorge.no/no/metadata/041f1e6e-bdbc-4091-b48f-8a5990f3cc5b) and file **opened**).
- **Independent check.** [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/)
  ([GeoJSON](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson), **opened**) gives `4.643809, 57.993150, 31.076996, 71.165269` for the
  96 Norway polygons wholly east of 0° and between 57° and 72° N. That filter removes Jan Mayen, Svalbard and
  Bouvetøya. The generalised land outline falls inside the administrative box on every side, as expected for
  boundaries extending to sea.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). All successful requests below worked without an account or API key.
The JSON pairs the exact catalogue titles with the tested downloads. These requests belong on a build machine.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | Kartverket [DTM 10 Terrengmodell (UTM33) - Historisk](https://kartkatalog.geonorge.no/no/metadata/dddbb667-1303-4ac5-8640-7ec04c0e3918) or [DTM 50 - Historisk](https://kartkatalog.geonorge.no/no/metadata/e25d0104-0858-4d06-bba8-d154514c11d2) | CC BY 4.0 | **opened** records, feeds and ZIP headers (206) |
| Water (`water.sqlite`) | USGS NHD | NVE [ELVIS elvenett](https://kartkatalog.geonorge.no/api/getdata/3f95a194-0968-4457-a500-912958de3d39) for river lines and Kartverket [N50 Kartdata](https://kartkatalog.geonorge.no/no/metadata/ea192681-d039-42ec-b1bc-f3ce04c189ac) for lake outlines | NLOD 1.0 and CC BY 4.0 | **opened** one GeoJSON line and full Oslo GML ZIP (200) |
| Dams and flood defences (`water.sqlite`) | USACE NID | NVE [Vannkraft, Utbygd og ikke utbygd](https://kartkatalog.geonorge.no/api/getdata/f587a15a-c72a-4b21-aae9-4132df1bdd27) and [Sikringstiltak](https://kartkatalog.geonorge.no/api/getdata/26e3a047-d2d3-4a6f-a24e-67c8e97e4c29) | NLOD 1.0 | **opened** dam and defence lines, reservoir polygon and power station point (200) |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | NIBIO [Arealressurskart - AR50](https://kartkatalog.geonorge.no/no/metadata/4bc2d1e0-f693-4bf2-820d-c11830d849a3) for land cover | NLOD 1.0 | **opened** county feed and full Oslo ZIP (200) |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | OpenStreetMap contributors via Geofabrik, polygons and tagged heights. Compare with Kartverket N50 | ODbL 1.0 and CC BY 4.0 respectively | **opened** PBF header (206) and Oslo N50 (200). OSM completeness **not checked** |
| Places (`places.sqlite`) | GNIS, Census and OSM | Kartverket [Stedsnavn](https://kartkatalog.geonorge.no/no/metadata/30caed2f-454e-44be-b5cc-26bb5c0110ca) from SSR and county and municipality names | CC BY 4.0 | **opened** three GML archives (200) and [complete SSR](https://kartkatalog.geonorge.no/no/metadata/e1c50348-962d-4047-8325-bdc265c853ed) national ZIP header (206) |
| Roads and base map | OSM | OpenStreetMap contributors via [Geofabrik Norway](https://download.geofabrik.de/europe/norway.html) or [Østlandet](https://download.geofabrik.de/europe/norway/ostlandet/) | ODbL 1.0 | **opened** listings, clips, checksum files and dated PBF headers (206) |
| Addresses (`addresses/<code>.sqlite`) | Overture Maps | Kartverket [Matrikkelen - Adresse](https://kartkatalog.geonorge.no/no/metadata/f7df7a18-b30f-4745-bd64-d0863812350c) and optional [Leilighetsnivå](https://kartkatalog.geonorge.no/no/metadata/365b0591-b536-42a6-a20d-22e404fbfe55) | CC BY 4.0 | **opened** two county CSV ZIPs and Oslo’s unit edition (200) |
| Help points (`poi` in `national.sqlite`) | OSM | OpenStreetMap contributors via the same Geofabrik PBF | ODbL 1.0 | **opened** header (206). National tag counts **not checked** (429) |

### What the files actually hold

- **Terrain.** The historical UTM33 grid is from 2013 (10 m, NN54), the coarser one from 2007. Check height
  datum and tile coverage before resampling. The [current WCS](https://kartkatalog.geonorge.no/no/metadata/0f0a0f38-00c4-4213-a9e5-2d861dc4abb0) returned 100 × 100 and 20 × 20
  GeoTIFFs for one 1 km square (**opened**). Its record says “No conditions apply to access and use”.
  Redistribution terms for bulk exports were **not checked** successfully. Keep the two samples out of packs.
- **Rivers and structures.** The [NVE download page](https://nedlasting.nve.no/gis/) **opened** as a JavaScript shell.
  Its order flow was **not checked**. The ArcGIS REST count requests (**opened**) returned
  [1,954,539 ELVIS line records](https://kart.nve.no/enterprise/rest/services/Elvenett1/MapServer/2/query?where=1%3D1&returnCountOnly=true&f=json), including centre lines through lakes,
  [3,329 dam rows](https://kart.nve.no/enterprise/rest/services/Vannkraft1/MapServer/5/query?where=1%3D1&returnCountOnly=true&f=json) of which [3,264 have `status=D`](https://kart.nve.no/enterprise/rest/services/Vannkraft1/MapServer/5/query?where=status%3D%27D%27&returnCountOnly=true&f=json) (in service),
  [1,548 reservoir rows](https://kart.nve.no/enterprise/rest/services/Vannkraft1/MapServer/6/query?where=1%3D1&returnCountOnly=true&f=json) and [1,897 power station rows](https://kart.nve.no/enterprise/rest/services/Vannkraft1/MapServer/0/query?where=1%3D1&returnCountOnly=true&f=json).
  These are service rows. For a build, page the data, reconcile counts, group dam parts by `damnr` and preserve
  status. Keep planned works and duplicate scales out. [Flomsikring](https://kart.nve.no/enterprise/rest/services/Sikringstiltak3/MapServer/3/query?where=1%3D1&outFields=*&outSR=4326&resultRecordCount=1&f=geojson) includes NVE works
  at different stages. A [Flomsoner](https://kartkatalog.geonorge.no/api/getdata/e95008fc-0945-4d66-8bc9-e50ab3f50401) 200-year flood polygon describes a modelled scenario
  in a studied area. It gives no live warning or location of a physical barrier (both **opened**).
- **Land cover.** The [AR50 feed](https://kartkatalog.nibio.no/api/atom/4bc2d1e0-f693-4bf2-820d-c11830d849a3) offers files for all 15 counties. Oslo’s
  [3,686,554-byte GML ZIP](https://kart8.nibio.no/uttak_Download/ar50/03_4258_ar50_gml.zip) contains 3,141 `ArealressursFlate` features.
  [Jordbruksareal i AR50](https://www.nibio.no/tema/jord/arealressurser/ar50/jordbruksareal) distinguishes cultivated areas and pasture (all **opened**).
  Leave the US orchard, vineyard and berry kinds empty unless a source actually distinguishes them.
- **Buildings.** [Oslo N50](https://nedlasting.geonorge.no/geonorge/Basisdata/N50Kartdata/GML/Basisdata_0301_Oslo_25833_N50Kartdata_GML.zip) (**opened**) contains 7,897 `Bygning` features. Only 4,462 are
  surfaces. The other 3,435 are points. Keep those out of any footprint count. Leave heights unknown where
  the source has none.
- **Roads.** The [national PBF](https://download.geofabrik.de/europe/norway/norway-261227.osm.pbf) advertises 1,382,210,179 bytes and
  [Østlandet](https://download.geofabrik.de/europe/norway/ostlandet/ostlandet-261227.osm.pbf) 457,640,093, both through 27 December 2026 at 21:21:36 UTC.
  The latter’s [clipping polygon](https://download.geofabrik.de/europe/norway/ostlandet/ostlandet.geojson) covers Oslo’s padded box. Only bytes 0–2047 of each PBF
  were **opened**. Full PBF contents and digests were **not checked**. Norway-wide free Shapefile and
  GeoPackage archives were unavailable on the listing.

### Help points

Keep hospitals, clinics, pharmacies, police, fire stations, drinking water and fuel from OSM. Follow
[build_places_region.py](../tools/build_places_region.py) for shelters, including basic huts and weather
shelters while excluding bus shelters. It keeps ambulance stations distinct. It has no
`emergency=defibrillator` class. Preserve access and opening hours if AEDs are added. Never infer current
availability or an emergency department from a map pin.

[Hjertestarterregisteret](https://hjertestarterregister.113.no/ords/f?p=110:1) and [NAKOS registration terms](https://nakos.no/course/index.php?categoryid=527) were **opened**.
A [secondary description of API terms](https://wiki.openstreetmap.org/wiki/Import/Catalogue/AED_import_for_Norway) (**opened**) describes credentials, an agreement
and real-time display conditions. Permission for an OSM import does not establish a general right to copy the
feed offline. The API itself was **not checked**. [Nkom](https://nkom.no/telefoni-og-telefonnummer/nodnummer-nodanrop-og-lokalisering) (**opened**) lists **110** for fire,
**112** for police and **113** for medical emergencies across Norway.

## How addresses are written

[Posten’s examples](https://www.posten.no/sende/adressering) (**opened**) put the street before the house number and letter, then the
four-digit *postnummer* and *poststed* (postal town) on the last domestic line. Accept both `12 B` and `12B`.
A place can stand in for the street. A *Postboks* identifies a postal box and gives no house location.

- **Postcodes are strings.** Bring’s [1 October 2026 register](https://www.bring.no/tjenester/adressetjenester/postnummer) and
  [guide](https://www.bring.no/tjenester/adressetjenester/postnummer/postnummertabeller-veiledning) (**opened**) yielded 5,112 distinct codes in the downloaded table. The endpoints
  `0001 OSLO` and `9991 BÅTSFJORD` are both for boxes. There are 3,322 street or place codes, 1,726 box
  codes, 60 for both and four service codes. The range has gaps and includes Arctic addresses. A shared
  postcode can list just the primary municipality. Keep the postcode and postal town supplied by Kartverket.
- **Units are separate.** A [bruksenhetsnummer](https://www.kartverket.no/eiendom/mine-eiendommer/adresser/finn-bruksenhetsnummer-bolignummer) (**opened**) has a floor type
  (`H`, `L`, `U` or `K`), two floor digits and two unit digits. If used in a postal address, put a line such as
  `Bolignummer H0201` above the street. The Oslo unit edition has 380,001 rows. Its key is `adresseId` with
  nullable `bruksenhetId`. Adding these rows to the ordinary edition would repeat entrances.
- **Two address types.** Oslo’s ordinary file has 106,264 street addresses (*vegadresse*) and 135 cadastral
  ones (*matrikkeladresse*), including `96/100-1, 0978 OSLO`. Keep that identifier intact. The optional
  `bokstav` field has a value on 57,062 rows. Use the main `Øst` and `Nord` fields for longitude and latitude.
  The file also has separate access coordinates.
- **Repeated streets.** Akershus has both `Storgata 12B, 2050 JESSHEIM` and
  `Storgata 12B, 2000 LILLESTRØM`. The latter is inside Oslo’s padded box and has `tettstednavn = Oslo`.
  Its municipality is `3205`. Filter on `kommunenummer`, and keep `uuidAdresse` to identify a row across cuts.

These are inclusive comparisons of main coordinates in the two EPSG:4258 CSVs (**opened**). Each file has
one distinct address UUID per row. Other counties were **not checked** for this comparison.

| Source file | Rows | Inside raw Oslo box | Inside padded Oslo box |
|---|---:|---:|---:|
| [Oslo](https://nedlasting.geonorge.no/geonorge/Basisdata/MatrikkelenAdresse/CSV/Basisdata_03_Oslo_4258_MatrikkelenAdresse_CSV.zip) | 106,399 | 106,399 | 106,399 |
| [Akershus](https://nedlasting.geonorge.no/geonorge/Basisdata/MatrikkelenAdresse/CSV/Basisdata_32_Akershus_4258_MatrikkelenAdresse_CSV.zip) | 257,383 | 54,400 | 173,336 |

### Names and search

Preserve the written street and town in Bokmål or Nynorsk and the parallel Sámi and Kven names supplied by
Kartverket’s *Sentralt stadnamnregister* (SSR). For search, keep Unicode, normalise to NFC and case-fold.
Try exact spellings first. Add `æ/ae`, `ø/oe`, `å/aa` and weaker `a/o` variants as lower-ranked alternatives.
Keep *gate/gata* and *vei/veg* in the stored form. Only match translated names where the source links them.

In [Tromsø](https://nedlasting.geonorge.no/geonorge/Basisdata/Stedsnavn/GML/Basisdata_5501_Tromso_25833_Stedsnavn_GML.zip) the SSR city record `503295` links **Tromsø**, **Romsa** (Northern Sámi) and
**Tromssa** (Kven). In [Trondheim](https://nedlasting.geonorge.no/geonorge/Basisdata/Stedsnavn/GML/Basisdata_5001_Trondheim_25832_Stedsnavn_GML.zip) record `558690` links **Trondheim** and **Tråante**
(Southern Sámi). Both archives were **opened**. Keep `lokalId`, `språk`, `komplettskrivemåte`,
`skrivemåtestatus` and `offentligBruk` together. Filter by feature type before populating `places.sqlite`.
The [Oslo extract](https://nedlasting.geonorge.no/geonorge/Basisdata/Stedsnavn/GML/Basisdata_03_Oslo_25832_Stedsnavn_GML.zip) (**opened**) has 5,610 `Sted` features including roads. The regional
OSM place builder’s list of alternative name tags omits these local languages.

Calling [engine/address_search.py](../engine/address_search.py) at `a6f85ba` showed the following.

| Input | Current reading |
|---|---|
| `Storgata 12B` or `Storgata 12 B` | `is_address_query` is false. `_parts_de` gets `12B` but searches German indexes only. |
| `Gråkamveien 12B, 0779 Oslo` | `_parts_de` selects house `0779`, street `gr kamveien 12b`, no postcode. It recognises five-digit postcodes only. |
| `0779 Oslo` | The number-first US path interprets `0779` as a house number. |
| `Tromsø`, `Tråante`, `Lærdal`, `Ås` | Both normalisers produce `troms`, `tr ante`, `l rdal`, `s`. |
| `Storgata 12B H0201` | The German parser returns no parts. |

`find_addresses` recognises only `us` (also the default for missing metadata) and `de-1`.
[build_addresses.py](../tools/build_addresses.py) filters on `country = 'US'`, keeps two characters of the
region and up to five of the postcode. A Norwegian index needs its own declared rule and later a reader that
recognises the postcode before picking the house number.

## Licences and attribution

- **Kartverket, CC BY 4.0, no share-alike.** [Vilkår for bruk](https://www.kartverket.no/api-og-data/vilkar-for-bruk) gives **© Kartverket** and
  asks for a link where possible. Its example for systematic name extracts is “Alle stadnamn er henta frå SSR
  ©Kartverket”. Scope that sentence to SSR names. Link the dataset and [licence](https://creativecommons.org/licenses/by/4.0/), retain supplied
  notices, disclaimers and earlier changes, and describe Lastbook’s changes, for example “County extents
  calculated and padded by Lastbook.” The [legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en) and records were **opened**. An
  [older product sheet](https://register.geonorge.no/data/documents/Administrative%20enheter%20Norge%202_Administrative_enheter_Norge-1.pdf) (**opened**, dated 2014) mentions CC BY 3.0. The current
  [county record](https://kartkatalog.geonorge.no/api/getdata/6093c8a8-fa80-11e6-bc64-92361f002671) explicitly links 4.0. Do not copy restricted Geovekst tiles.
- **NVE and NIBIO, [NLOD 1.0](https://data.norge.no/nlod/no/1.0), no share-alike.** The [ELVIS sheet](https://gis3.nve.no/metadata/produktark/produktark_elvis_elvenett.pdf) requires
  **Kilde: NVE.** and [NIBIO’s download terms](https://nibio.no/tjenester/nedlasting-av-kartdata) require **Kilde: NIBIO.** For NVE records without
  prescribed wording use the §5 default with the publisher filled in, “Inneholder data under Norsk lisens for
  offentlige data (NLOD) tilgjengeliggjort av Norges vassdrags- og energidirektorat.” Name the version, link
  source and licence where feasible, and clearly state what Lastbook changed. Avoid implying endorsement or
  misleading readers. All three pages were **opened**.
- **OpenStreetMap, [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), database share-alike.** Show
  [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) visibly, identify the licence and retain notices.
  Make a publicly used derivative database available under ODbL and offer the database or the required
  machine-readable alterations under §4.6. Keep other independently built datasets separate.
  [Attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines), copyright page and licence **opened**.
- **Natural Earth, public domain.** [Terms of Use](https://www.naturalearthdata.com/about/terms-of-use/) (**opened**) make “Made with Natural Earth.”
  optional. No share-alike. Used only for the extent check.

**Not usable as found** for unrestricted offline packs (records **opened**).

- [FKB-AR5](https://kartkatalog.geonorge.no/no/metadata/166382b4-82d6-4ea9-a68e-6fd0c87bf788?search=AR5) requires [participation rights](https://www.kartverket.no/geodataarbeid/norge-digitalt/partsinformasjon/avtaler-og-vilkar/norge-digitalt-lisens). The [UTM32](https://kartkatalog.geonorge.no/no/metadata/fd851873-f363-46f9-9fc6-bb1b403575df) and
  [UTM35](https://kartkatalog.geonorge.no/no/metadata/294c21ca-eb83-49b9-8861-bb1595ce8768) historical DTM 10 records say [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (non-commercial, no
  share-alike). Do not carry UTM33’s terms over to them.
- No open offline distribution grant was verified for Bring’s table, a direct AED feed, bulk exports of the
  current terrain service or the standalone [NVE lake vector service](https://kart.nve.no/enterprise/rest/services/Innsjodatabase2/MapServer). The latter returned a
  polygon, but separate WMS terms do not establish the vector licence. Use N50 for lake areas.

## Suggested first pilot build

**Start with Oslo (`NO-03`) and a standalone street-address index.** One municipality tests county selection,
leading zeroes, house letters, non-ASCII names and leakage across the border without bringing in a second licence.

1. Pin the [county ZIP](https://nedlasting.geonorge.no/geonorge/Basisdata/Fylker/GeoJSON/Basisdata_0000_Norge_4258_Fylker_GeoJSON.zip) and [Oslo ordinary address ZIP](https://nedlasting.geonorge.no/geonorge/Basisdata/MatrikkelenAdresse/CSV/Basisdata_03_Oslo_4258_MatrikkelenAdresse_CSV.zip) by the
   SHA-256 values under `pilot.pins` in the JSON. The latter is 5,747,625 bytes, dated 25 December in the feed.
   Both URLs roll forward. Reuse matching copies or record and recheck a new snapshot.
2. In an isolated output directory write `derived/geo/addresses/NO-03.sqlite` with `meta.norm = no-1`,
   source, date and credits. Select `0301` before spatial checks. Expect 106,264 street addresses with distinct
   `uuidAdresse` values. Report the 135 cadastral rows separately. Check `Gråkamveien 12B, 0779 Oslo`, reject a
   neighbouring `3205` fixture inside the margin, and verify identical counts and ordered rows on a second run.
3. **Budget about 16–20 MiB uncompressed.** In-memory SQLite probes over the street rows in CSV order used
   10,547,200 bytes with the US builder’s eight columns, case-folded street, empty metadata and `(norm,num)`
   index, and 16,490,496 bytes with municipality, UUID, NFC case-folding and a postcode index. The budget
   allows for metadata. No alias table, complete map or packaged download was measured.

Keep app search, Setup, public distribution, apartments, cadastral search and all other layers out of the
first builder PR. For a later map trial, the dated Østlandet PBF is a smaller starting point than the national
file. Hash the entire download before using it.
