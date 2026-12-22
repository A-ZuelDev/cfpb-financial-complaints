# Power BI report setup

## Open the prototype in Power BI Desktop

1. Download and extract the complete starter bundle through File Explorer. The report and semantic model folders must stay next to `CFPB.pbip`. If using the repository files, generate `data/processed/cfpb_powerbi.csv` first.
2. Open `CFPB.pbip` in a current Power BI Desktop release. The model's CSV Path parameter defaults to `C:\CFPB\cfpb_powerbi.csv`. Either copy the supplied CSV there or set the parameter to the full path of your extracted CSV via **Home → Transform data ▼ → Edit parameters**.
3. Select **Refresh**. If you changed the path, apply the change first. The overview page has complaint volume, timely-response rate, monthly volume, and counts by reported issue. It includes slicers for received month and credit-card sub-product.
4. Verify the five rows in the check table below. The source project was checked against the public report schemas and CSV field names. Desktop refresh and visual rendering are the acceptance check for this prototype.

The steps below are also available for constructing the same measures and a report page directly from the CSV.

## Import the report data manually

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
| May 2026 | 7,920 | 7,747 | 7,920 | 97.82% |
| Store credit card, all months | 25,686 | 25,332 | 25,686 | 98.62% |
| Store credit card, January 2024 | 645 | 644 | 645 | 99.84% |

### Desktop verification status

Desktop screenshots verified the all-month KPI cards and the combined January 2024 store-card page filters. The updated source gives each on-canvas dropdown more room. Desktop verification of that layout and its interactions is pending.

If the overview trend shows a single point with the baseline KPI cards, select the trend, then clear any month selection under **Filters on this visual**. Check that **Small multiples** is empty and the X-axis uses the raw `month` field. Use **Format visual → Callout values → Apply settings to → Complaints** and set **Display units** to **None** for the exact count. To test the canvas slicers without other filters affecting the results, clear both page-level filters first.

In Desktop, clear both slicers before the all-months check. Test the month and sub-product slicers individually, then select January 2024 and Store credit card together. Verify that both cards and both charts respond. Clear both slicers before capturing the main report screenshot. Keep one additional screenshot showing the combined filter state as QA evidence, and record the Desktop version and any differences from the expected values.

The CSV contains 52,623 aggregate rows across 32 months. Each aggregate matches an independent calculation from the four raw CSVs. Check the Desktop visuals and DAX measures against the table above after refreshing. Save the project after checking both filter states. You can also save a `.pbix` copy from Power BI Desktop.

Use the timely-response measure to describe the published CFPB indicator. Compare complaint volumes across matched time windows, especially for 2026, which ends in August. Company complaint counts are suitable for describing the published data and prioritizing questions for investigation. Company size or exposure would be needed for risk comparisons.
