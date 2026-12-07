"""Render pages at phone width and fail on JS errors or horizontal overflow.
usage: python3 tools/smoke.py <built-site-dir> <path-without-.html> [...]"""
import re, sys, subprocess, time, os
root = sys.argv[1]; paths = sys.argv[2:]
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8799", "-d", root], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1); bad = 0
from playwright.sync_api import sync_playwright
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for u in paths:
            pg = b.new_page(viewport={"width": 390, "height": 900}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.route(re.compile(r".*(currency-api|goatcounter|zgo).*"), lambda r: r.abort())
            pg.goto(f"http://localhost:8799/{u}.html"); pg.wait_for_timeout(300)
            w = pg.evaluate("document.documentElement.scrollWidth")
            ok = w <= 392 and not errs; bad += not ok
            print(("OK  " if ok else "FAIL"), u, "width", w, errs)
        b.close()
finally:
    srv.terminate()
sys.exit(1 if bad else 0)
