# Detailed maps for Czechia: a proposal

This proposal for discussion recommends **one map for Czechia (`CZ`)**, with the 14 regional maps below as an
alternative. It follows [MAPS.md](MAPS.md), [REGIONS.md](REGIONS.md) and the [UAE proposal](REGIONS-AE.md).
This is not a decision. No code reads [regions-cz-proposed.json](regions-cz-proposed.json), and nothing here ships.

## How things were checked

On **28 December 2026** an AI assistant read the repository at `a6f85ba`, checked public sources without an account
or API key and ran the measurements below. **opened** means the named page, response, file or stated byte sample
was read. **search only** means the result appeared in a search but the page could not be read. **not checked**
marks a remaining gap. The JSON gives source URLs, dates and hashes. All counts refer to the indicated snapshots.

- **A region box can contain more addresses from outside than inside.** That happens in 12 of 14 padded boxes.
  Cutting the address layer that way would store the average geocoded row 2.39 times.
- **The address register covers villages without street names.** Requiring a street would drop 1,445,281 of
  3,024,881 rows. House number type, part of municipality and the slash between two numbers all matter.
- **National terrain, topography, names and register data have explicit CC BY 4.0 records.** The agricultural
  ministry's crop files were also downloadable, but their reuse terms could not be verified.
- **One OpenStreetMap extract is enough to test the place finder and help points.** The first build can use the
  existing region tool while decisions about Czech house search and publishing remain open.

## What a region is

The first level comprises 13 *kraje* and the capital city, Prague. The Czech register of territorial identification,
addresses and real estate (RÚIAN) groups all 14 as *vyšší územní samosprávné celky* (VÚSC). Central Bohemia
surrounds Prague. In the south and east the national box reaches into Austria and
Slovakia, in the north and west into Poland and Germany. The source has no overseas or remote national component.
A rectangular search window does not determine administrative membership.

### Codes

