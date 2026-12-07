# halalseoul.co.kr — site source

- `build.py` builds the static site into `dist/`. `./deploy.sh "message"` builds, copies `dist/` into the `main` branch checkout at `../halal-seoul-landing` and pushes both branches.
- Blog posts: hand-written ones in `posts.py`; card-news posts are one JSON per post in `content/posts/` (schema at the top of `cardposts.py`).
- Card-news covers: `tools/cover.py` → `make_board_cover(...)` (no photo needed).
- Product halal-check pages: `products.json` → `checks.py`.
- Covers (2026-12): hand-written posts use `make_collage_cover()` (2-3 reel photos side by side). Card-news posts use `make_sticker_cover(out, [(name, ko, verdict)...], tag, seed=<number of existing card posts>)` — pastel background rotates per post. Don't use the old green `make_board_cover()`.
- Covers (2026-12-07): card-news posts use `make_photo_cover(out, [(name, ko, verdict, 'img/p-<product>.jpg')...], tag, seed=<number of existing card posts>)` with real pack photos. Cut each pack out of the card-news image (dark background) into `img/p-<product>.jpg`, and set the same file as the item's `photo` so it shows on the product card too. `make_sticker_cover()` (text only) is the fallback when no pack photo exists.
