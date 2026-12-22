# Collection, versioning and rights

The 22 December 2026 Singapore vintage contains eight CSV downloads. [Dataset identifiers](../data/metadata/sg_catalogue.json), [update dates and digests](../data/metadata/sg_vintage.json) and the [source register](../references/sources.csv) distinguish observation, publication and retrieval dates. Empty publication dates indicate that only a version or update time was verified. The reference date never substitutes for first publication. The [claim register](../references/claims.csv) identifies locators and calculations. Synthesis reports point to the underlying report and its entries.

## Official Singapore files

Run `make collect` for current public data.gov.sg series. The collector reads public metadata, initiates each download and polls for the file. Signed download links are transient and excluded from logs. Requests are spaced by at least six seconds with bounded backoff on transient failures, respecting the [public download limits](https://guide.data.gov.sg/developer-guide/api-overview/api-rate-limits). A failure leaves successful downloads cached, returns a failure status after inspecting the remaining sources and prevents a partial update. A repeated run checks local digests. Use a later date or archive a conflicting cache before retrying. New data stay under ignored data/raw/sg-YYYY-MM-DD. Replication always reads [the released data](../data/snapshots/sg-2026-12-22).

- M183901 employment changes, M184071 vacancies and M213801 CPI contain overlapping hierarchies. Convert columns to time indices. Treat dashes and provider missing codes as unknown. Never combine industry totals with their components.
- MOM quarterly vacancy counts include overlapping occupation partitions. Select only the named PMET row per industry for the recruitment join. Keep the all-occupation vacancy rate separate. These series end in Q2 2026. M184071 extends to Q3.
- Occupational Wage Survey fields are resident monthly percentiles for June 2025. Graduate cells stop at the 2024 cohort. Some school names have source encoding artefacts. Exact joins make these imperfections visible and can lose matches.

Contains information from MOM, MOE and the Singapore Department of Statistics via [data.gov.sg](https://data.gov.sg/), downloaded 22 December 2026, under the [Singapore Open Data Licence 1.0](https://data.gov.sg/open-data-licence). The [bibliography](../references/README.md) lists each title. This project has no government endorsement.

## Other sources

[Hiring acquisition](hiring.md) uses board APIs with local caches. [Classification](classification.md) documents the international bulk files and the manual BLS alternative. [Industry methods](industry.md) identify the selected published observations. A direct request for the Q3 report PDF was denied. The official report page provided a readable indexed document and Chart 15 note 8, cross-checked against M184071. No blocked page was bypassed.

## Updating

The [monitor](../src/monitor.py) compares file digests and description fingerprints against the released vintage. An unchanged run creates no review packet. A change produces an isolated dated packet and changelog entry. A description or title change requires a manual method comparison before numerical promotion. Unexpected structures may halt the run. Inspect the job log and preserve the incomplete packet locally. When compatible, the packet regenerates Singapore tables on the locked study windows, a current vacancy comparison and a draft change report. This does not automatically rewrite signed-off prose, international data or the headline series.

[GitHub Actions](../.github/workflows/monitor.yml) schedules a monthly public-source check, with a quarterly review label in January, April, July and October. The workflow requests a review branch and PR only on change. The GitHub token must be permitted to create PRs. If denied, check the logged branch and open the PR through the repository UI. There is no automatic merge. The same historical vintage remains the reference until a reviewed promotion. The local check and simulated change gates have run. Hosted scheduling and automated PR creation are unverified. Recruitment boards have no scheduled job.
