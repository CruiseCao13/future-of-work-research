# Economic opportunity discovery · design log

22 December 2026 · Release candidate 2026.12.22-2. The v0.1.0 replication preceded this design. The MOF catalogue, its examples and the first study are known. This is an exploratory design, without registered significance tests.

| ID | Question and prior expectation | Deliberate challenge |
|---|---|---|
| EXP-026 | Do Singapore agencies actually award repeat work for verification, integration and equipment support? Expect more evidence for established operating needs than stand-alone AI evaluation. | Use distinct tender numbers rather than supplier rows. Include unsuccessful awards separately. Require different agencies and years and remove the largest buyer. Audit literal matches and inspect selected scopes. |
| EXP-027 | Can a small supplier enter the resulting markets? Expect documented contracts to overstate solo access. | Check bundled scope, supplier recurrence and single-supplier observations. Stress an unpaid sales funnel and zero sales. No inference about profits or company size from an award. |
| EXP-028 | Can a part-time career investment pay back before its task premium expires? | Compare a reversible demonstration, a longer course and postgraduate study with continued work. Include failure, compressed earnings gaps, income loss, a delay and zero benefit. |
| EXP-029 | Does a stable career ordering survive a change of objectives? | Hold observations fixed and vary weights separately from eligibility screens. Compare Pareto status and regret. Decline comparisons when important inputs are missing. |
| EXP-030 | Which of the requested transitions have direct evidence of a route for an entrant? | Distinguish literal hiring evidence, lower-level bridges, occupational pay analogues and unsupported titles. Exclude internships and multi-location listings in the strict test. |

## EXP-031 · Is a monitoring service technically useful?

Before computing recurrence rates, a scan of selected GeBIZ titles revealed two similar building monitoring notices and some spurious keyword hits. Compare a simple normalised title match against within-agency word-set similarity of at least 0.60 (stress at 0.45 and 0.75). Require five distinct informative tokens per title. For each of FY2024 and FY2025, use only earlier fiscal years to build a lookup. Score each current decision once. Compare a one-year archive with all earlier years. Inspect false links, amount and incumbent changes and abstentions. An enriched match is evidence for further review only. A retrospective archive can test retrieval, not the timeliness of a live notification or willingness to pay. Reject a launch based on hit counts alone.

## EXP-032 · Energy screening under changing demand

Before computing building-level distributions, test a second low-cost service prototype using BCA data. Do prior high-intensity buildings remain high within building type and size a year later? For groups of at least 20 usable observations, test a top-quartile flag against a naive peer rate and report attrition. Compare the pre-disruption and 2020 vintages if available. Use neither realised savings nor revenue as an outcome. Same-file historical values can be revised and the reporting frame may select survivors.

## Executed results and reproducibility

All experiments below use dataset 2026.12.22-2. Run `make analyse` then `make figures` and `make verify-r` after setup. The machine-readable inputs, decision units and exclusions are documented in [the opportunity methods](../methodology/opportunities.md). These are comparisons and scenario tests, without population inference.

| ID | Finding and alternative interpretation | Output |
|---|---|---|
| 026 | 56 upkeep awards, 48 outside the largest buyer. No narrow model-check hit, but the post-review expansion catches a real validation award and a lease-model false positive. Hidden demand remains possible. | [Purchasing](../reports/36-second-order-ai-opportunities.md) |
| 027 | The 9,294 single-record suppliers category decisions include 7,296 with a recurring supplier label. With 30 sales approaches and one eight-hour S$500 sale the illustrative economic balance is −S$30. Reducing delivery to three hours raises it to +S$70. This is an illustrative condition, with unknown actual sales effort. | [Sales grid](../tables/opportunity_funnel.csv) |
| 028 | At four years of study and six months to full benefits, adding six months eliminates all positive cash inflows in a five-year window. A two-year course changes the result. No realised premium is observed. | [Simulation](../reports/43-economic-mobility-simulation.md) |
| 029 | Removing the binary degree variable displaces eight of ten balanced leaders. Restricting workplace training changes the minimum-regret choice. US-only preference diagnostic. | [Regret](../reports/44-robust-career-decision-framework.md) |
| 030 | Four of 20 direct target labels survive a location, seniority and internship screen at least once. Additional bridge roles have direct hiring evidence. Phrase ordering hides related roles. The post-review archive sensitivity removes 32 of 62 candidate rows. | [Transitions](../reports/39-career-transition-economics.md) |
| 031 | FY2025 review flags rise from 60 to 535 with the similarity rule. Only 11 of 30 sampled nonexact pairs have close scope under a strict review. The proposed tool requires human review. | [Backtest](../tables/opportunity_backtest.csv) |
| 032 | In the 2020 BCA file 117 of 132 high observations stay high from 2019 to 2020. Similar persistence in earlier frames may reflect stable use differences. No intervention effect or bill savings are measured. | [Building screen](../tables/opportunity_energy.csv) |

Pre-analysis design commits are `00d24d7` (026–030), `0785b15` (031) and `1403d6e` (032). Eligibility refinements, tied-score diagnostics and wider language matching were exploratory checks after inspection.
