import json, sys, subprocess, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, "/tmp/ft/_source")
from hero_anim import P
L = sys.argv[1]; OUT = sys.argv[2]; STILLS = len(sys.argv) > 3
W, H, FPS, DUR = 1280, 720, 30, 18.0
TX = {
 "en": dict(kick="Save the date", date=["23", "09", "2027"], summit="Summit 2027", day="day", ppl="decision makers", spk="speakers",
            themes=["Payments", "Neobanks", "Remittances", "Regulation", "Insurtech", "Startups"], one=["One day.", "One room.", "The whole ecosystem."],
            when="Thursday 23 September 2027", where="Tunis · Les Berges du Lac", cta="Sponsors: limited packages", url="fintechtunisia.com/summit"),
 "fr": dict(kick="Save the date", date=["23", "09", "2027"], summit="Summit 2027", day="journée", ppl="décideurs", spk="intervenants",
            themes=["Paiements", "Néobanques", "Transferts", "Réglementation", "Insurtech", "Startups"], one=["Une journée.", "Une salle.", "Tout l'écosystème."],
            when="Jeudi 23 septembre 2027", where="Tunis · Les Berges du Lac", cta="Sponsors : places limitées", url="fintechtunisia.com/summit"),
 "ar": dict(kick="احجز الموعد", date=["23", "09", "2027"], summit="قمة 2027", day="يوم", ppl="صانع قرار", spk="متحدثًا",
            themes=["المدفوعات", "البنوك الرقمية", "التحويلات", "التشريعات", "التأمين الرقمي", "المؤسسات الناشئة"], one=["يوم واحد.", "قاعة واحدة.", "المنظومة كاملة."],
            when="الخميس 23 سبتمبر 2027", where="تونس · ضفاف البحيرة", cta="الرعاة: باقات محدودة", url="fintechtunisia.com/summit"),
}[L]
rtl = L == "ar"
font = "'PlexAr', 'Inter', sans-serif" if rtl else "'Inter', sans-serif"
logo = (f'<svg class="lg" viewBox="0 -40 2158 760"><g fill-rule="evenodd"><path class="lf" fill="#F3F1EC" d="{P["fin"]}"/><path class="le" fill="#F3F1EC" d="{P["ech"]}"/>'
        f'<path class="lu" fill="#F3F1EC" d="{P["uni"]}"/><path class="lr" fill="#E31E24" d="{P["red"]}"/></g></svg>')
