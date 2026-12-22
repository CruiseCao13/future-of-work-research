SELECT year, count(*) AS labels, avg(mthly_gross_wage_50_pctile) AS mean_median,
stddev_samp(mthly_gross_wage_50_pctile) AS sd_median,
quantile_cont(mthly_gross_wage_50_pctile,0.25) AS p25_median,
median(mthly_gross_wage_50_pctile) AS median_median,
quantile_cont(mthly_gross_wage_50_pctile,0.75) AS p75_median
FROM wages GROUP BY year ORDER BY year;
