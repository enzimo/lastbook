# Detailed maps for Liechtenstein: a proposal

This proposal for discussion recommends **one map for Liechtenstein**. It follows [REGIONS.md](REGIONS.md)
and answers the questions in [MAPS.md](MAPS.md). The eleven municipal boxes remain available for comparison,
as the emirate boxes do in [REGIONS-AE.md](REGIONS-AE.md). No decision has been made. No code reads
[regions-li-proposed.json](regions-li-proposed.json). Nothing here changes the app or ships in a build.

## How things were checked

An AI assistant checked the sources on **29 December 2026 UTC** without an account or API key. The code
and packaging checks use `2ec41fb`. **Opened** means the page, licence, API response or file was fetched
and read, to the extent stated. **Search only** would mean only a search result was available. No
recommendation relies on a search result alone. **Not checked** identifies missing evidence, including
blocked pages. Counts and sizes marked **measured** come from the files or local trials. Exact links,
titles, archive members and full SHA-256 values are in the JSON.

- **Eleven maps would repeat almost everything.** Nine municipal boxes with the usual margin contain
  every address in the country. Keeping just the largest polygon per municipality would lose 307 addresses.
- **A national extract still crosses borders.** The trial included a hospital in Feldkirch, Austria.
  Filtering the results by the OSM country polygon left 108 places and 217 help points in 100 KiB.
- **The official address file is usable for research now.** It has 12,966 points in both projected and
  geographic coordinates. The current German parser takes the four-digit postcode as the house number
  on every complete address tested.
- **The terms travel with the data.** The download portal requires the same conditions on onward supply.
  The address and street archives also contain a PDF prescribing the exact source line.

## What a region is

