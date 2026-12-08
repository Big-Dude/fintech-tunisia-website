import base64
from playwright.sync_api import sync_playwright
logo="data:image/png;base64,"+base64.b64encode(open("logo.png","rb").read()).decode()
html=f"""<html><head><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#16181D;color:#F3F1EC;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:18px;background:#E31E24}}.w{{padding:80px 90px}}
.lg{{background:#FAF8F5;border-radius:14px;padding:14px 22px;display:inline-block}}.lg img{{height:56px}}
.k{{margin-top:110px;color:#FF6B6F;font-weight:800;font-size:30px;letter-spacing:.12em;text-transform:uppercase}}
h1{{font-size:112px;line-height:.98;font-weight:800;letter-spacing:-.03em;margin-top:24px}}
.d{{margin-top:56px;font-size:46px;font-weight:800}}.p{{font-size:34px;color:#FF8A8D;margin-top:10px;font-weight:600}}
.t{{margin-top:56px;font-size:30px;line-height:1.45;color:#C9CCD3;max-width:860px}}
.f{{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font-size:28px;color:#AEB3BD;border-top:2px solid #33373F;padding-top:26px}}.f b{{color:#F3F1EC}}</style></head>
<body><div class=bar></div><div class=w><div class=lg><img src="{logo}"></div>
<div class=k>Save the date · 1re édition</div><h1>Fintech Tunisia Summit 2027</h1>
<div class=d>Jeudi 23 septembre 2027</div><div class=p>Tunis · Les Berges du Lac</div>
<div class=t>Banques, établissements de paiement, néobanques, transferts d'argent, insurtechs, startups et régulateurs. Une journée, une salle.</div></div>
<div class=f><b>fintechtunisia.com/summit</b><span>Sponsors : places limitées</span></div></body></html>"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350}); pg.set_content(html); pg.wait_for_timeout(200)
    pg.screenshot(path="summit-2027-save-the-date.jpg",type="jpeg",quality=90); b.close()
