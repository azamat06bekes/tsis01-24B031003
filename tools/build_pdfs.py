"""Builds submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.
Needs: pip install reportlab ; DejaVu fonts (path below). Run from repo root: python3 tools/build_pdfs.py"""
import re, os, glob, textwrap, csv
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, PageBreak, Image, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
FD="/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV",FD+"DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("DVB",FD+"DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM",FD+"DejaVuSansMono.ttf")); pdfmetrics.registerFontFamily("DV",normal="DV",bold="DVB",italic="DV",boldItalic="DVB")
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=dict(
 body=ParagraphStyle("b",fontName="DV",fontSize=9,leading=12.5,spaceAfter=4),
 h1=ParagraphStyle("h1",fontName="DVB",fontSize=17,leading=21,spaceBefore=6,spaceAfter=8,textColor=colors.HexColor("#0f766e")),
 h2=ParagraphStyle("h2",fontName="DVB",fontSize=12.5,leading=16,spaceBefore=8,spaceAfter=4),
 h3=ParagraphStyle("h3",fontName="DVB",fontSize=10.5,leading=14,spaceBefore=6,spaceAfter=3),
 li=ParagraphStyle("li",fontName="DV",fontSize=9,leading=12.5,leftIndent=12,bulletIndent=2,spaceAfter=2),
 cell=ParagraphStyle("c",fontName="DV",fontSize=7,leading=9),
 cellh=ParagraphStyle("ch",fontName="DVB",fontSize=7,leading=9,textColor=colors.white),
 pre=ParagraphStyle("p",fontName="DVM",fontSize=6.8,leading=8.6,backColor=colors.HexColor("#f3f3f1"),borderPadding=3,spaceAfter=6),
 title=ParagraphStyle("t",fontName="DVB",fontSize=24,leading=30,spaceAfter=10),
)
def esc(t): return t.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def inl(t):
    t=esc(t); t=re.sub(r"`([^`]+)`",r'<font name="DVM" size="8">\1</font>',t); t=re.sub(r"\*\*([^*]+)\*\*",r"<b>\1</b>",t); return t
