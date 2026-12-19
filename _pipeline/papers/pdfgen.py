# -*- coding: utf-8 -*-
"""UHS Dhamuchak exam-PDF generator (HTML -> Chromium PDF)."""
import html, pathlib, asyncio, base64
from playwright.async_api import async_playwright
FONTS=pathlib.Path('/home/claude/dco/fonts')
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
LOGO=b64('/home/claude/dco/school-logo.jpg')
def ff(name,weight,file): return f"@font-face{{font-family:'{name}';font-weight:{weight};src:url(data:font/woff2;base64,{b64(FONTS/file)}) format('woff2')}}"
FONT_CSS="\n".join([ff('Martel',w,f'martel-devanagari-{w}-normal.woff2') for w in (400,600,700,800)]+[ff('Nunito',w,f'nunito-latin-{w}-normal.woff2') for w in (400,600,700,800)] if False else [ff('Martel',w,f'martel-devanagari-{w}-normal.woff2') for w in (400,600,700,800)]+[ff('Lato',w,f'lato-latin-{w}-normal.woff2') for w in (400,700,900)])
CSS=FONT_CSS+"""
@page{size:A4}
*{box-sizing:border-box}
body{font-family:'Lato','Martel',sans-serif;font-size:11.2px;line-height:1.55;color:#1f2937;margin:0}
.hi{font-family:'Martel','Lato',sans-serif}
sup{font-size:.7em;line-height:0}
.pb{page-break-before:always}
.cover{border:2.5px solid #1e3a8a;border-radius:16px;padding:22px 26px;min-height:240mm;display:flex;flex-direction:column;gap:16px;background:linear-gradient(#fff,#f5f8ff)}
.brand{display:flex;gap:14px;align-items:center;border-bottom:2px solid #dbe4ff;padding-bottom:14px}
.brand img{width:70px;height:70px;border-radius:50%;border:3px solid #1e3a8a;object-fit:cover}
.brand .n{font-size:20px;font-weight:800;color:#1e3a8a;font-family:'Martel'}
.brand .s{font-size:11.5px;color:#475569;margin-top:2px}
.badge{align-self:center;background:linear-gradient(90deg,#d97706,#ea580c);color:#fff;padding:8px 22px;border-radius:10px;font-weight:900;letter-spacing:.6px;font-size:12px}
.ctitle{text-align:center;font-family:'Martel';font-weight:800;font-size:23px;color:#1e293b;line-height:1.35}
.csub{text-align:center;font-family:'Martel';font-weight:800;font-size:38px;color:#16a34a;line-height:1.2;margin-top:-4px}
.csub2{text-align:center;font-weight:700;font-size:16px;color:#334155;margin-top:-10px}
.chips{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.chip{border:1.5px solid #93c5fd;background:#eff6ff;color:#1e40af;border-radius:10px;padding:5px 12px;font-weight:700;font-size:11.5px}
.chip.g{border-color:#86efac;background:#f0fdf4;color:#166534}.chip.o{border-color:#fdba74;background:#fff7ed;color:#9a3412}
.feat{border:1.5px solid #bfdbfe;background:#fff;border-radius:12px;padding:14px 16px}
.feat h3{margin:0 0 8px;color:#1e3a8a;font-size:13.5px}
.feat li{margin:5px 0}
.credit{margin-top:auto;border-radius:14px;padding:14px 18px;color:#fff;background:linear-gradient(90deg,#1e3a8a,#7c3aed 55%,#db2777);display:flex;align-items:center;gap:14px}
.credit img{width:46px;height:46px;border-radius:50%;border:2px solid #fff}
.credit b{font-size:16px;display:block}.credit small{opacity:.95;font-size:11px}
.cfoot{display:flex;justify-content:space-between;color:#475569;font-size:10.5px;border-top:1px solid #dbe4ff;padding-top:8px}
.bar{background:linear-gradient(90deg,#1e3a8a,#2563eb);color:#fff;padding:8px 14px;border-radius:9px 9px 0 0;font-weight:800;font-size:13px;font-family:'Martel'}
.box{border:1.5px solid #bfdbfe;border-top:0;border-radius:0 0 10px 10px;padding:12px 16px;margin-bottom:16px;background:#fbfdff}
.box li{margin:5px 0}
h2.pt{font-family:'Martel';font-size:18px;color:#1e293b;border-bottom:3px solid #2563eb;padding-bottom:6px;margin:0 0 14px}
table.w{width:100%;border-collapse:collapse;font-size:11px}
table.w th{background:#eef2ff;color:#1e3a8a;text-align:left;padding:6px 8px;border-bottom:2px solid #1e3a8a}
table.w td{padding:5px 8px;border-bottom:1px solid #e5e7eb}
table.w tr.t td{font-weight:800;border-top:2px solid #1e3a8a;background:#f8fafc}
.num{text-align:center}
.toc{margin-top:6px}.toc div{display:flex;justify-content:space-between;padding:9px 6px;border-bottom:1px solid #e5e7eb;font-weight:700}
.sect{border:2px solid #1e3a8a;border-radius:14px;padding:28px 26px;margin:30px 0 20px;background:linear-gradient(135deg,#eff6ff,#f5f3ff)}
.sect .k{display:inline-block;background:#0f172a;color:#fff;border-radius:20px;padding:4px 14px;font-weight:700;font-size:11px}
.sect h1{font-family:'Martel';font-size:26px;margin:12px 0 4px;color:#1e293b}.sect p{margin:4px 0 0;color:#475569}
.chap{display:inline-block;background:#1e3a8a;color:#fff;border-radius:7px;padding:3px 12px;font-weight:700;font-size:11px;margin:12px 0 8px;font-family:'Martel'}
.q{border-bottom:1px dashed #cbd5e1;padding:8px 0 12px;page-break-inside:avoid}
.qt{font-family:'Martel';font-weight:700;font-size:12.5px;color:#111827}
.qt span.n{color:#1e3a8a;margin-right:4px}
.tags{margin:6px 0}.tag{display:inline-block;border-radius:6px;padding:2px 9px;font-size:9.5px;font-weight:800;margin-right:6px}
.t1{background:#e0e7ff;color:#3730a3}.t2{background:#fee2e2;color:#b91c1c}.te{background:#dcfce7;color:#166534}.tm{background:#fef3c7;color:#92400e}.th{background:#fee2e2;color:#991b1b}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:6px 20px;margin:8px 4px;font-family:'Martel'}
.opts b{color:#1e3a8a;margin-right:4px}
.ans{border:1.5px solid #86efac;background:#f0fdf4;border-radius:10px;padding:9px 12px;margin-top:8px}
.ans .h{display:inline-block;background:#bbf7d0;color:#14532d;border-radius:6px;padding:1px 9px;font-weight:800;font-size:10.5px;margin-bottom:5px}
.ans ol,.ans ul{margin:4px 0 0 16px;padding:0}.ans li{margin:2px 0}
.src{display:inline-block;background:#dcfce7;border-radius:5px;padding:1px 8px;font-size:9.8px;font-weight:700;color:#166534;margin-right:6px}
.tip{border:1.5px solid #fdba74;background:#fff7ed;border-radius:8px;padding:6px 10px;margin-top:7px;color:#9a3412;font-size:10.6px}
.year{page-break-before:always;page-break-after:always;min-height:240mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border-radius:20px;background:linear-gradient(135deg,#f59e0b,#ef4444 55%,#8b5cf6);color:#fff}
.year .y{font-size:92px;font-weight:900;font-family:'Lato';letter-spacing:2px}.year .l{font-size:22px;font-weight:700;margin-top:6px;font-family:'Martel'}.year .m{margin-top:18px;background:rgba(255,255,255,.25);border-radius:14px;padding:8px 22px;font-weight:800}
.yh{background:linear-gradient(90deg,#f59e0b,#ef4444);color:#fff;border-radius:10px;padding:7px 16px;font-weight:900;font-size:15px;margin:0 0 12px;font-family:'Martel'}
"""
e=html.escape
def tagrow(marks,diff):
    dc={'Easy':'te','Medium':'tm','Hard':'th'}.get(diff,'tm')
    return f'<div class="tags"><span class="tag t1">{e(marks[0])}</span><span class="tag t2">{e(marks[1])}</span><span class="tag {dc}">{diff}</span></div>'
