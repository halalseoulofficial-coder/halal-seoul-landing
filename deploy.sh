#!/bin/bash
# Build the site and publish it to the main branch (GitHub Pages).
# Layout: this folder = "source" branch worktree; ../halal-seoul-landing = "main" worktree (built site).
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"; SITE="${SITE:-$SRC/../halal-seoul-landing}"
cd "$SRC" && python3 build.py
cd "$SITE" && find . -mindepth 1 -maxdepth 1 ! -name .git ! -name google49b5046c5f912dd5.html ! -name terms.html ! -name refund-policy.html ! -name privacy.html -exec rm -rf {} +
cp -r "$SRC/dist/." "$SITE/"
git add -A && git commit -q -m "${1:-Update site}" && git push -q origin HEAD:main && echo "deployed main"
cd "$SRC" && git add -A && git commit -q -m "${1:-Update site} (source)" || true; git push -q origin HEAD:source && echo "pushed source"
