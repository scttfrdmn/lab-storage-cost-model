# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-15

### Added
- Single-file Lab Storage Cost Model page (`index.html`): storage bill over time
  for a growing lab, keep-or-recompute break-even, and a reference sheet of rates
  and assumptions.
- S3 rates from the AWS Price List (us-east-1, published 2026-10-15) and EC2 rates
  from instances.vantage.sh (2026-10-12), embedded in the page.
- `pricing/refresh.py` to pull current S3 rates from the public AWS Price List.
- Published on GitHub Pages.

[0.1.0]: https://github.com/scttfrdmn/lab-storage-cost-model/releases/tag/v0.1.0
