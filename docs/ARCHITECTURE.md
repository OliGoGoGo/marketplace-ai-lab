# Parallel research modules

One monorepo, one portfolio, independent project code and execution boundaries.

| Scope | Location | Workflow |
| --- | --- | --- |
| LAB-00 supply-demand | `labs/lab-00/` | `lab-00.yml`: synthetic checks |
| LAB-001 coupon | `labs/lab-001/` | `lab-001.yml`: cloud reproduction and unit checks |
| Repository | `docs/`, `tools/` | `repository-checks.yml`: links, metrics, archive tests |
| Portfolio | `site/` | `portfolio.yml`: manual publishing |

Each module owns its source, tests and dependency declaration. LAB-001 additionally
owns its completed research docs, reports and download-reproduction notebook.
Raw input paths are project-specific and ignored. Authorized cloud jobs must use
separate storage prefixes, identities and protected environments; directories alone
do not enforce access control. Real-data LAB-00 execution is not configured.

## Compatibility contract

Coupon numerical results and provenance files are unchanged. The script now resolves
`docs/`, `reports/` and `data/raw/` within LAB-001 independent of the caller's working
directory. Root commands are in README; module commands are in module README.

The site and downloadable `coupon-research.zip` are frozen public release artifacts,
unchanged by this migration. Their documented legacy commands run inside the ZIP's
`olivia-ai-lab` directory. The Colab notebook intentionally keeps that archive root.
Repository checks extract the ZIP and execute its unit suite, compare published
metrics with canonical module metrics and validate site links. A future updated
release must change the archive, notebook and website instructions together.

Historical delivery EDA moved to `labs/lab-00/src/legacy_eda.py`; it expects a private
manifest and is not an enabled public pipeline. Two generic helpers used in coupon
tests remain in LAB-001's `src/eda.py`; no cross-lab import is required.

## Migration and rollback

The initial scaffold PR retained the legacy root layout. This follow-up migrates
LAB-001 and names all four workflows consistently. No automatic website deployment
is added. Revert this follow-up commit to recover the prior layout; results and
published release bytes are unaffected. UCI reproduction runs in its own cloud job on project changes and manual dispatch.
LAB-00 synthetic tests do not establish real-data reproducibility.