themes = "".join(f'<div class="th" style="animation-delay:{10.15 + i * 0.32:.2f}s">{w}</div>' for i, w in enumerate(TX["themes"]))
ones = "".join(f'<div class="on" style="animation-delay:{13.35 + i * 0.55:.2f}s">{w}</div>' for i, w in enumerate(TX["one"]))
date = "".join(f'<span class="dg" style="animation-delay:{0.45 + i * 0.18:.2f}s">{d}</span>{"<i class=dt></i>" if i < 2 else ""}' for i, d in enumerate(TX["date"]))
html = f"""<!doctype html><html dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>
@font-face{{font-family:PlexAr;src:url(ibm-plex-sans-arabic-700.woff2);font-weight:700}}
*{{margin:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#111317}}
body{{font-family:{font};color:#F3F1EC;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(1200px 700px at 80% 10%,#2a1416 0%,#111317 60%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:64px 64px;animation:pan 18s linear both}}
@keyframes pan{{from{{background-position:0 0}}to{{background-position:-256px -128px}}}}
.sc{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 110px;opacity:0}}
.bar{{position:absolute;top:0;bottom:0;{'right' if rtl else 'left'}:0;width:14px;background:#E31E24;transform-origin:top;animation:grow .6s cubic-bezier(.2,.8,.2,1) .05s both}}
@keyframes grow{{from{{transform:scaleY(0)}}to{{transform:none}}}}
@keyframes vis{{0%{{opacity:0}}6%{{opacity:1}}90%{{opacity:1}}100%{{opacity:0}}}}
@keyframes visEnd{{0%{{opacity:0}}20%{{opacity:1}}100%{{opacity:1}}}}
.s1{{animation:vis 3.3s linear 0s both}}.s2{{animation:vis 3.3s linear 3.1s both}}.s3{{animation:vis 3.8s linear 6.3s both}}
.s4{{animation:vis 3.4s linear 9.95s both}}.s5{{animation:vis 2.2s linear 13.2s both}}.s6{{animation:visEnd 2.7s linear 15.3s both}}
.kick{{color:#FF6B6F;font-weight:800;font-size:30px;letter-spacing:{'0' if rtl else '.18em'};text-transform:uppercase;animation:up .6s cubic-bezier(.2,.8,.2,1) .25s both}}
.date{{display:flex;align-items:center;gap:26px;margin-top:18px;direction:ltr;{'justify-content:flex-end' if rtl else ''}}}
.dg{{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:210px;line-height:1;letter-spacing:-.04em;animation:rise .7s cubic-bezier(.2,1.2,.4,1) both}}
.dt{{display:block;flex:none;width:22px;height:22px;border-radius:50%;background:#E31E24}}
@keyframes rise{{from{{opacity:0;transform:translateY(120px)}}to{{opacity:1;transform:none}}}}
@keyframes up{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
.s2{{align-items:center;text-align:center}}
.lg{{width:760px;overflow:visible}}
.lr{{transform-box:fill-box;transform-origin:50% 0;animation:drop .8s cubic-bezier(.2,1.4,.4,1) 3.35s both}}
.lf{{transform-box:fill-box;animation:fl .7s cubic-bezier(.2,.8,.2,1) 3.75s both}}.le{{transform-box:fill-box;animation:fr .7s cubic-bezier(.2,.8,.2,1) 3.85s both}}.lu{{transform-box:fill-box;animation:up2 .6s ease-out 4.25s both}}
@keyframes drop{{from{{opacity:0;transform:translateY(-500px)}}to{{opacity:1;transform:none}}}}
@keyframes fl{{from{{opacity:0;transform:translateX(-400px)}}to{{opacity:1;transform:none}}}}
@keyframes fr{{from{{opacity:0;transform:translateX(400px)}}to{{opacity:1;transform:none}}}}
@keyframes up2{{from{{opacity:0;transform:translateY(120px)}}to{{opacity:1;transform:none}}}}
.sum{{margin-top:34px;font-family:'Inter Display','Inter',{font};font-weight:800;font-size:86px;letter-spacing:{'0' if rtl else '-.02em'};color:#E31E24;animation:up .6s cubic-bezier(.2,.8,.2,1) 4.55s both}}
.nums{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}}
.nm{{border-top:6px solid #E31E24;padding-top:22px;animation:up .6s cubic-bezier(.2,.8,.2,1) both}}
.nm b{{display:block;font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:150px;line-height:1;letter-spacing:-.04em;direction:ltr;{'text-align:right' if rtl else ''}}}
.nm span{{display:block;font-size:36px;color:#C9CCD3;margin-top:10px;font-weight:600}}
.ths{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.th{{font-size:50px;font-weight:800;padding:30px 34px;border-radius:22px;background:#1C1F25;border:2px solid #2E3239;animation:pop .5s cubic-bezier(.2,1.3,.4,1) both, hl 3.4s linear both}}
@keyframes pop{{from{{opacity:0;transform:scale(.7)}}to{{opacity:1;transform:none}}}}
.th:nth-child(odd){{color:#F3F1EC}}.th:nth-child(even){{color:#FF6B6F}}
.on{{font-family:'Inter Display','Inter',{font};font-weight:800;font-size:110px;line-height:1.08;letter-spacing:{'0' if rtl else '-.03em'};animation:slam .45s cubic-bezier(.2,1.2,.4,1) both}}
.on:last-child{{color:#E31E24}}
@keyframes slam{{from{{opacity:0;transform:scale(1.35)}}to{{opacity:1;transform:none}}}}
.s6 .lg2{{width:420px}}
.endt{{font-family:'Inter Display','Inter',{font};font-weight:800;font-size:78px;line-height:1;margin-top:26px;letter-spacing:{'0' if rtl else '-.03em'}}}
.endt em{{font-style:normal;color:#E31E24}}
.when{{font-size:44px;font-weight:800;margin-top:26px}}.where{{font-size:34px;color:#FF8A8D;margin-top:8px;font-weight:600}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:44px;border-top:2px solid #2E3239;padding-top:24px;font-size:30px}}
.url{{font-weight:800;direction:ltr}}.cta{{background:#E31E24;color:#fff;font-weight:800;padding:14px 26px;border-radius:999px;font-size:28px;animation:pulse 1.4s ease-in-out 16.4s 2 both}}
@keyframes pulse{{0%,100%{{transform:none}}50%{{transform:scale(1.07)}}}}
.e1{{animation:up .6s cubic-bezier(.2,.8,.2,1) 15.4s both}}.e2{{animation:up .6s cubic-bezier(.2,.8,.2,1) 15.6s both}}.e3{{animation:up .6s cubic-bezier(.2,.8,.2,1) 15.8s both}}.e4{{animation:up .6s cubic-bezier(.2,.8,.2,1) 16.0s both}}
</style></head><body>
<div class="bg"></div><div class="grid"></div><div class="bar"></div>
<div class="sc s1"><div class="kick">{TX['kick']}</div><div class="date">{date}</div></div>
<div class="sc s2">{logo}<div class="sum">{TX['summit']}</div></div>
<div class="sc s3"><div class="nums">
 <div class="nm" style="animation-delay:6.45s"><b id="n1">1</b><span>{TX['day']}</span></div>
 <div class="nm" style="animation-delay:6.65s"><b id="n2">0</b><span>{TX['ppl']}</span></div>
 <div class="nm" style="animation-delay:6.85s"><b id="n3">0</b><span>{TX['spk']}</span></div></div></div>
<div class="sc s4"><div class="ths">{themes}</div></div>
<div class="sc s5">{ones}</div>
<div class="sc s6"><div class="e1">{logo.replace('class="lg"','class="lg lg2"').replace('class="lf"','').replace('class="le"','').replace('class="lu"','').replace('class="lr"','')}</div>
 <div class="endt e2">{"<em>قمة</em> Fintech Tunisia <em>2027</em>" if rtl else "Fintech Tunisia <em>"+TX['summit']+"</em>"}</div>
 <div class="e3"><div class="when">{TX['when']}</div><div class="where">{TX['where']}</div></div>
 <div class="foot e4"><span class="url">{TX['url']}</span><span class="cta">{TX['cta']}</span></div></div>
<script>
const ease=x=>1-Math.pow(1-x,3);
window.seek=t=>{{for(const a of document.getAnimations()){{a.pause();a.currentTime=t*1000;}}
 const k=Math.min(1,Math.max(0,(t-6.6)/1.6)); document.getElementById('n2').textContent=Math.round(400*ease(k));
 const k3=Math.min(1,Math.max(0,(t-6.8)/1.4)); document.getElementById('n3').textContent=Math.round(40*ease(k3))+(k3>=1?'+':'');}};
</script></body></html>"""
open(f"v_{L}.html", "w").write(html)
frames = int(DUR * FPS)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto("file://" + os.path.abspath(f"v_{L}.html")); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    if STILLS:
        for t in [1.6, 5.4, 8.6, 12.2, 14.9, 17.5]:
            pg.evaluate(f"seek({t})"); pg.screenshot(path=f"still_{L}_{t}.jpg", type="jpeg", quality=85)
        b.close(); sys.exit()
    tmp = OUT.replace(".mp4", ".part.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", tmp], stdin=subprocess.PIPE)
    for i in range(frames):
        pg.evaluate(f"seek({i / FPS})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close(); rc = ff.wait(); b.close()
    if rc == 0: os.rename(tmp, OUT)
    pg = None
