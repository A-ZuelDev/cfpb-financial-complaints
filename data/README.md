# Data provenance and acquisition

**Dataset:** [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)  
**References:** [CFPB field documentation](https://cfpb.github.io/api/ccdb/fields.html) and [export release notes](https://cfpb.github.io/api/ccdb/release-notes.html)

## January 2024 smoke test

On December 18, 2026, the CFPB browser search returned **5,247** matches for `Product = Credit card` and `Date received` January 1–31, 2024. A browser download was confirmed. The validation below uses an independent CSV retrieved under the same filters from the official CFPB API at 10:38:42 a.m. Eastern. The API file was saved as `january-complaints.csv` (1,655,803 bytes).

- The CSV held **5,247 records and 15 columns**. All 5,247 complaint IDs were valid and unique.
- The first and last received timestamps were January 1 at 00:04:58 UTC and January 31 at 23:59:29 UTC. All 31 dates were present and zero rows fell outside the range.
- All rows had the product `Credit card`. Sub-products were general-purpose credit card or charge card (4,602) and store credit card (645).
- Every row had a date received, product, sub-product, issue, company, company response to consumer, timely-response indicator, and complaint ID. The observed null marker was the literal `None`. It appeared in sub-issue (4), company public response (2,791), state (10), and tags (4,406). The validator also treats a blank cell as missing.
- The browser and API row counts agreed. The independently retrieved January API file also had exactly the same 5,247 complaint IDs as the January records in the 2024 partition.

[January search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2024-01-31&date_received_min=2024-01-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) · [January CSV](https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_max=2024-01-31&date_received_min=2024-01-01&field=all&format=csv&no_aggs=true&product=Credit%20card&size=5247&sort=created_date_desc)

```text
6ff139b50da0c7587726d0ab552588f6ab16689af0c83578bb34a996345cc19e  january-complaints.csv
```

## Full-period snapshot

CFPB caps a filtered CSV at **100,000 complaints**. The [full-period search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2026-08-31&date_received_min=2024-01-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) returned **231,391 matches**, so the acquisition used four inclusive date windows. All files were retrieved on December 18, 2026. The count in each file matched the browser search for its window.

| Date received window | Rows | Bytes | Retrieved (ET) | Source |
| --- | ---: | ---: | --- | --- |
| 2024-01-01 to 2024-12-31 | 75,989 | 24,339,680 | 10:42:38 | [Search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2024-12-31&date_received_min=2024-01-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) · [CSV](https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_max=2024-12-31&date_received_min=2024-01-01&field=all&format=csv&no_aggs=true&product=Credit%20card&size=75989&sort=created_date_desc) |
| 2025-01-01 to 2025-06-30 | 43,317 | 13,790,552 | 10:42:29 | [Search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2025-06-30&date_received_min=2025-01-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) · [CSV](https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_max=2025-06-30&date_received_min=2025-01-01&field=all&format=csv&no_aggs=true&product=Credit%20card&size=43317&sort=created_date_desc) |
| 2025-07-01 to 2025-12-31 | 46,661 | 14,834,844 | 10:42:33 | [Search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2025-12-31&date_received_min=2025-07-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) · [CSV](https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_max=2025-12-31&date_received_min=2025-07-01&field=all&format=csv&no_aggs=true&product=Credit%20card&size=46661&sort=created_date_desc) |
| 2026-01-01 to 2026-08-31 | 65,424 | 20,910,227 | 10:42:41 | [Search](https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_max=2026-08-31&date_received_min=2026-01-01&page=1&product=Credit+card&searchField=all&size=25&sort=created_date_desc) · [CSV](https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_max=2026-08-31&date_received_min=2026-01-01&field=all&format=csv&no_aggs=true&product=Credit%20card&size=65424&sort=created_date_desc) |
| **Total** | **231,391** | **73,875,303** | | |

Local naming uses `cfpb-YYYY-MM-DD_YYYY-MM-DD.csv`, with the first and last dates of the window. SHA-256 checksums for the retrieved files:

```text
902dc67e63a3ccc68fcde4d8e428e1380cc39dddc8ec28defd4ef0b3ed3e312d  cfpb-2024-01-01_2024-12-31.csv
ea4103f2024d69380c2ef0877aa572b24bc604a383c36f4f8628da96e621f211  cfpb-2025-01-01_2025-06-30.csv
34579bb82afeb62b0b20ca61d63fb222c1156c9f3eb5ed0967d6912250e1ae4c  cfpb-2025-07-01_2025-12-31.csv
e0b1c4e60cb1a0b81bc7d368dc13c50e331e006e6238aa6697bf5687898a86cd  cfpb-2026-01-01_2026-08-31.csv
```

All four files had identical headers, complete UTC calendar-day coverage across the date window, the expected product on every row, valid dates and identifiers, and **231,391 distinct IDs across partitions**. All essential values checked in the smoke test were populated. Missing values across the full snapshot were 224 sub-issues, 119,391 company public responses, 951 states, 225 ZIP codes, and 197,437 tags.

### Observed CSV columns and working types

| Working type | Fields |
| --- | --- |
| UTC timestamp | `Date received`, `Date sent to company` |
| Text identifiers | `Complaint ID` (digits only), `ZIP code` (preserve leading zeros and published precision) |
| Categorical text | `Product`, `Sub-product`, `Issue`, `Sub-issue`, `Company public response`, `Company`, `State`, `Tags`, `Submitted via`, `Company response to consumer` |
| Yes/No category | `Timely response?` |

## Reproduce the checks

1. Open the partition searches to confirm the counts at your retrieval time. Use the filtered CSV option in the browser, or use the linked API query with its `size` set to the current match count. Split a window further if it exceeds the export cap.
2. Save exports under the ignored `data/raw/` directory. Run the validation command for each partition, replacing the filename, dates, and expected count. For January alone use the smoke-test links and parameters below.
3. When combining the four full-period CSVs, require identical headers and a zero duplicate-ID count across the union. Compare the sum of the four file counts with the full-period search captured at the same time. Use January separately as a smoke test since the 2024 partition already contains those rows.

```bash
python src/validate_cfpb_csv.py data/raw/january-complaints.csv --start 2024-01-01 --end 2024-01-31 --expected-rows 5247
```

## Cleaned snapshot and Power BI extract

The four uploaded full-period browser exports contained the same complaint IDs and field values as their corresponding API exports. The January browser sample also matched its API export. Some browser files differed at the byte level, so the checksums above describe the recorded API files.

The cleaning pipeline retained all 231,391 complaint IDs and preserved ZIP codes as text. Dates are parsed as UTC timestamps. The literal `None` and blank strings become nulls. The five optional-field null counts listed above matched the cleaned table.

The DuckDB export grouped the complaints by received month, sub-product, issue, sub-issue, company, and company response. An independent calculation on the raw browser files reproduced all 52,623 aggregate rows. See [Power BI setup](../powerbi/README.md) for the report measures and check values.

## Attribution and limitations

Source: Consumer Financial Protection Bureau, *Consumer Complaint Database*. The live database may revise counts, categories, or records after retrieval. Checksums identify the exact bytes of the recorded extraction. The published complaints are self-selected, and company counts lack denominators for comparing market-adjusted rates. The timely-response indicator measures timeliness under CFPB rules. The optional public-facing response and the response reported to the consumer are separate fields. CFPB documents that the filtered export dropped complaint narratives in September 2026.
