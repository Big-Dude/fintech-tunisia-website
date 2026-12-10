import sys,subprocess,os,threading,http.server,functools,socketserver
from playwright.sync_api import sync_playwright
L=sys.argv[1]; OUT=sys.argv[2]; stills=sys.argv[3] if len(sys.argv)>3 else None
port={"en":8811,"fr":8812,"ar":8813}[L]
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=os.getcwd()); h.log_message=lambda *a:None
class S(socketserver.ThreadingMixIn,http.server.HTTPServer): pass
srv=S(("127.0.0.1",port),h); threading.Thread(target=srv.serve_forever,daemon=True).start()
FPS,DUR=30,20.0
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":1280,"height":720}); errs=[]; pg.on("pageerror",lambda e: errs.append(str(e))); pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
    pg.goto(f"http://127.0.0.1:{port}/scene.html?lang={L}"); pg.wait_for_function("window.ready===true",timeout=60000)
    if stills:
        for t in map(float,stills.split(",")):
            pg.evaluate(f"renderAt({t})"); pg.screenshot(path=f"c_{L}_{t}.jpg",type="jpeg",quality=85)
        print(errs); b.close(); sys.exit()
    tmp=OUT.replace(".mp4",".part.mp4")
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","slow","-crf","26","-pix_fmt","yuv420p","-movflags","+faststart","-an",tmp],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        pg.evaluate(f"renderAt({i/FPS})"); ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
    ff.stdin.close(); rc=ff.wait(); b.close(); print(errs)
    if rc==0: os.rename(tmp,OUT)
