-- Run this file from the repository root after generating complaints.parquet.
-- All windows use date received in UTC. Company names are the labels in the source.
CREATE OR REPLACE TEMP VIEW followup_complaints AS
SELECT
    *,
    year(date_received AT TIME ZONE 'UTC') AS received_year,
    month(date_received AT TIME ZONE 'UTC') AS received_month
FROM read_parquet('data/processed/complaints.parquet')
WHERE year(date_received AT TIME ZONE 'UTC') IN (2025, 2026)
  AND month(date_received AT TIME ZONE 'UTC') <= 8;

-- Monthly prevalence and count, keeping the known-status denominator explicit.
SELECT
    received_month,
    received_year,
    count(*) AS complaints,
    count(*) FILTER (
        WHERE issue = 'Problem with a purchase shown on your statement'
    ) AS statement_purchase_complaints,
    count(*) FILTER (WHERE timely_response = 'No') AS untimely,
    count(*) FILTER (WHERE timely_response IN ('Yes', 'No')) AS known_timeliness
FROM followup_complaints
GROUP BY received_month, received_year
ORDER BY received_month, received_year;

-- Which recorded sub-issues explain the statement-purchase volume change?
SELECT
    sub_issue,
    count(*) FILTER (WHERE received_year = 2025) AS complaints_2025,
    count(*) FILTER (WHERE received_year = 2026) AS complaints_2026,
    complaints_2026 - complaints_2025 AS change
FROM followup_complaints
WHERE issue = 'Problem with a purchase shown on your statement'
GROUP BY sub_issue
ORDER BY abs(change) DESC, sub_issue;

-- Which issues and source company labels account for the change?
SELECT
    issue,
    count(*) FILTER (
        WHERE received_year = 2025 AND timely_response = 'No'
    ) AS untimely_2025,
    count(*) FILTER (
        WHERE received_year = 2026 AND timely_response = 'No'
    ) AS untimely_2026,
    untimely_2026 - untimely_2025 AS change
FROM followup_complaints
GROUP BY issue
ORDER BY change DESC, issue;

SELECT
    company,
    count(*) FILTER (WHERE received_year = 2025) AS complaints_2025,
    count(*) FILTER (WHERE received_year = 2026) AS complaints_2026,
    complaints_2026 - complaints_2025 AS change
FROM followup_complaints
WHERE issue = 'Problem with a purchase shown on your statement'
GROUP BY company
ORDER BY change DESC, company;

SELECT
    company,
    count(*) FILTER (
        WHERE received_year = 2025 AND timely_response = 'No'
    ) AS untimely_2025,
    count(*) FILTER (
        WHERE received_year = 2026 AND timely_response = 'No'
    ) AS untimely_2026,
    untimely_2026 - untimely_2025 AS change
FROM followup_complaints
GROUP BY company
ORDER BY change DESC, company;

-- Compare within company × issue groups present in both periods.
-- Reweight 2026 rates to the 2025 distribution within the shared groups.
-- Test progressively larger groups to see whether sparse groups drive the result.
-- Timeliness uses known statuses. Response mix uses all complaints.
WITH grouped AS (
    SELECT
        company,
        issue,
        received_year,
        count(*) AS complaints,
        count(*) FILTER (WHERE timely_response IN ('Yes', 'No')) AS known,
        count(*) FILTER (WHERE timely_response = 'Yes') AS timely,
        count(*) FILTER (WHERE company_response = 'Closed with explanation') AS explanation
    FROM followup_complaints
    GROUP BY company, issue, received_year
),
common AS (
    SELECT
        prior.complaints AS prior_volume,
        recent.complaints AS recent_volume,
        prior.known AS prior_known,
        recent.known AS recent_known,
        prior.timely AS prior_timely,
        recent.timely AS recent_timely,
        prior.explanation AS prior_explanation,
        recent.explanation AS recent_explanation
    FROM grouped AS prior
    JOIN grouped AS recent USING (company, issue)
    WHERE prior.received_year = 2025 AND recent.received_year = 2026
)
SELECT
    minimum_per_year,
    count(*) AS shared_groups,
    sum(prior_volume) AS shared_2025_complaints,
    sum(recent_volume) AS shared_2026_complaints,
    sum(prior_known) AS shared_2025_known,
    sum(recent_known) AS shared_2026_known,
    sum(prior_timely) FILTER (WHERE recent_known > 0) /
        nullif(sum(prior_known) FILTER (WHERE recent_known > 0), 0) AS timely_2025_comparable,
    sum(recent_timely) FILTER (WHERE prior_known > 0) /
        nullif(sum(recent_known) FILTER (WHERE prior_known > 0), 0) AS timely_2026_comparable,
    sum((recent_timely::DOUBLE / nullif(recent_known, 0)) * prior_known) /
        nullif(sum(prior_known) FILTER (WHERE recent_known > 0), 0) AS timely_2026_at_2025_mix,
    sum(prior_explanation) / nullif(sum(prior_volume), 0) AS explanation_2025_shared,
    sum(recent_explanation) / nullif(sum(recent_volume), 0) AS explanation_2026_shared,
    sum((recent_explanation::DOUBLE / recent_volume) * prior_volume) /
        nullif(sum(prior_volume), 0) AS explanation_2026_at_2025_mix
FROM common
CROSS JOIN (VALUES (1), (10), (25)) AS sensitivity(minimum_per_year)
WHERE prior_volume >= minimum_per_year AND recent_volume >= minimum_per_year
GROUP BY minimum_per_year
ORDER BY minimum_per_year;
