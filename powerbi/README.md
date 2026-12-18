# Power BI report setup

## Import the report data

Run the preparation commands in the [project README](../README.md) to generate `data/processed/cfpb_powerbi.csv`. You can also use the prepared CSV for the December 18, 2026 snapshot.

1. In Power BI Desktop on Windows, choose **Home → Get data → Text/CSV**, select `cfpb_powerbi.csv`, and choose **Transform Data**. Power BI Desktop is the Windows application. Power BI Service is the browser workspace for sharing and collaboration.
2. Name the table `CFPB`. Set `month` to **Date**. Set `complaint_count`, `timely_count`, and `known_timeliness_count` to **Whole number**. Keep all five category fields as **Text**.
3. Select **Close & Apply**. Add the measures below using **New measure**. Set Timely Response Rate to Percentage with two decimal places.
4. Add cards for complaints and timely rate, a line chart with the month column on the axis, and a horizontal bar chart for complaints by issue. Add a month or sub-product slicer to test filtering.

[Microsoft Learn Text/CSV connector](https://learn.microsoft.com/en-us/power-query/connectors/text-csv) · [Power BI Desktop and Service](https://learn.microsoft.com/en-us/power-bi/fundamentals/power-bi-overview)

## Measures

The CSV has one row per combination of UTC received month, sub-product, issue, sub-issue, company, and response category. Sum the provided count columns. The rate uses the sum of timely responses divided by the sum of complaints with an explicit Yes or No response indicator. This keeps the rate weighted correctly when filters combine groups of different sizes. A slice with no known statuses returns blank.

```dax
Complaints = SUM(CFPB[complaint_count])
```

```dax
Timely Responses = SUM(CFPB[timely_count])
```

```dax
Known Timeliness = SUM(CFPB[known_timeliness_count])
```

```dax
Timely Response Rate = DIVIDE([Timely Responses], [Known Timeliness])
```

## Check the report against the snapshot

| Filter | Complaints | Timely responses | Known statuses | Timely rate |
| --- | ---: | ---: | ---: | ---: |
| All months | 231,391 | 229,863 | 231,391 | 99.34% |
| January 2024 | 5,247 | 5,244 | 5,247 | 99.94% |

The CSV contains 52,623 aggregate rows across 32 months. Each aggregate matches an independent calculation from the four raw CSVs. The Desktop visuals and DAX measures still need to be checked in the application using the table above. Save the report locally as a `.pbix` after checking both filter states.

Use the timely-response measure to describe the published CFPB indicator. Compare complaint volumes across matched time windows, especially for 2026, which ends in August. Company complaint counts are suitable for describing the published data and prioritizing questions for investigation. Company size or exposure would be needed for risk comparisons.
