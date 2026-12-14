# Product check pages (/check/)

`python3 tools/check/build.py` rebuilds every page under `/check/` and the
`/check/` entries in `sitemap.xml` from `products.json`. Never edit the pages by
hand: the site must show the same verdict as the app.

- `products.json`: the 100 most-scanned products with the verdict and reason the
  app shows today. It is the output of `export.sql` run against the app database
  (the query returns the whole file as one JSON value). No barcodes or ingredient
  lists are published.
- Refresh: run `export.sql`, save the result as `products.json`, run `build.py`,
  commit. A verdict changed in the database does not reach the site until this is done.
- Products whose reason text gives nothing concrete to show are skipped.
- To add a product photo, set `"image"` on a product (only images we may use).
- Store links carry `ct=check_page` (App Store) and `utm_medium=check_page`
  (Google Play) so installs from these pages can be counted.
