# Engineering conventions

- One monorepo, isolated research modules, one portfolio in `site/`.
- LAB-001 paths (`src/coupon.py`, `coupon/`, `tests/`, `notebooks/`,
  `data/raw/`) are compatibility paths. Preserve them until a separately reviewed migration.
- New LAB-00 code belongs in `labs/lab-00/`; never import LAB-001 implementation.
- Each lab owns dependencies, tests, data storage and cloud workflow. Do not share
  credentials, raw-data caches or generated research artifacts between labs.
- Research computation runs in authorized cloud environments. Local verification
  uses unit tests and synthetic fixtures; never fetch restricted Meituan records.
- Never commit credentials, restricted raw/processed rows or unreviewed outputs.
  `.gitignore` is an accident guard, not access control; review staged files.
- Use short-lived branches and PRs. Do not deploy the website or merge automatically.
- Run `python3 -m unittest discover -s tests`, LAB-00 synthetic tests, and
  `python3 tools/check_repository.py` for changes affecting repository boundaries.
- Preserve public URLs, notebook archive paths and completed research results.
  Review publication permissions before adding any LAB-00 result to `site/`.
