"""axe-core accessibility audit. Usage: python3 docs/evidence/axe_check.py /path/to/axe.min.js [BASE_URL]"""
import json, sys, os, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.abspath(os.path.join(HERE,"..","..","src"))
AXE=open(sys.argv[1],encoding="utf-8").read(); BASE=sys.argv[2] if len(sys.argv)>2 else None
if not BASE:
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=SRC,**k)
        def log_message(s,*a): pass
    h=socketserver.TCPServer(("127.0.0.1",0),H); BASE=f"http://127.0.0.1:{h.server_address[1]}/"; threading.Thread(target=h.serve_forever,daemon=True).start()
out=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ["light","dark"]:
        for w in [1280,375]:
            for l in ["kk","ru","en"]:
                c=b.new_context(viewport={"width":w,"height":900},color_scheme=scheme); pg=c.new_page(); pg.goto(BASE)
                pg.click(f'[data-testid="lang-{l}"]'); pg.wait_for_timeout(900)  # let reveal animation finish
                pg.evaluate(AXE); r=pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']})")
                for v in r["violations"]:
                    out.append(dict(scheme=scheme,width=w,lang=l,id=v["id"],impact=v["impact"],help=v["help"],nodes=[n["target"] for n in v["nodes"]][:4]))
                c.close()
    b.close()
json.dump(out,open(f"{HERE}/axe_results.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
seen={}
for o in out: seen.setdefault((o["id"],o["impact"],o["help"]),[]).append(f'{o["scheme"]}/{o["width"]}/{o["lang"]}')
print("violations:",len(out))
for k,v in seen.items(): print(k,len(v),v[:3])
