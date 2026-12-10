import sys, subprocess, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, "/tmp/ft/_source")
from hero_anim import P
L = sys.argv[1]; OUT = sys.argv[2]; STILLS = len(sys.argv) > 3
W, H, FPS, DUR = 1280, 720, 30, 20.0
TX = {
 "en": dict(c1=["Money is moving.", "From Paris, Milan and Berlin to Tunis."], c2=["Wallets. Cards. QR.", "Tunisia pays digital."], pay="Payment sent", recv="Received", bal="Balance",
            c3=["One stage.", "The whole ecosystem."], c4=["Banks meet fintechs.", "Deals happen."], facts="1 day · 400 decision makers · 40+ speakers",
            summit="Summit 2027", when="Thursday 23 September 2027", where="Tunis · Les Berges du Lac", cta="Sponsors: limited packages", url="fintechtunisia.com/summit", tunis="Tunis"),
 "fr": dict(c1=["L'argent circule.", "De Paris, Milan et Berlin vers Tunis."], c2=["Wallets. Cartes. QR.", "La Tunisie paie en digital."], pay="Paiement envoyé", recv="Reçu", bal="Solde",
            c3=["Une scène.", "Tout l'écosystème."], c4=["Les banques rencontrent les fintechs.", "Les deals se font."], facts="1 journée · 400 décideurs · 40+ intervenants",
            summit="Summit 2027", when="Jeudi 23 septembre 2027", where="Tunis · Les Berges du Lac", cta="Sponsors : places limitées", url="fintechtunisia.com/summit", tunis="Tunis"),
 "ar": dict(c1=["المال يتحرّك.", "من باريس وميلانو وبرلين إلى تونس."], c2=["محافظ. بطاقات. رموز QR.", "تونس تدفع رقميًا."], pay="تم الدفع", recv="تم الاستلام", bal="الرصيد",
            c3=["منصة واحدة.", "المنظومة كاملة."], c4=["البنوك تلتقي بشركات التكنولوجيا المالية.", "والصفقات تُعقد."], facts="يوم واحد · 400 صانع قرار · +40 متحدثًا",
            summit="قمة 2027", when="الخميس 23 سبتمبر 2027", where="تونس · ضفاف البحيرة", cta="الرعاة: باقات محدودة", url="fintechtunisia.com/summit", tunis="تونس"),
}[L]
rtl = L == "ar"
F = "'PlexAr','Inter',sans-serif" if rtl else "'Inter',sans-serif"
D = "'PlexAr','Inter Display','Inter',sans-serif" if rtl else "'Inter Display','Inter',sans-serif"
def logo(cls, red="#E31E24", ink="#F3F1EC"):
    return f'<svg class="{cls}" viewBox="0 -40 2158 760"><g fill-rule="evenodd"><path fill="{ink}" d="{P["fin"]}"/><path fill="{ink}" d="{P["ech"]}"/><path fill="{ink}" d="{P["uni"]}"/><path fill="{red}" d="{P["red"]}"/></g></svg>'
def cap(lines, t0):
    return "".join(f'<div class="cl{" cl2" if i else ""}" style="animation-delay:{t0 + i*0.35:.2f}s">{s}</div>' for i, s in enumerate(lines))

# ---------- scene 1: money moving (Europe -> Tunis) ----------
cities = [("Paris", 720, 170), ("Milan", 930, 120), ("Berlin", 1160, 100), ("Lyon", 770, 300), ("Rome", 1100, 280)]
tx, ty = 960, 590
arcs = ""; dots = ""
for i, (n, x, y) in enumerate(cities):
    cx = (x + tx) / 2 + (-80 if x < tx else 80); cy = min(y, ty) - 40
    d = f"M{x} {y} Q{cx} {cy} {tx} {ty}"
    arcs += f'<path class="arc" d="{d}" style="animation-delay:{0.3 + i*0.12:.2f}s"/><circle class="city" cx="{x}" cy="{y}" r="9" style="animation-delay:{0.2+i*0.1:.2f}s"/><text class="cityt" x="{x}" y="{y-30}" text-anchor="middle" style="animation-delay:{0.2+i*0.1:.2f}s">{n}</text>'
    for k in range(3):
        dots += f'<div class="coin" style="offset-path:path(\'{d}\');animation-delay:{0.9 + i*0.25 + k*0.8:.2f}s">{"€" if k%2==0 else "DT"}</div>'
