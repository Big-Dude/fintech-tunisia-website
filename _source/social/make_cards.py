import json, sys, base64, html
from playwright.sync_api import sync_playwright
E=html.escape
logo="data:image/png;base64,"+base64.b64encode(open("logo.png","rb").read()).decode()
CSS="""*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:Inter,sans-serif;background:#fff;color:#111;position:relative;overflow:hidden}
.top{height:14px;background:#e31e24}.wrap{padding:64px 80px 0}.logo{height:62px}
.kick{margin-top:70px;color:#e31e24;font-weight:800;font-size:30px;letter-spacing:.08em;text-transform:uppercase}
h1{font-size:76px;line-height:1.05;font-weight:800;letter-spacing:-.02em;margin-top:18px}
.grid{margin-top:48px;display:grid;gap:22px}
.st{background:#f6f5f2;border-radius:28px;padding:30px 36px;display:flex;align-items:center;gap:30px}
.st b{font-size:58px;font-weight:800;color:#e31e24;letter-spacing:-.02em;min-width:340px;white-space:nowrap}
.st span{font-size:30px;line-height:1.3;color:#333}
.row{background:#f6f5f2;border-radius:24px;padding:24px 34px;font-size:32px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.row b{font-weight:800}.row i{font-style:normal;color:#555;font-size:27px;text-align:right}
.ok{color:#0a7a3d;font-weight:800}.no{color:#b42318;font-weight:800}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;font-size:26px;color:#666;border-top:2px solid #eee;padding-top:26px}
.foot b{color:#111}"""
def card(c):
    body=f'<div class="top"></div><div class="wrap"><img class="logo" src="{logo}"><div class="kick">{E(c["kick"])}</div><h1>{E(c["title"])}</h1><div class="grid">'
    for s in c.get("stats",[]): body+=f'<div class="st"><b>{E(s[0])}</b><span>{E(s[1])}</span></div>'
    for r in c.get("rows",[]): body+=f'<div class="row"><b>{E(r[0])}</b><i>{r[1]}</i></div>'
    body+=f'</div></div><div class="foot"><b>fintechtunisia.com</b><span>{E(c["src"])}</span></div>'
    return f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
cards=json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    for c in cards:
        pg.set_content(card(c)); pg.wait_for_timeout(150)
        pg.screenshot(path=c["out"],type="jpeg",quality=90)
    b.close()
