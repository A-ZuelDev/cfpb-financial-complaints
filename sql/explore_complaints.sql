-- Run against data/processed/complaints.parquet from the repository root.
-- January–August windows match the latest year in the recorded snapshot.
CREATE OR REPLACE TEMP VIEW matched_complaints AS
SELECT *, year(date_received AT TIME ZONE 'UTC') AS received_year
FROM read_parquet('data/processed/complaints.parquet')
WHERE month(date_received AT TIME ZONE 'UTC') <= 8;

-- Complaint volume and observed timeliness, with an explicit denominator.
SELECT
    received_year,
    count(*) AS complaints,
    count(*) FILTER (WHERE timely_response = 'No') AS untimely,
    count(*) FILTER (WHERE timely_response IN ('Yes', 'No')) AS known_timeliness,
    round(
        100.0 * count(*) FILTER (WHERE timely_response = 'Yes')
        / nullif(count(*) FILTER (WHERE timely_response IN ('Yes', 'No')), 0), 2
    ) AS timely_pct
FROM matched_complaints
GROUP BY received_year
ORDER BY received_year;

-- Decompose the 2026 change in published volume by the recorded issue label.
WITH comparison AS (
    SELECT
        issue,
        count(*) FILTER (WHERE received_year = 2025) AS complaints_2025,
        count(*) FILTER (WHERE received_year = 2026) AS complaints_2026
    FROM matched_complaints
    WHERE received_year IN (2025, 2026)
    GROUP BY issue
)
SELECT *, complaints_2026 - complaints_2025 AS change_in_complaints
FROM comparison
ORDER BY abs(change_in_complaints) DESC, issue;

-- Show which company response categories account for each period.
WITH response_counts AS (
    SELECT received_year, company_response, count(*) AS complaints
    FROM matched_complaints
    GROUP BY received_year, company_response
)
SELECT
    received_year,
    company_response,
    complaints,
    round(100.0 * complaints / sum(complaints) OVER (PARTITION BY received_year), 2) AS pct_of_year_to_august
FROM response_counts
ORDER BY received_year, complaints DESC, company_response;