def qcard(i,q,label):
    if q.get('note'):
        h=f'<div class="q"><div class="qt hi"><span class="n">{i}.</span> {q["q"]}</div>'
        h+=f'<div class="ans hi"><span class="h">📌 मुख्य बिंदु</span> <span class="src">{e(q["chap"])}</span><div>{q["ans_html"]}</div></div>'
        if q.get('tip'): h+=f'<div class="tip hi">⚡ <b>परीक्षा टिप:</b> {q["tip"]}</div>'
        return h+'</div>'
    h=f'<div class="q"><div class="qt hi"><span class="n">{i}.</span> {q["q"]}</div>'
    h+=tagrow((label,f'{q["m"]} अंक / Marks'),q.get('d','Medium'))
    if q.get('opts'):
        h+='<div class="opts">'+''.join(f'<div><b>({"ABCD"[k]})</b> {o}</div>' for k,o in enumerate(q['opts']))+'</div>'
    ans=q['ans_html']
    h+=f'<div class="ans hi"><span class="h">✔ सही उत्तर / हल</span> <span class="src">{e(q["chap"])}</span><div>{ans}</div></div>'
    if q.get('tip'): h+=f'<div class="tip hi">⚡ <b>सावधानी / टिप:</b> {q["tip"]}</div>'
    return h+'</div>'
