"""Automated checks for the TSIS #01 site (Playwright + Chromium).
Usage: python3 docs/evidence/run_checks.py [BASE_URL]   (default: local static server on src/)
Writes docs/evidence/results.json and screenshots. Real results only."""
import json, re, sys, threading, http.server, socketserver, os, datetime
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, "..", "..", "src"))
BASE = sys.argv[1] if len(sys.argv) > 1 else None
httpd = None
if not BASE:
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory=SRC,**k)
        def log_message(s,*a): pass
    httpd = socketserver.TCPServer(("127.0.0.1", 0), H)
    BASE = f"http://127.0.0.1:{httpd.server_address[1]}/"
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

DATE = datetime.date.today().isoformat()
results = []
def rec(tid, ac, cat, steps, expected, fn):
    try:
        actual = fn() or "as expected"; res = "PASS"
    except Exception as e:
        msg = str(e).strip(); actual = (msg.splitlines()[0] if msg else repr(e))[:200]; res = "FAIL"
    results.append(dict(test_id=tid, ac_id=ac, category=cat, steps=steps, expected=expected, actual=actual, result=res, date=DATE))
    print(tid, res, actual)

SECTIONS = ["intro","education","subjects","activities","projects","plans","contact","privacy"]
CYR = re.compile(r"[А-Яа-яЁёӘәҒғҚқҢңӨөҰұҮүҺһІі]")
KKONLY = re.compile(r"[ӘәҒғҚқҢңӨөҰұҮүҺһ]")