s1 = f'''<div class="sc s1"><div class="stage1"><svg class="map" viewBox="0 0 1280 720" width="1280" height="720">
<defs><radialGradient id="glow"><stop offset="0" stop-color="#E31E24" stop-opacity=".55"/><stop offset="1" stop-color="#E31E24" stop-opacity="0"/></radialGradient></defs>
<path d="M0 420 C 200 380, 380 470, 560 430 S 900 360, 1280 420 L1280 720 L0 720Z" fill="#16191E"/>
<path d="M0 300 C 240 330, 420 300, 600 330 S 960 300, 1280 330" fill="none" stroke="#24282F" stroke-width="2" stroke-dasharray="6 10"/>
{arcs}<circle cx="{tx}" cy="{ty}" r="110" fill="url(#glow)" class="tglow"/><circle cx="{tx}" cy="{ty}" r="16" fill="#E31E24"/><text class="tunis" x="{tx}" y="{ty+58}" text-anchor="middle">{TX["tunis"]}</text></svg>{dots}</div>
<div class="cap capR">{cap(TX["c1"], 0.6)}</div></div>'''

# ---------- scene 2: phone + terminal ----------
rows = "".join(f'<div class="row" style="animation-delay:{4.4 + i*0.25:.2f}s"><span class="ic" style="background:{c}"></span><span class="rt"><b>{a}</b><i>{b}</i></span><span class="am">{v}</span></div>'
               for i, (c, a, b, v) in enumerate([("#E31E24", "Monoprix", "QR", "-48,500"), ("#2E6BE6", "Steg", "Facture", "-62,000"), ("#19A974", TX["recv"], "Paris → Tunis", "+650,000")]))
s2 = f'''<div class="sc s2"><div class="phone"><div class="notch"></div><div class="scr">
<div class="bal"><span>{TX["bal"]}</span><b>1&#8239;250,000 TND</b></div>{rows}
<div class="qr"><div class="qrg"></div></div><div class="toast"><span class="ok">✓</span>{TX["pay"]} · 48,500 TND</div></div></div>
<div class="pos"><div class="posscr"><span class="okp">✓</span></div><div class="keys"></div><div class="waves"><i></i><i></i><i></i></div></div>
<div class="card"><div class="chip"></div><div class="cn">•••• 2027</div></div>
<div class="cap capL">{cap(TX["c2"], 3.8)}</div></div>'''

# ---------- scene 3: conference stage ----------
heads = ""
import random
random.seed(7)
for r, (y, n, s, col) in enumerate([(560, 13, 1.0, "#2A2E36"), (615, 12, 1.15, "#20232A"), (680, 11, 1.35, "#17191E")]):
    for j in range(n):
        x = 40 + j * (1280 - 80) / (n - 1) + random.uniform(-18, 18)
        heads += f'<g class="hd" style="animation-delay:{random.uniform(0,1.2):.2f}s;transform-origin:{x:.0f}px {y:.0f}px"><ellipse cx="{x:.0f}" cy="{y+40*s:.0f}" rx="{44*s:.0f}" ry="{34*s:.0f}" fill="{col}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{22*s:.0f}" fill="{col}"/></g>'