def md(text, base):
    out=[]; lines=text.split("\n"); i=0
    while i<len(lines):
        l=lines[i]
        if l.startswith("```"):
            i+=1; buf=[]
            while i<len(lines) and not lines[i].startswith("```"): buf.append(lines[i]); i+=1
            wrapped=[]
            for b in buf: wrapped+= textwrap.wrap(b,105,replace_whitespace=False,drop_whitespace=False) or [""]
            out.append(Preformatted("\n".join(wrapped),S["pre"])); i+=1; continue
        if l.startswith("|") and i+1<len(lines) and re.match(r"^\|[\s:|-]+\|$",lines[i+1].strip()):
            rows=[]
            while i<len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[\s:|-]+\|$",lines[i].strip()): rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i+=1
            n=len(rows[0]); wts=[max(10,min(70,max(len(r[j]) if j<len(r) else 0 for r in rows))) for j in range(n)]
            avail=A4[0]-36*mm; cw=[avail*x/sum(wts) for x in wts]
            data=[[Paragraph(inl(c),S["cellh"]) for c in rows[0]]]+[[Paragraph(inl(c),S["cell"]) for c in (r+[""]*n)[:n]] for r in rows[1:]]
            t=Table(data,colWidths=cw,repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#0f766e")),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#bbbbbb")),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f6f6f3")])]))
            out+= [t,Spacer(1,6)]; continue
        m=re.match(r"^(#{1,3}) (.*)",l)
        if m: out.append(Paragraph(inl(m.group(2)),S["h"+str(len(m.group(1)))])); i+=1; continue
        if l.startswith("---") and i==0:  # front matter
            i+=1; fm=[]
            while i<len(lines) and not lines[i].startswith("---"): fm.append(lines[i]); i+=1
            out.append(Paragraph(" · ".join(esc(x) for x in fm),S["cell"])); i+=1; continue
        if re.match(r"^\s*[-*] ",l): out.append(Paragraph(inl(re.sub(r"^\s*[-*] ","",l)),S["li"],bulletText="•")); i+=1; continue
        if re.match(r"^\d+\. ",l): out.append(Paragraph(inl(re.sub(r"^\d+\. ","",l)),S["li"],bulletText=re.match(r"^(\d+)\.",l).group(1)+".")); i+=1; continue
        if l.startswith("> "): out.append(Paragraph("<i>"+inl(l[2:])+"</i>",S["body"])); i+=1; continue
        if l.strip()=="" : i+=1; continue
        out.append(Paragraph(inl(l),S["body"])); i+=1
    return out
def footer(c,d):
    c.saveState(); c.setFont("DV",7); c.setFillColor(colors.grey); c.drawString(18*mm,10*mm,"TSIS #01 · Azamat Bekesov · 24B031003"); c.drawRightString(A4[0]-18*mm,10*mm,f"Page {d.page}"); c.restoreState()
def build(path,story):
    SimpleDocTemplate(path,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm,title="TSIS #01 – Azamat Bekesov",author="Azamat Bekesov").build(story,onFirstPage=footer,onLaterPages=footer)
def read(p): return open(os.path.join(ROOT,p),encoding="utf-8").read()
def cover(title,sub):
    sj=__import__("json").loads(read("submission.json"))
    return [Spacer(1,40*mm),Paragraph(title,S["title"]),Paragraph(sub,S["h2"]),Spacer(1,8*mm),
      Paragraph(f"<b>Student:</b> {esc(sj['full_name'])}",S["body"]),Paragraph(f"<b>Student ID:</b> {sj['student_id']}",S["body"]),Paragraph(f"<b>Group:</b> {esc(sj['group'])}",S["body"]),
      Paragraph(f"<b>Website:</b> {sj['site_url']}",S["body"]),Paragraph(f"<b>Repository:</b> {sj['repo_url']}",S["body"]),Paragraph(f"<b>Release tag:</b> {sj['release_tag']}",S["body"]),
      Paragraph(f"<b>AI tool:</b> {esc(sj['vibe_platform'])}",S["body"]),PageBreak()]
# ---- 01_Report
st=cover("TSIS #01 Report","Vibe-coded personal website (Kazakh / Russian / English)")
for f in sorted(glob.glob(os.path.join(ROOT,"docs/0[1-8]_*.md"))):
    if f.endswith("05_ai_review.md"): pass
    st+=md(open(f,encoding="utf-8").read(),ROOT)+[PageBreak()]
st.append(Paragraph("Appendix A. Diagram sources",S["h1"]))
for n in ["sitemap","sequence-language-switch","component"]:
    st+=[Paragraph(f"docs/diagrams/{n}.mmd",S["h3"]),Preformatted(read(f"docs/diagrams/{n}.mmd"),S["pre"])]
st.append(PageBreak()); st.append(Paragraph("Appendix B. Wireframes",S["h1"]))
st+=[Paragraph("Desktop (docs/diagrams/wireframe-desktop.svg)",S["h3"]),Image(os.path.join(ROOT,"docs/diagrams/wireframe-desktop.png"),width=150*mm,height=150*mm*1110/1000),PageBreak(),
     Paragraph("Mobile 375 px (docs/diagrams/wireframe-mobile.svg)",S["h3"]),Image(os.path.join(ROOT,"docs/diagrams/wireframe-mobile.png"),width=90*mm,height=90*mm*980/375)]
build(os.path.join(ROOT,"submission/01_Report.pdf"),st)
# ---- 03_AI_Evidence
st=cover("AI Evidence","Exact prompts, complete responses and evaluation")
st+=md("# Overview\nSeven exchanges with Claude (claude.ai chat, model Claude Sonnet 5.5) covering planning, implementation, testing, debugging, refactoring and review. Exchanges 4 to 7 happened inside the same turn after the student's message 'Continue'; their exact prompt is therefore that message. My evaluation is in the last section.\n",ROOT)
for f in sorted(glob.glob(os.path.join(ROOT,"ai/exchange-*.md"))):
    st+=[PageBreak()]+md(open(f,encoding="utf-8").read().replace("---\n","---\n",1),ROOT)
st+=[PageBreak(),Paragraph("Evaluation of the AI-assisted workflow",S["h1"])]+md(read("docs/05_ai_review.md").split("\n",1)[1],ROOT)
build(os.path.join(ROOT,"submission/03_AI_Evidence.pdf"),st)
print("pdfs built")