def build(P):
    """P: dict(cls, sub_hi, sub_en, title_hi, code, total, time, tag, session, features[], instr[], weight[(chap,m,s,l)], sections[ dict(key,title,sub,items=[...],label,kind) ], tips[] )"""
    H=[]
    H.append(f'''<div class="cover hi"><div class="brand"><img src="data:image/jpeg;base64,{LOGO}"><div><div class="n">उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक</div><div class="s">अंचल रजौली · जिला नवादा · बिहार &nbsp;|&nbsp; dhamuchakonline.github.io &nbsp;|&nbsp; Class {P["cls"]} / {P["board"]}</div></div></div>
<div class="badge">{P["tag"]}</div>
<div class="ctitle">{P["title_hi"]}</div><div class="csub">{P["sub_hi"]}</div><div class="csub2">{P["sub_en"]}</div>
<div class="chips"><span class="chip"># विषय कोड: {P["code"]}</span><span class="chip">≡ कुल प्रश्न: {P["qcount"]}</span><span class="chip g">पूर्णांक: {P["total"]}</span><span class="chip o">⏱ समय: {P["time"]}</span></div>
<div class="feat"><h3>📘 इस स्व-अध्ययन समाधान पुस्तिका की विशेषताएँ:</h3><ul>{"".join(f"<li>{x}</li>" for x in P["features"])}</ul></div>
<div class="credit"><img src="data:image/jpeg;base64,{LOGO}"><div><b>Created by Ankush Sir</b><small>English Teacher · UHS Dhamuchak (Rajauli, Nawada) · निःशुल्क ऑनलाइन कक्षा</small></div></div>
<div class="cfoot"><span>संस्करण: v1.0</span><span>सत्र: {P["session"]}</span><span>by UHS Dhamuchak</span></div></div>''')
    H.append('<div class="pb hi"><h2 class="pt">परीक्षा निर्देश, चयन रणनीति एवं अध्याय-वार अंक विभाजन</h2><div class="bar">📋 परीक्षार्थियों के लिए मुख्य निर्देश</div><div class="box"><ul>'+''.join(f'<li>{x}</li>' for x in P['instr'])+'</ul></div>')
    if not P.get('notes'):
        H.append('<div class="bar">📊 अध्याय-वार प्रश्न विवरण</div><div class="box"><table class="w"><tr><th>क्र.</th><th>अध्याय / इकाई</th><th class="num">MCQ</th><th class="num">लघु</th><th class="num">दीर्घ</th><th class="num">कुल</th></tr>')
        tm=ts=tl=0
        for i,(c,m,s,l) in enumerate(P['weight'],1):
            tm+=m;ts+=s;tl+=l
            H.append(f'<tr><td>{i}</td><td>{c}</td><td class="num">{m}</td><td class="num">{s}</td><td class="num">{l}</td><td class="num">{m+s+l}</td></tr>')
        H.append(f'<tr class="t"><td></td><td>कुल योग (Total Questions)</td><td class="num">{tm}</td><td class="num">{ts}</td><td class="num">{tl}</td><td class="num">{tm+ts+tl}</td></tr></table></div></div>')
    else: H.append('</div>')
    H.append('<div class="pb hi"><h2 class="pt">विषय सूची</h2><div class="toc">'+''.join(f'<div><span>{k+1}. {s["title"]}</span><span>{s["count"]} {"टॉपिक" if P.get("notes") else "प्रश्न"}</span></div>' for k,s in enumerate(P['sections']))+'<div><span>★ परीक्षा के लिए सुझाव</span><span>अंतिम पृष्ठ</span></div></div></div>')
    for s in P['sections']:
        H.append(f'<div class="pb hi"><div class="sect"><span class="k">{P["sub_hi"]} • Class {P["cls"]}</span><h1>{s["title"]}</h1><p>{s["sub"]}</p></div>')
        cur=None;n=0
        for q in s['items']:
            n+=1
            if q['chap']!=cur and s.get('group'):
                cur=q['chap'];H.append(f'<div class="chap">📚 {cur}</div>')
            H.append(qcard(n,q,s['label']))
        H.append('</div>')
    H.append('<div class="pb hi"><h2 class="pt">★ परीक्षा के लिए सुझाव</h2><div class="bar">💡 याद रखिए</div><div class="box"><ul>'+''.join(f'<li>{x}</li>' for x in P['tips'])+'</ul></div><div class="credit"><img src="data:image/jpeg;base64,'+LOGO+'"><div><b>Created by Ankush Sir · UHS Dhamuchak</b><small>रोज़ नए वीडियो, नोट्स और मॉडल पेपर: dhamuchakonline.github.io</small></div></div></div>')
    return '<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+''.join(H)+'</body></html>'
