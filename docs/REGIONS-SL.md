# Detailed maps for Sierra Leone: a proposal

This proposal for discussion answers the questions in [MAPS.md](MAPS.md) for Sierra Leone. It follows
[REGIONS.md](REGIONS.md) and the one-map option in [REGIONS-AE.md](REGIONS-AE.md). The recommendation is
**one nationwide map, `SL`**, starting with places and help points. The choice is still open. No code reads
[regions-sl-proposed.json](regions-sl-proposed.json), and nothing here ships.

**How things were checked.** On 29 December 2026 UTC, an AI assistant read the publishers' pages, licences and
public services without an account or API key. It ran the existing regional builder and search functions at
`2ec41fb` in scratch storage. **Opened** means the named content was fetched and read. **Search only** means
only a search result was available. **Not checked** identifies a gap. **Measured** figures come from the files
or from calls to the code. No proposed layer depends on a search result alone.

- The trial stored **9,449 places and 2,546 help points in 1.82 MiB**. Five separate padded boxes would
  nearly double the place rows.
- The [HDX download](https://data.humdata.org/dataset/cod-ab-sle) has North Western. The current
  [geoBoundaries release](https://www.geoboundaries.org/api/current/gbOpen/SLE/ADM1/) still represents 2014.
- GRID3 supplies 15,998 named points, 1,119 with an alternate spelling. The same spelling can put two points
  over 200 km apart. Keep the district and the source identifier.
- The two SQLite files need a further step before they can be used together. The help-point file lacks a
  table the place finder queries for names such as *Bo*.

## What a region is

[WanGov's Administrative Divisions](https://citizens.wan.gov.sl/information-hub/adminstrative-divisions) (opened)
lists four provinces and the Western Area. The provinces are Eastern, Northern, North Western and Southern.
The Western Area includes Freetown and Waterloo. [Statistics Sierra Leone's 2018 survey note, paragraph 60](https://www.statistics.sl/images/StatisticsSL/Documents/SLIHS2018/SLIHS_2018_Tools/SLIHS_2018_Methodology_Note_for_Poverty_Calculations.pdf#page=28)
(opened) maps the 2017 split of the former Northern Province. Kambia, Karene and Port Loko are in North Western.

The HDX file has 16 districts. A [1 October report](https://wadr.org/sierra-leone-expands-administrative-map-to-18-districts/)
described 18, but the [ministry on 28 October](https://moice.gov.sl/ministry-of-information-concludes-western-area-rural-town-halls-on-redistricting-and-2026-census/)
still described the plan as before Parliament (both opened). Final status **not checked**. Treat district counts
and labels as properties of each release.

The [National Water Resources Management Agency](https://nwrma.gov.sl/wp-content/uploads/2022/08/NWRMA-Strategic-Development-Plan-2019-2023.pdf#page=15)
gives a surface area of 71,740 km² (opened). The COD country feature reports 72,416 km² rounded. No area
figure is used to size a download. The padded envelope spans 3.34° by 3.38°, and Geofabrik offers a country
extract. Freetown and Lungi-Town fall in different divisions but both fit in the two neighbouring padded
boxes. One map keeps both without a second copy.

### Codes

The [Slovak mapping authority's Sierra Leone sheet](https://www.gku.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/sierra-leone.pdf)
(opened) gives `SL` and all five ISO 3166-2:SL codes below. The five `admin_level=4` relations in the PBF agree
(measured). ISO's own record was **not checked** directly (HTTP 403). Keep ISO codes separate from HDX codes.
For example, North Western is `SL-NW`, source ID `SL05` and P-code `SLE.002`.

- Tested `SL`, `SL-E`, `SL-N`, `SL-NW`, `SL-S`, `SL-W` and the five bare suffixes against
  [STATE_CODES](../engine/address_search.py) and [NAMES](../packaging/state_maps.py). Neither 52-entry set
  contained any of them. The address parser already uses `nw` for a direction. Keep the full subdivision codes.
- `Lastbook-Map-SL.zip` and `addresses/SL.sqlite` would avoid those collisions. `SL` is absent from
  [the country table](../packaging/europe-countries.json). The two-capital address-index rules in
  [manifest.py](../engine/setup/manifest.py) and [install.py](../engine/setup/install.py) fit `SL` alone.
  Adding the country to Setup is a separate decision.

### Boxes

**Opened and measured.** [Sierra Leone - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-sle),
COD-AB version 01. HDX credits OCHA (SSL) revised by WFP, published by the World Food Programme through OCHA
Field Information Services Section (FISS). The source was last edited on 17 January 2023. The ADM1 file says
updated 18 December 2026. Its country edge was matched to FAO GAUL.

In the [GeoJSON ZIP](https://data.humdata.org/dataset/a4816317-a913-4619-b1e9-d89e21c056b4/resource/0b176d36-4148-4f8c-b8f1-93fdf282616d/download/sle_admin_boundaries.geojson.zip)
(SHA-256 `bf6a295e…4e022af0`), `sle_admin1.geojson` is 1,065,264 bytes (SHA-256 `304bdb1e…b6e9cf22`).
Take every vertex of every polygon, including islands, then the extrema in longitude and latitude. Widen by
0.15° on each side as in [build_packs.py](../packaging/build_packs.py), then round the lower edges down
and the upper edges up to 0.01°. Raw boxes here are displayed to six decimals. The JSON retains the source
precision and full digests.

| Code | Name | Parts | West, south, east, north | With 0.15° margin |
|---|---|---:|---|---|
| `SL` | Sierra Leone | 150 | -13.302072, 6.921616, -10.271683, 9.999974 | -13.46, 6.77, -10.12, 10.15 |
| `SL-E` | Eastern | 1 | -11.592258, 7.340972, -10.271683, 9.077827 | -11.75, 7.19, -10.12, 9.23 |
| `SL-NW` | North Western | 41 | -13.302072, 8.258829, -11.873194, 9.940181 | -13.46, 8.10, -11.72, 10.10 |
| `SL-N` | Northern | 1 | -12.647650, 8.236510, -10.573470, 9.999974 | -12.80, 8.08, -10.42, 10.15 |
| `SL-S` | Southern | 92 | -13.073666, 6.921616, -11.141867, 8.488802 | -13.23, 6.77, -10.99, 8.64 |
| `SL-W` | Western Area | 15 | -13.298530, 8.093162, -12.911892, 8.568568 | -13.45, 7.94, -12.76, 8.72 |

“Parts” counts outer polygons, summed across the five features for `SL`. There are no interior rings. The
separate `sle_admin0.geojson` has 146 parts and the same bounds. The [full geoBoundaries file](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/SLE/ADM1/geoBoundaries-SLE-ADM1.geojson)
(gbOpen `SLE-ADM1-38320839`, built 2 November 2026, SHA-256 `fbe538a5…6ffe8986`) has four features and
90 parts. Its extent is -13.309011, 6.923379, -10.270559, 9.999253. It gives the same padded national box.
The two sources share OCHA lineage. The older outline cannot supply `SL-NW`.

**Coast and borders.** [Bonthe is a town on Sherbro Island](https://sledp.gov.sl/wp-content/uploads/2022/12/Final_ESIA-Report_Bonthe_SLEDP_01082022_Fin.pdf#page=59)
(opened). Both trial points lie in Southern. The Banana islands point lies in the Western Area. Keep island
names even when their representative point falls in water. The *Turtle Islands* point is inside the box and
outside HDX ADM0. No separate overseas region or enclosed foreign territory was identified in these files.
The rectangle includes the Atlantic and parts of Guinea and Liberia. The [Office of National Security](https://ons.gov.sl/news/ons-hosts-ecowas-fact-finding-delegation-on-the-yenga-border-dispute)
describes the Yenga border dispute (opened via web reader, direct GET 403). These boxes express no position
on sovereignty.

### How much the boxes repeat

Count each stored point in every padded rectangle that contains it, including the edges. This measures the cost
of cutting by box. It does not assign a province to a settlement.

| Box | OSM places | OSM help points | GRID3 settlement points |
|---|---:|---:|---:|
| Eastern | 3,670 | 983 | 5,280 |
| North Western | 3,937 | 1,308 | 7,192 |
| Northern | 4,999 | 1,134 | 9,395 |
| Southern | 5,153 | 556 | 7,898 |
| Western Area | 1,113 | 642 | 1,136 |
| **Five boxes added up** | **18,872** | **4,623** | **30,901** |
| **One country box** | **9,449** | **2,546** | **15,998** |

The national margin keeps every trial row. Against the actual COD ADM0 geometry, 153 OSM places and 99 help
points fall outside (measured by point intersection). Differences in coastline, point placement and extract
coverage can all matter. Review those records before calling them domestic or discarding them.

## Sources, layer by layer

OSM means OpenStreetMap contributors via [Geofabrik's Sierra Leone download](https://download.geofabrik.de/africa/sierra-leone/index.html).
All proposed inputs below were accessible anonymously. Figures for raw tags count objects across the full
PBF, including nodes, ways and relations. One object can have several tags. Counts are evidence of mapped
features, with no assurance of completeness, service availability or water quality.

| Layer | US source today | Proposed source and publisher | Licence | Checked |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30 Public](https://registry.opendata.aws/copernicus-dem/), ESA / Airbus | WorldDEM-30 | opened, 23 public TIFF headers |
| Water (`water.sqlite`) | USGS NHD | OSM waterways and water areas | ODbL 1.0 | opened, 5,847 `waterway` and 1,586 `natural=water` |
| Dams and flood defences | USACE NID | OSM dams, reservoirs and dykes | ODbL 1.0 | opened, 6 `waterway=dam`, 29 `water=reservoir`, 0 `man_made=dyke`. National inventory not checked |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), ESA WorldCover consortium | CC BY 4.0 | opened, four public TIFF headers |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | OSM shapes and heights | ODbL 1.0 | opened, 841,047 objects with `building`, 57 also with `height`. Geometry quality not checked |
| Places (`places.sqlite`) | GNIS, Census gazetteers, OSM | OSM for the pilot, GRID3 names for comparison, WFP/OCHA for boxes | ODbL 1.0, CC BY 4.0, CC BY 3.0 IGO respectively | opened, measured below |
| Roads and base map | OSM | OSM | ODbL 1.0 | opened, 111,657 `highway` objects including non-road features. No routability check |
| Addresses (`addresses/SL.sqlite`) | Overture Maps | Defer. Sample OSM `addr:*` only | ODbL 1.0 for OSM | opened, no `SL` in Overture's coverage table |
| Points of interest (`poi` in `national.sqlite`) | OSM | OSM for the pilot, Ministry of Health and Sanitation / CIESIN via GRID3 for comparison | ODbL 1.0 and CC BY 4.0 respectively | opened, measured below |

**Raster downloads.** The [Copernicus collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
describes a surface model. Trees and roofs can affect relief. The portal uses registration. The public AWS
[tile list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) has 23 of the 25 one-degree cells
at N06–10, W010–014, omitting N06W013 and N06W014. [WorldCover on AWS](https://registry.opendata.aws/esa-worldcover-vito/index.html)
covers the box in four 3° tiles. Its 11 classes at 10 m include cropland, with no distinction between orchards,
vineyards and berries. Do not convert a cropland pixel to a food source.

Anonymous range requests for bytes 0–4095 returned HTTP 206 and TIFF headers for all 23 DEM and four WorldCover
tiles (opened). Full object sizes from `Content-Range` total 898,281,003 and 395,199,154 bytes respectively,
including neighbouring land. Pixel values and the size of clipped SQLite layers are **not checked**.

### What GRID3 adds to the place finder

The [GRID3 SLE - Settlement Names v1.0 item](https://www.arcgis.com/sharing/rest/content/items/ff8b35a55804402b86f9040f352b0a60?f=json),
[release notes](https://academiccommons.columbia.edu/doi/10.7916/ve3w-2h47/download) and [archive](https://doi.org/10.7916/bxa4-bv46)
were opened. CIESIN, Statistics Sierra Leone and the Ministry of Basic and Senior Secondary Education combined
census cartography, school data and local contributions. The notes describe cleaning punctuation and dropping
some same-name settlements within a section. Points over 250 m outside a settlement extent were inspected.
That rule gives no 250 m accuracy guarantee.

The public [layer](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/ArcGIS/rest/services/GRID3_SLE_settlement_names_v1_0/FeatureServer/0)
returned **15,998 points** in seven pages of 2,000 and one of 1,998, ordered by `OBJECTID`. The count query,
unique `OBJECTID`s and unique `grid3id`s agree. All have a name. The `long` and `lat` values match the WGS 84
point geometries, which occupy 15,986 distinct positions. The remaining fields are `country`, `iso`,
`district`, `settlement`, `alt_settlement`, `source` and `date`. There is no chiefdom, language or accuracy field.

- 11,053 distinct primary strings include 102 *Madina* rows and two *Freetown* rows, in Kono and Western Area
  Urban. Store the district with the display name and preserve `grid3id`.
- 1,119 rows carry a nonblank alternate spelling, for example *Belebu / Mbelebu* and *Maboka / Magboka*.
  Some contain punctuation, such as *Yankassa/Maruba*. Keep the original value alongside any search key.
- The row labels are StatsSL 2016 (15,284), MBSSE 2018 (632) and Premise 2023 (82). The notes describe the
  2015 census and 2019 school census. Keep the row dates as supplied.

**Position check.** Compare all GRID3 points with the 8,817 OSM cities, towns, villages and hamlets. Exclude
islands, suburbs and other place kinds. Case-fold and collapse whitespace, keeping punctuation and accents.
Of 11,051 normalized GRID3 primary names and 5,690 OSM names, 2,196 occur in both. For the 1,050 names
occurring exactly once on each side, great-circle separation has a median of 87 m. Of those pairs, 649 are
within 250 m, 767 within 1 km and 213 over 10 km apart. One pair exceeds 230 km. Even a name unique in both
files may refer to different villages. This selected sample measures agreement only.

Allow repeated names and count a GRID3 row once if any OSM point of the same name lies within 1 km.
That gives 2,617 primary matches and another 117 using the entire alternate field. The same OSM point can
answer more than once. Use these candidates for review, never as an automatic merge or a count of missing villages.

### Help points

The stored OSM rows include 132 hospitals, 242 clinics, 150 pharmacies, 73 police stations, 7 fire stations,
144 fuel points and 2 shelters. Of 2,546 rows, 1,433 lack names. Keep the 847 `drinking_water`, 125 `water_point`
and 32 `water_tank` rows separate. The [builder](../tools/build_places_region.py) filters shelters by type
and name. The extract has 37 `amenity=shelter` and 51 `amenity=ferry_terminal` objects. The builder has
no ferry-terminal or AED class. No `emergency=defibrillator` object was found. A national AED register and
the real-world status of any of these services were **not checked**.

The [GRID3 SLE - Health Facilities v1.0 item](https://www.arcgis.com/sharing/rest/content/items/122099ebee284caba6e1d68ae4496ba7?f=json),
[release](https://doi.org/10.7916/ag19-s334) and public GeoJSON were opened. Both CSV and service have 1,616 records
(72 HOSPITAL, 128 CLINIC, 315 CHC, 486 CHP, 615 MCHP). Of 1,561 positioned records, 78 use village centres.
The other 55 records have null geometry and zero coordinate attributes in the API. Reject those coordinates.
The [July 2023 notes](https://academiccommons.columbia.edu/doi/10.7916/514p-gz80/download) report 63 missing
locations and 30 unvalidated ones. The discrepancy is unresolved. A historical facility status cannot confirm
that someone can receive emergency care today. Keep this list separate from the OSM pilot.

## How addresses are written

The [UPU Sierra Leone sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/sleEn.pdf) (July 2002)
shows recipient, `7A Ross Road Cline`, `FREETOWN`, `SIERRA LEONE`, each on a separate line. The September 2025
table in [General Addressing Issues](https://www.upu.int/UPU/media/upu/documents/PostCode/General-Addressing-Issues.pdf#page=4)
lists Sierra Leone among countries that do not require a postcode (both opened). No national pattern was verified.
Leave the field optional and empty when unknown.

[SLIEPA's Business Service directory](https://www.sliepa.gov.sl/trade-information/business-service-directory/?cat=Energy) and
[Exporters in Sierra Leone](https://www.sliepa.gov.sl/export/exporters) (opened) show house letters,
floors, offices, sections and landmarks. Examples include *Hospital Road, Kortigbuma Section* in Bo and
*Old D.F.O Building opposite Kenema Law Court*. A single *00232* before Freetown in the directory does not
establish a postcode. Of 89 OSM `addr:postcode` objects, values include `321`, `000` and `00232`.
There are 2,614 `addr:housenumber` objects, 2,571 with `addr:street` too. Of those, 406 have an ASCII letter
in the number. Only one object in the extract has `addr:unit`. These observations cannot establish a national
numbering or sub-unit convention.

[Overture's December 2026 table](https://docs.overturemaps.org/guides/addresses/) lists 41 countries and no `SL`.
Its [attribution page](https://docs.overturemaps.org/attribution/) gives no Sierra Leone address source
(both opened, underlying Parquet **not checked**). [build_addresses.py](../tools/build_addresses.py) still
requires `country = 'US'` with a box, keeps five postcode characters and cuts the region to two letters.

### Names and searches

The [Ministry of Tourism and Cultural Affairs](https://tourism.gov.sl/history-of-sierra-leone/) and
[Kuma](https://kuma.dsti.gov.sl/research) (opened) describe English in administration, Krio as a common
language, and Mende and Temne among the languages in use. The [1985 Peace Corps Krio manual](https://www.sierra-leone.org/Books/1985_Peace_Corps_Krio_Manual.pdf)
uses *Salon* and *Fritohng* for Sierra Leone and Freetown (PDF pages 14 and 52, opened). These are historical
examples. Current local-language subdivision names were **not checked** with speakers. The HDX name fields
supply English only.

The PBF contains 620 objects with both `place` and `alt_name`. Across the whole extract, one road carries
`name=Malema` and `name:men=Misila`. No `name:kri` or `name:tem` was found. This says little about what
people speak. Preserve original names, language tags and spelling variants separately. The builder chooses
one name from Chinese variants, English, Russian, Spanish, French and Arabic for the detail, skipping
`alt_name` and these three local tags. For example, `Modia` is an alternate name for Lungi-Town in the PBF,
but its search result here is a different village.

**Measured at `2ec41fb`** by calling [address_search.py](../engine/address_search.py). The scratch data
had no address index. `find_addresses` returned no results. The table describes parsing, without claiming
that any house was located.

| Input | Observed behaviour |
|---|---|
| `7A Ross Road Cline, Freetown`, `32D Wilkinson Road` | Number-first queries keep `7A` and `32D`. `Road` becomes `rd`. A comma immediately after `7A` prevents the number-first match. |
| `12 Lumley beach road (opposite SOS)` | `opposite sos` remains in the words. There is no landmark field. |
| `64 Pademba Road, 2nd floor BSI offices` | The floor and office remain in the words. A synthetic leading `Flat 2, 12 Siaka Stevens Street, Freetown` takes the German reading with `flat 2` as street. |
| `Hospital Road, Kortigbuma Section` | Neither address order matches. |
| `12A Siaka Stevens Street, Freetown SL` | Synthetic example. `sl` stays in the words. A trailing five-digit token in a number-first query becomes a US ZIP. |
| `Tolokouré`, `Kriɔ`, `Mɛnde` | `normalize()` gives `tolokour`, `kri`, `m nde`. The last two inputs test the letters ɔ and ɛ. |

Only `us` (also the default for old indexes) and `de-1` are searched. A future index needs local handling of
letters, sections, landmarks and optional units. The place index uses SQLite FTS5 `unicode61`,
and `Tolokoure` found *Tolokouré* in the trial.

## Licences and attribution

**Opened** unless a gap is named. The JSON gives source links, exact notices and share-alike flags.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)** (OSM, share-alike). Display “© OpenStreetMap contributors”
  and make the [licence](https://www.openstreetmap.org/copyright) clear. Include the licence or link with
  the database and offer the derivative database or reconstructible changes under ODbL. The
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) cover maps, databases and search.
- **[CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode)** (HDX, no share-alike). The
  [package API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-sle) names this licence
  and reports `isopen: false`. The [licence list](https://data.humdata.org/api/3/action/license_list)
  marks conformance “not reviewed”. All four resource records and downloads (GDB, SHP, GeoJSON, XLSX)
  opened anonymously. No resource-level grant or conflicting notice was found. Rely on the explicit package
  terms for these boxes and recheck any replacement. Retain notices and link source and licence.
  No fixed sentence was found. Suggested credit is “Sierra Leone - Subnational Administrative Boundaries.
  OCHA Field Information Services Section (FISS). Source: OCHA (SSL) revised by WFP. Published by World
  Food Programme (WFP). ADM1 envelopes and margins calculated by Lastbook.”
- **geoBoundaries** names CC BY 3.0 IGO for this specific file. For the extent comparison, credit
  geoBoundaries, Government of Sierra Leone and OCHA ROWCA, with the
  [Runfola et al. citation](https://doi.org/10.1371/journal.pone.0231866).
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en)** (GRID3 names and health, ESA WorldCover, no share-alike).
  Carry the supplied credits below, source and licence links, copyright and disclaimer notices. Identify any
  changes. Replace the access date if using a later copy.
- **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode)** (share-alike). The [GRID3 catalogue map](https://www.arcgis.com/sharing/rest/content/items/c61a65ec337a4bbc89ce82abad30e86a/data?f=json)
  and public organisation searches yielded no separate SL ADM1 product. [Settlement Extents v3.0](https://www.arcgis.com/sharing/rest/content/items/d673d48d5ef04056935e8ae6da152a78?f=json)
  has 24,468 settlement polygons in the queried layer. These describe built-up areas. Its share-alike
  licence is separate from the names licence. Exclude it.
- **Not usable as found.** No bulk reuse licence was verified for SLIEPA's directories. Use them only
  to understand how addresses are written.

**GRID3 names.** The item prints the version as “v1. 0” in its citation.

> Center for International Earth Science Information Network (CIESIN), Columbia University, Statistics Sierra Leone, and Sierra Leone Ministry of Basic and Senior Secondary Education. 2023. GRID3 SLE - Settlement Names v1. 0. New York: Geo-Referenced Infrastructure and Demographic Data for Development (GRID3). https://doi.org/10.7916/bxa4-bv46. Accessed 29 December 2026
>
> Copyright 2023. The Trustees of Columbia University in the City of New York.

**GRID3 health.**

> Sierra Leone Ministry of Health and Sanitation (MoHS) and Center for International Earth Science Information Network (CIESIN), Columbia University. 2023. Sierra Leone National Health Facilities Dataset Version 01. Palisades, NY: Geo-Referenced Infrastructure and Demographic Data for Development (GRID3). https://doi.org/10.7916/ag19-s334. Accessed 29 December 2026
>
> Copyright 2023. Sierra Leone Ministry of Health and Sanitation (MoHS) and Trustees of Columbia University in the City of New York.

**[WorldCover 2021](https://doi.org/10.5281/zenodo.7254221)** (Zanaga et al., 2022). Use the map credit

> © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium

**[Copernicus WorldDEM-30](https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf#page=23)**
(Article 6, no share-alike). For modified relief tiles use

> produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

For an unchanged copy use

> © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

In either case pass the duties on, avoid implying endorsement and include

> The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30

## Suggested first pilot build

Build **`SL` places and help points from one dated OSM extract**. Use COD for extent checks. Keep GRID3 as a
separate comparison so the first builder can reproduce these counts with a single input database licence.

1. Pin [`sierra-leone-261228.osm.pbf`](https://download.geofabrik.de/africa/sierra-leone/sierra-leone-261228.osm.pbf),
   46,377,446 bytes, data through 28 December 2026 21:21:02 UTC, SHA-256
   `64d4c879cbb3fbc07dc2fda3a0373b96b6f29b2158a398948d1a711ede65bb63`. Check both the COD archive and
   member hashes in `bbox_source`. Record the timestamp, bytes and digests before each build.
2. Run [build_places_region.py](../tools/build_places_region.py) with the whole PBF, `--region "Sierra Leone"`
   and `--out` pointing to a new, empty directory. No `--bbox` was needed. Count committed rows and run
   `PRAGMA integrity_check` on both databases. The builder reported 9,450 place candidates. Its unique key
   on `name,kind,lat,lon` and `INSERT OR IGNORE` left 9,449 stored rows.
3. Stage the POIs in a compatible map database and exercise the reader before packaging. Preserve the source
   and credit in the build record. Never point a trial at the shared map.

| Raw output | Stored rows | Bytes | Integrity |
|---|---:|---:|---|
| `places.sqlite` | 9,449 places plus the search index | 1,626,112 | ok |
| `national.sqlite` | 2,546 help points plus builder metadata | 286,720 | ok |
| **Total** | | **1,912,832** | |

**Reader check.** With both raw outputs in a scratch data folder, [server.places](../server.py) returned
Freetown, Port Loko and Bonthe. Bo, Kenema, Makeni, Koidu, Lungi, Waterloo and Sherbro Island raised
`no such table: feat_idx`. Ranking exact matches below town rank looks for nearby map features. The regional
builder's `national.sqlite` has `poi` and `build_meta` only.

The same queries ran with the place index alone and again with the POI rows copied into a separate database
using [MAP_SCHEMA](../tools/build_map.py). The latter was 151,552 bytes with empty `feat`, `feat_idx` and
`meta`. `map_contents()` listed 19 classes and `pins()` returned hospital clusters. This checks compatibility
for these calls only. A complete map, the installed app and the visibility of each class were **not checked**.

Keep *Bo* (eight exact OSM rows, city first) and *Lungi* (a village first, use *Lungi-Town* for the town)
as ambiguity tests. *Bonthe* and *Sherbro Island* resolve separately. With the combined query
*Bonthe / Sherbro Island*, no row matched all words. The server dropped a word and returned the island.

Budget about **2 MiB uncompressed** for the two raw databases at this snapshot. Defer a street map,
address indexes, GRID3 imports, AED and ferry classes, terrain, water, crops, buildings, Setup and publication.
The trial gives no size estimate for a complete map.
