# Detailed maps for the Democratic Republic of the Congo: a proposal

This is a proposal for discussion. It follows [REGIONS.md](REGIONS.md), [the Netherlands](REGIONS-NL.md)
and [the UAE](REGIONS-AE.md) in answering the questions in [MAPS.md](MAPS.md). No decision has been made.
No code reads [regions-cd-proposed.json](regions-cd-proposed.json). Nothing here changes the app or a build,
and nothing here ships.

**How things were checked.** On 29 December 2026 UTC an AI assistant read the publishers' pages and public
endpoints without a login or API key and ran the repository's tools at `2ec41fb`. **Opened** means a page,
file, licence or specified sample was read. **Search only** means a result was visible but the page could
not be read. **Not checked** identifies the missing test or evidence. **Measured** figures come from the
downloads, live counts or local tests. A successful range request only tests the bytes specified.

- **Share the place finder and help points across the country.** They take 3.60 MiB together in the trial.
  Save provincial cuts for heavier layers such as terrain and buildings.
- **A rectangle is a poor way to assign a settlement.** The 26 padded boxes include 91,713 of GRID3's
  136,755 points more than once.
- **GRID3 is worth a separate import.** It has 110,048 village records alone, but also avenues, camps
  and blocks. Its settlement file carries a third-party notice for IPIS.
- **There is a seven-digit postal standard.** The Universal Postal Union gives examples for urban and
  rural delivery. How often people use it and whether a directory can be redistributed remain open.

## What a region is

