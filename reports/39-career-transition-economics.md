# 39 · A first job that creates a second option

22 December 2026 · Singapore · EXP-030

## Test the bridge before pricing the destination

The reference worker can describe equipment incidents, handovers and resource constraints. These are hypotheses to test with a work sample. An engineering qualification by itself does not show commercial experience. Of the 20 requested titles, only four pass the narrow screen at least once across the two archives. Counting adjacent jobs exposes additional ways to gain the missing experience.

| Title family | First snapshot strict | Workable archive strict | Workable posters | Workable entry cues | Cues dated 2026 |
|---|---:|---:|---:|---:|---:|
| Business analyst | 2 | 12 | 7 | 2 | 1 |
| Operations analyst | 1 | 2 | 1 | 1 | 1 |
| Data analyst | 2 | 1 | 1 | 0 | 0 |
| Service engineer, including field roles | 1 | 10 | 5 | 1 | 1 |
| Operations executive or associate | 6 | 10 | 5 | 4 | 2 |
| Procurement officer or similar | 1 | 4 | 2 | 0 | 0 |
| Project engineer | 1 | 8 | 2 | 0 | 0 |
| Data scientist | 1 | 5 | 3 | 1 | 1 |

The [full crosswalk](../data/metadata/opportunity_routes.csv) covers 20 destinations plus six possible bridges or alternatives. Use the [title rules](../src/expansion/analyse.py) with one first match. Require each frame's strict location flag, exclude internships, senior cues and obvious software reliability titles for a physical transition. Asset management is unresolved without duties. The legacy internship field uses title wording. The service family includes titles without the word field. Report 38 restricts to 2026 dates and retains senior cues. This table uses all archive dates and removes senior titles. Workable entry cues mix a vendor tag with explicit text. These are permissive filters. The strict group still includes contract work, positions with experience requirements and potentially expired notices. Nine of 12 archived business analyst rows have no numeric experience floor detected. Treat every one as unknown.

## Adversarial re-screen

A second filter requires a 2026 Workable date and removes contract flags, explicitly part-time roles and titles containing manager, managerial or freelance. Of 62 original archive matches, 30 remain, including eight with an entry cue. Requiring an explicit full-time tag leaves 27. Business analyst falls from 12 to five, service engineering from ten to two and data analyst from one to zero. The sole initial data analyst row was freelance. Only two of the ten service titles literally mention field service.

XW-C87CC279A2 and XW-F578036101 reveal management duties missed in the first pass. A managerial title can also signal false exclusion, as XW-930AA21224 illustrates. XW-BE92C85119 describes manufacturing analytics under data science. It misses the industrial data scientist phrase. Do not interpret a zero in the narrow label column as absence of a task.

## What a title can conceal

| Documented example in the [Workable extract](../data/processed/expansion_ads.csv) | Attainable first task | Barrier or counterexample |
|---|---|---|
| XW-556C042577 product support as business analysis | Reproduce a complaint and translate it into a test. Diploma or degree across fields accepted. | XW-39EA1E6FFE expects SQL, data integration and prior delivery experience. |
| XW-5DBB864487 merchant operations | Investigate a failed transaction. New graduates and 0–2 years welcomed. | Derivatives operations XW-BF130861EA asks for finance or business study and Excel automation even for graduates. |
| XW-E59CEA178E service engineer | Explain a mechanical fault and an escalation. Little prior experience is allowed. | XW-2F4AC69761 asks for an electrical degree, three rail years and existing permission. |
| XW-0B55080731 materials procurement | Track a delayed order and quantify effects on production. Engineering study is relevant. | Two relevant years and ERP exposure make this a second move for many entrants. |
| XW-BAEC7C0A67 junior data science | Validate a time series with Python and SQL. A related bachelor's can suffice. | Strong projects or an internship, statistics and libraries are expected. This is a single example. |

A stringent reviewer could reject all five for a particular person. An explicit invitation is evidence of an advertised route, with no applicant denominator, selection rate or proof of employer willingness to sponsor.

## Cost and transfer

The [route table](../tables/opportunity_routes.csv) places June 2025 resident occupational quartiles beside titles. Maintenance planners span S$3,150–6,492 in the middle half, purchasing agents S$3,054–5,353 and the statistical officer/data analyst composite S$4,561–7,375. The first two are bridge references. None is an entry offer or an earnings floor. A planning move could reduce pay. Test a negative monthly difference using [the mobility grid](../tables/opportunity_simulation.csv) before changing roles.

Start with a bounded project inside the existing job if permitted. Ask for documented responsibility for data quality, scheduling, service records or customer exceptions. Repeated exceptions teach rules that transfer better than employer-specific screens. Portability of equipment licences, customer language and work rights must be established separately. Automation can eliminate routine inputs while leaving accountable escalation, or remove even the bridge. Test both by checking the next vacancy's assigned decisions.

[Role-level evidence](../tables/opportunity_links.csv) · [Official wage population](05-salary-and-compensation.md) · [Screen implementation](../src/opportunity/routes.py) · [Practical sequence](47-actionable-pathways.md)