The Principality of Liechtenstein (*Fürstentum Liechtenstein*) has eleven municipalities (*Gemeinden*).
The [ATG boundary record](https://www.geocat.ch/geonetwork/srv/api/records/7dd0cb7f-43f9-4db4-b83f-66b43a47f943/formatters/xml)
(**opened**) describes the cadastral basis for municipal lines and treaties with Switzerland and Austria
for the national line. The municipal polygons together cover 160.48 km² in the survey grid. The padded national box spans
0.47° by 0.54°. That and the trial size favour one region, `LI`.

### Codes

- **Opened** the [pycountry subdivision list](https://raw.githubusercontent.com/pycountry/pycountry/main/src/pycountry/databases/iso3166-2.json).
  All eleven ISO 3166-2:LI name/code pairs agree with `shapeISO` in geoBoundaries and the `ISO3166-2`
  tags on the PBF's level-8 relations. The [ISO record](https://www.iso.org/obp/ui/#iso:code:3166:LI)
  itself was **not checked** (HTTP 403). Keep leading zeroes. The survey's `R2_BFSNR` numbers follow
  a different order.
- Compared `LI`, `LI-01` through `LI-11` and the numeric suffixes `01` through `11` with all 52 entries
  in both [STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py). No hits.
  `FL` means Florida. Keep Limburg's `NL-LI` intact. For addresses only `LI` fits the two-capital-letter
  rules in [manifest.py](../engine/setup/manifest.py) and [install.py](../engine/setup/install.py).
- Keep [europe-countries.json](../packaging/europe-countries.json)'s existing `eu-li` key, ISO `LI`,
  extract `liechtenstein`. Its box is `9.4711, 47.0477, 9.6362, 47.2713`. It agrees with the current
  Geofabrik mask to four decimal places. [country_box](../packaging/build_packs.py) adds the same 0.15°
  as `state_box` without rounding, giving `9.3211, 46.8977, 9.7862, 47.4213`.
  [country-publication.json](../packaging/country-publication.json) has no entry for `eu-li`.

### Boxes

**Opened and measured.** The [Geodatenportal der Liechtensteinischen Landesverwaltung](https://service.geo.llv.li/download/)
lists [Hoheitsgrenzen](https://service.geo.llv.li/download//getfile.php?theme=hgredxf) from the Amt für Tiefbau und
Geoinformation (ATG). The portal and GeoCat's [download by UUID](https://service.geo.llv.li/download/getfileByUUID.php?id=7dd0cb7f-43f9-4db4-b83f-66b43a47f943)
gave the same 1,222,448-byte ZIP (SHA-256 `de7b69b2…634522ef`). Its `Ge_Gemeindegrenze_A.shp`
(`72ba564b…cb5e115c`, member dated 10 September 2021) has 30 polygon records and 10,231 vertices
including ring closures. The download date says nothing about the currency of individual lines.

The ZIP has no `.prj`. GeoCat lists EPSG:21782, 4258 and 4326. The actual eastings start at 2,754,377 m
and northings at 1,212,874 m. We used CH1903+ / LV95 (EPSG:2056) based on those ranges and ATG's
[Referenzsysteme](https://www.llv.li/de/landesverwaltung/amt-fuer-tiefbau-und-geoinformation/landesvermessung/referenzsysteme)
(**opened**). All 12,966 address points in the explicitly projected address file fall in their stated
municipality. The separate geographic checks below also support this interpretation.

Group by `R2_NAME` and `R2_BFSNR`, retain holes, dissolve in LV95 and transform vertices with pyproj 3.8.0,
PROJ 9.8.1, `always_xy=True`, CH1903+ to WGS 84 (1). The extrema agree with those of the original parts.
The table shows **west, south, east, north** in degrees to seven decimals. The JSON retains the computed
values. Apply the `map_sets.state` margin to those values, then round west and south down and east and
north up to 0.01° as in [REGIONS-NL.md](REGIONS-NL.md). Address counts include planned rows, grouped
by `COM_FOSNR`. The country row counts polygons after union.

| Code | German name | BFS | Pieces | Box | Box with 0.15° margin | Addresses |
|---|---|---:|---:|---|---|---:|
| `LI` | Liechtenstein | — | 1 | 9.4716829, 47.0484269, 9.6356934, 47.2705751 | 9.32, 46.89, 9.79, 47.43 | 12,966 |
| `LI-01` | Balzers | 7003 | 3 | 9.4716829, 47.0490899, 9.6349875, 47.1646110 | 9.32, 46.89, 9.79, 47.32 | 1,621 |
| `LI-02` | Eschen | 7007 | 2 | 9.4878769, 47.1867840, 9.5789965, 47.2290633 | 9.33, 47.03, 9.73, 47.38 | 1,340 |
| `LI-03` | Gamprin | 7009 | 2 | 9.4923734, 47.1870793, 9.5651737, 47.2334408 | 9.34, 47.03, 9.72, 47.39 | 609 |
| `LI-04` | Mauren | 7008 | 1 | 9.5293482, 47.1951509, 9.5848790, 47.2314994 | 9.37, 47.04, 9.74, 47.39 | 1,363 |
| `LI-05` | Planken | 7006 | 5 | 9.5243572, 47.1560421, 9.5912209, 47.1925376 | 9.37, 47.00, 9.75, 47.35 | 219 |
| `LI-06` | Ruggell | 7010 | 1 | 9.5103195, 47.2257279, 9.5579322, 47.2705751 | 9.36, 47.07, 9.71, 47.43 | 851 |
| `LI-07` | Schaan | 7005 | 5 | 9.4858490, 47.0607552, 9.6247078, 47.1941552 | 9.33, 46.91, 9.78, 47.35 | 1,782 |
| `LI-08` | Schellenberg | 7011 | 1 | 9.5284408, 47.2243460, 9.5673939, 47.2524053 | 9.37, 47.07, 9.72, 47.41 | 438 |
| `LI-09` | Triesen | 7002 | 1 | 9.5127784, 47.0484269, 9.6034792, 47.1240701 | 9.36, 46.89, 9.76, 47.28 | 1,535 |
| `LI-10` | Triesenberg | 7004 | 2 | 9.5304267, 47.0781399, 9.6356934, 47.1665493 | 9.38, 46.92, 9.79, 47.32 | 1,626 |
| `LI-11` | Vaduz | 7001 | 7 | 9.4950466, 47.0870920, 9.6117527, 47.1940723 | 9.34, 46.93, 9.77, 47.35 | 1,582 |

- **Exclaves and holes.** Seven municipalities have detached parts. The two holes in Planken match
  pieces of Vaduz and Schaan exactly. The two in Schaan match Planken and Vaduz. The national union is
  one polygon without holes or remote components. The smaller Triesenberg part contains Malbun and
  273 addresses. Gritsch is in a detached Schaan part. Keeping only the largest pieces also loses 16
  addresses in Vaduz, 12 in Schaan, four in Gamprin and two in Eschen.
- **Overlap.** Each padded box intersects all ten other municipalities. Ruggell and Schellenberg each
  hold 11,609 address rows. The other nine each hold all 12,966. Counting every row once per containing
  padded box gives 139,912 matches. Use the municipality field or the actual polygons for assignment.
- **Cross-check.** [geoBoundaries gbOpen LIE ADM1](https://www.geoboundaries.org/api/current/gbOpen/LIE/ADM1/)
  (**opened**, OSM/Wambacher, ODbL 1.0, represents 2017) gives `9.4716736, 47.0484291, 9.6357143,
  47.2705810` from the full GeoJSON (11 features, SHA-256 `49b358b2…23796769`). The largest difference
  is under 0.000021°. The newer PBF's national relation also agrees to within 0.0000001° on each edge.
  Both checks draw on OSM. These are build extents, with no view on legal boundary placement.

### Where neighbouring extracts overlap

[Geofabrik Liechtenstein](https://download.geofabrik.de/europe/liechtenstein.html) (**opened**) has its own PBF.
The [Swiss proposal](REGIONS-CH.md) gives a St. Gallen box that contains the whole country and a
Graubünden box that reaches into the south. The [Austrian proposal](REGIONS-AT.md)'s padded Vorarlberg
box contains the entire country too. To test actual extract shapes, intersect the current `.poly`
masks with the ATG outline, and test the address points and raw trial rows against each mask (**measured**).

| Mask, all opened | LI area inside (km²) | Address rows | Places | Help points |
|---|---:|---:|---:|---:|
| [Liechtenstein](https://download.geofabrik.de/europe/liechtenstein/liechtenstein.poly) | 160.48 | 12,966 | 110 | 219 |
| [Switzerland](https://download.geofabrik.de/europe/switzerland/switzerland.poly) | 9.51 | 61 | 1 | 7 |
| [Austria](https://download.geofabrik.de/europe/austria/austria.poly) | 16.10 | 219 | 10 | 3 |
| [Alps](https://download.geofabrik.de/europe/alps/alps.poly) | 160.48 | 12,966 | 110 | 220 |

The Alps mask contains the LI mask. The LI mask misses about 98 m² of the ATG polygon despite the same
rounded area. Complete OSM ways can yield centroids outside a download mask. Actual duplicates in the
three larger PBFs were **not checked**. Avoid appending them to LI. If packs are combined later, keep OSM
object type and ID through the build for deduplication.

## Sources, layer by layer

The [LLV download page](https://service.geo.llv.li/download/) (**opened**) asks the user to accept the
conditions for each row. The listed downloads worked anonymously. AV means ATG's *Amtliche Vermessung*,
one ZIP per municipality. OSM means OpenStreetMap contributors via the [dated Geofabrik extract](https://download.geofabrik.de/europe/liechtenstein/liechtenstein-261228.osm.pbf).
The US column follows [MAPS.md](MAPS.md). Only places and help points went into the pilot.

| Layer | US source today | Proposed for Liechtenstein | Publisher | Licence | Checked |
|---|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) 2 m ground grid | swisstopo | swisstopo OGD | opened, anonymous index and one complete tile |
| Water (`water.sqlite`) | USGS NHD | [Fliessgewässer inkl. Einzugsgebiete](https://service.geo.llv.li/download//getfile.php?theme=FliessgewaesserFL12LV95) and AV water areas | Amt für Umweltschutz, ATG | OGD BY | opened, anonymous GeoPackages |
| Dams and flood defences | USACE NID | OSM dams and dykes, AV structures for comparison | OSM contributors, ATG | ODbL 1.0, OGD BY | opened, anonymous files, no complete inventory verified |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | AV `BO_Bodenbedeckung`, OSM land use as fallback | ATG, OSM contributors | OGD BY, ODbL 1.0 | opened, all 11 AV archives and PBF |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | AV building outlines, OSM as fallback | ATG, OSM contributors | OGD BY, ODbL 1.0 | opened, all 11 AV archives and PBF |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM names, check against AV and Hoheitsgrenzen | OSM contributors, ATG | ODbL 1.0, OGD BY | opened, PBF built locally |
| Roads and base map | OSM | OSM, with [Verzeichnis der Strassen](https://service.geo.llv.li/download//getfile.php?theme=officialStreet) for name checks | OSM contributors, ATG | ODbL 1.0, OGD BY + ABI PDF | opened, PBF and anonymous SHP/CSV ZIP |
| Addresses (`addresses/LI.sqlite`) | Overture addresses | [Verzeichnis der Gebäudeadressen](https://service.geo.llv.li/download//getfile.php?theme=officialAdress) | ATG | OGD BY + ABI PDF | opened, anonymous SHP/CSV ZIP |
| Points of interest (`national.sqlite`, `poi`) | OSM | OSM amenities, shops and emergency tags | OSM contributors | ODbL 1.0 | opened, PBF built locally |

**Terrain.** ATG's [Höhenmodelle](https://www.llv.li/de/landesverwaltung/amt-fuer-tiefbau-und-geoinformation/geodateninfrastruktur/produkte/hoehenmodelle)
describes a 2 m DTM. The [Reliefkarte 10m - 2001](https://service.geo.llv.li/download//getfile.php?theme=dhm10m)
ZIP linked to a DTM catalogue record actually contains a 1,487 × 2,754 palette and alpha image.
It cannot supply elevations. Anonymous access and reuse terms for the raw ATG grid were **not checked**.

The [September 2026 update](https://www.swisstopo.admin.ch/en/height-model-swissalti3d-update-20260928) and
[SWISELD](https://ogd.swisstopo.admin.ch/updated-assets/list?lang=en) index (**opened**) provide a second route.
Three STAC bounding-box queries returned 503. The September CSV had a 2 m GeoTIFF link for every
1 km square intersecting the LV95 national polygon (205 of 205). One [tile centred in Vaduz](https://data.geo.admin.ch/ch.swisstopo.swissalti3d/swissalti3d_2026_2758-1223/swissalti3d_2026_2758-1223_2_2056_5728.tif)
decoded as 500 × 500 Float32, LV95 / LN02, 453.26–1,108.32 m, 1,366,622 bytes. The other 204 files and
the area beyond the border were **not checked**. The [STAC collection](https://data.geo.admin.ch/api/stac/v0.9/collections/ch.swisstopo.swissalti3d)
uses a generic `proprietary` flag. The product terms and [GeoCat record](https://www.geocat.ch/geonetwork/srv/api/records/691cb471-c3b5-48ec-a107-d0ad612fa70b/formatters/xml)
explicitly allow open use with attribution.

**Water and flood protection.** The `Fliesgewaesser.gpkg` layer `Flige_Gewaesserabschnitt` has 3,268 rows,
including 144 marked `gueltig=nein`. Check that flag before importing. There are 733 routes including
the Rhein and 15 catchments. AV adds 801 flowing and 155 standing water polygons. None establish
drinking-water safety. The [government report on the Bendern works](https://www.llv.li/de/medienmitteilungen/hochwassersicherheit-am-rhein-lokalaugenschein-auf-der-dammsanierungsbaustelle-in-bendern)
(**opened**) describes the Rhine flood embankment. The PBF has 22 `man_made=dyke` ways including
Rheindamm way 6078883 and two `waterway=dam` ways. AV has 24 `Uferverbauung`, 63 `Reservoir` and 114
`Schwelle` area records. Keep bank protection, weirs and reservoirs distinct. No open NID equivalent
or verified level of protection was established.

**Survey data.** Across the eleven AV GeoPackages (122,717,602 bytes of ZIPs, EPSG:2056), the 44,961
`BO_Bodenbedeckung` records include 17,403 `Gebaeude` and 95 `humusiert.Intensivkultur.Reben`.
Exclude 472 projected building rows from the separate planned layer. Linearise the curved polygons.
The 2,792 `humusiert.Acker_Wiese_Weide` polygons combine arable land, meadow and pasture. They cannot
identify berries or orchards. OSM has 79 vineyard and seven orchard ways. Building heights and crop
completeness were **not checked**. These and other tag counts are for the unfiltered extract.

**Names and streets.** AV has 1,847 `NO_Nomenklatur_Text` points, including eleven `Ortsname`.
The official street ZIP has 1,237 records in `OfficialIndexOfStreetsStreet.dbf` and one in the area
DBF. Its `dataset.csv` contains just the Alpila record. Use the shapefiles for street checks. OSM
has 14,699 `highway=*` ways, including paths. Routing was **not checked**.

### Help points

The filtered trial has one hospital, one clinic, ten doctors' offices, six pharmacies, four ambulance stations,
four police and twelve fire stations, 71 drinking-water points and four shelters among its 217 rows.
These are mapped categories. Opening hours, emergency departments and availability were **not checked**.
The [Landespolizei FAQ](https://www.landespolizei.li/ueber-uns/haeufige-fragen-faq)
(**opened**) lists 112 for the European emergency number, 117 for police, 118 for fire and 144 for rescue.

The PBF contains 244 `emergency=defibrillator` nodes, all inside the OSM national outline. Their `access`
values are `yes` 123, `permissive` 56, `private` 54, `no` four and absent seven. The builder emits no
AED class. It also omits the 23 siren and two assembly-point nodes. The municipality's
[Defibrillatoren in Triesen](https://www.triesen.li/defibrillatoren-in-triesen) (**opened**) gives local examples.
No open redistribution licence was verified for that list. It is **not usable as found**.

## How addresses are written

The [official survey and register guideline](https://www.llv.li/serviceportal2/amtsstellen/amt-fuer-tiefbau-und-geoinformation/richtlinie_av-gwr.pdf)
(pp. 10–12) and [Liechtensteinische Post AG](https://post.li/?post_type=filialen) (**opened**) give the
German order. Write street and house number on one line, then postcode and locality on the next,
as in `Städtle 36` / `9490 Vaduz`. Municipalities name streets. Liechtensteinische Post assigns
postal codes and localities. [Swiss Post](https://www.post.ch/de/kundencenter/onlinedienste/plz-suche/info)
and [swisstopo](https://www.swisstopo.admin.ch/de/amtliches-ortschaftenverzeichnis) (**opened**) cover both countries
in the postal directory. A four-digit code alone cannot select a country.

**Measured.** The [official address record](https://www.geocat.ch/geonetwork/srv/api/records/50b86c0b-242c-4be0-9bad-659aed6fe147/formatters/xml)
and the download give the following checks.

- The 1,306,445-byte ZIP (`ea8592cc…6983bcea`) contains `dataset.csv`, dated 18 August 2026,
  and `OfficialIndexOfAddresses.shp`. The semicolon CSV, SHP and DBF each have 12,966 records.
  Every SHP point matches `EAST,NORTH` to the millimetre. The `.prj` is CH1903+ / LV95, EPSG:2056.
  The CSV also gives `WGS84_N` before `WGS84_E`. Reverse that pair for longitude, latitude.
- There are 12,966 distinct `ADR_EGAID` values and 12,757 distinct `BDG_EGID` values.
  `ADR_EDID` is an entrance identifier. No flat number was verified. Keep sub-units separate if supplied.
  Of 12,733 `real` and 233 `planned` rows, 12,693 meet all three tests `real`, `OFFICIAL=TRUE`,
  `RELIABLE=TRUE`. Use these for a later index and report the 273 excluded rows.
- The 13 postcode/locality pairs in both the CSV and the boundary ZIP are 9485 Nendeln, 9486 Schaanwald,
  9487 Gamprin-Bendern, 9488 Schellenberg, 9490 Vaduz, 9491 Ruggell, 9492 Eschen, 9493 Mauren,
  9494 Schaan, 9495 Triesen, 9496 Balzers, 9497 Triesenberg and 9498 Planken. Neither file has
  9489. Keep `ZIP_ZIP4` as text. `ZIP_ZIPA` is zero throughout. `9497 Triesenberg` includes 12 rows
  in Schaan and nine in Vaduz. Retain both `ZIP_NAME` and `COM_FOSNR`.
- `ADR_NUMBER` is digits alone in 12,184 rows and digits with a single lowercase letter in 782.
  Preserve the 861 original street strings, punctuation, umlauts and 944 `STR_ESID` values. No
  alternate-language street columns were found. Keep OSM aliases separately. The place builder
  takes the first supported other-language name for `detail`, such as `瓦杜茲` for Vaduz.

### What the current search does

Called [address_search.py](../engine/address_search.py) on all CSV rows, and ran selected `find_addresses`
queries against a separate scratch `de-1` index of the 12,693 qualifying rows (**measured**).

| Query or test | Result at `2ec41fb` |
|---|---|
| Street and house number, then postcode (PLZ) and locality | `_parts_de` reads the PLZ as the house number on all 12,966 rows. Removing the PLZ recovers all 12,966 numbers, with letters uppercased. This is a parser test. |
| `Städtle 36, 9490 Vaduz` | House `9490`, street `staedtle 36`, empty postcode. No hit. |
| `Städtle 36 Vaduz`, `Staedtle 36 Vaduz` | Both find the address. `Stadtle 36 Vaduz` misses. |
| `9490 Vaduz` | `is_address_query` is true and `is_german_postcode_query` is false. |
| `Landstrasse 20` | Matches Balzers, Schaan and Triesenberg. |
| `Fürst-Franz-Josef-Strasse 43b Mauren` | Matches with the letter. A synthetic `Wohnung 2` after `Städtle 36` makes 2 the house number. |

The `de-1` normalizer maps ä/ö/ü to ae/oe/ue, ß to ss and final `strasse` to `str`. It collapses 861
names to 859, including `Aeulestrasse` in Triesen and `Äulestrasse` in Vaduz. Keep the display form and
use locality and postcode to disambiguate. Both German parsing orders and the postcode/place check
expect five digits. The US path starts with a number. [build_addresses.py](../tools/build_addresses.py)
selects only US rows. A future index needs a country-aware four-digit rule, postcode-first place lookup
and explicit index dispatch. Merely declaring a new normalization in `meta` would leave it unsearched.

## Licences and attribution

**Opened** the following licence texts and the archive notices. Keep the ATG and OSM databases separate
until the onward terms have been reconciled.

- **OpenStreetMap.** Display `© OpenStreetMap contributors`, identify the
  [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) and link the
  [copyright page](https://www.openstreetmap.org/copyright). Include the licence or URI with the database and
  documentation and retain notices. Share-alike applies to publicly used derivative databases. Offer
  the database or machine-readable changes as required by sections 4.2–4.6.
- **LLV geodata.** [Nutzungsbedingungen ("OGD BY - CC BY")](https://service.geo.llv.li/download/ogd.txt),
  ATG version 1.0 of 1 June 2026, permits commercial and non-commercial use and modification. Its
  credit requirement is “Eine Quellenangabe muss in geeigneter Weise angebracht werden.” Use
  `Liechtensteinische Landesverwaltung` plus office, dataset and date. The text imposes the same
  conditions on onward distribution of original and modified data, recorded as share-alike here.
  The boundary ZIP's `licence.txt` (ABI, 10 September 2018) repeats these conditions. It differs from
  the current online file of that name. Excessive or abusive access can be restricted.
- **Official address, locality and street directories.** The address and street ZIPs both carry
  `AbiOGDLizenz.pdf` (ABI/OGD version 2, 5 February 2021). Section 3 requires the exact legible
  credit `Liechtensteinische Landesverwaltung` on digital and analogue graphics, publications and
  onward supply. Copying, enrichment, processing, combination and commercial use are permitted.
  Pass the data on free of charge and include or link the PDF with every transfer. Preserve the portal
  terms too. The [general opendata.li terms](https://www.opendata.li/de/nutzungsbedingungen) describe
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) without share-alike. Confirm which
  terms control before distributing a derived index. Likewise resolve the fee flag in the
  [AV catalogue record](https://www.geocat.ch/geonetwork/srv/api/records/f8ec7564-4d7f-4636-8368-efb9b7377017/formatters/xml)
  against the eleven free OGD BY downloads before using survey data in a pack.
- **swissALTI3D.** [swisstopo OGD terms](https://www.swisstopo.admin.ch/en/terms-of-use-free-geodata-and-geoservices)
  and [Attribution](https://www.swisstopo.admin.ch/en/source-reference-ogd-swisstopo) allow commercial reuse,
  processing and redistribution with attribution. `©swisstopo` is an accepted credit. No share-alike.
- **Not usable as found.** The [non-commercial terms](https://service.geo.llv.li/download/licence.txt)
  require source credit and the same onward terms for [Flurnamenkarte/Namenbuch](https://service.geo.llv.li/download//getfile.php?theme=FlurnamenskarteFL10LV95)
  (Amt für Kultur) and [Gefahrenkartierung](https://service.geo.llv.li/download//getfile.php?theme=Hazard_Mapping_LV95_V1_3FL_V3)
  (Amt für Bevölkerungsschutz). Only the first 131,958 bytes of the hazards ZIP were inspected.
  The [GWR](https://service.geo.llv.li/download//getfile.php?theme=gwr) has 18,144 rows in `gwrli.csv`.
  Its [Disclaimer](https://service.geo.llv.li/download/gwrlicence.txt) permits use including commercial use
  and requires `Gebäude- und Wohnungsregister des Amts für Statistik, Liechtenstein`. Permission
  for onward distribution and share-alike are unclear. Leave these sources out.

## Suggested first pilot build

Build the **nationwide LI place finder and help points** from one OSM snapshot. The scratch run used
[liechtenstein-261228.osm.pbf](https://download.geofabrik.de/europe/liechtenstein/liechtenstein-261228.osm.pbf)
(3,531,737 bytes, data through 28 December 2026 at 21:21:02 UTC, SHA-256
`83e3683f01fce4e289c6c37c2eb1f4cdcfed1bf4708d0ce9dba5d9b8aec4005a`).
Pin the dated file and verify its hash. Use the national administrative relation `1155955` inside it.
Keep Hoheitsgrenzen as an independent check with the ZIP hash in `bbox_source`.

1. Run [build_places_region.py](../tools/build_places_region.py) with the pinned file, `--region Liechtenstein`,
   a new region-owned `--out` directory and no `--bbox`. Measure both databases after close.
2. In a separate scratch copy, test each stored point or area centroid with `covers` on the OSM polygon.
   Retain covered rows, rebuild `place_fts` and check the index and both databases. This extra step was
   done outside the builder. Both the ATG union and the OSM polygon identify the same five outliers.
3. Review the border cases before adopting a permanent rule. The two localities Bettlerjöchle and
   Gemsagrat lie within a metre of the ATG line, comparable to the transformation accuracy. Two
   unnamed `drinking_water` points and the centroid of Landeskrankenhaus Feldkirch also fall outside.
   All five fit even the raw national rectangle. Keep Liechtensteinisches Landesspital, Malbun and
   Gritsch. Test both sides of the Rhine and the Austrian border on later snapshots.

| Scratch output | Unfiltered | Inside OSM polygon | Bytes per file in either run |
|---|---:|---:|---:|
| `places.sqlite`, `place` and `place_fts` | 110 | 108 | 57,344 |
| `national.sqlite`, `poi` only plus build metadata | 220 | 217 | 45,056 |
| **Total** | | | **102,400 (100 KiB)** |

**Measured.** Both SQLite integrity checks passed, as did the rebuilt FTS integrity check. Full-text
lookups found each municipality name and Bendern, Nendeln, Schaanwald, Malbun and Gritsch after filtering.
The JSON records file hashes for both runs. The 100 KiB is the uncompressed pair without vacuuming.
It excludes a rendered map, address index and installer. Leave roads, terrain, water, crops, buildings,
AED ingestion, runtime changes and publication out of the first builder PR. Neither a full pack nor the
installed app was tested.