The [Constitution, articles 1–2](https://presidence.cd/uploads/files/Constitution%20de%20la%20RDC%20%202011.pdf) gives Kinshasa provincial status alongside 25 provinces.
These 26 units would be the detailed map regions. DR Congo straddles the equator and covers 2,345,409 km²
according to the [Ministry of Health's national plan, §2.1](https://anicns.gouv.cd/restapi/uploads/documents/pnds_2019_2022.pdf) (both opened).
The country box before padding spans 19.08° of longitude and 18.85° of latitude.

The padded national rectangle touches 400 one-degree elevation cells and Kinshasa’s touches nine.
The WorldCover grid uses three-degree cells. The two boxes touch 49 and two cells respectively. Fetch by box, then assign
features by a reliable province field or by geometry and keep stable IDs for any deliberate edge overlap.
A common `CD` search file lets someone find a place across a provincial border without installing the next
province's detailed terrain. Full map sizes are **not checked**.

### Codes

Use `CD` for the country and the full ISO 3166-2:CD identifiers below. The [UK PCGN factfile](https://assets.publishing.service.gov.uk/media/65a66847867cd8000d5ae933/Democratic_Republic_of_Congo_Toponymic_Factfile.pdf)
and [Slovak geographical authority's table](https://www.gku.sk/files/sk/slovensky/ugkk/geodezia-kartografia/standardizacia-geografickeho-nazvoslovia/nazvy-statov/konzska-demokraticka-republika.pdf) agree on the 26 codes, as do `shapeISO` in the boundary
file and the OSM province relations (opened). ISO's own table was **not checked** behind an HTTP 403 challenge.

I compared `CD`, all 26 full IDs and all 26 suffixes separately with both `STATE_CODES` in
[engine/address_search.py](../engine/address_search.py) and `NAMES` in
[packaging/state_maps.py](../packaging/state_maps.py). Each has 52 entries. Neither `CD` nor any full ID
collides. Exactly four suffixes collide in both.

| Province | Unsafe alone | Already used for |
|---|---|---|
| Kasaï | `KS` | Kansas |
| Maniema | `MA` | Massachusetts |
| Mai-Ndombe | `MN` | Minnesota |
| Mongala | `MO` | Missouri |

`SK` is clear in both US lists. Still use `CD-SK` for Sud-Kivu. Setup accepts hyphenated map IDs but
[manifest.py](../engine/setup/manifest.py) restricts address IDs to two capitals and
[install.py](../engine/setup/install.py) carries over only matching address filenames. A future
`addresses/CD-MO.sqlite` would need both rules widened. A bare `MO.sqlite` would select Missouri.

### Boxes

The [geoBoundaries](https://www.geoboundaries.org/) [gbOpen COD ADM1 record](https://www.geoboundaries.org/api/current/gbOpen/COD/ADM1/)
names OpenStreetMap via Wambacher, ODbL 1.0, reference year 2017, source update 19 January 2023
and build 6 November 2026 (opened). Its [GeoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/COD/ADM1/geoBoundaries-COD-ADM1.geojson) is 5,291,826 bytes,
SHA-256 `10bfee8f…7009520b`. The JSON gives the full digest and unrounded extrema.

For each `shapeISO` take every vertex of every polygon in longitude, latitude order. Subtract 0.15°
from west and south and add it to east and north, the `map_sets.state` margin in
[build_packs.py](../packaging/build_packs.py). Round outwards to 0.01° only after padding.
Raw values below are shown to five decimals. Parts count polygons in the input, before any union.

| Code | Name | Parts | Box (west, south, east, north) | Box with 0.15° margin |
|---|---|---:|---|---|
| `CD` | Whole country | 40 | 12.20099, -13.45904, 31.27742, 5.39200 | 12.05, -13.61, 31.43, 5.55 |
| `CD-BC` | Kongo-Central | 14 | 12.20099, -6.02571, 16.26751, -4.27824 | 12.05, -6.18, 16.42, -4.12 |
| `CD-BU` | Bas-Uélé | 1 | 22.43340, 1.93821, 27.70210, 5.39200 | 22.28, 1.78, 27.86, 5.55 |
| `CD-EQ` | Équateur | 1 | 16.52807, -2.00056, 20.78176, 2.12641 | 16.37, -2.16, 20.94, 2.28 |
| `CD-HK` | Haut-Katanga | 1 | 25.48682, -13.45904, 29.81479, -7.58031 | 25.33, -13.61, 29.97, -7.43 |
| `CD-HL` | Haut-Lomami | 1 | 23.62657, -10.03467, 27.86413, -6.15989 | 23.47, -10.19, 28.02, -6.00 |
| `CD-HU` | Haut-Uélé | 1 | 26.86977, 1.46985, 30.57878, 5.20952 | 26.71, 1.31, 30.73, 5.36 |
| `CD-IT` | Ituri | 1 | 27.38827, 0.58270, 31.27742, 3.68346 | 27.23, 0.43, 31.43, 3.84 |
| `CD-KC` | Kasaï-Central | 1 | 21.40616, -7.91874, 23.76403, -4.20187 | 21.25, -8.07, 23.92, -4.05 |
| `CD-KE` | Kasaï-Oriental | 1 | 22.93246, -6.78177, 24.17584, -5.63666 | 22.78, -6.94, 24.33, -5.48 |
| `CD-KG` | Kwango | 1 | 16.09596, -8.13104, 19.97523, -4.28993 | 15.94, -8.29, 20.13, -4.13 |
| `CD-KL` | Kwilu | 1 | 16.47907, -6.40112, 20.20513, -3.22041 | 16.32, -6.56, 20.36, -3.07 |
| `CD-KN` | Kinshasa | 1 | 15.12822, -5.03254, 16.53407, -3.92761 | 14.97, -5.19, 16.69, -3.77 |
| `CD-KS` | Kasaï | 1 | 19.67378, -7.28333, 22.53856, -2.46455 | 19.52, -7.44, 22.69, -2.31 |
| `CD-LO` | Lomami | 1 | 23.01522, -7.99703, 26.27826, -4.81365 | 22.86, -8.15, 26.43, -4.66 |
| `CD-LU` | Lualaba | 1 | 21.75154, -11.70829, 27.15004, -7.65759 | 21.60, -11.86, 27.31, -7.50 |
| `CD-MA` | Maniema | 1 | 24.47079, -5.00000, 28.79982, 0.00952 | 24.32, -5.15, 28.95, 0.16 |
| `CD-MN` | Mai-Ndombe | 1 | 15.89472, -4.38270, 21.00530, -0.73528 | 15.74, -4.54, 21.16, -0.58 |
| `CD-MO` | Mongala | 1 | 19.20853, 0.72562, 23.57961, 3.33333 | 19.05, 0.57, 23.73, 3.49 |
| `CD-NK` | Nord-Kivu | 1 | 27.20624, -2.06577, 29.98725, 0.96417 | 27.05, -2.22, 30.14, 1.12 |
| `CD-NU` | Nord-Ubangi | 1 | 19.01593, 2.88427, 23.51568, 5.15063 | 18.86, 2.73, 23.67, 5.31 |
| `CD-SA` | Sankuru | 1 | 21.70058, -5.85735, 25.11675, -1.69391 | 21.55, -6.01, 25.27, -1.54 |
| `CD-SK` | Sud-Kivu | 1 | 26.81065, -5.01032, 29.26450, -1.58369 | 26.66, -5.17, 29.42, -1.43 |
| `CD-SU` | Sud-Ubangi | 1 | 18.07194, 1.88433, 20.90643, 4.77484 | 17.92, 1.73, 21.06, 4.93 |
| `CD-TA` | Tanganyika | 2 | 25.94147, -8.39556, 30.59375, -4.99995 | 25.79, -8.55, 30.75, -4.84 |
| `CD-TO` | Tshopo | 1 | 22.26073, -1.98102, 28.18235, 2.39990 | 22.11, -2.14, 28.34, 2.55 |
| `CD-TU` | Tshuapa | 1 | 19.46000, -2.66879, 24.41239, 1.76262 | 19.30, -2.82, 24.57, 1.92 |

- **Separate pieces.** Kongo-Central has 13 small additional polygons along the lower Congo near the
  Atlantic. The second Tanganyika polygon is about 7.8 km² near 29.41° E, 5.65° S. The other 24 units
  are single polygons. There are no interior rings or separate overseas units in the file. The coastal
  strip lies between Angola's Cabinda and the rest of Angola. Kinshasa's box reaches across the Congo
  River towards Brazzaville in the Republic of the Congo (`CG`). A box does not decide a border.
- **Cross-checks.** The [Natural Earth 1:10m countries file](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip) v5.1.1 gives
  `12.21054, -13.45835, 31.28045, 5.37528`, within 0.017° on each side. Its [project README](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/README.md)
  says public domain (opened, separate terms page search only). The HDX national feature and the extent
  of its 26 ADM1 features both give `12.19566, -13.45568, 31.31180, 5.39233`, about 0.0344° farther east.
  These are comparisons of file extents, with no position taken on territorial claims.

### What the boxes include

Of 325 possible pairs, 66 have positive-area overlap before padding and 71 after it. Padded rectangles
cover 238.6662 square degrees together, but adding their areas gives 421.3015. The single country
rectangle covers 371.3208. These are angular areas, useful for comparing grid cuts only.

The table counts each point once in every inclusive rectangle containing its longitude and latitude.
GRID3's `province` is the health system's assignment. For OSM, “Input rows” counts the entire
Geofabrik extract, which can include features beyond the outline.

| Source (measured) | Input rows | Sum over raw boxes | Sum over padded boxes |
|---|---:|---:|---:|
| GRID3 settlement names v10 | 136,755 | 231,065 | 262,681 |
| GRID3 health facilities v10 | 37,836 | 65,658 | 74,558 |
| OSM places | 18,033 | 29,507 | 33,802 |
| OSM help points | 7,780 | 11,355 | 12,344 |

The raw boxes miss 149 GRID3 settlements and 27 health points **in their assigned provinces**. The padded
boxes miss none of those GRID3 assignments, but some records fall in five boxes. In the OSM trial,
27 places and one help point fall outside every padded province box.

Kinshasa's padded box holds all 11,329 of its GRID3 settlement records and 1,200 others. It includes all 5,025 of its health points
and 163 from other provinces. Kongo-Central picks up 11,332 other settlements, more than its own 9,981.
The JSON gives counts and OSM boundary relation IDs by province.

### Which provincial boundary to use

[HDX's Democratic Republic of the Congo - Subnational Administrative Boundaries](https://data.humdata.org/dataset/cod-ab-cod)
(`cod-ab-cod`, opened) is a useful second outline. OCHA describes aggregating GRID3 and ministry
health areas modified with WHO. The ministry is the Ministère de la Santé Publique, Hygiène et
Prévention (MSPHP). The [catalogue API](https://data.humdata.org/api/3/action/package_show?id=cod-ab-cod) lists 165 territories/cities,
519 health zones and 9,566 health areas below the provinces. These are operational layers.
The [GRID3 Health Areas v10 service](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/GRID3_COD_health_areas_v10_0/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) returned 9,808 features. The two counts describe different releases.

- The [GeoJSON ZIP](https://data.humdata.org/dataset/f42132b9-8cc6-4201-b020-9259c56e8868/resource/0dca496f-edc0-4f84-a1f4-6365a06c6bd4/download/cod_admin_boundaries.geojson.zip) contained 26 ADM1 features in 34 pieces, updated 18 December 2026.
  Kinshasa carries `adm1_pcode=COD.001` and `adm1_srcid=CD10`. Neither is the ISO ID.
  The catalogue distinguishes an outline omitting border lakes from a 2019 outline including portions
  of Tanganyika, Mweru, Albert and Edward. No separate `_em` files were in this ZIP.
- **Permission unresolved.** The package declares [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/legalcode.en), but its caveat says CC BY 4.0
  with credit to CIESIN, Columbia University, MSPHP and GRID3. All four resource pages and API records
  were opened. None supplies a separate licence. The GeoJSON and XLSX were downloaded, the geodatabase
  and shapefile ZIPs sampled by range. The site footer gives no resource-specific clearance.
  [GRID3 Health Areas v10](https://doi.org/10.7916/fj5e-7e62) also retains IPIS terms on derived portions. Whether these pass
  through to a particular HDX file is **not checked**. Treat all four as **not usable as found** for
  redistribution pending clarification. Use geoBoundaries for the proposed boxes.

## Sources, layer by layer

All entries marked **opened** include the applicable terms or identify a gap. Access below means
anonymous build-time access. The [JSON](regions-cd-proposed.json) gives the endpoints, exact notices,
source dates and limits of each sample. No running app would contact these services.

| Layer | US source today | Proposed source and publisher | Licence | Checked and access |
|---|---|---|---|---|
| Terrain (`terrain.sqlite`) | USGS 3DEP | [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), ESA / Airbus | WorldDEM-30 | opened AWS list and TIFF header, free instance. Data Space requires registration |
| Water (`water.sqlite`) | USGS NHD | [OSM via Geofabrik](https://download.geofabrik.de/africa/congo-democratic-republic/index.html), rivers and water areas | ODbL 1.0 | opened full PBF, 19,581 `waterway=river` objects |
| Dams and flood defences | USACE NID | OSM contributors, dams, reservoirs, weirs and embankments | ODbL 1.0 | opened PBF, 97 `waterway=dam`, 995 `water=reservoir`, 20 weirs and 13 `man_made=embankment` |
| Crops (`crops.sqlite`) | USDA Cropland Data Layer | [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access), consortium, 10 m | CC BY 4.0 | opened AWS grid and TIFF header, land cover only |
| Buildings (`buildings.sqlite`) | Microsoft US footprints, OSM heights | [Microsoft Global ML Building Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints), or [Overture buildings](https://docs.overturemaps.org/guides/buildings/) and OSM heights | direct CDLA Permissive 2.0, Overture and OSM ODbL 1.0 | opened index and two full Microsoft files, Overture listing and global Parquet header |
| Places (`places.sqlite`) | USGS GNIS, Census gazetteers, OSM | OSM first, then [GRID3 Settlement Names v10](https://doi.org/10.7916/2kr0-v024), CIESIN, MSPHP and GRID3 | ODbL, separately CC BY 4.0 with ODC-By 1.0 for IPIS | opened PBF, service and GeoPackages |
| Roads and base map | OSM | OSM contributors, [GRID3 Roads v1](https://doi.org/10.7916/00gb-e164) by CIESIN for comparison | ODbL, separately CC BY-SA 4.0 | opened PBF, GRID3 count and sample |
| Addresses (`addresses/<code>.sqlite`) | Overture addresses | [Overture Maps Foundation](https://docs.overturemaps.org/guides/addresses/) lists no CD source. OSM `addr:*` for study only | no CD Overture licence inferred, OSM ODbL | opened guide, attribution list, global Parquet header and PBF |
| Help points (`poi` in `national.sqlite`) | OSM | OSM, later [GRID3 Health Facilities v10](https://doi.org/10.7916/az7c-5076), CIESIN, MSPHP and GRID3 | ODbL, separately CC BY 4.0 | opened PBF, service and GeoPackages |

- **Terrain and crops.** The [AWS DEM list](https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt) contains 397 of the 400 cells. The three
  absent cells (`S09`, `S11`, `S12` at `E012`) fall outside the province polygons. The surface model
  includes forest canopy and buildings. The [WorldCover grid](https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/esa_worldcover_grid.geojson) lists all 49 cells.
  HTTP 206 reads of the first 4,096 bytes at `S05 E015` and `S06E015` respectively verified TIFF headers.
  Pixel completeness is **not checked**. Cropland cannot identify the US orchard, vine and berry classes.
- **Rivers and roads.** Tag totals count objects, including separate pieces of a river. No national
  engineering register or assessment of flood protection was verified. A water polygon says nothing
  about potability. The GRID3 road service returned 1,862,226 features. Its publisher warns that filtering
  for settlement access can leave disconnected pieces and miss roads to isolated settlements. Keep it
  out of the OSM database.
- **Buildings.** Microsoft's [12 November index](https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv) has 396 `CongoDRC` and 112
  `DemocraticRepublicoftheCongo` entries, sharing 91 tile keys. Exclude `RepublicoftheCongo`.
  Both DRC files for `300012101` were opened, with 12,352 and 7,173 features respectively and no
  identical coordinate arrays across the two. That does not rule out overlapping footprints.
  [Overture's attribution list](https://docs.overturemaps.org/attribution/) names Microsoft under ODbL. Keep the two delivery routes
  separate and use the terms of the chosen release. No CD building count was taken from Overture.

### Settlement names and provenance

The [GRID3 metadata](https://www.arcgis.com/sharing/rest/content/items/40854ce3cb21438fb456e2874e835e3e/info/metadata/metadata.xml) identifies the IPIS exception.
The [live count](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/ArcGIS/rest/services/GRID3_COD_settlement_names_v10_0/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) and national
[GeoPackage](https://academiccommons.columbia.edu/doi/10.7916/sa4e-mq04/download) both give **136,755** rows.
The file has as many distinct `grid3id` values. The previous services returned 128,236 for v9
and 127,942 for v8. The [release notes](https://academiccommons.columbia.edu/doi/10.7916/50d8-wz51/download) are dated 18 December 2026.

The OSM trial gives **18,033** place rows, including 14,373 villages. Subtracting the totals cannot
measure missing villages. GRID3 includes 110,048 `Village`, 7,940 `Campement`, 6,460 `Avenue` and 2,916 `Bloc` records.
It has 85,659 distinct `localite` strings and 3,223 non-null `localite_alt` fields.
OSM includes named islands, neighbourhoods and other features. Check type, province, aliases and
coordinates as well as spelling before matching records. Test a separate GRID3 index first. Preserve the source ID and keep
uncertain matches distinct. The publisher notes limited inputs for Boko, Kenge and Kimbao in Kwango
and uneven access for collection in the Kivus.

Three settlement records have `source_acronym=IPIS` and `sourceid=IPIS_001`, all in Nord-Kivu.
The release notes (pp. 14, 16, 23) identify IPIS *Mines Curated Data* for 2009–2021, accessed on 14 August
2026. A row date of 2026 can reflect an edit. Carry `grid3id`, `source_acronym`, `sourceid`, `date`
and the original province through any conversion. Three explicit tags cannot exclude indirect inputs.
Preserve the IPIS notice for the integrated dataset.

### Help points

The [health service count](https://services3.arcgis.com/BU6Aadhn6tbBEdyk/arcgis/rest/services/GRID3_COD_health_facilities_v10_0/FeatureServer/0/query?where=1%3D1&returnCountOnly=true&f=json) and [GeoPackage](https://academiccommons.columbia.edu/doi/10.7916/nwbb-rq39/download) agree on 37,836 records.
For both point products the service totals match the files in all 26 provinces. The separate Kinshasa
downloads match the national files' Kinshasa IDs. The [health metadata](https://www.arcgis.com/sharing/rest/content/items/13407cb0b380400cb9ef283d196d85bd/info/metadata/metadata.xml) gives CC BY 4.0.
The shared bibliography mentions IPIS, but neither a health licence exception nor IPIS source tags
were found in this product.

Of those records, 305 are health zone offices and 154 lack a type. The [release notes](https://academiccommons.columbia.edu/doi/10.7916/tsd9-7k65/download)
warn of errors exceeding a kilometre in some positions. The publisher reports fewer than half of
Kongo-Central's DHIS2 facilities geolocated and some inputs as old as 2018. Check type, age, access and
duplicates before adding pins. A point cannot confirm a facility is open or provides emergency care.

The trial retained 7,780 OSM help points, including 632 hospitals, 1,041 clinics, 528 pharmacies,
230 police stations, seven fire stations and 1,340 drinking-water points. Of all help points, 980 lacked names.
There were **zero** `emergency=defibrillator` tags across nodes, ways and relations in this extract.
[The regional builder](../tools/build_places_region.py) also lacks an AED class. Neither observation
establishes how many devices exist. An open national AED register and emergency numbers were **not checked**.
Keep water tanks separate from drinking water and do not treat every mapped shelter as an evacuation site.

## How addresses are written

The UPU's [Congo (Dem. Rep.)](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/codEn.pdf) and [French sheet](https://www.upu.int/UPU/media/upu/PostalEntitiesFiles/addressingUnit/codFr.pdf) (September 2022, opened)
show **seven digits before the locality**. Read `1003071` as `10 03 07 1`, for province, ville/commune,
secteur/quartier and delivery zone or post office. Write it without spaces. Store it as optional text.
The [postal operator's announcement](https://scpt.cd/web/page/3/) was **search only**. A usable national directory and uptake were
**not checked**. The official format is enough to rule out assuming a five-digit ZIP or no postcode.

- **Urban.** Recipient, avenue and premises, optional quartier, commune, code plus province, country.
  The UPU gives `Avenue de la Poste N°1`, `COM LIMETE` and `1004131 KINSHASA`. It also shows a number
  before the boulevard and a building name. [Masina's municipal procedure](https://servicepublic.gouv.cd/service/7790) (opened)
  ties parcel numbering to a commune, quartier and avenue. Keep the parcel number, any letter,
  building and unit distinct. No uniform suffix or apartment syntax was verified.
- **Rural.** Village, secteur, territoire, then code and province, for example `3202011 KWILU`.
  Keep a `B.P.` box or poste restante separate from a premises location.
- **Coverage.** Overture's December guide lists 41 address jurisdictions without CD. No country scan
  of the global Parquet files was made. Of 9,699 OSM objects with house numbers, 4,248 also had a street
  and just 70 had both plus a postcode. Of the 4,248, at least 2,886 name Kinshasa as city, 188 have a
  letter in the number and none has `addr:unit`. Of 243 postcode tags in the extract, 141 read `00243`.
  These tags are too concentrated in the capital to estimate national coverage.
- **Names.** French is official. Kikongo, Lingala, Swahili and Tshiluba are national languages.
  Kinshasa's OSM relation gives `Kinsasa`, `Kinsásá`, `Kinshasa` and `Cìnsansà` respectively.
  The JSON records observed name tags where present. These need local review, especially older names
  such as `Lulua` on Kasaï-Central. Preserve display forms, accents, hyphens and name variants in separate
  alias fields. The builder takes one alternate in Chinese, English, Russian, Spanish, French or Arabic
  priority order. It never asks for `name:kg`, `name:ln`, `name:sw` or `name:lua`.

**Measured at `2ec41fb`.** Calls to [address_search.py](../engine/address_search.py) gave these results.
The letter and slash examples are synthetic tests.

| Input | Result |
|---|---|
| `1004131 KINSHASA` | US number-first query. The postcode becomes the house number. |
| `Avenue de la Poste N°1, COM LIMETE, 1004131 KINSHASA` | Fails the US test. `_parts_de` selects `1004131` as the house number. |
| `95, Blvd du 30 juin, Building INSS` | The comma prevents US detection. German parsing takes `30` as the number. |
| `12B Avenue de la Poste` and `12/B Avenue de la Poste` | The first passes `is_address_query`. The slash prevents the second from passing. |
| `1 Avenue de la Poste CD-MO` | `MO` is Missouri and `cd` remains among the street words. |
| `Équateur`, `Kasaï`, `Avenue de la Révolution`, `Mbuji-Mayi` | `normalize` gives `quateur`, `kasa`, `ave de la r volution` and `mbuji mayi`. |

Two synthetic one-row `addresses/CD-KN.sqlite` fixtures differed only in `meta.norm`.
`find_addresses` found `1 Avenue de la Poste Kinshasa` with `us` and returned nothing with an invented
`cd-1`. Adding `1004131` after the street instead of the city gave no hit in either. The engine knows
`us` and `de-1`. [build_addresses.py](../tools/build_addresses.py) keeps `country = 'US'` even with
a box, cuts postcodes to five characters and regions to two. Any CD index needs its own parsing and
normalisation tests, including fallback to place lookup for a postcode and town.

## Licences and attribution

The following pages and licence texts were **opened**. Keep the credits available offline.
The JSON pairs the exact dataset citations with their permanent links and records the notice for
unmodified terrain as well. These are build requirements to review before combining databases.

- **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), share-alike.** Show [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and identify
  ODbL. Keep the licence or URI and notices with the database and documentation. For a publicly used
  derivative database, apply ODbL and offer the database or complete changes under section 4.6. Follow the
  [OSMF guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). Credit [geoBoundaries](https://www.geoboundaries.org/) in credits or help, printing
  the full URL offline. For Overture buildings its example is “© OpenStreetMap contributors, Overture Maps
  Foundation.” Include applicable input credits as well.
- **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode), no share-alike.** Keep supplied creator, copyright, licence and disclaimer
  notices, link to source and terms and identify modifications including previous changes. Credit the
  GRID3 products separately, using their citations and “Copyright 2026. The Trustees of Columbia University in the City of New York.”
  For example, the settlement citation is “Center for Integrated Earth System Information (CIESIN), Columbia University, Ministère de la Santé Publique, Hygiène et Prévention, Democratic Republic of the Congo, and GRID3. 2026. GRID3 COD - Settlement Names v10.0. New York: Columbia University. https://doi.org/10.7916/2kr0-v024. Accessed 29 December 2026.”
- **IPIS exception, [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/).** The settlement metadata says “Users of this integrated dataset must preserve attribution to IPIS Research for the portions derived from IPIS data.”
  [IPIS](https://ipisresearch.be/home/maps-data/open-data/) asks for “Source: IPIS – International Peace Information Service vzw”. A produced-work notice following section 4.3 is
  “Contains information from IPIS Research Open Data which is made available under the ODC Attribution License.” Link the database and licence, or print both URLs. Keep notices and the licence
  or URI with both database and documentation. Convey the database and derivatives on those terms
  without further restrictions. There is no ODbL-style obligation to offer a change file.
  A separate GRID3 store would keep these obligations visible.
- **[GRID3 Roads, CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode), share-alike.** Retain credit and notices, mark changes,
  link the licence and keep adaptations on the same terms as the publisher specifies.
- **[Copernicus WorldDEM-30](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf), free GLO-30-F instance.** For modified terrain use
  “produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved”. Include “The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30” and pass those obligations on. No endorsement or
  general share-alike requirement.
- **WorldCover 2021, CC BY 4.0.** The requested map credit is “© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium”.
- **[CDLA Permissive 2.0](https://cdla.dev/permissive-2-0/), direct Microsoft files.** Make the agreement text available
  with shared data, including modifications. No fixed credit or share-alike.
- **HDX COD-AB.** CC BY 3.0 IGO has no share-alike. The package and source notices do not resolve
  the rights of each resource. Keep it out of the build.

## What the sizing trial showed

The [dated Geofabrik download](https://download.geofabrik.de/africa/congo-democratic-republic/congo-democratic-republic-261228.osm.pbf) (opened) holds data through 28 December 2026,
21:21:02 UTC. Its 419,641,383 bytes matched the published MD5. SHA-256 is
`b4a8d37caa3bbd0ab4383c3164fa4fc5ddf7452d18bfec5c561800b98ddb7068`.

I ran [tools/build_places_region.py](../tools/build_places_region.py) twice on that same file with
Python 3.13.13, pyosmium 4.4.0 and SQLite 3.50.4. Each run had a fresh separate `--out` directory.
`--region CD` used no box. `--region CD-KN` used `--bbox=14.97,-5.19,16.69,-3.77`.
These are stored rows and closed SQLite files, before packaging.

| Run | Places | `places.sqlite` bytes | Help points | `national.sqlite` bytes | Combined bytes |
|---|---:|---:|---:|---:|---:|
| `CD` | 18,033 | 2,854,912 | 7,780 | 921,600 | 3,776,512 |
| `CD-KN` | 315 | 98,304 | 2,449 | 303,104 | 401,408 |

All four databases passed `PRAGMA integrity_check`. The JSON includes their hashes and class counts.
The uncut run reported 18,052 places and 8,093 help points before duplicate suppression by
`INSERT OR IGNORE`. The Kinshasa run reported 315 places and 2,454 help points before that step. Its stored
rows matched the national selection by name, type and coordinates inside the box. With the national FTS5 index and a prefix per word, the first SQL hit
by rank and BM25 was the city for Kinshasa, Lubumbashi, Mbuji-Mayi, Kisangani, Goma, Bukavu, Matadi and
Kananga. `Mbuji Mayi` also worked. `Mbujimayi` instead found a village. `Kinsásá`, `Kinsasa` and `Cìnsansà`
returned nothing. Only 102 national place rows had a distinct alternate in the detail field.
These were direct full-text tests. The installed app and its final ranking were **not checked**.

In the uncut extract, 758 places and 573 help points fall outside all 26 polygons. This is a stricter
test than checking whether a row lies inside a padded rectangle.
Of the Kinshasa box results, 275 places and 2,437 help points intersect the Kinshasa polygon.
This test uses the same geoBoundaries polygons as the table. A point outside one outline can reflect
coverage across a border, different survey dates or an area represented by its centroid. Review such rows before
describing the file as province-only.

## Suggested first pilot build

Start with a **country-wide `CD` place finder and help-point build**. The measured output is
3.60 MiB and uses one data source. It avoids duplicating search rows across 26 downloads.
Keep `CD-KN` (392 KiB) as the smaller regression case and the first candidate for detailed streets.

1. Pin the dated PBF and SHA-256 above. For the Kinshasa comparison also pin the ADM1 file and full
   `bbox_source.sha256` in the JSON. Fail on changed bytes. Record tool versions, options, credits
   and per-file digests alongside the outputs.
2. Run the existing tool into an isolated folder, check stored counts, named-city queries, help-point
   types, border spill and a duplicate-free rerun. Retain ODbL credit with both outputs.
3. Treat the `poi` table as input for a later merge. The scratch `national.sqlite` lacks `feat` and
   `feat_idx`, which [server.py](../server.py) uses for map features and some place ranking.
   It cannot replace a complete base map.

Leave GRID3 import and deduplication, street geometry, address parsing, terrain, water, crops, buildings,
Setup, publishing and runtime changes for later work. Before adding GRID3, review the IPIS notices,
health classifications and local spellings with people who know the areas.
