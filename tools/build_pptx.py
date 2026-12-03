"""Builds submission/05_presentation.pptx. Needs python-pptx. Run from repo root."""
import os, json, csv
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sj=json.load(open(f"{ROOT}/submission.json",encoding="utf-8"))
reqs=list(csv.DictReader(open(f"{ROOT}/docs/requirements.csv",encoding="utf-8")))
tests=list(csv.DictReader(open(f"{ROOT}/docs/tests.csv",encoding="utf-8")))
cnt=lambda t:sum(r["type"]==t for r in reqs)
ran=[t for t in tests if t["result"] in ("PASS","FAIL")]; passed=sum(t["result"]=="PASS" for t in ran)
TEAL=RGBColor(0x0f,0x76,0x6e); INK=RGBColor(0x1c,0x1b,0x19); GREY=RGBColor(0x5b,0x5a,0x56); BG=RGBColor(0xfb,0xfa,0xf7)
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
blank=prs.slide_layouts[6]
def slide(title,bullets=None,img=None,notes=None):
    s=prs.slides.add_slide(blank)
    bg=s.background.fill; bg.solid(); bg.fore_color.rgb=BG
    bar=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,Inches(0.25),prs.slide_height); bar.fill.solid(); bar.fill.fore_color.rgb=TEAL; bar.line.fill.background()
    tb=s.shapes.add_textbox(Inches(0.7),Inches(0.4),Inches(12),Inches(1)); p=tb.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(34); p.font.bold=True; p.font.color.rgb=INK
    if bullets:
        w=Inches(6.6) if img else Inches(11.8)
        tb=s.shapes.add_textbox(Inches(0.7),Inches(1.6),w,Inches(5.3)); tf=tb.text_frame; tf.word_wrap=True
        for i,b in enumerate(bullets):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text="• "+b; p.font.size=Pt(20); p.font.color.rgb=INK; p.space_after=Pt(10)
    if img: s.shapes.add_picture(img,Inches(7.6),Inches(1.7),width=Inches(5.2))
    if notes: s.notes_slide.notes_text_frame.text=notes
    return s
s=prs.slides.add_slide(blank); bg=s.background.fill; bg.solid(); bg.fore_color.rgb=TEAL
tb=s.shapes.add_textbox(Inches(0.9),Inches(2.2),Inches(11.5),Inches(3)); tf=tb.text_frame; tf.word_wrap=True
p=tf.paragraphs[0]; p.text="Vibe-coded personal website"; p.font.size=Pt(46); p.font.bold=True; p.font.color.rgb=RGBColor(255,255,255)
for t,sz in [("TSIS #01 · Software Engineering · KBTU",24),("Azamat Bekesov · 24B031003 · Computer Engineering and Software",20),(sj["site_url"],18)]:
    p=tf.add_paragraph(); p.text=t; p.font.size=Pt(sz); p.font.color.rgb=RGBColor(235,250,248)
slide("Development history",["Planning: read the brief, split work between student and AI assistant, agree on honest scope","Content and privacy: only verified facts; no achievements, phone or address; photo metadata removed","Design: single page, sitemap, wireframes, sequence and component diagrams (Mermaid)","Implementation: HTML + CSS + vanilla JS, one translation dictionary (kk / ru / en)","Quality: 24 automated checks, axe-core audit, agentic review with 6 findings","Launch: InfinityFree free subdomain over HTTPS, GitHub tag v1.0"])
slide("Key features and attributes",["Three languages: Kazakh, Russian, English; <html lang>, title and description switch too","Responsive: no sideways scrolling at 375 px; menu on mobile","Accessible: skip link, alt text per language, keyboard use, light and dark theme, reduced motion",f"Private and safe: no cookies, no forms, no third-party files, strict CSP, site under {os.popen('du -sk '+ROOT+'/src').read().split()[0]} KB","Maintainable: content separated from presentation, README, AGENTS.md, no dependencies"],img=f"{ROOT}/docs/evidence/t03_en_desktop.png")
slide("Architecture",["index.html: 8 sections marked with data-section","i18n.js: dictionary with 73 keys × 3 languages","app.js: setLang(), mobile menu, language stored in localStorage (try/catch)","style.css: theme variables, 700 px breakpoint","Decisions: D-01 single page, D-02 no framework, D-03 client-side translation, D-04 CSP meta tag"],img=f"{ROOT}/docs/diagrams/wireframe-desktop.png")
slide("Traceability: requirements to evidence",[f"{cnt('FR')} functional and {cnt('NFR')} non-functional requirements",f"{cnt('US')} user stories, {cnt('AC')} Given/When/Then acceptance criteria","Every acceptance criterion maps to at least one test (docs/tests.csv)","Two iterations: core build, then privacy, accessibility and security hardening","Report, tests, AI log and review table all point to the same IDs"])
slide("Testing and quality results",[f"{passed} of {len(ran)} automated browser checks passed (Chromium)","axe-core accessibility audit: 0 violations in 12 combinations (light/dark × 1280/375 px × 3 languages)","Security checks: no http:// URLs, no third-party requests, CSP present, works with storage blocked or JavaScript off","Manual test with another person and hosted-site checks: see docs/tests.csv T-25 to T-27"])
slide("Challenges",["Very little time: small scope, no frameworks","Honest content: school awards cannot be documented, so none are shown","AI suggestion needed correction: strict CSP default-src 'none' broke the site (12 of 24 checks failed), fixed with explicit 'self' rules","Weak test assertions and a test-runner crash were found and fixed","Limits: only Chromium available for tests; Kazakh and Russian text needs a human read-through"])
slide("Summary",["Original three-language personal website, published on free HTTPS hosting","Complete evidence chain: requirements → design → code → tests → review → launch","6 AI review findings: 3 accepted, 1 corrected, 2 rejected, with reasons","Next: real project screenshots, one static page per language, tests on every commit",f"Repository: {sj['repo_url']}"])
prs.save(f"{ROOT}/submission/05_presentation.pptx"); print("pptx saved",len(prs.slides.__iter__.__self__._sldIdLst))
