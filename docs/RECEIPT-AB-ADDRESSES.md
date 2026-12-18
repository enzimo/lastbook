# Alberta address sample: receipt

A small, repeatable sample of Alberta street addresses, made so the maintainers can check the data before a full build. It answers the request on [#511](https://github.com/Immortal-Protocols/lastbook/pull/511) to coordinate, in [#31](https://github.com/Immortal-Protocols/lastbook/issues/31), with the Canada work in [#174](https://github.com/Immortal-Protocols/lastbook/issues/174) and [#516](https://github.com/Immortal-Protocols/lastbook/pull/516), and the follow-up in [this #31 comment](https://github.com/Immortal-Protocols/lastbook/issues/31#issuecomment-7247458261): pin the exact Overture release, the source identifier and this receipt, and keep the published upstream attribution separate from an inferred input edition until there is a direct match.

Nothing here changes the app, the engine or a build. The sample file and the checker scripts are not in this repository; the figures and the SHA-256 below are the receipt.

It sits beside the Alberta region proposal in [REGIONS-AB.md](REGIONS-AB.md).

## Pinned release and source identifier

| What | Value |
|---|---|
| Data | Overture Maps Foundation address theme, release `2026-11-18.0` (the latest release on 28 November 2026; `tools/build_addresses.py` still defaults to `2026-10-21.0`. The Alberta box held the same 2,088,419 rows in both releases.) |
| Where it was read | Overture's public S3 bucket, `s3://overturemaps-us-west-2/release/2026-11-18.0/theme=addresses/type=address/` |
| Read on | 28 November 2026 (the province-wide scan finished at 21:41 UTC) |
| Source identifier | Every row counted in the Alberta box, and every row in the sample, has `sources[].dataset` = `ca/countrywide` (OpenAddresses). All 4,485 sample rows have `source_update_time` = `2026-10-27T19:33:10.110Z`. All 1,756,400 rows inside the Alberta polygon share the date 2026-10-27. Every one of those rows has `sources[].license` = `LicenseRef-Proprietary` (see [Licence](#licence-and-the-required-notice)). |
| Alberta boundary | Government of Alberta, "ATS v4_1 Alberta Provincial Boundary", read from the [feature service](https://geospatial.alberta.ca/titan/rest/services/boundary/goa_administrative_area/MapServer/0) in WGS84 on 28 November 2026 (the same layer [#511](https://github.com/Immortal-Protocols/lastbook/pull/511) used). Extent −120.0014, 48.9967, −110.0048, 60.0005, which matches the four coordinates in [REGIONS-AB.md](REGIONS-AB.md). 20,655 vertices. SHA-256 `9c9a1a6ac974e73c1b00346c613293f55448231e50a6e13491d2c9a24bdc142e`. |

During the same scan, the Overture `sources` object also carried `provider` `open_addresses`, `resource` `ca_countrywide`, a `version` field, and a per-row `record_id`. Those fields were observed on the first batches; they were not written into the sample file, so they are not part of this receipt's checksum.

## Three source records

These are three different records. They are quoted as published, not reconciled. The June 26, 2026 Statistics Canada edition is listed because it exists, and because it is the official user-guide edition that the July 2026 OpenAddresses input is *inferred* to hold. That inference is not a direct match.

### (a) Overture published attribution

From the [Overture attribution page, Canada](https://docs.overturemaps.org/attribution/#canada), re-read on 28 November 2026 (the sentence is also in the generated source, last updated in [OvertureMaps/docs@3ffb8c60a7c1899e089dbc5bbaf3973b80c1d36a](https://github.com/OvertureMaps/docs/commit/3ffb8c60a7c1899e089dbc5bbaf3973b80c1d36a), 18 November 2026, “November 2026 attribution updates”). The “Accessed” date on the page is 2026-11-17. The wording, as published:

> Statistics Canada, National Address Register, 2024. Reproduced and distributed on an "as is" basis with the permission of Statistics Canada. Available under OGL - Statistics Canada Open Licence. Distributed by OpenAddresses. Accessed: 2026-11-17.

The page links the register to `https://www150.statcan.gc.ca/n1/pub/46-26-0002/462600022022001-eng.htm` and the licence to `https://www.statcan.gc.ca/en/reference/licence`.

### (b) OpenAddresses configuration

From [`sources/ca/countrywide.json`](https://github.com/openaddresses/openaddresses/blob/9955823a24cae84f118a8ccf6d83a7e234ce834d/sources/ca/countrywide.json) at commit [`9955823a24cae84f118a8ccf6d83a7e234ce834d`](https://github.com/openaddresses/openaddresses/commit/9955823a24cae84f118a8ccf6d83a7e234ce834d) (9 July 2026, “try .zip”). The file on `master` was byte-identical to that commit when re-read on 28 November 2026 (SHA-256 of the file `c3830baa7dd3421f97c60111d6daa0881916d948ebe494aa9252af48383ebb0d`).

The configuration's attribution string, still:

> Adapted from Statistics Canada, National Address Register, 2025-07-29. This does not constitute an endorsement by Statistics Canada of this product.

The data URL in the same file, a July 2026 input:

`https://data.openaddresses.io/cache/uploads/jeffdefacto/2026-07-09-cysgh/canada-nar-combined.csv.zip`

That URL was opened on 28 November 2026 and served a zip of 1,305,203,170 bytes (`Content-Type: application/zip`, `Last-Modified: Sat, 25 Jul 2026 15:07:38 GMT`). The zip was not downloaded in full and was not checksummed.

The same file still points its `website` at the Statistics Canada catalogue page `https://www150.statcan.gc.ca/n1/pub/46-26-0002/462600022022001-eng.htm`, and its licence URL at `https://www.statcan.gc.ca/en/reference/licence`.

For context only, not as a fourth “current” record: the attribution string with `2025-07-29` was introduced in [`2f9e90b`](https://github.com/openaddresses/openaddresses/commit/2f9e90b268b9b5bc35d0f2f039d4eb53cab076e6) (29 July 2025), when the data path also contained `2025-07-29`. It was left unchanged when the data file was later replaced, including [`2c47d33`](https://github.com/openaddresses/openaddresses/commit/2c47d334b5716e8e9b7d42eb18eae67add8b715c) (8 July 2026, commit message “June 2026 data”) and the 9 July 2026 zip commit above.

### (c) Statistics Canada National Address Register, June 26, 2026 edition — inferred, not confirmed

Statistics Canada does have a 26 June 2026 National Address Register user-guide edition. The Government of Canada Publications record [9.963033](https://publications.gc.ca/site/eng/9.963033/publication.html), opened on 28 November 2026, lists:

- Title: *National address register : user guide.*
- Catalogue no. 46-26-0002
- Publishing information: “[Ottawa] : Statistics Canada = Statistique Canada, June 26, 2026.”
- Edition: “[June 26, 2026 edition].”
- Earlier edition, on the same record: the July 18, 2025 edition

The catalogue URL cited by Overture, OpenAddresses and [the #31 request](https://github.com/Immortal-Protocols/lastbook/issues/31#issuecomment-7247458261), `https://www150.statcan.gc.ca/n1/pub/46-26-0002/462600022022001-eng.htm`, could not be opened on 28 November 2026 from the environment that prepared this receipt (HTTP 403, Cloudflare challenge). The June 26, 2026 edition is therefore taken from the Publications record above, not from that www150 page.

Other official user-guide editions on Publications, also opened on 28 November 2026, are 28 June 2024 ([9.938752](https://publications.gc.ca/site/eng/9.938752/publication.html)), 20 December 2024 ([9.945262](https://publications.gc.ca/site/eng/9.945262/publication.html)) and 18 July 2025 ([9.951998](https://publications.gc.ca/site/eng/9.951998/publication.html)).

**Why the June 26, 2026 edition is inferred, not confirmed.** OpenAddresses’ 8 July 2026 commit is titled “June 2026 data”, the current data URL is dated 2026-07-09, and every sample row’s `source_update_time` is 2026-10-27, after that refresh. That is consistent with OpenAddresses having ingested the June 26, 2026 edition, and with Overture release `2026-11-18.0` holding that ingest. It has not been confirmed by comparing the Overture parquet, or the OpenAddresses zip, with Statistics Canada’s own files. Until that direct match exists, the published upstream attribution remains record (a), and the June 26, 2026 date is not used as a confirmed reference date.

## Licence and the required notice

The official name is the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence). The URL `https://www.statcan.gc.ca/en/reference/licence` redirects there (HTTP 301, confirmed 28 November 2026). It is not the same text as the Open Government Licence – Canada. The [SPDX License List](https://github.com/spdx/license-list-data) includes `OGL-Canada-2.0` for that latter licence and has no identifier for the Statistics Canada Open Licence.

`LicenseRef-Proprietary` on every sample row is an SPDX *user-defined* identifier (`LicenseRef-…`), not a listed SPDX licence, and not a sign that the rows are closed. In `overture-dataset-configs` 1.2.1 (PyPI, opened 28 November 2026) the `ca/countrywide` entry sets `license.type` to `LicenseRef-Proprietary`, points at the Statistics Canada Open Licence, sets `requires_attribution` to true, and stores an excerpt of the licence grant. The addresses theme allowlist in the same package includes `LicenseRef-Proprietary`.

The licence, re-read on 28 November 2026, asks for one of two notices. The *reference date* is the slot that the three records above do not yet agree on.

For a reproduction of the information:

> Source: Statistics Canada, name of product, reference date. Reproduced and distributed on an "as is" basis with the permission of Statistics Canada.

For a value-added product (a Lastbook address index would be this case):

> Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product.

Filled only as far as each record supports, and not as a finished notice:

| Record | What it would put in “name of product, reference date” | Status |
|---|---|---|
| (a) Overture published attribution | National Address Register, 2024 | Published upstream, not a confirmed edition |
| (b) OpenAddresses configuration | National Address Register, 2025-07-29 | Published in that file; 2025-07-29 is OpenAddresses’ 29 July 2025 ingest date, not a Statistics Canada edition date |
| (c) Statistics Canada 26 June 2026 edition | National Address Register, June 26, 2026 | Official edition; **inferred** as the OpenAddresses / Overture input, **not confirmed** |

Until there is a direct match, do not treat any one of those dates as the settled reference date.

The Alberta boundary, separately, is under the [Open Government Licence – Alberta](https://open.alberta.ca/licence) (version 2.2). The fixed sentence that licence provides is: “Contains information licensed under the Open Government Licence – Alberta.”

## Sample receipt

The sample is the inside-polygon rows whose Overture id satisfies `int(sha256(id)[:8], 16) % 400 == 0`. The rule uses only the id, so the same release gives the same file. A second run on 28 November 2026 produced the identical bytes.

| File | SHA-256 | Role |
|---|---|---|
| `ab_address_sample.csv` | `4eca9dd327b8e5ead1a5e212116d999f495aa6a37948e85b52f853ecc7970011` | 4,485-row sample (721,190 bytes) |
| `ab_boundary_ats41.geojson` | `9c9a1a6ac974e73c1b00346c613293f55448231e50a6e13491d2c9a24bdc142e` | ATS v4.1 boundary used for the check |

| | Rows |
|---|---|
| Canadian rows in Alberta's box plus the 0.15° margin (−120.16, 48.84, −109.85, 60.16) | 2,088,419 |
| …of those, outside the Alberta polygon (BC 325,424; SK 5,462; NT 600; no province 517; labelled AB 16) | 332,019 |
| …of those, inside the polygon | 1,756,400 |
| **Sample** (inside the polygon, and the id rule above) | **4,485** |

Query used for the box (then the polygon filter, then the id rule):

```sql
SELECT *
FROM read_parquet(
  's3://overturemaps-us-west-2/release/2026-11-18.0/theme=addresses/type=address/*',
  hive_partitioning = 1)
WHERE country = 'CA'
  AND bbox.xmin BETWEEN -120.16 AND -109.85
  AND bbox.ymin BETWEEN  48.84  AND  60.16
```

### Boundary check

Every sample point was tested against the ATS v4.1 polygon with an even-odd ray cast in plain Python (no packages), so the check can be rerun offline. A point exactly on the edge counts as inside.

- **Sample: 4,485 of 4,485 inside, 0 outside. Result: pass.**
- Province-wide, the same test on all 2,088,419 rows in the box removed 332,019 as outside. The box alone would have put 15.9% of the rows in the wrong province.
- The same test agreed with Shapely on 20,000 random points and on all 4,485 sample points. A test file with one point moved to longitude −121.5 (British Columbia) fails, as it should.

### Postcode coverage

| | Sample (4,485) | All rows inside the polygon (1,756,400) |
|---|---|---|
| Rows with a postcode | 4,435 (98.89%) | 1,734,771 (98.77%) |
| Distinct postal codes | 4,015 | 86,051 |
| Distinct FSAs (first three characters) | 152 | 156 |
| Postcodes not shaped like A1A1A1 | 0 | 0 |
| Postcodes not starting with T | 0 | 0 |
| Postcodes written with a space | 0 | 0 |

Overture's Canadian postcodes in this release have no space (`T0H0C0`). `tools/build_addresses.py` keeps `left(postcode, 5)`, which would give `T0H0C`. [REGIONS-AB.md](REGIONS-AB.md) says a spaced `T5K 2J6` would become `T5K 2`, which is not what this release holds.

### Empty fields and duplicates

| | Sample | All rows inside the polygon |
|---|---|---|
| Empty house number | 0 | 0 |
| Empty street | 0 | 0 |
| Empty unit | 3,117 | 1,213,014 (units are normally empty) |
| Empty city | 36 | 10,942 |
| Empty province | 16 | 5,112 |
| Repeated Overture ids | 0 | 0 |
| Extra rows sharing number, unit, street, postcode and coordinates with another row | 0 | 3 |

The province field reads `AB` on all other rows inside the polygon. 16 rows labelled `AB` lie just outside the polygon (they are not in the sample). Neither the empty province values nor those 16 rows were investigated.

## What this means for #174 and #516

[#174](https://github.com/Immortal-Protocols/lastbook/issues/174) states that comprehensive postal addresses are outside its coverage, so there is no overlap to merge. [#516](https://github.com/Immortal-Protocols/lastbook/pull/516) manages installed address indexes by region (`addresses/<code>.sqlite`). This receipt is a CSV sample, not an index file.

## What was not checked

- No byte-level comparison of the Overture parquet or the OpenAddresses zip with Statistics Canada’s own National Address Register files (the missing direct match above).
- The www150 catalogue page, which could not be opened on 28 November 2026 (HTTP 403).
- Completeness against any other Alberta address source, and no check of a row against the street, only against the boundary.
- The OpenAddresses zip was not fully downloaded or hashed.