FOOT='''<div style="width:100%;font-family:Lato,sans-serif;font-size:8px;padding:0 12mm;display:flex;justify-content:space-between;align-items:center;color:#475569;border-top:1px solid #cbd5e1;padding-top:4px"><span style="color:#1e3a8a;font-weight:700">★ Created by Ankush Sir</span><span style="background:#e0e7ff;color:#3730a3;border-radius:8px;padding:2px 10px;font-weight:700">Page <span class="pageNumber"></span> of <span class="totalPages"></span></span><span style="color:#7c3aed;font-weight:700">by UHS Dhamuchak · dhamuchakonline.github.io</span></div>'''
HEAD='''<div style="width:100%;font-family:Lato,sans-serif;font-size:8px;padding:0 12mm;display:flex;justify-content:space-between;color:#1e3a8a;font-weight:700"><span>%s</span><span>UHS Dhamuchak • Smart Class</span></div>'''
async def _pdf(htmltxt,out,head):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(htmltxt); await pg.wait_for_timeout(800)
        await pg.pdf(path=out,format='A4',print_background=True,display_header_footer=True,header_template=HEAD.replace('%s',head),footer_template=FOOT,margin=dict(top='16mm',bottom='17mm',left='12mm',right='12mm'))
        await b.close()
def make_pdf(P,out): asyncio.run(_pdf(build(P),out,P['head']))
