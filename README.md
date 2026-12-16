# Lab Storage Cost Model

A single-file web page (`index.html`) that models what a research lab pays to keep
data in Amazon S3, and when recomputing a result costs less than keeping it.
No build step, no dependencies beyond two Google Fonts (it works without them).

**Live page:** https://scttfrdmn.github.io/lab-storage-cost-model/

- Open `index.html` in a browser, or serve the folder from GitHub Pages, S3 static
  hosting, or any web server.
- S3 rates are embedded from the AWS Price List (us-east-1, published 2026-10-15).
  `pricing/refresh.py` pulls current rates from the public Price List endpoint and
  prints the values to paste into the `RATE` object in `index.html`.
- EC2 rates (the `RES` array) were taken from instances.vantage.sh on 2026-10-12.

Copyright 2026 Scott Friedman. Licensed under the Apache License, Version 2.0.
