# Marketplace AI Lab

**Marketplace Decision Science & Applied AI**

Independent research and engineering by **Olivia Wang**.

Exploring how data, experimentation, machine learning and optimization can improve
marketplace growth, matching efficiency and resource allocation. The lab connects
business questions to measurable decisions, reproducible evaluation and practical
implementation, with attention to tradeoffs among users, merchants, fulfillment
participants and the platform.

[Portfolio](https://olivia-wang-marketplace-ai-lab.frillycargo.chatgpt.site) ·
[Completed coupon study](labs/lab-001/reports/REPORT.md) ·
[Architecture](docs/ARCHITECTURE.md)

## Research directions

| Research track | Questions | Methods to investigate |
| --- | --- | --- |
| Marketplace efficiency & fulfillment | Where do delays originate? How should ETA balance accuracy and reliability? How can matching account for availability, acceptance and workload? | Operational diagnostics, forecasting, calibrated prediction, constrained optimization and simulation |
| Growth & incremental value | Which offers or ads cause additional behavior? Who should receive a limited incentive budget? How do short-term conversion and longer-term value differ? | Experimentation, causal inference, heterogeneous treatment effects and policy evaluation |
| Discovery & personalization | How can users find relevant supply? How should new users and merchants be served? How should ranking balance relevance, coverage and experience? | Retrieval, ranking, cold-start modeling, multi-objective evaluation and feedback-bias analysis |

The scope includes demand–supply optimization, ETA, coupons, advertising
incrementality, personalization and recommendation. These tracks are a research
agenda; they are not a claim that every topic has an implemented model.

Work may take the form of problem and method reviews, paper or public-system
replications, baseline comparisons, ablations, model applications and original
solution experiments. AI is evaluated through concrete questions: whether a
representation helps cold start, whether a more complex model justifies its cost,
and whether improved prediction translates into a better decision.

## Current projects

| Project | Current status | Evidence and next step |
| --- | --- | --- |
| [LAB-00 · Supply–demand](labs/lab-00/README.md) | **Engineering scaffold; synthetic checks only** | Isolated code, tests and workflow. No published Meituan findings or validated optimization model. Next: authorized data/schema review and operational diagnostics. |
| [LAB-001 · Coupon acceptance](labs/lab-001/README.md) | **Part 1 completed; cloud reproduction verified** | UCI survey analysis and an evaluated acceptance baseline. [Report](labs/lab-001/reports/REPORT.md), [metrics](labs/lab-001/reports/metrics.json) and [sensitivity analysis](labs/lab-001/reports/dedup_sensitivity.json). Incremental targeting is proposed, pending suitable authorized experimental data. |

### LAB-001: acceptance is not incrementality

The study retains all **12,684** survey rows. Predictor-profile grouping prevents
identical profiles crossing train, validation and test partitions. Held-out ROC AUC
is **0.6397**, versus **0.5000** for the global-rate baseline. This measures stated
acceptance in hypothetical driving scenarios, not observed redemption, causal
lift or profit. Respondent IDs are unavailable, so person-disjoint evaluation
cannot be guaranteed.

[Data dictionary](labs/lab-001/docs/DATA_DICTIONARY.md) ·
[Source hashes](labs/lab-001/docs/source_manifest.json) ·
[Research protocol](labs/lab-001/docs/RESEARCH_PROTOCOL.md) ·
[Colab notebook](labs/lab-001/notebooks/coupon-colab.ipynb) ·
[Verified cloud reproduction](https://github.com/OliGoGoGo/marketplace-ai-lab/actions/runs/52152970859)

## Next research questions

These are proposed studies, not completed results. Progress depends on usable data,
publication permission and evaluation feasibility.

1. **Fulfillment diagnostics and ETA:** establish event-level definitions, identify
   delay components, compare simple and learned ETA baselines using time-aware
   splits, and evaluate error, tail risk and calibration.
2. **Matching under constraints:** compare a simple assignment policy with policies
   incorporating workload and acceptance probabilities. Report simulation
   assumptions and sensitivity; do not interpret simulated gains as live impact.
3. **Incremental incentives:** with authorized treatment/control data, compare
   response targeting and incremental targeting under a budget. Evaluate uncertainty
   and costs; do not infer uplift from the current acceptance survey.
4. **Ads measurement:** investigate experiment design and incremental conversion
   measurement with suitable exposure, assignment and outcome data. Attribution
   and incremental impact must be distinguished.
5. **Recommendation and personalization:** compare retrieval/ranking baselines and
   cold-start representations, then examine relevance, coverage, feedback bias,
   latency and cost. Offline ranking metrics alone do not establish business lift.

Initial depth is prioritized in fulfillment/ETA and incentives. Ads and recommendation
remain candidate follow-on projects rather than empty modules or promised deliverables.

## Reproduce and verify

Python 3.11 recommended; current modules use the standard library only. From the
repository root, run offline checks:

```sh
python3 -m unittest discover -s labs/lab-001/tests
python3 -m unittest discover -s labs/lab-00/tests
python3 tools/check_repository.py
```

For full LAB-001 reproduction, run the **LAB-001 coupon checks and reproduction**
GitHub Actions workflow, or execute the following in an authorized cloud workspace:

```sh
python3 labs/lab-001/src/coupon.py
```

The downloader checks official archive and extracted-file SHA-256 hashes, stores
ignored raw inputs within LAB-001 and regenerates the two committed result files.
[The migrated cloud pipeline passed full reproduction](https://github.com/OliGoGoGo/marketplace-ai-lab/actions/runs/52152970859).
LAB-00 checks use invented counts only and do not validate real-data research.

## Repository and cloud workflows

```text
labs/
  lab-00/             Supply-demand scaffold, source, tests and dependencies
  lab-001/            Coupon source, tests, docs, reports, notebook and dependencies
site/                 One portfolio and the frozen coupon download release
docs/                 Repository architecture and migration notes
tools/                Repository-wide checks
.github/workflows/
  lab-00.yml          LAB-00 synthetic checks
  lab-001.yml         Coupon reproduction, tests and result comparison
  repository-checks.yml  Site paths, published metrics and download compatibility
  portfolio.yml       Manual GitHub Pages publication
```

Each lab owns its dependencies, data paths and workflow. Research computation runs
in authorized cloud environments; restricted inputs require separate storage and
access controls. Directories and branches alone do not enforce data permissions.
See [engineering conventions](AGENTS.md).

## Portfolio and published download

The public portfolio is hosted on chatgpt.site. Repository pushes do not automatically
publish that hosted copy. GitHub Pages is an optional separate deployment: configure
Pages to use GitHub Actions and manually run **Portfolio publishing**.

The [coupon ZIP](site/downloads/coupon-research.zip) is a frozen, self-contained
release with its original `src/coupon.py` commands. The paired Colab notebook uses
that extracted release layout; repository commands use the module paths above.
Compatibility checks execute the archived test suite and compare released metrics.

## Data, evidence and licenses

Do not commit raw restricted data, participant records, credentials or unreviewed
outputs. No Meituan dataset is bundled. Future publication requires source and
license review. Completed analyses, replications, simulations and proposed studies
must be labeled separately; historical correlation is not a causal effect.

LAB-001 source: *In-Vehicle Coupon Recommendation* [Dataset]. (2017).
UCI Machine Learning Repository. [DOI: 10.24432/C5GS4P](https://doi.org/10.24432/C5GS4P),
CC BY 4.0. Changes include aggregated summaries, missingness auditing, profile-based
splits and a smoothed category baseline.

Original code: [MIT](LICENSE). UCI-derived reports and aggregates: CC BY 4.0 with
attribution above. No affiliation with or endorsement by UCI, the dataset authors
or Meituan is implied.