The [UK PCGN factfile, p. 4](https://assets.publishing.service.gov.uk/media/6941572c58a21370f58f2fcd/Czechia_Toponymic_Factfile.pdf) and the [Slovak mapping authority's table, p. 1](https://www.gku.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/cesko.pdf)
(both **opened**) agree with all 14 `shapeISO` values below. The [ISO register](https://www.iso.org/obp/ui/#iso:code:3166:CZ) itself was
**not checked** (HTTP 403). VÚSC numbers come from the November state XML (**opened**). They are different identifiers.
For example, VÚSC `51` is Karlovarský kraj (`CZ-41`), while `CZ-51` is Liberecký kraj.

- Compared `CZ`, the 14 full ISO 3166-2:CZ codes and their numeric suffixes with both `STATE_CODES` in
  `engine/address_search.py` and the keys of `NAMES` in `packaging/state_maps.py`. The two sets have the same
  52 entries and no collisions. Keep the prefix for regional ids.
- Use **`eu-cz`** for the map in the existing European packaging scheme. `packaging/europe-countries.json`
  already pairs that key with `CZ` and `czech-republic`. A bare `CZ` sent to the US state builder would look for ZIP
  centres. `packaging/country-publication.json` has no countries enabled.
- A national `addresses/CZ.sqlite` fits the two-capital address index rule in `engine/setup/manifest.py` and
  the carry-over rule in `engine/setup/install.py`. Neither `CZ-10` nor `eu-cz` fits those rules. Accepting a
  filename still leaves the search language to implement.

### Boxes

[geoBoundaries](https://www.geoboundaries.org/) · ČÚZK, 2021 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · extents calculated and
padded here. The [gbOpen CZE ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/CZE/ADM1/) and its [full GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/CZE/ADM1/geoBoundaries-CZE-ADM1.geojson) were **opened**.
`CZE-ADM1-73172107` represents 2021, built 2 November 2026, 14 features, 17,203,601 bytes, SHA-256
`a18d9c30…b421ccf4`. The full digest and original precision are in `bbox_source` and the box objects in the JSON.

Take the extrema of every ring vertex in CRS84, longitude first. The country row counts all 16 source polygons
before merging them. Subtract 0.15° on the west and south and add it on the east and north, the margin in `map_sets.state`
in `derived/packs/pack-spec.json`. Round the result **outward** to 0.01° from the original values. Raw boxes here
are shown to five decimal places.

| Code | Czech name | VÚSC | Polygons | West, south, east, north | With 0.15° margin |
|---|---|---:|---:|---|---|
| `CZ` | Česko (all 14) | — | 16 | 12.09057, 48.55181, 18.85925, 51.05570 | 11.94, 48.40, 19.01, 51.21 |
| `CZ-10` | Hlavní město Praha | 19 | 1 | 14.22444, 49.94190, 14.70679, 50.17743 | 14.07, 49.79, 14.86, 50.33 |
| `CZ-20` | Středočeský kraj | 27 | 1 | 13.39646, 49.50135, 15.53546, 50.61895 | 13.24, 49.35, 15.69, 50.77 |
| `CZ-31` | Jihočeský kraj | 35 | 1 | 13.53597, 48.55181, 15.60421, 49.62111 | 13.38, 48.40, 15.76, 49.78 |
| `CZ-32` | Plzeňský kraj | 43 | 1 | 12.40050, 48.94126, 13.84035, 50.10442 | 12.25, 48.79, 14.00, 50.26 |
| `CZ-41` | Karlovarský kraj | 51 | 1 | 12.09057, 49.89040, 13.30175, 50.46029 | 11.94, 49.74, 13.46, 50.62 |
| `CZ-42` | Ústecký kraj | 60 | 1 | 12.94034, 50.07695, 14.65285, 51.05570 | 12.79, 49.92, 14.81, 51.21 |
| `CZ-51` | Liberecký kraj | 78 | 2 | 14.34264, 50.47190, 15.63263, 51.02322 | 14.19, 50.32, 15.79, 51.18 |
| `CZ-52` | Královéhradecký kraj | 86 | 1 | 15.10423, 50.03840, 16.58552, 50.78046 | 14.95, 49.88, 16.74, 50.94 |
| `CZ-53` | Pardubický kraj | 94 | 1 | 15.36281, 49.57213, 16.86740, 50.20764 | 15.21, 49.42, 17.02, 50.36 |
| `CZ-63` | Kraj Vysočina | 108 | 1 | 14.88818, 48.93759, 16.41830, 49.86122 | 14.73, 48.78, 16.57, 50.02 |
| `CZ-64` | Jihomoravský kraj | 116 | 1 | 15.54243, 48.61654, 17.64693, 49.63325 | 15.39, 48.46, 17.80, 49.79 |
| `CZ-71` | Olomoucký kraj | 124 | 1 | 16.71200, 49.26879, 17.91810, 50.44945 | 16.56, 49.11, 18.07, 50.60 |
| `CZ-72` | Zlínský kraj | 141 | 2 | 17.10969, 48.85413, 18.41556, 49.53977 | 16.95, 48.70, 18.57, 49.69 |
| `CZ-80` | Moravskoslezský kraj | 132 | 1 | 17.14653, 49.39259, 18.85925, 50.32798 | 16.99, 49.24, 19.01, 50.48 |

**What the shapes show.** Prague fits a hole in `CZ-20`. Both the `CZ-20` and `CZ-42` padded boxes contain the
entire city. Two very small pieces in the 2021 file also fit holes exactly, one of `CZ-51` in `CZ-20` (about
5.5 m²) and one of `CZ-72` in `CZ-71` (about 132 m², WGS 84 ellipsoid). The [30 November 2026 state VFR](https://vdp.cuzk.gov.cz/vymenny_format/soucasna/20261130_ST_UKSH.xml.zip)
(**opened**) has one GML exterior per VÚSC and only the Prague interior. Keep the small pieces when repeating
the calculation. Their administrative status is **not checked**.

**Cross-checks.** The state VFR's `gml:posList` vertices transformed from EPSG:5514 give
`12.0905713, 48.5518093, 18.8592569, 51.0557002` nationwide. The largest edge difference is under 0.000011°.
This checks two vintages of related data. Separately, [Natural Earth 1:10m Admin 0 – Countries](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/),
[ZIP](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip) (**opened**, `ADM0_A3=CZE`), gives `12.07614, 48.55792, 18.83743, 51.04001`, within 0.022° on
each side. These comparisons concern envelopes only.

`packaging/build_packs.py` takes its country box from the extract envelope, here
`12.0848, 48.5429, 18.8632, 51.0643`, then adds the margin without rounding. That yields
`11.9348, 48.3929, 19.0132, 51.2143`. Keep that publishing convention separate from the boundary experiment above.

### What the boxes would duplicate

The measurement joined [ČÚZK address CSVs](https://vdp.cuzk.gov.cz/vymenny_format/csv/20261130_OB_ADR_csv.zip) to the [hierarchy ZIP](https://vdp.cuzk.gov.cz/vymenny_format/csv/20261130_strukt_ADR.csv.zip) by
`Kód ADM` = `ADM_KOD` and read `VUSC_KOD` (**opened**, both 30 November 2026). Every id matched exactly once
on both sides. Of the 3,024,881 rows, 894 lack a complete coordinate pair. Leave those unplaced. All 3,023,987
located rows fall inside their own **raw** box. The counts include coincident points and use inclusive edges.

| Region | Register rows | Located in own region by VÚSC | Other regions in raw box | Other regions in padded box |
|---|---:|---:|---:|---:|
| `CZ-10` | 134,796 | 134,790 | 52,359 | 242,275 |
| `CZ-20` | 518,894 | 518,719 | 398,487 | 721,927 |
| `CZ-31` | 224,744 | 224,693 | 103,832 | 243,130 |
| `CZ-32` | 191,685 | 191,680 | 34,946 | 143,176 |
| `CZ-41` | 70,559 | 70,553 | 15,051 | 82,326 |
| `CZ-42` | 214,625 | 214,567 | 211,769 | 439,946 |
| `CZ-51` | 127,070 | 127,026 | 44,835 | 143,187 |
| `CZ-52` | 176,634 | 176,595 | 111,152 | 283,603 |
| `CZ-53` | 169,218 | 169,205 | 95,150 | 273,690 |
| `CZ-63` | 191,227 | 191,073 | 119,676 | 349,405 |
| `CZ-64` | 369,921 | 369,640 | 294,286 | 444,069 |
| `CZ-71` | 181,925 | 181,910 | 114,121 | 349,529 |
| `CZ-72` | 182,977 | 182,942 | 88,439 | 247,444 |
| `CZ-80` | 270,606 | 270,594 | 117,317 | 231,831 |
| **Sum** | **3,024,881** | **3,023,987** | **1,801,420** | **4,195,538** |

The 14 padded windows count 7,219,525 rows in total. Only 453,011 points occur once. Prague's window alone
contains 134,790 located Prague addresses and 242,275 in Central Bohemia. A single country index avoids these
copies. If a detailed map with terrain and buildings proves too large, try `CZ-41` first. It has the fewest
register rows. Assign addresses by VÚSC and clip other data to polygons with a deliberate border strip. The overlap figures
measure addresses only. They do not predict the compressed size of other layers.

## Sources, layer by layer

The US column follows [MAPS.md](MAPS.md). ZÚ is *Zeměměřický úřad*, the Land Survey Office. ČÚZK is the Czech
Office for Surveying, Mapping and Cadastre. It maintains RÚIAN. All successful probes below used
public downloads without login or API key. The app would read local files only.

| Layer | US source today | Czech source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [DMR 5G](https://geoportal.cuzk.gov.cz/Default.aspx?metadataID=CZ-CUZK-DMR5G-ETRS89-V&mode=TextMeta&side=vyskopis), ZÚ | CC BY 4.0 | **opened** product, Atom and one LAZ ZIP prefix |
| Water (`water.sqlite`) | USGS NHD | OSM streams and water bodies via Geofabrik, or [ZABAGED® - Polohopis](https://geoportal.cuzk.gov.cz/Default.aspx?lng=CZ&mapid=8&menu=241&metadataID=CZ-CUZK-ZABAGED-VP&mode=TextMeta&side=zabaged) from ZÚ | ODbL 1.0 or CC BY 4.0 | **opened** PBF and ZÚ GPKG ZIP prefix. Hydrographic completeness **not checked** |
| Dams and flood defences (`water.sqlite`) | USACE NID | OSM dams, reservoirs and dikes, separate from weirs. VÚV DIBAVOD evaluated below | ODbL 1.0 for OSM | **opened** PBF and DIBAVOD catalogue. Safety and operating status **not checked** |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | OSM orchards and vineyards pending clearance of [MZe LPIS](https://mze.gov.cz/public/portal/mze/farmar/agrigis-mapovy-a-datovy-portal-mze/data-z-lpis-ke-stazeni) | ODbL 1.0 for OSM | **opened** PBF and two LPIS ZIP prefixes. LPIS rights **search only** |
| Buildings (`buildings.sqlite`) | Microsoft US footprints and OSM heights | ČÚZK municipal RÚIAN building polygons, or separate OSM outlines and heights | CC BY 4.0 or ODbL 1.0 | **opened** one municipal XML ZIP and PBF. Nationwide footprint coverage **not checked** |
| Places (`places.sqlite`) | USGS GNIS, Census and OSM | OSM names, later [Czech Geonames](https://geoportal.cuzk.gov.cz/Default.aspx?menu=261&metadataID=CZ-CUZK-GEONAMES-V&mode=TextMeta&side=Geonames) from ZÚ and RÚIAN administrative names | ODbL 1.0 for OSM, CC BY 4.0 for ZÚ and ČÚZK | **opened** PBF, Geonames GPKG ZIP prefix and national XML |
| Roads and base map | OSM | [OSM contributors via Geofabrik](https://download.geofabrik.de/europe/czech-republic.html), ZABAGED transport as an alternative | ODbL 1.0 or CC BY 4.0 | **opened** both sources. Road conversion **not checked** |
| Addresses (`addresses/CZ.sqlite`) | Overture Maps | ČÚZK [RÚIAN address points and hierarchy](https://nahlizenidokn.cuzk.gov.cz/StahniAdresniMistaRUIAN.aspx) | CC BY 4.0 | **opened** both national ZIPs and measured every row |
| Points of interest (`poi` in `national.sqlite`) | OSM | OSM amenities, emergency and supply points | ODbL 1.0 | **opened** PBF and measured the regional tool's output |

### Which national downloads worked

- **RÚIAN.** [Veřejný dálkový přístup k datům RÚIAN](https://vdp.cuzk.gov.cz/) (**opened**) describes free, informative public
  access. The [Atom service](https://atom.cuzk.gov.cz/) uses JavaScript for discovery. Direct XML works without it. Follow the
  alternate dataset link and then its ZIP link. The [address feed](https://atom.cuzk.gov.cz/RUIAN-CSV-ADR-ST/RUIAN-CSV-ADR-ST.xml) led through
  [RÚIAN csv - adresy - stát](https://atom.cuzk.cz/RUIAN-CSV-ADR-ST/datasetFeeds/CZ-00025712-CUZK_RUIAN-CSV-ADR-ST_1.xml) to 63,413,243 bytes. The [hierarchy feed](https://atom.cuzk.gov.cz/RUIAN-CSV-HIE-ST/RUIAN-CSV-HIE-ST.xml) led to
  34,259,994 bytes. Both **opened**. Resolve the monthly links and pin the dated pair together.
- **Streets, buildings and administrative areas.** The [complete VFR service](https://atom.cuzk.gov.cz/RUIAN-S-K-U/RUIAN-S-K-U.xml) had one state entry
  and 6,258 municipal entries (**opened**). The [service description](https://geoportal.cuzk.gov.cz/Default.aspx?mode=TextMeta&side=WFS.ATOM_RUIAN&metadataID=CZ-00025712-CUZK_ATOM-MD_RUIAN-S-K-U&metadataXSL=metadata.sluzba) refers to three state files, but the
  [state entry](https://atom.cuzk.cz/RUIAN-S-K-U/datasetFeeds/CZ-00025712-CUZK_RUIAN-S-K-U_1.xml) offered one `ST_UKSH` ZIP, 35,782,790 bytes. It supplies higher units.
  For detail, the [Skorošice entry](https://atom.cuzk.cz/RUIAN-S-K-U/datasetFeeds/CZ-00025712-CUZK_RUIAN-S-K-U_553484.xml) led to a [1,067,165-byte GML ZIP](https://vdp.cuzk.gov.cz/vymenny_format/soucasna/20261130_OB_553484_UKSH.xml.zip) with
  two streets with definition lines, 310 address points and 493 building objects. Of those, 492 had a
  `gml:Polygon`. That is one municipality, so check geometry on each object. A street definition line alone
  says little about roads or access.
- **ZÚ.** The [23 March 2026 policy, §§1–3](https://geoportal.cuzk.gov.cz/Dokumenty/Podminky.pdf) (**opened**) dates free ZABAGED and geographic names
  to 1 July 2023, with restrictions for protected infrastructure. Special conversions can cost extra.
  Aerial survey photographs and ÚAZK archival data follow a registered, paid order process. Each of the three
  product records linked in the table separately says `Bez poplatků` and CC BY 4.0.
- **Terrain.** The [DMR 5G feed](https://atom.cuzk.gov.cz/DMR5G-ETRS89/DMR5G-ETRS89.xml) listed 20,308 entries. [Tile 302_5550](https://openzu.cuzk.gov.cz/opendata/DMR5G/epsg-3045/302_5550.zip) returned
  4,096 of 191,035 bytes (HTTP 206, **opened**). Its member is `302_5550.laz`. Rasterize the ground model
  before tiling. Check horizontal axis order (ETRS89/TM33N) and EVRS heights. The product has no fixed update
  cycle. Tile coverage and a national terrain size estimate are **not checked**.
- **Topography and names.** [ZABAGED GPKG](https://atom.cuzk.gov.cz/ZABAGED-GPKG/ZABAGED-GPKG.xml) and [GEONAMES GPKG](https://atom.cuzk.gov.cz/GEONAMES-GPKG/GEONAMES-GPKG.xml) (**opened**)
  offered EPSG:5514 national ZIPs of 5,814,077,418 and 36,233,669 bytes. Both returned HTTP 206 with a
  4,096-byte prefix, enough to identify the GeoPackages. Full contents **not checked**. The first is quarterly.
  The second publishes monthly updates and includes simplified label positions. Keep its names distinct from
  address points.

### Water and crop files with unresolved terms

- [DIBAVOD](https://www.dibavod.cz/), VÚV T. G. Masaryka (**opened**), warns that only selected datasets are kept up to
  date. The [index](https://www.dibavod.cz/27/id_dib_zpet-36_katobj_id-4.html) dates [A05](https://www.dibavod.cz/27/id_dib-5.html) to 16 April 2010. It includes lakes and ponds as
  well as artificial reservoirs. The [A05 ZIP](https://www.dibavod.cz/data/download/dib_A05_Vodni_nadrze.zip) and [I01 weirs ZIP](https://www.dibavod.cz/data/download/dib_I01zvm_Jezy.zip) returned
  8,192-byte samples (**opened**). [D06 dikes](https://www.dibavod.cz/27/id_dib-40.html) are marked unprocessed. The index showed no file for
  D07 polders or [I10 dam walls](https://www.dibavod.cz/27/id_dib-70.html). Neither the project page nor [usage page](https://www.dibavod.cz/20/vyuziti-dat-dibavod.html) established
  redistribution rights. The project asks prospective users to contact VÚV. **Not usable as found.** MZe's [Objekty v korytě](https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F00020478%2Fe644b1e76e9ff5274ba89ac4d2d3de3b) was **search only**
  (HTTP 504). Water geometry carries no assurances about drinking water or flood protection.
- **LPIS.** The Ministry of Agriculture's [public export listing](https://agrigis.gov.cz/portal/sharing/rest/content/items/99ddc665f57a4843b878e86c23e99b31/data?f=json) (**opened** via AgriGIS JSON)
  links [declared crops](https://agrigis.gov.cz/download/lpis/plodiny/GPZ_DP_2026-08-01_epsg4258.zip) and [land blocks](https://agrigis.gov.cz/download/lpis/dpb/2026/DPB_VEREJNY_GUI_2026-08-01_epsg4258.zip) for 1 August 2026, SHP in EPSG:4258.
  The first 8,192 bytes of each ZIP exposed DBF fields including `PLODINA_ID` and `PLOD_NAZE` for crops and
  `KULTURAKOD` for blocks. [Item metadata](https://agrigis.gov.cz/portal/sharing/rest/content/items/99ddc665f57a4843b878e86c23e99b31?f=json) has null `licenseInfo`. The national catalogue entries
  for [crops](https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F00020478%2F2477d8bf852458bd1b51a2cf67f31ea6) and [blocks](https://data.gov.cz/datov%C3%A1-sada?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F00020478%2Fcfeefeb9ad2e0156b6ae6260c69c7340) were **search only** (HTTP 504). **Not usable as found.**
  Verify terms and class mappings before taking any geometry. Omit operator identifiers. OSM orchard and vineyard
  tags offer partial land use only. Leave berries empty without a specific crop classification.

### Help points and emergency data

A separate tag count over the **whole extract** found 392 `emergency=defibrillator` nodes. Only 142 carried
`access` and 88 carried `opening_hours`. Neither field proves a device is accessible now. Of 17,517
`amenity=shelter` objects, 8,939 explicitly said `shelter_type=public_transport`. These counts include the
extract fringe, count each object once per tag and do not deduplicate facilities.

`tools/build_places_region.py` filters shelter types, keeps ambulance stations distinct from fire stations and
maps `amenity=drinking_water` with `drinking_water=no` to `water_point`. Its shelter class also includes huts. Do not present
these as designated evacuation centres. The tool has no defibrillator class. [Záchranka's AED page](https://www.zachrankaapp.cz/cs/aed)
(**opened**) offers a searchable map and reporting, with no verified open bulk licence. **Not usable as found.**
Coverage of other national emergency registers and field availability are **not checked**.

The same scan found 40,863 `water=reservoir`, 1,174 `waterway=dam`, 6,869 `waterway=weir`, 311 `man_made=dyke`,
13,855 `landuse=orchard` and 10,890 `landuse=vineyard` objects. These counts indicate possible inputs.
One dam can have several mapped parts.

## How addresses are written

[Decree 359/2011, §6 and Annex 1](https://www.zakonyprolidi.cz/cs/2011-359), [Decree 326/2000, §5](https://www.zakonyprolidi.cz/cs/2000-326) and
[Act 128/2000, §§29 and 31](https://www.zakonyprolidi.cz/cs/2000-128) were **opened** via Zákony pro lidi. For delivery, the
[Universal Postal Union sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/czeEn.pdf) and ČÚZK's [Ověření adresy](https://vdp.cuzk.gov.cz/help/topics/overeniadresy.htm) were **opened** too.

- **Street first.** `Václavské náměstí 846/1`, `Nové Město`, `110 00 Praha 1` is address id `21706484`
  in this snapshot. The *číslo popisné* (`č.p.`) identifies the building within the municipality part.
  The optional *číslo orientační* identifies it along the street. Its suffix, if present, is one lowercase
  unaccented letter, as in `Studentská 1903/14a`. Keep both numbers and the slash. A flat or floor is a separate
  qualifier, absent from these CSV fields.
- **Type matters.** Recreational and some temporary buildings use *číslo evidenční* (`č.ev.`). Accept
  `ev. č. 12` as an input variant of `č.ev. 12`. Keep it distinct from `č.p. 12`. Of all rows, 2,618,116 are
  `č.p.` and 406,765 `č.ev.`. Across both types, 539,542 have an orientation number and 30,036 a letter.
- **Without a street**, keep the distinct municipality part and house number together, as in
  `Dolní Adršpach 13, 549 57 Adršpach`. Use `č.p.` for a standalone descriptive number. With streets, keep
  the distinct part on the next line, in Prague the cadastral territory, then the postcode and municipality
  with the Prague district number where applicable. A part and number can still have multiple matches.
- **Postal delivery.** Store the five-digit *PSČ* as text (`11000`), display `110 00`, accept either form.
  The [register examples](https://www.zakonyprolidi.cz/cs/2011-359) show compact postcodes.
  The UPU uses one space after the third digit and two before the locality or delivery office. When they differ,
  the locality can appear on the preceding line. A trailing office number in `Praha 102` belongs to the postal
  name. Never infer a region from a postcode or treat that last number as the house.
- **Names.** Preserve Czech spelling. For a second search key, case-fold, decompose to Unicode NFD and remove
  combining marks. `á č ď é ě í ň ó ř š ť ú ů ý ž` becomes `a c d e e i n o r s t u u y z`. Match
  `Vaclavske namesti` without losing the display name. Bilingual signs occur in the Polish-speaking border
  area (PCGN, **opened**). Index supplied town and street aliases separately, including `name:cs` and
  `name:pl`. The current place tool's `local_name` picks one other name and its list omits both tags.

**Why a single number can be ambiguous.** A search for `Bílkova 6, 110 00 Praha 1` can mean `6/8`
(ADM 21692807) or `122/6` (ADM 21693536). Both are in Josefov on street code 443620. Across the register,
18,113 combinations of municipality, street code and number had exactly one `č.p.` match and exactly one
unsuffixed orientation match at a different address id. This conservative count excludes cases with multiple
matches on either side. Show both full addresses when the input fits both readings.

**Reading the register.** The [column definitions](https://vdp.cuzk.gov.cz/vymenny_format/csv/ad-csv-struktura.pdf) and [hierarchy description](https://vdp.cuzk.gov.cz/vymenny_format/csv/hierarchie-prvku-ruian-popis.pdf)
(**opened**) distinguish street, building type, house number, orientation, letter, part and district. Read the
semicolon-separated address files as Windows-1250. Their S-JTSK columns are positive `Y` then `X` in metres.
The measurement used `(-Y, -X)` as EPSG:5514 easting and northing with pyproj 3.8.0, `always_xy=True` to
EPSG:4326, operation *S-JTSK to WGS 84 (4)*. For `Václavské náměstí 846/1` (ADM 21706484), this gave
`14.424030, 50.084181` longitude first.
Do not apply that sign change again to signed VFR coordinates.

**What the engine does today.** Calling the functions in `engine/address_search.py` at `a6f85ba` gave these results.

| Input | Observed reading |
|---|---|
| `Václavské náměstí 846/1` | `is_address_query` is false. `_parts_de` takes house `1` and street `v clavsk n m st 846`. |
| `Václavské náměstí 846/1, 110 00 Praha` | `_parts_de` takes house `00` and no postcode. Compact `11000` fixes the postcode alone. |
| `Václavské náměstí 846/1, 110 00 Praha 1` | `_parts_de` takes the district's final `1` and includes `praha` in the street. |
| `110 00 Praha 1` | The number-first US path takes house `110`, no ZIP. |
| `ev. č. 12` | The German parser reads house `12` on street `ev`. |
| `Český Těšín` | `normalize` leaves `esk t n`. It splits at accents. |

`find_addresses` dispatches only to US or `de-1` indexes. `tools/build_addresses.py` filters to the US even with
a box, requires a street, takes the first five postcode characters and truncates the region to two. A future
`cz-1` reader and builder would first parse the type, slash pair, PSČ and district, then fold spelling. Permit an
exact match on either number in its own context and show alternatives when ambiguous. Preserve address id and
original fields. Test against the rows above, streetless villages and same-number pairs of different types.

## Licences and attribution

- **ČÚZK and ZÚ, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.cs), no share-alike.** The [spatial data terms](https://cuzk.gov.cz/Predpisy/Podminky-poskytovani-prostor-dat-a-sitovych-sluzeb/Podminky-poskytovani-prostorovych-dat-CUZK.aspx) require
  **`ČÚZK, [rok]`** for printed and viewing outputs, where the year is the data's currency, e.g. `ČÚZK, 2026`
  for the November files. Include corresponding metadata, source and licence links, retained notices and a
  description of changes such as reprojection or clipping. The [network terms](https://cuzk.gov.cz/Predpisy/Podminky-poskytovani-prostor-dat-a-sitovych-sluzeb/Podminky-poskytovani-sitovych-sluzeb-CUZK.aspx) point downloaded data
  back to these conditions. `ČÚZK – on-line` concerns an embedded viewing service. All **opened**.
- Atom says `žádné podmínky neplatí`, but the **opened** dataset records for [addresses](https://geoportal.cuzk.gov.cz/SDIProCSW/service.svc/get?REQUEST=GetRecordById&SERVICE=CSW&VERSION=2.0.2&OUTPUTSCHEMA=http://www.isotc211.org/2005/gmd&ELEMENTSETNAME=full&Id=CZ-00025712-CUZK_SERIES-MD_RUIAN-CSV-ADR-ST),
  [hierarchy](https://geoportal.cuzk.gov.cz/SDIProCSW/service.svc/get?REQUEST=GetRecordById&SERVICE=CSW&VERSION=2.0.2&OUTPUTSCHEMA=http://www.isotc211.org/2005/gmd&ELEMENTSETNAME=full&Id=CZ-00025712-CUZK_SERIES-MD_RUIAN-CSV-HIE-ST) and [VFR](https://geoportal.cuzk.gov.cz/SDIProCSW/service.svc/get?REQUEST=GetRecordById&SERVICE=CSW&VERSION=2.0.2&OUTPUTSCHEMA=http://www.isotc211.org/2005/gmd&ELEMENTSETNAME=full&Id=CZ-00025712-CUZK_SERIES-MD_RUIAN-S-K-U) explicitly name CC BY 4.0. Follow those records. The
  [VFR FAQ](https://cuzk.gov.cz/ruian/Poskytovani-udaju-ISUI-RUIAN-VDP/Vymenny-format-RUIAN-%28VFR%29/FAQ-casto-kladene-otazky-k-VFR/4-Je-mozne-ziskat-data-RUIAN-i-pro-komercni-ucely.aspx) dates free CC BY provision to 1 January 2020, including commercial use.
- **geoBoundaries, CC BY 4.0 here, no share-alike.** The [credits guidance](https://www.geoboundaries.org/) (**opened**)
  asks for `geoBoundaries` in credits or help and the full URL offline. Keep the line under “Boxes” with
  `https://www.geoboundaries.org/`. [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/) (**opened** via web reader after direct
  HTTP 406) place the cross-check in the public domain. Optional credit is `Made with Natural Earth.`
- **OSM, [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike for derivative databases.** Display
  [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and identify the licence. Keep notices and the licence text or
  link with the database. For public use, offer the derivative database or the qualifying changes in
  machine-readable form. The [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) accept this credit (**opened**). Keep the OSM
  database separate from register data pending review of any merger. The fixed `MAP_CREDIT` string alone
  cannot carry the source-specific notices.
- **No verified redistribution terms.** Exclude DIBAVOD, LPIS and the Záchranka map from packs until the
  respective rights are documented. A successful response proves access only.

## Suggested first pilot build

Start with **all of Czechia (`CZ`)**, limited to the place finder and help points. A small builder PR could pin the
[dated Czech PBF](https://download.geofabrik.de/europe/czech-republic/czech-republic-261227.osm.pbf) from the [Geofabrik listing](https://download.geofabrik.de/europe/czech-republic.html) (**opened**, OSM data through
27 December 2026 21:21:36 UTC, 957,393,627 bytes, SHA-256 `41671379…e4c9b636`) and the geoBoundaries snapshot above.
Keep both hashes in a build receipt, since a rolling link can change. With pyosmium installed and the PBF saved
as `cz.osm.pbf`, run the existing tool into an empty directory outside the library. This example uses PowerShell.

```powershell
$scratch = 'D:/lastbook-builds/regions/cz'
python -B tools/build_places_region.py "$scratch/cz.osm.pbf" --region Czechia --bbox=11.94,48.40,19.01,51.21 --out "$scratch/pilot"
```

**Measured pilot size.** At `a6f85ba` with pyosmium 4.4.0, this run produced **14,118,912 bytes (13.46 MiB)**
in two uncompressed SQLite files. Both passed `PRAGMA integrity_check`. Every stored point was inside the window.

| Output | Stored rows | Bytes |
|---|---:|---:|
| `places.sqlite` including the full-text index | 61,054 places | 10,407,936 |
| `national.sqlite` | 37,277 help points | 3,710,976 |

The tool reported 37,284 help-point candidates before its unique index removed seven exact repeats.
The stored rows include 306 hospitals, 2,569 pharmacies, 134 ambulance stations and 1,248 shelters.
14,816 help points lack a name. The JSON gives every class count.

Direct phrase searches in `place_fts` for `Český Těšín` and `Cesky Tesin` each found the same two town rows at
different coordinates. Row counts do not measure unique places or facilities. Test how these results are
presented, including credit text, before integrating the files. Use boundary fixtures at Prague and on a
national border. A Czech extract can include neighbours, and a box cannot create detail outside the extract.

Leave road rendering, terrain, water resources, crops, buildings, AED classes, the RÚIAN index and `cz-1` search for
later changes. The pilot's `national.sqlite` contains help points only. It cannot replace a complete base map.
Keep Setup and publication out of the first PR. Country publication requires real detail across the coverage checks
in `packaging/state_maps.py` and visible attribution. Full map size and installed-app behaviour are **not checked**.
