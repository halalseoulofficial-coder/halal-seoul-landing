# halalseoul.co.kr — site source

- `build.py` builds the static site into `dist/`. `./deploy.sh "message"` builds, copies `dist/` into the `main` branch checkout at `../halal-seoul-landing` and pushes both branches.
- Blog posts: hand-written ones in `posts.py`; card-news posts are one JSON per post in `content/posts/` (schema at the top of `cardposts.py`).
- Card-news covers: `tools/cover.py` → `make_board_cover(...)` (no photo needed).
- Product halal-check pages: `products.json` → `checks.py`.
- Covers (2026-12): hand-written posts use `make_collage_cover()` (2-3 reel photos side by side). Card-news posts use `make_sticker_cover(out, [(name, ko, verdict)...], tag, seed=<number of existing card posts>)` — pastel background rotates per post. Don't use the old green `make_board_cover()`.
- Covers (2026-12-08): card-news posts use `make_photo_cover(out, [(name, ko, verdict, 'img/p-<product>.png')...], tag, seed=<number of existing card posts>)` with real pack photos on a light background (never a black background). Cut each pack out of the card-news image with `tools/cutout.py` → `cutout(src, box, 'img/p-<product>.png')` (transparent PNG; returns False if the card background isn't plain dark) and set the same file as the item's `photo` so it also shows on the product card. Photos are optional: if a clean pack photo can't be made for a product, leave its `photo` out; if none can be made, use the text-only `make_sticker_cover()`.
