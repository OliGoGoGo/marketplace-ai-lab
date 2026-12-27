# LAB-00 · Marketplace Supply–Demand

Status: isolated engineering scaffold; no Meituan data or research findings.

This module owns its code, dependencies, tests and future private cloud execution.
LAB-001 is its parallel sibling at `labs/lab-001/`. Each lab owns its paths.

## Smoke check (synthetic only)

Python 3.11, standard library only. From the repository root:

```sh
python3 -m unittest discover -s labs/lab-00/tests
```

The `LAB-00 synthetic checks` workflow runs this command in a separate cloud job.
It never downloads restricted data or uploads research artifacts. These checks
validate the module scaffold, not a supply-demand model or a Meituan reproduction.

## Data boundary

Use an access-controlled cloud workspace and a LAB-00-specific storage prefix and
identity for authorized research. Do not use LAB-001's data, credentials or cache.
Keep raw data, processed rows, identifiers and generated outputs outside Git.
No downloader is included. Before enabling a real-data job, record the exact source,
version/hash, authorized access, applicable license and approved publication scope
in private storage. Do not infer redistribution permission from a public URL.

Reserved ignored directories: `data/`, `artifacts/`, `reports/`. Publish only explicitly
reviewed aggregate results by copying approved files into the single `site/` tree.
A future real-data workflow must use its own protected environment and credentials,
no PR-triggered secret access, no raw-data logs, and no blanket artifact uploads.

`src/legacy_eda.py` is legacy supporting code with unavailable input manifests. It is not
LAB-00's entry point; adopting it requires a separate schema and provenance review.
