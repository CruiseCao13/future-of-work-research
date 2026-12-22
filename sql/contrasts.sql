WITH ads AS (
    SELECT *, list_contains(string_split(skills, '|'),'Python')
         OR list_contains(string_split(skills, '|'),'SQL') AS analytics_term
    FROM read_csv_auto('data/processed/hiring_ads.csv', all_varchar=true)
), comparison AS (
    SELECT family AS cohort, * FROM ads WHERE family IN ('Data science','Data engineering')
    UNION ALL
    SELECT CASE WHEN segment IN ('Trading and investment','Financial technology') THEN 'Finance' ELSE segment END AS cohort, *
    FROM ads WHERE segment IN ('Trading and investment','Financial technology','Industrial and physical systems','Logistics')
), samples AS (
    SELECT 'inclusive' AS sample,* FROM comparison
    UNION ALL SELECT 'strict' AS sample,* FROM comparison WHERE sg_only='1'
), firm AS (
    SELECT sample,cohort,employer,count(*) AS ads,count(*) FILTER (WHERE analytics_term) AS mentions
    FROM samples GROUP BY ALL
)
SELECT sample,cohort,sum(ads)::INTEGER AS ads,count(*) AS employers,max(ads) AS largest_count,
    sum(mentions)::INTEGER AS python_or_sql, count(*) FILTER (WHERE mentions>0) AS firms_mentioning,
    round(100*sum(mentions)/sum(ads),2) AS ad_share_pct,round(100*avg(mentions/ads),2) AS equal_employer_pct
FROM firm GROUP BY sample,cohort ORDER BY sample,cohort;
