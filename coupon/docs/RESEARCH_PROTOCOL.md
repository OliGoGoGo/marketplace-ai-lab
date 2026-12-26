# Coupon research protocol

## Completed Part 1
Question: how much can coupon category explain stated acceptance in a real public survey?
Input: UCI 603, complete verified CSV. Primary analysis retains source rows. Profile-hash split, 70/15/15 buckets. Baselines: global training mean and coupon-category empirical rates shrunk toward it. Hyperparameter selection: validation log loss, alpha in {1,10,100}. Frozen training model evaluated once on test. Exact-duplicate sensitivity reported separately. No causal or profit claim.

## Planned Part 2: incremental coupon targeting
Blocked until an authorized experiment dataset is available. MT-LIFT was preferred, but its access and licensing are unresolved and a withdrawal notice appears in its issue tracker. Do not bypass this with an unapproved mirror.

Required evidence: experiment assignment, verified control/arm meaning, pre-treatment features, propensities, mature conversion labels, cost and margin. If multiple coupons exist, compare each pre-specified arm against verified control with appropriate multiplicity handling. Preserve experiment/episode units across splits, use chronological holdouts if timestamps permit, and prevent repeated-entity leakage. Do not create a claim of randomized treatment from feature balance alone.

Proposed baselines: no-offer policy, randomized offer policy at matching budget, constant average-effect policy, then a simple uplift learner. Lock policy thresholds on validation data and estimate held-out value and uncertainty under explicit identification assumptions. If costs or margins are unavailable, report sensitivity to stated assumptions; do not report realized profit.
