#!/bin/bash
# Build the site and publish it to the main branch (GitHub Pages).
# Layout: this folder = "source" branch worktree; ../halal-seoul-landing = "main" worktree (built site).
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"; SITE="${SITE:-$SRC/../halal-seoul-landing}"
cd "$SRC" && python3 build.py
# /check/ (product verdict pages) and tools/check/ live only on main: built there by tools/check/build.py
# (weekly refresh PR). Keep them, and keep their sitemap entries.
cd "$SITE" && CHECK_URLS="$(grep '/check/' sitemap.xml 2>/dev/null || true)"
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name google49b5046c5f912dd5.html ! -name terms.html ! -name refund-policy.html ! -name check ! -name tools -exec rm -rf {} +
cp -r "$SRC/dist/." "$SITE/"
if [ -n "$CHECK_URLS" ]; then
  python3 - "$CHECK_URLS" <<'PY'
import sys; s = open('sitemap.xml', encoding='utf-8').read()
open('sitemap.xml', 'w', encoding='utf-8').write(s.replace('</urlset>', sys.argv[1].rstrip('\n') + '\n</urlset>', 1))
PY
fi
[ -d check ] || echo "WARNING: no check/ folder on main"
# legal pages are maintained by hand on main: keep their nav and CSS version in sync
CSSV=$(grep -o 'base.css?v=[0-9a-f]*' "$SRC/dist/index.html" | head -1 | cut -d= -f2)
for f in terms.html refund-policy.html; do
  if grep -q "^REPORTS_ON = True" "$SRC/build.py"; then
    [ -f "$SITE/$f" ] && ! grep -q 'href="/reports/"' "$SITE/$f" && sed -i 's#<a href="/blog/">BLOG</a>#<a href="/blog/">BLOG</a><a href="/reports/">REPORTS</a>#' "$SITE/$f"
  else
    [ -f "$SITE/$f" ] && sed -i 's#<a href="/reports/">REPORTS</a>##g' "$SITE/$f"
  fi
  [ -f "$SITE/$f" ] && sed -i 's#<a href="/\#app">GET THE APP</a>#<a href="/\#app">GET<span class="nl">\&nbsp;THE</span>\&nbsp;APP</a>#' "$SITE/$f"
  [ -f "$SITE/$f" ] && sed -i "s#\(base\|pages\)\.css?v=[0-9a-f]*#\1.css?v=$CSSV#g" "$SITE/$f"
  [ -f "$SITE/$f" ] && sed -i 's#<span>사업장주소: 서울 동대문구 이문로9가길 14 (이문동) 506호</span><span>연락처: 07080955734</span>#<span>사업장주소: 서울 동대문구 이문로9가길 14 (이문동)</span>#' "$SITE/$f"
done
[ -d "$SITE/check" ] && find "$SITE/check" -name index.html -exec sed -i "s#\(base\|pages\)\.css?v=[0-9a-f]*#\1.css?v=$CSSV#g" {} +
# Reports tab is off (build.py REPORTS_ON): drop the REPORTS link from /check/ pages and their builder too
if grep -q "^REPORTS_ON = False" "$SRC/build.py"; then
  [ -d "$SITE/check" ] && find "$SITE/check" -name index.html -exec sed -i 's#<a href="/reports/">REPORTS</a>##g' {} +
  [ -f "$SITE/tools/check/build.py" ] && sed -i 's#<a href="/reports/">REPORTS</a>##g' "$SITE/tools/check/build.py"
fi
git add -A && git commit -q -m "${1:-Update site}" && git pull -q --rebase origin main 2>/dev/null; git push -q origin HEAD:main && echo "deployed main" || { echo "MAIN PUSH FAILED"; exit 1; }
cd "$SRC" && git add -A && git commit -q -m "${1:-Update site} (source)" || true; git push -q origin HEAD:source && echo "pushed source"
