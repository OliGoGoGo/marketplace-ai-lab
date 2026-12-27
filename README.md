# Olivia Wang · Applied AI for Marketplace & Commerce

Research repository: https://github.com/OliGoGoGo/marketplace-ai-lab

## LAB-001 — Who actually needs a coupon?

Part 1: **Acceptance is not incrementality.** Real UCI coupon-survey EDA and an evaluated baseline. No Meituan coupon data, observed redemption, causal lift or profit claim.

- [Public portfolio](https://olivia-wang-marketplace-ai-lab.frillycargo.chatgpt.site)
- [Research report](labs/lab-001/reports/REPORT.md)
- [Data dictionary](labs/lab-001/docs/DATA_DICTIONARY.md)
- [Source hashes](labs/lab-001/docs/source_manifest.json)
- [Research protocol](labs/lab-001/docs/RESEARCH_PROTOCOL.md)
- [Results](labs/lab-001/reports/metrics.json) and [duplicate sensitivity](labs/lab-001/reports/dedup_sensitivity.json)
- [Cloud notebook](labs/lab-001/notebooks/coupon-colab.ipynb)

## Reproduce

Python 3.9+; 3.11 recommended. No external packages or GPU.

```sh
python3 labs/lab-001/src/coupon.py
python3 -m unittest discover -s labs/lab-001/tests
```

The first command downloads the official UCI archive, checks both archive and extracted-file hashes, and regenerates metrics. The test suite verifies AUC ties/ranking, probability scores, profile grouping, unseen-category backoff, safe list parsing, interpolation and result consistency. Each lab owns its source, tests, dependencies and data paths. No Meituan-derived results or inputs are bundled.

Source: In-Vehicle Coupon Recommendation [Dataset]. (2017). UCI Machine Learning Repository. https://doi.org/10.24432/C5GS4P. CC BY 4.0. The data records stated acceptance in hypothetical driving scenarios, not observed purchases. No raw records or participant profiles are bundled.

## Layout

```text
labs/lab-001/         Coupon code, tests, docs, reports, notebook and dependencies
labs/lab-00/          Supply-demand code, synthetic tests and dependencies
site/                 Single public portfolio and frozen coupon download release
docs/                 Repository architecture and migration notes
tools/                Repository-wide checks
.github/workflows/    lab-00, lab-001, repository-checks and portfolio
```

## Evaluation

All 12,684 source rows are retained in the primary EDA. Full predictor-profile hashing prevents identical profiles crossing partitions (8,910 train / 1,907 validation / 1,867 test). No respondent IDs exist, so a person-disjoint guarantee is unavailable. Category probabilities are trained on training data; smoothing is selected by validation log loss. Test ROC AUC is 0.6397, versus 0.5000 for the global-rate baseline. This evaluates survey acceptance only. No confidence interval, uplift, ROI or policy gain is claimed.

## Hosting and cloud execution

The portfolio is currently hosted at the link above. To use GitHub Pages instead, set Settings → Pages → Source to GitHub Actions and manually run “Portfolio publishing”. The site uses relative links and works under a project path. Manually run “LAB-001 coupon checks and reproduction” for a cloud rerun. Local clean-room reproduction and tests passed; cloud workflow execution has not yet been verified.

MT-LIFT was prioritized, but access and license could not be established. Its issue tracker contains a claimed withdrawal notice (poster maintainer identity unverified), and the associated arXiv paper is withdrawn. The coupon study transparently uses UCI data. Incremental coupon targeting remains a proposed Part 2 awaiting an authorized experiment dataset. The separate Meituan delivery EDA is a local supporting deliverable, excluded here because of noncommercial-use restrictions.

## Licenses

Original code: MIT (LICENSE). UCI-derived reports and aggregates: CC BY 4.0 with the attribution above. Changes: aggregated summaries, missingness audit, profile-based split and smoothed category baseline. No affiliation with UCI, the dataset authors or Meituan is implied.


## Parallel research modules

- [LAB-001 coupon](labs/lab-001/README.md): completed research, preserved results.
- [LAB-00 supply-demand](labs/lab-00/README.md): synthetic-only scaffold.
- [Architecture and migration](docs/ARCHITECTURE.md).

```sh
python3 -m unittest discover -s labs/lab-00/tests
python3 tools/check_repository.py
```

The website download remains the frozen self-contained release with its original
`src/coupon.py` commands. The Colab notebook uses that release layout. Repository
commands above use the new module paths. Raw data stays outside Git.
