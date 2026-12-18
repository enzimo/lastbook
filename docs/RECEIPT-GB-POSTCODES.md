# GB postcodes and place names: source receipt

A check of the two Ordnance Survey OpenData products that a Great Britain place finder would rest on, made so the
maintainers can settle a question that is currently open on
[#103](https://github.com/Immortal-Protocols/lastbook/pull/103) before any builder depends on them.

`REGIONS-UK.md` (in #103) marks **Code-Point Open** and **OS Open Names** as "not checked", because their terms were
found through search rather than read in the download. [#139](https://github.com/Immortal-Protocols/lastbook/pull/139)
proposes to build London's place finder from exactly these two products and promises "what the licence files inside the
Code-Point Open and Open Names downloads say". This receipt does that: it quotes the licence file shipped inside each
archive, records the geography the data actually covers, and notes two things a builder will hit.

Nothing here changes the app, the engine or a build. The archives are not in this repository; the figures and the
checksums below are the receipt.

## What was downloaded

Both came from the OS Downloads API on 29 November 2026. **No API key or account is needed** for either: the listing
request returns HTTP 200 with a JSON list, and the `redirect` URL serves the archive without authentication. That
matters, because a key-gated source would not fit a build that other people have to reproduce.

| | Code-Point Open | OS Open Names |
|---|---|---|
| Listing | `https://api.os.uk/downloads/v1/products/CodePointOpen/downloads` | `https://api.os.uk/downloads/v1/products/OpenNames/downloads` |
| File taken | `codepo_gb.zip` (CSV, `area=GB`) | `opname_csv_gb.zip` (CSV, `area=GB`) |
| Size as published | 14,470,875 bytes | 103,312,081 bytes |
| MD5 as published | `4c0935d67129402dd0719e063676d9ae` | `bba5aa44ba375d39de60584099e335cd` |
| MD5 observed | identical | identical |
| SHA-256 observed | `2b1718d5f63d4eabb44c61c7b801586908f0cc7cf820844affa97ed2ce4c439a` | `81ee5ba2c96d8fe5ddbf83fb4f9928e8740563618c6c5eb9376280b399a74532` |
| Licence file | `Doc/licence.txt` | `Doc/licence.txt` |
| Licence file SHA-256 | `2273fa3818d2b009ab38c11f3cfc9563e48c0e9e940bf73c1a3685b3188255ad` | `1be838dcdba14daa10f6a5015833100858711fcda9e495a9442c9295d357f99f` |
| Entries dated | 2026-10-30 | 2026-10-15, 2026-10-16 |

Code-Point's `Doc/metadata.txt` records `DATASET VERSION NUMBER: 2021.4.0`, `COPYRIGHT DATE: 20261019` and
`RM UPDATE DATE: 20261016`. The 2021 version number is as published and was not explained on the page that served it.

Both `licence.txt` files are **ISO-8859-1 with CRLF line endings**, not UTF-8: the `©` is a single `0xA9` byte. A build
that reads them as UTF-8 will mangle the attribution line it is copying.

## Licence: what the shipped file says

### Code-Point Open, `Doc/licence.txt`, in full

> ORDNANCE SURVEY DATA LICENCE
>
> Your use of data is subject to terms at www.ordnancesurvey.co.uk/opendata/licence.
>
> Contains Ordnance Survey data © Crown copyright and database right 2026.
>
> Contains Royal Mail data © Royal Mail copyright and database right 2026.
> Contains National Statistics data © Crown copyright and database right 2026.

### OS Open Names, `Doc/licence.txt`, in full

> ORDNANCE SURVEY DATA LICENCE
>
> Your use of OS OpenData is subject to the terms at http://os.uk/opendata/licence.
>
> The copyright acknowledgements to use for the attribution statement are:
>
> Contains OS data © Crown Copyright and database rights 2026.
>
> Contains Royal Mail data © Royal Mail copyright and database right 2026.
>
> Contains National Statistics data © Crown copyright and database right 2026

Three things in that text are worth recording:

- **The licence is OGL v3.** `https://os.uk/opendata/licence` redirects (HTTP 200 at the end) to
  `https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/`. The OGL v3 text there allows the user to
  "adapt the Information" and to "exploit the Information commercially and non-commercially for example, by combining it
  with other Information, or by including it in your own product or application", on condition of the attribution
  statement. That is what the licence the archive ships with says. **Whether a particular published pack meets those
  terms is a separate check, and this receipt does not make it**: it records the licence and the wording, not a decision
  about any pack.
- **Three attribution lines are required, not one.** Both products carry Royal Mail data and National Statistics data as
  well as OS data. A pack credit that says only "Contains OS data © Crown copyright and database right" does not meet
  what the file asks for.
- **The two products word the OS line differently.** Code-Point says "Contains Ordnance Survey data © Crown copyright and
  database right 2026."; Open Names says "Contains OS data © Crown Copyright and database rights 2026." The last line of
  the Open Names file has no closing full stop. They are quoted here as published, not reconciled: a pack that carries
  both sources should carry both spellings rather than one merged sentence.

## Geography: Great Britain only, and Northern Ireland is not in either

Three independent checks, all agreeing:

1. **The catalogue offers no other area.** Every listing entry for both products reports `"area":"GB"`. Asking either
   product for `area=NI` returns HTTP 404 and the message *"Product 'CodePointOpen' does not have any downloads for the
   supplied format, area."* (likewise `OpenNames`). The OS Downloads catalogue's 25 products include no
   Northern Ireland-specific one.
2. **Code-Point's own contents.** 120 postcode areas and 1,749,385 postcode rows; the row count matches the per-area
   totals in `Doc/metadata.txt` exactly. There is no `Data/CSV/bt.csv`, and nor are `gy.csv`, `je.csv` or `im.csv`
   present, so the Crown Dependencies are absent too. A scan of all 120 data CSVs for a postcode beginning `BT` returns **0**
   rows.
3. **Open Names' own contents.** 3,050,396 records across the 819 data CSVs under `Data/`, and **every record** carries a
   `…/id/country/<name>` tag — there are 0 records without one. They break down as England 2,551,418, Scotland 337,109,
   Wales 161,869, which sums to the total. A search for `country/northern-ireland` across all 820 files returns **0**.

So a GB place finder built from these two products covers England, Scotland and Wales and silently has nothing for
`GB-NIR`. That is not a gap in the build; it is where the product stops.

## Coordinates: British National Grid, not latitude and longitude

Neither product carries a latitude or longitude.

- Code-Point's columns are `PC,PQ,EA,NO,CY,RH,LH,CC,DC,WC` — `EA`/`NO` are **Eastings** and **Northings**. A row reads
  `"B1 1AY",10,406523,286448,"E92000001",…`.
- Open Names' rows carry Eastings and Northings in the same grid, e.g. `457077,1205289` for Shetland, and identify the
  country by URI (`…/id/country/scotland`) rather than by a code.

That grid is the British National Grid (OSGB36 / EPSG:27700). The `addr` table the app reads stores `lat` and `lon`, and
the region boxes and terrain tiles are in degrees, so a builder using either product needs a grid-to-geographic
conversion before it can write the table. This is a real step in the build, not a formatting detail, and it is the one
thing in this receipt that changes what a builder has to do.

## Northern Ireland: a candidate postcode source, pending the Northern Ireland terms

`REGIONS-UK.md` leaves Northern Ireland's addresses open. For **postcodes** there is a candidate UK-wide source, and it
needs no conversion: the **ONS Postcode Directory** (ONSPD), from the Gridlink Consortium, whose members include
**Land & Property Services (Northern Ireland)**. The ONS page describes it as linking "all current and terminated UK
postcodes" to administrative and health geographies.

**What is established here is coverage, not permission.** A hosted table showing 63,132 `BT` rows proves the rows exist
and carry coordinates. It does not establish the right to redistribute them in a Lastbook pack, and on ONS's own terms
it does not: see "Permission to distribute" below.

Read on 29 November 2026 from ONS's hosted table `ONSPD_NOV_2025_UK` (ONS ArcGIS service
`services1.arcgis.com/ESMARspQHYMw9BZ9`). The four rows below are the ones this check classified by `ctry25cd`; they are
not the whole table:

| Country code | Country | Rows |
|---|---|---|
| `E92000001` | England | 2,271,923 |
| `W92000004` | Wales | 141,855 |
| `S92000003` | Scotland | 230,494 |
| `N92000002` | Northern Ireland | 63,132 |
| | **classified subtotal** | **2,707,404** |
| | **table total** | **2,720,556** |
| | **not classified by this check** | **13,152** |

The 63,132 Northern Ireland rows equal the number of `BT` postcodes in the table. The remaining 13,152 rows are left
unclassified: this check counted the four countries and did not account for the rest. Each Northern Ireland row carries
**`lat` and `long`** as decimal degrees as well as `east1m`/`north1m`; a sample is `BT1 1AA`, 54.602438, −5.922291. The
table also gives `dointr`/`doterm`, so current postcodes can be separated from terminated ones.

### Permission to distribute: not established

[ONS's geography licensing page](https://www.ons.gov.uk/methodology/geography/licences/) (opened 29 November 2026) says,
of postcode products, that they "are subject to the Open Government Licence", and then, in the same paragraph:

> If you also use the Northern Ireland data (postcodes starting with "BT"), you need a separate licence for commercial
> use direct from Land and Property Services. We only issue a Northern Ireland End User Licence (for internal business
> use only) with the data. ... Use of the Northern Ireland data contained within the ONS postcode products constitutes
> acceptance of the Northern Ireland licensing terms and conditions.

And in its copyright statement, the free re-use it grants is expressly "not including logos or Northern Ireland data".
The page links Northern Ireland's terms to [Land and Property Services](https://www.finance-ni.gov.uk/articles/lps-copyright-licensing-and-publishing)
and offers the Northern Ireland End User Licence as a separate document.

What follows is not a conclusion about permission, which this receipt cannot reach:

- **The hosted table is not the download.** The table this check read has no terms file, and ONS's page describes separate
  Northern Ireland terms without itself granting redistribution of these rows. The two documents that would settle it are
  **unread here**: the terms file inside an ONSPD download, and the separate Northern Ireland licence. What this receipt
  establishes is that the rows exist. Whether permission exists, under which terms, and whether some other licence
  covers them, are left open — to be settled with Land and Property Services or the maintainers before a `GB-NIR` or
  island-wide pack ships those rows.

So ONSPD is the candidate source for Northern Ireland's postcodes, with permission and terms **left open**. The
address-point gap is separate and unchanged: Northern Ireland's address-level product (LPS *Pointer*) is licensed, as is
Royal Mail's PAF for the rest of the UK, so a Northern Ireland region would be postcode-led in the same way #103 already
is for GB.

## Sizes, for the shared format checklist

`#31` asks a region proposal to give "separate compressed download and installed byte counts for the map and address
index". These are the two source figures, measured here rather than estimated:

| | Compressed (as downloaded) | Installed (unpacked) | Files |
|---|---|---|---|
| Code-Point Open, CSV | 14,470,875 B (13.8 MiB) | 162,875,101 B (155.3 MiB) | 120 data CSVs, plus a header CSV under `Doc/` |
| OS Open Names, CSV | 103,312,081 B (98.5 MiB) | 1,808,148,149 B (1.68 GiB) | 819 data CSVs, plus a header CSV under `Doc/` |

A pack would not ship these files as they stand — an address index keeps a subset — so these are input sizes, not pack
sizes. The Open Names figure is the one to watch: unpacked it is larger than most US state maps.

## Postcode spellings observed

- Code-Point writes one space and no fixed width: the outward code is 2 to 4 characters before the space (`B1 1AY`,
  `SW1A 2AA`), and the code is 5 to 7 characters in all without it.
- ONSPD writes both forms in the same row: `pcd7` = `BT1 1AA` (one space) and `pcd8` = `BT1  1AA` (**two** spaces, fixed
  width 8). A builder that splits on whitespace rather than on the final three characters gets a different answer from
  each file.

## What was not checked

- No index was built from either product and nothing was run in the app. Whether these sources give a usable UK place
  finder is untested here; [#139](https://github.com/Immortal-Protocols/lastbook/pull/139) is where that is being built.
- The OGL v3 text was read for the operative permissions and attribution clauses quoted above, not examined line by line.
- **Two documents that bear on Northern Ireland were not read:** the terms file inside an ONSPD download, and the
  separate Northern Ireland licence ONS's page points to. The `BT` position here is described from ONS's licensing page,
  which is neither of them.
- The GML and GeoPackage variants of Open Names, and the GeoPackage variant of Code-Point, were not downloaded; claims
  about content and geography are for the CSV editions named in the table.
- Welsh-language names and any Welsh/English duplication in Open Names were not examined.
- Whether a shipped credit should carry the data's own copyright year (`20261019` for Code-Point) or the year of the
  pack build was not resolved.

## Reproducing this

```bash
# listings, including the area each product offers and the published MD5 and size
curl -s 'https://api.os.uk/downloads/v1/products/CodePointOpen/downloads'
curl -s 'https://api.os.uk/downloads/v1/products/OpenNames/downloads'

# the archives themselves (no key)
curl -L -o codepo_gb.zip 'https://api.os.uk/downloads/v1/products/CodePointOpen/downloads?area=GB&format=CSV&redirect'
curl -L -o opname_csv_gb.zip 'https://api.os.uk/downloads/v1/products/OpenNames/downloads?area=GB&format=CSV&redirect'

# the licence the product ships with (Latin-1, CRLF)
unzip -p codepo_gb.zip Doc/licence.txt | iconv -f latin1 -t utf8
unzip -p opname_csv_gb.zip Doc/licence.txt | iconv -f latin1 -t utf8

# Great Britain only: the area totals, and the absence of Northern Ireland
unzip -p codepo_gb.zip Doc/metadata.txt
unzip -p codepo_gb.zip 'Data/CSV/*.csv' | grep -c '^"BT'                      # 0
unzip -p opname_csv_gb.zip 'Data/*.csv' | grep -o 'id/country/[a-z]*' | sort | uniq -c
```
