# Monthly report PDF build

Builds the KR/EN PDFs for /reports/. Raw monthly data (`data_YYMM.py`) is private and is NOT kept in this
repo; it lives in the Halal Seoul Claude project (`claude/monthly-report/`). Never commit it here.

    npm pack pretendard@1.3.9 && tar xzf pretendard-*.tgz      # fonts -> package/dist/web/static/woff2
    REPORT_FONT_DIR=$PWD/package/dist/web/static/woff2 \
    REPORT_DATA=data_2612 REPORT_CONTENT=content_2612 REPORT_OUT=/tmp/out \
    python3 build4.py

`content_YYMM.py` holds only rounded, public wording (copy the previous month's file and rewrite).
Rules: see the project doc `claude/월간리포트_런북.md`.