s3 = f'''<div class="sc s3"><svg viewBox="0 0 1280 720" width="1280" height="720" class="hall">
<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4E0" stop-opacity=".35"/><stop offset="1" stop-color="#FFF4E0" stop-opacity="0"/></linearGradient>
<linearGradient id="scrg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1C1F26"/><stop offset="1" stop-color="#2A1416"/></linearGradient></defs>
<rect x="0" y="0" width="1280" height="720" fill="#0E1014"/>
<rect x="250" y="70" width="780" height="330" rx="10" fill="url(#scrg)" stroke="#33373F" stroke-width="3"/>
<g transform="translate(470 150) scale(0.16)">{logo("x").replace('<svg class="x" viewBox="0 -40 2158 760">','').replace('</svg>','')}</g>
<text x="640" y="320" text-anchor="middle" class="scrt">{TX["summit"]}</text>
<rect x="0" y="420" width="1280" height="30" fill="#1B1E24"/><rect x="0" y="450" width="1280" height="270" fill="#121418"/>
<g class="spk"><rect x="868" y="300" width="64" height="120" rx="6" fill="#2B2F37"/><circle cx="900" cy="250" r="26" fill="#C68B5E"/><path d="M862 300 q38 -40 76 0 v20 h-76z" fill="#E31E24"/><rect x="852" y="330" width="96" height="92" rx="6" fill="#E31E24"/><rect x="852" y="330" width="96" height="14" fill="#B5131A"/></g>
<polygon class="beam b1" points="300,0 360,0 760,450 520,450" fill="url(#beam)"/><polygon class="beam b2" points="980,0 1040,0 1060,450 800,450" fill="url(#beam)"/>
{heads}</svg><div class="cap capTop">{cap(TX["c3"], 8.2)}</div></div>'''

# ---------- scene 4: handshake ----------
s4 = f'''<div class="sc s4"><svg viewBox="0 0 1280 720" width="1280" height="720" class="hs">
<defs><radialGradient id="sp"><stop offset="0" stop-color="#E31E24" stop-opacity=".35"/><stop offset="1" stop-color="#E31E24" stop-opacity="0"/></radialGradient></defs>
<circle cx="640" cy="380" r="300" fill="url(#sp)" class="spg"/>
<g class="shake">
 <g class="armL"><rect x="-40" y="330" width="520" height="120" rx="20" fill="#2B3445"/><rect x="430" y="322" width="46" height="136" rx="10" fill="#F3F1EC"/>
  <path d="M470 340 h120 q40 0 40 34 v40 q0 34 -40 34 h-120z" fill="#C68B5E"/></g>
 <g class="armR"><rect x="800" y="330" width="520" height="120" rx="20" fill="#E31E24"/><rect x="804" y="322" width="46" height="136" rx="10" fill="#F3F1EC"/>
  <path d="M810 350 h-150 q-30 0 -30 26 v0 q0 26 30 26 h150z" fill="#E8B48A"/>
  <rect x="560" y="356" width="120" height="26" rx="13" fill="#E8B48A"/><rect x="556" y="384" width="124" height="26" rx="13" fill="#DDA77B"/><rect x="560" y="412" width="118" height="26" rx="13" fill="#E8B48A"/><rect x="570" y="440" width="104" height="22" rx="11" fill="#DDA77B"/>
  <path d="M700 352 q-40 -26 -92 -10 q-14 6 -4 16 q40 6 80 22z" fill="#F0C29A"/></g>
 <g class="armL2"><path d="M560 352 q50 -28 104 -6 q12 8 0 16 q-50 4 -96 10z" fill="#B57D52"/></g>
</g>
<g class="spark"><path d="M640 190 l10 -40 l10 40 l40 10 l-40 10 l-10 40 l-10 -40 l-40 -10z" fill="#FFD166"/></g>
<g class="spark sp2"><path d="M820 240 l6 -24 l6 24 l24 6 l-24 6 l-6 24 l-6 -24 l-24 -6z" fill="#F3F1EC"/></g>
<g class="spark sp3"><path d="M470 250 l6 -24 l6 24 l24 6 l-24 6 l-6 24 l-6 -24 l-24 -6z" fill="#FF6B6F"/></g>
</svg><div class="cap capBot">{cap(TX["c4"], 11.6)}</div></div>'''

s5 = f'<div class="sc s5"><div class="facts">{TX["facts"]}</div></div>'
endt = "<em>قمة</em> Fintech Tunisia <em>2027</em>" if rtl else f"Fintech Tunisia <em>{TX['summit']}</em>"
s6 = f'''<div class="sc s6"><div class="e1">{logo("lg2")}</div><div class="endt e2">{endt}</div>
<div class="e3"><div class="when">{TX["when"]}</div><div class="where">{TX["where"]}</div></div>
<div class="foot e4"><span class="url">{TX["url"]}</span><span class="cta">{TX["cta"]}</span></div></div>'''

