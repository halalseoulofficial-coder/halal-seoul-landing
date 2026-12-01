# halalseoul.co.kr — site source

- `build.py` builds the static site into `dist/`. `./deploy.sh "message"` builds, copies `dist/` into the `main` branch checkout at `../halal-seoul-landing` and pushes both branches.
- Blog posts: hand-written ones in `posts.py`; card-news posts are one JSON per post in `content/posts/` (schema at the top of `cardposts.py`).
- Card-news covers: `tools/cover.py` → `make_board_cover(...)` (no photo needed).
- Product halal-check pages: `products.json` → `checks.py`.
