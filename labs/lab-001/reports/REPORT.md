# LAB-001 — Who actually needs a coupon?

## Part 1: Acceptance is not incrementality

Olivia Wang · Applied AI for Marketplace & Commerce · 26 December 2026

**Completed:** real-data EDA and held-out acceptance baseline. **Not completed:** coupon uplift, profit optimization, or a deployed targeting policy.

### The question
Can an observed willingness to accept a coupon justify subsidizing a purchase? First, establish what an available public dataset can measure; then identify the evidence needed for an incremental targeting decision.

### Source decision
MT-LIFT was the preferred Meituan coupon dataset. The author-linked Google download redirected to sign-in, its repository has no explicit dataset license, and a [repository issue](https://github.com/MTDJDSP/MT-LIFT/issues/5) claims public access was withdrawn for privacy-policy reasons. The issue is signed “The MT-LIFT Authors,” but GitHub marks its posting account as author_association NONE; authorship is not independently verified. The [linked arXiv record](https://arxiv.org/abs/2402.03379) independently shows that the paper was withdrawn for revision. We did not obtain MT-LIFT rows and did not use unofficial mirrors.

To keep the coupon research moving, this study uses the official [UCI In-Vehicle Coupon Recommendation dataset](https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation), DOI [10.24432/C5GS4P](https://doi.org/10.24432/C5GS4P), licensed **CC BY 4.0**. This is a substantive change of dataset and measurement target: **it is not Meituan data**. It contains Mechanical Turk survey responses about hypothetical driving scenarios, not observed coupon redemption or purchase transactions. The separate Meituan delivery EDA remains supporting work; it does not answer the coupon question.

### Data and quality
The official ZIP was downloaded and hashed, and the complete CSV was analyzed: **12,684 rows**, **25 predictors**, and one binary response `Y`. There are **7,210 positive responses (56.84%)**. This is the share of survey rows indicating acceptance, not the share of unique people, actual redemptions, or incremental purchases.

We found **74 exact duplicate rows** and **23 predictor profiles with both labels**. The primary analysis preserves source rows; a deduplicated sensitivity analysis is reported separately. No row is silently deleted or imputed. `toCoupon_GEQ5min` is constant, and the two direction flags are complementary in every row. `car` is nearly empty and is excluded from the baseline.

| Field with missing entries | Missing rows | Share |
|---|---:|---:|
| car | 12,576 | 99.15% |
| Bar | 107 | 0.84% |
| CoffeeHouse | 217 | 1.71% |
| CarryAway | 151 | 1.19% |
| RestaurantLessThan20 | 130 | 1.02% |
| Restaurant20To50 | 189 | 1.49% |

### Descriptive findings

| Coupon category | Survey rows | Stated acceptance |
|---|---:|---:|
| Bar | 2,017 | 41.00% |
| Carry out & Take away | 2,393 | 73.55% |
| Coffee House | 3,996 | 49.92% |
| Restaurant(20-50) | 1,492 | 44.10% |
| Restaurant(<20) | 2,786 | 70.71% |

Category differences are observational descriptions of this survey. They do not isolate an offer effect: coupon categories differ in scenario context and respondent characteristics. No subgroup difference is described as causal. We publish no row samples or demographic targeting recommendations.

### A modest prediction baseline
We compare a constant probability estimated on training data against one smoothed acceptance probability per coupon category. The latter uses only `coupon` as a predictor, with `(category positives + alpha × training base rate)/(category count + alpha)`; unseen categories fall back to the training mean.

A deterministic SHA-256 hash of the full predictor profile assigns rows to train/validation/test with 70/15/15 bucket proportions. The actual sizes are **8,910 / 1,907 / 1,867**. Identical predictor profiles stay in one partition, including conflicting-label rows. Respondent IDs are absent, so this does **not** guarantee person-disjoint evaluation. This is a profile-held-out survey benchmark, not a temporal or real-world generalization test.

Smoothing candidates 1, 10 and 100 are compared on validation log loss only; **alpha = 100** is selected. The training-only model is frozen before scoring the test set. The test set is not used to refit, select a policy, or choose the smoothing parameter.

| Held-out metric | Global-rate baseline | Coupon-category baseline |
|---|---:|---:|
| ROC AUC | 0.5000 | 0.6397 |
| Log loss (lower is better) | 0.6826 | 0.6481 |
| Brier score (lower is better) | 0.2448 | 0.2282 |

This establishes a reproducible benchmark for stated acceptance. It is not a model of who needs an incentive, and the score is not a business outcome. No confidence interval is claimed because the unknown respondent grouping makes an independent-row bootstrap questionable.

Deduplicated sensitivity: **12,610 rows**, test category-baseline AUC **0.6391** and log loss **0.6484**. This sensitivity is disclosed separately; it is not used to select the primary model.

### The causal gap
Everyone in these survey scenarios is being asked about a coupon. The data lacks a randomized no-coupon control, actual purchases, realized offer costs, margins and full assignment propensities. Predicting `P(accept | coupon, context)` cannot identify `E[purchase(offer) - purchase(no offer) | context]`. A customer who accepts might have bought anyway. No AUUC, Qini, ATE, CATE, incremental conversion, budget savings or ROI is reported from these rows.

### Proposed next experiment — not run
For a future authorized campaign dataset, define impression-level eligibility before randomization, include a no-offer arm and documented coupon arms, record assignment probability and compliance, define a fixed conversion window and outcome maturity, and log actual discount cost and contribution margin. Audit pre-treatment balance and attrition. Pre-register the primary contrast and correct or prioritize multiple treatment comparisons. Freeze a validation-selected targeting policy and evaluate on an untouched experiment holdout with an appropriate uncertainty calculation. Under the experiment's assumptions, the relevant decision metric is incremental contribution margin after incentive costs, not acceptance probability. Do not infer treatment semantics (including which MT-LIFT label is control) without provider documentation.

### Reproduce and attribution

Run from `labs/lab-001/` in this repository, or the root of the frozen website download:

```sh
python3 src/coupon.py
python3 -m unittest discover -s tests
```

Only Python 3.9+ standard-library modules are used. `docs/source_manifest.json` records both archive and extracted-file SHA-256. The script fails on changed bytes. This analysis ran locally; the supplied notebook and workflow are cloud rerun paths, not completed cloud runs.

Dataset credit: **In-Vehicle Coupon Recommendation [Dataset]. (2017). UCI Machine Learning Repository. https://doi.org/10.24432/C5GS4P.** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived processing: row-preserving aggregation, missingness audit, profile split and smoothed category baseline. Dataset authors and UCI do not endorse this project.

Introductory paper: Tong Wang, Cynthia Rudin, Finale Doshi-Velez, Yimin Liu, Erica Klampfl and Perry MacNeille (2017), *A Bayesian framework for learning rule sets for interpretable classification*, Journal of Machine Learning Research, 18. This portfolio's author Olivia Wang is not claimed to be an author of that paper.
