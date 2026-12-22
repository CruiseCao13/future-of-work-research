# Matching occupations across sources

Last updated 22 December 2026

A title describes a particular job. An occupation groups similar tasks in a statistical system. An industry describes the employer's activity. A single bank may employ software developers, risk analysts and electricians. Preserve all three variables.

## Units and mappings

- Singapore advertisements retain their original employer titles and study families. The [advertisement analysis](../reports/04-job-posting-analysis.md) gives the sampling and counting rules. Local titles by themselves cannot establish Singapore Standard Occupational Classification (SSOC) or International Standard Classification of Occupations (ISCO-08) codes.
- The [US National Employment Matrix](https://www.bls.gov/emp/data/occupational-data.htm) uses a structure based on the 2018 Standard Occupational Classification. Some line items combine occupations. Keep the matrix code as a string, even where its last digit is zero. Retain only the 831 line items and one separate benchmark row 00-0000. Never sum parents with their components.
- The [O*NET® 31.1 Database](https://www.onetcenter.org/database.html) has 1,016 US definitions. A suffix can distinguish narrower units, including 15-2051.01 for business intelligence analysts. The [matrix link file](../tables/comparison_profiles.csv) tries only the base extension .00. This produces 819 candidate links and 12 unmatched line items. Matching numbers can conceal different breadth. Treat the 738 nonmissing automation pairs as exploratory.
- The [50-role concordance](../tables/comparison_roles.csv) presents analyst-selected task proxies. A role's first candidate and scope restriction appear in [the manual register](../data/metadata/comparison_roles.csv). Read the definition and task in the [profile file](../data/snapshots/comparison_onet.csv) before applying a candidate. This list compresses to 33 occupation profiles and 26 candidate parent codes. It cannot support 50 independent wage estimates.

For example, a railway engineer designing infrastructure may resemble a transportation engineer. A locomotive driver does different work. A data engineer who builds a warehouse differs from a platform programmer. An AI governance role centred on compliance differs from model testing. If duties cannot resolve a case, retain multiple candidates or no code. Do not transfer US pay, training requirements or projected growth to an individual Singapore advertisement.

## Singapore wage labels and official international correspondence

The June 2025 [MOM wage file](../data/snapshots/sg-2026-12-22/wages.csv) supplies labels without occupation codes. We derived candidate codes for that specific release. All 523 labels matched one unique five-character title in the [SSOC 2024 classification structure](https://www.singstat.gov.sg/files/b4cb5e81-91bd-4b21-9745-e09383ee6d8e.xlsx) after changing case only. No punctuation removal, synonym matching, approximate matching or role inference was needed. The mapping is our reconstruction. It does not mean that a job advertisement with similar wording should inherit the code.

The [official correspondence workbook](https://www.singstat.gov.sg/files/64fec1e2-8a1f-426b-87f7-07b29aae61b3.xlsx) contains directional tables. Use the SSOC2024-ISCO08 sheet and check the title against the structure independently. Both workbooks carry a revision date of 21 March 2024. In the 523 matched rows, 482 have one ISCO destination, 38 have two or more destinations flagged as partial, and three have no destination. The three codes are 33491, 33492 and 33493. No weights for fractional allocations are available. Preserve multiple destinations as a sorted list separated by vertical bars and exclude them from group-level calculations. Never add medians or treat several occupations mapping to the same code as independent estimates of its wage.

The [derived lookup](../data/snapshots/comparison_codes.csv) retains a SHA-256 key of each case-folded MOM label and the numeric classification links. The [published join](../tables/comparison_ssoc.csv) uses the original MOM wording and one row per label. The [dispersion table](../tables/comparison_isco.csv) includes only groups with at least two unambiguous labels. For each group take the maximum divided by minimum label median, then report the unweighted median of those ratios. In [report 21](../reports/21-occupational-comparison.md) we test sensitivity to group size, pay concept and possible upper-end concentration. This estimates the loss of detail from grouping. A worker-level ISCO median would require the underlying distributions and worker counts.

Attribution is to the Singapore Department of Statistics, [SSOC 2024](https://www.singstat.gov.sg/standard-classifications/national-classifications/singapore-standard-occupational-classification-ssoc), and the Ministry of Manpower, [Resident Occupational Wages, June 2025](https://data.gov.sg/datasets/d_9917e751f7498502f70052a940a3f312/view). See [SingStat terms](https://www.singstat.gov.sg/terms-of-use) and the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence). The workbooks are not republished. Before linking US codes to these observations, obtain a separate versioned SOC–ISCO bridge and check task boundaries. No official three-way equivalence is claimed.

## Occupational profiles and skill distance

In the US database, select the highest available task importance rating by occupation, breaking ties by ascending task ID. For work context use degree of automation (4.C.3.b.2, scale CX). Exclude explicit suppression flags. Blank flags remain visible for estimates without an explicit recommendation. Keep rating date, source and, for automation, response count when available. There are 911 profiles with a selected task. Ratings can predate the 2016 baseline, so they serve as descriptive reference material only.

The [skills snapshot](../data/snapshots/comparison_skills.csv) retains essential skills, transferable skills and knowledge ratings for matched profiles. The [12 paths](../data/metadata/comparison_paths.csv) compare 35 essential and transferable skills with equal treatment of importance points on the 1–5 scale. For skill *k* compute destination minus origin. Report the two largest increases, the two highest minima across the pair, positive and negative totals separately and the mean absolute difference. Resolve ties by element ID. Leave an entire comparison blank if any of the 35 ratings is missing. Financial risk specialists lack ratings. Comparisons assume equal intervals and comparable assessments across dates. A one-point difference says nothing directly about required months of study, a worker's abilities or screening thresholds.

## Source credit and permissions

The US Bureau of Labor Statistics publishes these statistics in the [public domain](https://www.bls.gov/bls/linksite.htm). The [O*NET® 31.1 Database](https://www.onetcenter.org/database.html) is a product of the US Department of Labor, Employment and Training Administration (USDOL/ETA), used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O*NET® is a trademark of USDOL/ETA. This project selected records and columns, renamed fields, matched occupations, calculated differences and built charts. USDOL/ETA has neither endorsed nor tested these changes. See the [database licence](https://www.onetcenter.org/license_db.html).

The [World Development Indicators extract](../data/snapshots/comparison_wdi.csv) uses the World Bank and contributors listed in [the source registry](../data/metadata/comparison_sources.csv), including the ILO, UN Population Division, IMF, national statistical agencies, OECD, Eurostat and International Comparison Program. The eight indicator pages link the [CC BY 4.0 licence](https://creativecommons.org/licenses/by/4.0/). We selected economies and years, reshaped the data and calculated changes and price ratios. The original providers do not endorse this analysis.

## Recollecting the December edition

The committed snapshots suffice for offline analysis. To audit the transforms with newly retrieved files, create a fresh directory under the ignored raw folder. Preserve retrieval dates and compare vintage identifiers and checksums before treating any differences as revisions.

1. Save the [version 31.1 CSV archive](https://www.onetcenter.org/dl_files/database/db_31_1_csv.zip) as `onet.zip`.
2. Direct automated BLS retrieval returned access denied. We used the publicly indexed [Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.Htm). Through permitted manual access, export the all-occupations row and all line items, first 15 fields in source order, UTF-8 tab-separated without header as `bls.tsv`. Preserve em dashes and literal “None”. Check the table heading still reads 2025–35. The registry hashes the normalised CSV for this source. Future releases need a new schema.
3. Save the [ILOSTAT earnings file](https://rplumber.ilo.org/data/indicator/?id=EAR_EMTA_SEX_CUR_NB_A&lang=en&type=label&format=.csv) as `monthly.csv`. ILOSTAT, Wages and Working Time Statistics (COND), EAR_EMTA_SEX_CUR_NB_A, accessed 22 December 2026. The project retains selected facts from the three countries for 2021 and checks the original coverage notes. See [ILOSTAT citation terms](https://ilostat.ilo.org/about/dissemination-and-analysis/).
4. Download the World Bank API vintage only once into a new directory. For a reconstruction of the original release name the eight-file subdirectory `2026-12-22` only when using that vintage. The API returns latest revisions. For a later audit adapt the date in the extraction script or use its vintage option.
5. Save the Singapore structure and correspondence workbooks linked above as `ssoc.xlsx` and `isco.xlsx`. Keep the local MOM snapshot unchanged.
6. Run the extractor into a new comparison directory. Compare hashes and log changes by code and year before considering promotion.

```sh
python -m src.comparison.world data/raw/comparison/audit/NEW_DATE
python -m src.comparison.extract data/raw/comparison/rebuilt --raw data/raw/comparison/audit --vintage NEW_DATE
python -m src.comparison.analyse
python -m src.comparison.figures
python -m pytest tests/test_comparison.py
```

Replace `NEW_DATE` with the actual collection date. The last three commands always use the committed snapshots. [Extractor](../src/comparison/extract.py) and [API query](../src/comparison/world.py) contain exact source field names and economy codes.
