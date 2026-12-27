# Engineering conventions

- One monorepo, parallel `labs/lab-00/` and `labs/lab-001/`, one portfolio in `site/`.
- Each lab owns source, tests, dependencies, documentation, data paths and workflow.
  Never import another lab's implementation or share credentials/raw-data caches.
- Root `docs/` and `tools/` serve the repository. Approved research reports live in
  their owning module. Restricted data and generated LAB-00 outputs stay outside Git.
- Run research computation in authorized cloud environments. Local verification
  uses unit tests and synthetic fixtures; never fetch restricted Meituan records.
- Never commit credentials, raw/processed records or unreviewed outputs. Review
  staged files; ignore rules are not access control.
- Use short-lived branches and PRs; do not deploy or merge automatically.
- Run both module unittest suites and `python3 tools/check_repository.py`.
- Preserve existing research metrics, source provenance and website URLs. The
  published coupon ZIP is a frozen release with a legacy self-contained layout;
  its paired Colab notebook must remain compatible. Do not rewrite it casually.
- `labs/lab-00/src/legacy_eda.py` is historical, requires unavailable private inputs,
  and is excluded from automatic execution and publication.
