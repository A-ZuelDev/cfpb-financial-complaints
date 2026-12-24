-- One row per month and combination of complaint dimensions.
-- Each cleaned complaint contributes to one group.
SELECT
    CAST(date_trunc('month', date_received AT TIME ZONE 'UTC') AS DATE) AS month,
    sub_product,
    issue,
    sub_issue,
    company,
    company_response,
    count(*) AS complaint_count,
    count(*) FILTER (WHERE timely_response = 'Yes') AS timely_count,
    count(*) FILTER (WHERE timely_response IN ('Yes', 'No')) AS known_timeliness_count
FROM complaints
GROUP BY ALL
ORDER BY month, sub_product, issue, sub_issue, company, company_response
