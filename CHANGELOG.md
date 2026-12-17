# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.1] - 2026-12-16

### Changed
- Tools: for moving a large backlog in, the page now points to AWS DataSync and AWS Data
  Transfer Terminal instead of Snowball. Snowball closed to new customers in
  November 2025 and shuts down on 31 December 2026.

## [0.3.0] - 2026-12-16

### Added
- Storage bill: a "Global Data Egress Waiver applies to this account" checkbox, on by
  default. Clear it to charge internet egress on restored data downloaded out of
  AWS: $0.09 to $0.05 per GB tiers from the AWSDataTransfer Price List offer. The
  CargoShip archives download compressed bytes, and working-set reads stay in the
  Region. The cost table gains an Egress column, and the caption shows what egress would
  cost without the waiver.
- Assumptions: the waiver's eligibility rules and its 15% cap, measured across the
  whole institution rather than per account, with a link. Also a linked entry for
  the AWS Open Data Sponsorship Program.
- `pricing/refresh.py` prints the egress tiers.

## [0.2.2] - 2026-12-16

### Added
- Search and sharing metadata: a descriptive title, meta description, canonical
  URL, Open Graph and Twitter card tags with a 1200×630 social card, JSON-LD
  (schema.org WebApplication), theme colors, an SVG favicon, an Apple touch icon,
  a noscript notice and `sitemap.xml`.
- `CITATION.cff` for GitHub's "Cite this repository".

## [0.2.1] - 2026-12-16

### Added
- Disclaimer on the page and in the README: an independent project, not affiliated
  with or endorsed by AWS, provided as is under the Apache License 2.0 with no
  representation that the figures are accurate, complete or current.

## [0.2.0] - 2026-12-15

### Added
- Storage bill: a "Glacier Deep Archive, files uploaded as they are" approach. Every
  file goes straight to Deep Archive, one object per file, with $0.05 per 1,000
  uploads, 8 KB (Standard) plus 32 KB (Deep Archive) of overhead per object, and
  every read billed as a standard restore ($0.02 per GB plus $0.10 per 1,000
  requests). Derived data is billed to the 180-day minimum. Also added to the
  "Where the bytes sit" view.
- Storage bill: "Total at each file size" chart and table. They rerun the model at
  every option of the file-size input, with all other inputs unchanged, and
  highlight the selected size; picking a size on the chart sets the input.

### Changed
- CargoShip path: derived archives deleted less than 180 days after the lifecycle
  moves them to Deep Archive are now billed to the minimum.
- Campus-rate series moved to the fifth chart color, so Deep Archive keeps the
  same color in both models.
- Byte amounts under 1 TB are shown in GB.

## [0.1.0] - 2026-12-15

### Added
- Single-file Lab Storage Cost Model page (`index.html`): storage bill over time
  for a growing lab, keep-or-recompute break-even, and a reference sheet of rates
  and assumptions.
- S3 rates from the AWS Price List (us-east-1, published 2026-10-15) and EC2 rates
  from instances.vantage.sh (2026-10-12), embedded in the page.
- `pricing/refresh.py` to pull current S3 rates from the public AWS Price List.
- Published on GitHub Pages.

[Unreleased]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.3.1...HEAD
[0.3.1]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/scttfrdmn/lab-storage-cost-model/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/scttfrdmn/lab-storage-cost-model/releases/tag/v0.1.0
