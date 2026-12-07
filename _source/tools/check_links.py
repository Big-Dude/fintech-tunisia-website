import os,re,sys
R=sys.argv[1];bad=set();n=0
for dp,_,fs in os.walk(R):
    if '.git' in dp: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(dp,f);h=open(p,encoding='utf-8').read();n+=1
        for u in re.findall(r'href="([^"#?]+)',h):
            if u.startswith(('http','mailto','//','tel:','data:')): continue
            t=os.path.normpath(os.path.join(dp,u)) if not u.startswith('/') else os.path.join(R,u.lstrip('/'))
            if not (os.path.exists(t) or os.path.exists(t+'.html') or os.path.exists(os.path.join(t,'index.html'))): bad.add((p.replace(R,''),u))
print(n,'pages',len(bad),'broken');[print(b) for b in list(bad)[:10]]
