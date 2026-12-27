# LAB-001 · Coupon acceptance

Completed UCI survey study: acceptance is not incrementality. Research methods,
source attribution, report, metrics and sensitivity analysis are preserved.

From this directory (Python 3.11 standard library):

```sh
python3 -m unittest discover -s tests
python3 src/coupon.py
```

Run the second command in an authorized cloud environment. It downloads the official
UCI archive, verifies hashes, writes ignored `data/raw/` inputs and regenerates
`reports/metrics.json` and `reports/dedup_sensitivity.json`. No LAB-00 dependency.
The `LAB-001 coupon checks and reproduction` workflow reproduces the study, runs unit tests and checks committed metrics in
cloud jobs on project changes or manual dispatch.

`docs/` contains source provenance, schema and protocol. `reports/` contains the
reviewed public research release. `notebooks/coupon-colab.ipynb` intentionally
reproduces the frozen website download, whose legacy internal paths remain valid.
Website download commands are relative to that extracted release, not this repo.
The download ZIP is preserved byte-for-byte to keep existing consumers working.
