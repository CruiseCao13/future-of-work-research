SELECT year, count(*) AS rows_published, count(gross_real) AS cells_with_pay,
count(*) FILTER (WHERE regular AND gross_real IS NOT NULL) AS regular_observed,
median(employment_rate_ft_perm) FILTER (WHERE regular) AS ft_rate_median,
median(gross_monthly_median) FILTER (WHERE regular) AS gross_median,
median(gross_real) FILTER (WHERE regular) AS real_median
FROM graduates GROUP BY year ORDER BY year;