with sync_playwright() as p:
    br = p.chromium.launch()
    def page(w=1280, h=900, ctx_kwargs=None):
        ctx = br.new_context(viewport={"width":w,"height":h}, **(ctx_kwargs or {}))
        pg = ctx.new_page(); pg.goto(BASE, wait_until="load"); return ctx, pg
    def choose(pg, l): pg.click(f'[data-testid="lang-{l}"]'); pg.wait_for_timeout(100)
    def txt(pg, sel): return pg.inner_text(sel)

    def t01():
        c,pg=page(); choose(pg,"ru")
        assert pg.get_attribute("html","lang")=="ru"
        assert txt(pg,"h1")=="Азамат Бекесов"; assert "Образование" in txt(pg,"#education h2")
        assert len(CYR.findall(txt(pg,"#education")))>20
        pg.screenshot(path=f"{HERE}/t01_ru_desktop.png"); c.close(); return "lang=ru, Russian headings"
    rec("T-01","AC-01","language","Open home, click RU","html lang=ru, Russian text",t01)

    def t02():
        c,pg=page(); choose(pg,"kk")
        assert pg.get_attribute("html","lang")=="kk"
        assert "Әл-Фараби" in txt(pg,'[data-i18n="edu_school"]')
        assert KKONLY.search(txt(pg,"main"))
        pg.screenshot(path=f"{HERE}/t02_kk_desktop.png"); c.close(); return "lang=kk, Kazakh letters rendered"
    rec("T-02","AC-02","language","Open home, click KK","html lang=kk, Kazakh text with ә ғ қ ң ө ү",t02)

    def t03():
        c,pg=page(); choose(pg,"ru"); choose(pg,"en")
        assert pg.get_attribute("html","lang")=="en"; assert txt(pg,"#education h2")=="Education"
        pg.screenshot(path=f"{HERE}/t03_en_desktop.png"); c.close()
    rec("T-03","AC-03","language","Click RU then EN","html lang=en, English text",t03)

    def t04():
        c,pg=page(); seen={}
        for l in ["kk","ru","en"]:
            choose(pg,l); seen[l]=(pg.title(), pg.get_attribute('meta[name="description"]',"content"))
        assert len({v[0] for v in seen.values()})==3 and len({v[1] for v in seen.values()})==3
        assert all("Бекесов" in seen[l][0] or "Bekesov" in seen[l][0] for l in seen); c.close(); return "3 distinct titles and descriptions"
    rec("T-04","AC-04","metadata","Switch each language, read title and meta description","Distinct meaningful title and description per language",t04)

    def t05():
        c,pg=page(); choose(pg,"en"); e=txt(pg,"#education")
        for k in ["KBTU","Computer Engineering and Software","Al-Farabi Kazakh Lyceum","2024"]: assert k in e,k
        c.close()
    rec("T-05","AC-05","content","Open Education section (EN)","KBTU, major, school, year shown",t05)

    def t06():
        c,pg=page(); sets=[]
        for l in ["kk","ru","en"]:
            choose(pg,l); n=pg.locator("#subjects .cards li").count(); assert n==6,(l,n)
            sets.append(tuple(pg.locator("#subjects h3").all_inner_texts()))
        assert len(set(sets))==3; c.close(); return "6 subject cards in each language"
    rec("T-06","AC-06","content","Count subject cards in all languages","6 cards, translated",t06)

    def t07():
        c,pg=page()
        assert pg.locator('a[href="mailto:azamatbekesov06@gmail.com"]').count()==1
        assert pg.locator('#contact a[href^="https://github.com/azamat06bekes"]').count()==1; c.close()
    rec("T-07","AC-07","content","Inspect Contact section","mailto link and GitHub https link",t07)

    def t08():
        c,pg=page(); bad=[]
        for l in ["kk","ru","en"]:
            choose(pg,l); body=pg.inner_text("body")
            if re.search(r"(\+?\d[\d\s\-()]{9,}\d)",body): bad.append(l+":phone")
            if re.search(r"\b(ул\.|улица|street|көшесі|кв\.|д\.)\s*\d",body,re.I): bad.append(l+":address")
        assert not bad,bad; c.close(); return "no phone or address patterns in kk/ru/en"
    rec("T-08","AC-08","privacy","Scan visible text in all languages for phone/address","No phone, address",t08)

    def t09():
        out=[]
        for l in ["kk","ru","en"]:
            c,pg=page(375,800); choose(pg,l)
            sw,cw=pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
            assert sw<=cw,(l,sw,cw); out.append(f"{l}:{sw}<={cw}")
            pg.screenshot(path=f"{HERE}/t09_{l}_mobile375.png"); c.close()
        return "; ".join(out)
    rec("T-09","AC-09","responsive","Open at 375px in each language, compare scrollWidth","No horizontal scroll",t09)

    def t10():
        c,pg=page(375,800)
        assert pg.is_visible('[data-testid="menu"]'); assert not pg.is_visible("#nav")
        pg.click('[data-testid="menu"]'); assert pg.is_visible("#nav")
        assert pg.get_attribute('[data-testid="menu"]',"aria-expanded")=="true"
        pg.click('#nav a[href="#contact"]'); pg.wait_for_timeout(700)
        assert not pg.is_visible("#nav"); assert pg.evaluate("document.querySelector('#contact').getBoundingClientRect().top")<400
        c.close()
    rec("T-10","AC-10","navigation","375px: open menu, tap Contact","Menu opens, navigates, closes",t10)

    def t11():
        c,pg=page(); alts={}
        for l in ["kk","ru","en"]:
            choose(pg,l); imgs=pg.locator("img"); assert imgs.count()>=1
            for i in range(imgs.count()): assert (imgs.nth(i).get_attribute("alt") or "").strip()
            alts[l]=imgs.first.get_attribute("alt")
        assert len(set(alts.values()))==3
        assert pg.evaluate("[...document.images].every(i=>i.complete&&i.naturalWidth>0)"); c.close()
    rec("T-11","AC-11","accessibility","Check img alt in each language and image loaded","Non-empty alt per language",t11)

    def t12():
        c,pg=page()
        for s in SECTIONS: assert pg.locator(f'[data-section="{s}"]').count()==1,s
        c.close()
    rec("T-12","AC-12","structure","Look for 8 data-section markers","All 8 present once",t12)

    def t13():
        c,pg=page(); heads=[]
        for l in ["kk","ru","en"]:
            choose(pg,l); heads.append(txt(pg,"#privacy h2")); assert len(txt(pg,"#privacy"))>150
        assert len(set(heads))==3; c.close()
    rec("T-13","AC-13","content","Read Privacy section in all languages","Statement present in 3 languages",t13)

    def t14():
        c,pg=page(); pg.keyboard.press("Tab")
        assert pg.evaluate("document.activeElement.className")=="skip"
        seen=set()
        for _ in range(6):
            pg.keyboard.press("Tab"); seen.add(pg.evaluate("document.activeElement.getAttribute('data-testid')"))
        assert {"lang-kk","lang-ru","lang-en"} <= seen, seen
        c.close(); return "skip link first, then lang-kk/ru/en reachable by Tab"
    rec("T-14","AC-14","accessibility","Press Tab from page start","Skip link first; language buttons keyboard-reachable",t14)

    def t15():
        reqs=[]
        c=br.new_context(); pg=c.new_page(); pg.on("request",lambda r:reqs.append(r.url)); pg.goto(BASE,wait_until="networkidle")
        origin=BASE.rstrip("/"); ext=[u for u in reqs if not u.startswith(origin) and not u.startswith("data:")]
        assert not ext,ext; c.close(); return f"{len(reqs)} requests, all same-origin"
    rec("T-15","","security","Record all network requests on load","No third-party or insecure assets",t15)

    def t16():
        html=open(f"{SRC}/index.html",encoding="utf-8").read()+open(f"{SRC}/js/app.js",encoding="utf-8").read()+open(f"{SRC}/css/style.css",encoding="utf-8").read()
        bad=[u for u in re.findall(r"http://[^\s\"')]+",html) if "www.w3.org" not in u]
        assert not bad,bad
    rec("T-16","","security","Grep source for http:// URLs","No insecure URLs (SVG namespace excluded)",t16)

    def t17():
        js=open(f"{SRC}/js/i18n.js",encoding="utf-8").read()
        import subprocess
        out=subprocess.run(["node","-e",f"{js.replace('window.I18N','global.I18N')};const k=Object.keys(I18N.en);const m=[];for(const l of ['kk','ru']){{for(const x of k){{if(!I18N[l][x]||!I18N[l][x].trim())m.push(l+':'+x)}}}};console.log(JSON.stringify({{n:k.length,m}}))"],capture_output=True,text=True).stdout
        d=json.loads(out); assert not d["m"],d["m"]; return f"{d['n']} keys complete in 3 languages"
    rec("T-17","","language","Compare translation keys across kk/ru/en","No missing or empty translations",t17)

    def t18():
        c,pg=page(); choose(pg,"ru"); pg.reload(); pg.wait_for_timeout(200)
        assert pg.get_attribute("html","lang")=="ru"; c.close()
    rec("T-18","","language","Choose RU, reload page","Language persists",t18)

    def t19():
        c=br.new_context(); c.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
        pg=c.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.goto(BASE); choose(pg,"kk")
        assert pg.get_attribute("html","lang")=="kk" and not errs,errs; c.close()
    rec("T-19","","error handling","Block localStorage, switch to KK","Site still works, no JS errors",t19)

    def t20():
        c,pg=page(); ids=set(pg.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id)"))
        hrefs=pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
        for h in hrefs:
            assert h.startswith(("https://","mailto:")) or (h.startswith("#") and h[1:] in ids),h
        c.close(); return f"{len(hrefs)} links valid"
    rec("T-20","","links","Check every link target","Anchors resolve; external links are https/mailto",t20)

    def t21():
        c,pg=page(1280,900)
        sw,cw=pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]"); assert sw<=cw
        pg.screenshot(path=f"{HERE}/t21_en_desktop_full.png",full_page=True); c.close()
    rec("T-21","","responsive","Open at 1280px","No horizontal scroll",t21)

    def t22():
        dev=p.devices["Pixel 5"]; ctx=br.new_context(**dev); pg=ctx.new_page(); pg.goto(BASE)
        pg.click('[data-testid="lang-ru"]'); assert pg.get_attribute("html","lang")=="ru"
        sw,cw=pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]"); assert sw<=cw
        pg.screenshot(path=f"{HERE}/t22_pixel5_ru.png"); ctx.close(); return "Chromium, Pixel 5 emulation (Firefox/Safari not available here)"
    rec("T-22","","browser compatibility","Chromium with Pixel 5 mobile emulation: switch to RU","Works, no horizontal scroll",t22)

    def t23():
        c=br.new_context(java_script_enabled=False); pg=c.new_page(); pg.goto(BASE)
        assert pg.get_attribute("html","lang")=="en"; assert "Education" in pg.inner_text("#education h2")
        assert "JavaScript" in pg.locator("noscript").first.text_content()
        c.close(); return "JS disabled: English fallback content visible"
    rec("T-23","","error handling","Disable JavaScript, open home","English fallback content still readable",t23)

    def t24():
        c,pg=page(); errs=[]; pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
        pg.reload(); pg.wait_for_timeout(300)
        csp=pg.get_attribute('meta[http-equiv="Content-Security-Policy"]',"content"); assert csp and "script-src 'self'" in csp
        assert not [e for e in errs if "Content Security Policy" in e],errs; c.close(); return "CSP meta present, no CSP violations in console"
    rec("T-24","","security","Load page with CSP meta, read console","CSP present and not violated",t24)
    br.close()
if httpd: httpd.shutdown()
json.dump(results,open(f"{HERE}/results.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("TOTAL",len(results),"PASS",sum(r["result"]=="PASS" for r in results))
