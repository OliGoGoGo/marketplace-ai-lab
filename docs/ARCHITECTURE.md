# Incremental monorepo architecture

## Decision

Keep one repository and one portfolio. Isolate research by directories, storage,
execution identities and workflows, not long-lived Git branches.

| Project | Code / dependencies | Data / results | Cloud workflow |
| --- | --- | --- | --- |
| LAB-001 coupon (compatibility layout) | `src/coupon.py`, root `requirements.txt`, `tests/` | ignored `data/raw/`; public `coupon/reports/` | `research.yml` |
| LAB-00 supply–demand | `labs/lab-00/src/`, module requirements and tests | private cloud storage; module data and outputs ignored | `lab00.yml` (synthetic only) |
| Portfolio | `site/` | reviewed public files only | existing manual `pages.yml` |

## Migration stages

1. Add LAB-00 and conventions without moving existing files (this change).
2. Implement authorized LAB-00 research in a dedicated cloud environment after
   schema, provenance and license review. Keep credentials scoped to that lab.
3. Move LAB-001 only if maintenance warrants it. First inventory CLI, notebooks,
   archive content, imports, report paths and workflow consumers; provide compatibility
   entry points, regenerate downloads, and compare research results and site links.

`src/eda.py` is historical supporting code, not a working public pipeline: it expects
an absent `docs/source_manifest.json` and Meituan files. Leave it in place for
compatibility; do not silently execute it or copy its inputs into this repository.

## Site and rollback

The current public site is hosted separately on chatgpt.site. Repository changes do
not establish deployment there. GitHub Pages is optional and currently manual.
This migration changes no site files, downloads, existing notebook, coupon code,
committed results or existing workflows. Reverting the migration commit removes
the new module and conventions without relocating LAB-001.

## Review checklist

Run both unit suites and `python3 tools/check_repository.py`. Review the staged
file list for restricted records and credentials. Compare `site/`, `coupon/`,
`src/`, `tests/`, `notebooks/` and existing workflows against the base commit.
Synthetic CI cannot establish real-data reproducibility or license permission.
