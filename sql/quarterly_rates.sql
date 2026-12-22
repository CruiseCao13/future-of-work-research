SELECT quarter, industry, job_vacancy AS pmet_vacancies, recruitment_rate AS pmet_monthly_recruitment_pct,
job_vacancy_rate AS all_vacancy_pct
FROM rates WHERE quarter LIKE '%-Q2' ORDER BY quarter,industry;
