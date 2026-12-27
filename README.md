# Olivia Wang · Applied AI for Marketplace & Commerce

Research repository: https://github.com/OliGoGoGo/marketplace-ai-lab

## LAB-001 — Who actually needs a coupon?

Part 1: **Acceptance is not incrementality.** Real UCI coupon-survey EDA and an evaluated baseline. No Meituan coupon data, observed redemption, causal lift or profit claim.

- [Public portfolio](https://olivia-wang-marketplace-ai-lab.frillycargo.chatgpt.site)
- [Research report](coupon/reports/REPORT.md)
- [Data dictionary](coupon/docs/DATA_DICTIONARY.md)
- [Source hashes](coupon/docs/source_manifest.json)
- [Research protocol](coupon/docs/RESEARCH_PROTOCOL.md)
- [Results](coupon/reports/metrics.json) and [duplicate sensitivity](coupon/reports/dedup_sensitivity.json)
- [Cloud notebook](notebooks/coupon-colab.ipynb)

## Reproduce

Python 3.9+; 3.11 recommended. No external packages or GPU.

```sh
python3 src/coupon.py
python3 -m unittest discover -s tests
```

The first command downloads the official UCI archive, checks both archive and extracted-file hashes, and regenerates metrics. The test suite verifies AUC ties/ranking, probability scores, profile grouping, unseen-category backoff, safe list parsing, interpolation and result consistency. The src/eda.py helpers are shared with separate supporting work, but this public repository bundles no Meituan-derived results or inputs.

Source: In-Vehicle Coupon Recommendation [Dataset]. (2017). UCI Machine Learning Repository. https://doi.org/10.24432/C5GS4P. CC BY 4.0. The data records stated acceptance in hypothetical driving scenarios, not observed purchases. No raw records or participant profiles are bundled.

## Layout

```text
src/                  Downloader, deterministic coupon EDA and baseline
coupon/docs/          Schema, source hashes and research protocol
coupon/reports/       Report, metrics and sensitivity analysis
notebooks/            Colab reproduction notebook
site/                 Responsive English website and downloadable code
 tests/               Statistical and data integrity checks
.github/workflows/    Cloud EDA and GitHub Pages publishing
```

## Evaluation

All 12,684 source rows are retained in the primary EDA. Full predictor-profile hashing prevents identical profiles crossing partitions (8,910 train / 1,907 validation / 1,867 test). No respondent IDs exist, so a person-disjoint guarantee is unavailable. Category probabilities are trained on training data; smoothing is selected by validation log loss. Test ROC AUC is 0.6397, versus 0.5000 for the global-rate baseline. This evaluates survey acceptance only. No confidence interval, uplift, ROI or policy gain is claimed.

## Hosting and cloud execution

The portfolio is currently hosted at the link above. To use GitHub Pages instead, set Settings → Pages → Source to GitHub Actions and manually run “Publish portfolio”. The site uses relative links and works under a project path. Manually run “Reproduce coupon research” for a cloud rerun. Local clean-room reproduction and tests passed; cloud workflow execution has not yet been verified.

MT-LIFT was prioritized, but access and license could not be established. Its issue tracker contains a claimed withdrawal notice (poster maintainer identity unverified), and the associated arXiv paper is withdrawn. The coupon study transparently uses UCI data. Incremental coupon targeting remains a proposed Part 2 awaiting an authorized experiment dataset. The separate Meituan delivery EDA is a local supporting deliverable, excluded here because of noncommercial-use restrictions.

## Licenses

Original code: MIT (LICENSE). UCI-derived reports and aggregates: CC BY 4.0 with the attribution above. Changes: aggregated summaries, missingness audit, profile-based split and smoothed category baseline. No affiliation with UCI, the dataset authors or Meituan is implied.

## Multi-project architecture

This repository is evolving incrementally into a monorepo with one portfolio.
LAB-001 keeps its current paths and reproduction commands.
[LAB-00 supply–demand](labs/lab-00/README.md) is a separate synthetic-only scaffold
with its own tests, dependencies and cloud workflow. Restricted research inputs
belong in authorized private cloud storage, never in Git or website downloads.
See [architecture and migration stages](docs/ARCHITECTURE.md) and
[engineering conventions](AGENTS.md).

```sh
python3 -m unittest discover -s labs/lab-00/tests
python3 tools/check_repository.py
```