css = f"""
@font-face{{font-family:PlexAr;src:url(ibm-plex-sans-arabic-700.woff2);font-weight:700}}
*{{margin:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#111317}}
body{{font-family:{F};color:#F3F1EC;position:relative}}
.bar{{position:absolute;top:0;bottom:0;{'right' if rtl else 'left'}:0;width:12px;background:#E31E24;z-index:9}}
.sc{{position:absolute;inset:0;opacity:0;overflow:hidden}}
@keyframes vis{{0%{{opacity:0}}5%{{opacity:1}}92%{{opacity:1}}100%{{opacity:0}}}}
@keyframes visEnd{{0%{{opacity:0}}15%{{opacity:1}}100%{{opacity:1}}}}
.s1{{animation:vis 4s linear 0s both}}.s2{{animation:vis 4s linear 3.7s both}}.s3{{animation:vis 3.8s linear 7.5s both}}.s4{{animation:vis 3.8s linear 11.0s both}}.s5{{animation:vis 1.9s linear 14.6s both}}.s6{{animation:visEnd 3.7s linear 16.3s both}}
.s1{{background:radial-gradient(900px 500px at 50% 80%,#2a1416,#111317 70%)}}
.cap{{position:absolute;z-index:5}}.capR{{left:80px;top:250px;width:500px;text-align:{'right' if rtl else 'left'}}}.capL{{{'right' if rtl else 'left'}:90px;top:200px;width:520px}}
.capTop{{left:0;right:0;top:470px;text-align:center}}.capBot{{left:0;right:0;bottom:70px;text-align:center}}
.cl{{font-family:{D};font-weight:800;font-size:64px;line-height:1.05;letter-spacing:{'0' if rtl else '-.02em'};animation:up .6s cubic-bezier(.2,.8,.2,1) both;text-shadow:0 4px 24px #000a}}
.cl2{{font-family:{F};font-size:30px;font-weight:600;color:#FF8A8D;margin-top:10px;letter-spacing:0}}
@keyframes up{{from{{opacity:0;transform:translateY(28px)}}to{{opacity:1;transform:none}}}}
.map{{position:absolute;inset:0}}
.arc{{fill:none;stroke:#E31E24;stroke-width:3;stroke-opacity:.7;stroke-dasharray:900;stroke-dashoffset:900;animation:draw 1.2s ease-out both}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.city{{fill:#F3F1EC;animation:fade .5s both}}.cityt{{fill:#C9CCD3;font:600 22px Inter,sans-serif;animation:fade .5s both}}.tunis{{fill:#F3F1EC;font:800 34px {F}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
.tglow{{transform-box:fill-box;transform-origin:center;animation:pulse 1.2s ease-in-out infinite alternate}}
@keyframes pulse{{from{{transform:scale(.8)}}to{{transform:scale(1.15)}}}}
.stage1{{position:absolute;inset:0}}
.coin{{position:absolute;left:0;top:0;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#FFD166;color:#6B4A00;font:800 16px Inter,sans-serif;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #FFD16633,0 6px 16px #0008;offset-rotate:0deg;animation:fly 1.6s cubic-bezier(.4,0,.2,1) both}}
@keyframes fly{{0%{{offset-distance:0%;opacity:0}}10%{{opacity:1}}90%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}
.s2{{background:linear-gradient(120deg,#111317,#1a1013)}}
.phone{{position:absolute;{'left' if rtl else 'right'}:330px;top:60px;width:300px;height:600px;border-radius:44px;background:#05060A;border:3px solid #3A3F48;padding:14px;animation:ph .7s cubic-bezier(.2,1.1,.4,1) 3.8s both;box-shadow:0 30px 80px #000c}}
@keyframes ph{{from{{transform:translateY(140px) rotate(-6deg);opacity:0}}to{{transform:none;opacity:1}}}}
.notch{{position:absolute;left:50%;top:16px;width:90px;height:22px;margin-left:-45px;background:#05060A;border-radius:12px;z-index:2}}
.scr{{position:relative;height:100%;border-radius:32px;background:#F7F5F1;color:#16181D;padding:46px 16px 16px;overflow:hidden;direction:{'rtl' if rtl else 'ltr'}}}
.bal{{background:#E31E24;color:#fff;border-radius:18px;padding:14px 16px}}.bal span{{font-size:14px;opacity:.85}}.bal b{{display:block;font:800 26px Inter,sans-serif;margin-top:4px;direction:ltr;text-align:{'right' if rtl else 'left'}}}
.row{{display:flex;align-items:center;gap:10px;margin-top:12px;background:#fff;border-radius:14px;padding:10px;animation:up .45s both}}
.ic{{width:34px;height:34px;border-radius:10px;flex:none}}.rt{{flex:1;min-width:0}}.rt b{{display:block;font-size:15px}}.rt i{{display:block;font-style:normal;font-size:12px;color:#777}}
.am{{font:800 15px Inter,sans-serif;direction:ltr}}
.qr{{margin:14px auto 0;width:120px;height:120px;border-radius:12px;background:#fff;padding:10px;animation:fade .4s 5.3s both}}
.qrg{{width:100%;height:100%;background:conic-gradient(#16181D 25%,#fff 0 50%,#16181D 0 75%,#fff 0) 0 0/20px 20px}}
.toast{{position:absolute;left:12px;right:12px;bottom:18px;background:#16181D;color:#fff;border-radius:14px;padding:12px;font-size:15px;font-weight:700;display:flex;gap:8px;align-items:center;animation:toast .5s cubic-bezier(.2,1.2,.4,1) 6.1s both}}
.ok,.okp{{background:#19A974;color:#fff;border-radius:50%;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:15px}}
@keyframes toast{{from{{transform:translateY(90px);opacity:0}}to{{transform:none;opacity:1}}}}
.pos{{position:absolute;{'left' if rtl else 'right'}:90px;top:300px;width:170px;height:270px;border-radius:24px;background:#2B2F37;border:3px solid #3A3F48;padding:16px;animation:ph .7s cubic-bezier(.2,1.1,.4,1) 4.1s both}}
.posscr{{height:80px;border-radius:12px;background:#0E1014;display:flex;align-items:center;justify-content:center}}.okp{{width:44px;height:44px;font-size:26px;animation:pop .4s cubic-bezier(.2,1.4,.4,1) 6.2s both}}
@keyframes pop{{from{{transform:scale(0)}}to{{transform:none}}}}
.keys{{margin-top:14px;height:120px;background:repeating-linear-gradient(90deg,#3A3F48 0 36px,transparent 36px 46px),repeating-linear-gradient(#2B2F37 0 8px,transparent 8px 40px);border-radius:10px;opacity:.9}}
.waves{{position:absolute;{'right' if rtl else 'left'}:-70px;top:60px}}.waves i{{position:absolute;width:60px;height:60px;border:5px solid #FF6B6F;border-radius:50%;border-color:transparent transparent transparent #FF6B6F;opacity:0;animation:wave 1s ease-out infinite}}
.waves i:nth-child(2){{animation-delay:.25s;width:90px;height:90px;margin:-15px}}.waves i:nth-child(3){{animation-delay:.5s;width:120px;height:120px;margin:-30px}}
@keyframes wave{{0%{{opacity:0}}30%{{opacity:1}}100%{{opacity:0}}}}
.card{{position:absolute;{'left' if rtl else 'right'}:210px;top:430px;width:220px;height:136px;border-radius:16px;background:linear-gradient(135deg,#E31E24,#7a0d11);box-shadow:0 20px 40px #000a;padding:18px;animation:tap 1.6s cubic-bezier(.4,0,.2,1) 4.6s both}}
@keyframes tap{{0%{{opacity:0;transform:translate(-200px,120px) rotate(-20deg)}}50%{{opacity:1;transform:translate(60px,-40px) rotate(8deg)}}70%{{transform:translate(70px,-50px) rotate(8deg)}}100%{{opacity:1;transform:translate(0,0) rotate(-4deg)}}}}
.chip{{width:40px;height:30px;border-radius:6px;background:#FFD166}}.cn{{color:#fff;font:700 18px Inter,sans-serif;margin-top:44px;letter-spacing:.1em}}
.hall{{position:absolute;inset:0}}.scrt{{fill:#E31E24;font:800 54px {D}}}
.beam{{opacity:.8;transform-origin:330px 0;animation:sweep 3.8s ease-in-out 7.5s both}}.b2{{transform-origin:1010px 0;animation-name:sweep2}}
@keyframes sweep{{0%{{transform:rotate(-10deg)}}50%{{transform:rotate(8deg)}}100%{{transform:rotate(-4deg)}}}}
@keyframes sweep2{{0%{{transform:rotate(10deg)}}50%{{transform:rotate(-8deg)}}100%{{transform:rotate(4deg)}}}}
.hd{{animation:bob 1.6s ease-in-out infinite alternate}}
@keyframes bob{{from{{transform:translateY(0)}}to{{transform:translateY(-6px)}}}}
.spk{{animation:fade .6s 7.7s both}}
.s4{{background:#111317}}.hs{{position:absolute;inset:0}}
.armL,.armL2{{animation:inL .9s cubic-bezier(.2,.9,.3,1) 11.1s both}}.armR{{animation:inR .9s cubic-bezier(.2,.9,.3,1) 11.1s both}}
@keyframes inL{{from{{transform:translateX(-700px)}}to{{transform:none}}}}@keyframes inR{{from{{transform:translateX(700px)}}to{{transform:none}}}}
.shake{{animation:shake .5s ease-in-out 12.05s 3 alternate both}}
@keyframes shake{{from{{transform:translateY(0)}}to{{transform:translateY(-22px)}}}}
.spark{{transform-box:fill-box;transform-origin:center;animation:spark .8s cubic-bezier(.2,1.4,.4,1) 12.6s both}}.sp2{{animation-delay:12.8s}}.sp3{{animation-delay:12.95s}}
@keyframes spark{{0%{{opacity:0;transform:scale(0) rotate(-40deg)}}60%{{opacity:1}}100%{{opacity:1;transform:none}}}}
.spg{{animation:fade 1s 11.6s both}}
.s5{{display:flex;align-items:center;justify-content:center;background:#E31E24}}
.facts{{font-family:{D};font-weight:800;font-size:52px;color:#fff;animation:up .5s 14.7s both;text-align:center;padding:0 60px}}
.s6{{display:flex;flex-direction:column;justify-content:center;padding:0 110px;background:radial-gradient(1000px 600px at 80% 10%,#2a1416,#111317 60%)}}
.lg2{{width:420px;overflow:visible}}
.endt{{font-family:{D};font-weight:800;font-size:78px;line-height:1;margin-top:26px;letter-spacing:{'0' if rtl else '-.03em'}}}.endt em{{font-style:normal;color:#E31E24}}
.when{{font-size:44px;font-weight:800;margin-top:26px}}.where{{font-size:34px;color:#FF8A8D;margin-top:8px;font-weight:600}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:44px;border-top:2px solid #2E3239;padding-top:24px;font-size:30px}}
.url{{font-weight:800;direction:ltr}}.cta{{background:#E31E24;color:#fff;font-weight:800;padding:14px 26px;border-radius:999px;font-size:28px;animation:pulse2 1.4s ease-in-out 17.6s 2 both}}
@keyframes pulse2{{0%,100%{{transform:none}}50%{{transform:scale(1.07)}}}}
.e1{{animation:up .6s 16.4s both}}.e2{{animation:up .6s 16.6s both}}.e3{{animation:up .6s 16.8s both}}.e4{{animation:up .6s 17.0s both}}
"""
html = f'<!doctype html><html dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8"><style>{css}</style></head><body>{s1}{s2}{s3}{s4}{s5}{s6}<div class="bar"></div><script>window.seek=t=>{{for(const a of document.getAnimations()){{a.pause();a.currentTime=t*1000;}}}};</script></body></html>'
fn = f"v2_{L}.html"; open(fn, "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto("file://" + os.path.abspath(fn)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    if STILLS:
        for t in [float(x) for x in sys.argv[3].split(",")]:
            pg.evaluate(f"seek({t})"); pg.screenshot(path=f"s2_{L}_{t}.jpg", type="jpeg", quality=85)
        b.close(); sys.exit()
    tmp = OUT.replace(".mp4", ".part.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        pg.evaluate(f"seek({i / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close(); rc = ff.wait(); b.close()
    if rc == 0: os.rename(tmp, OUT)
