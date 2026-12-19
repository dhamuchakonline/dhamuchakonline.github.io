# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/home/claude/papers')
from pdfgen import *
from collections import OrderedDict
def ol(steps): return '<ol>'+''.join(f'<li>{s}</li>' for s in steps)+'</ol>'
def make(cls,sub_hi,sub_en,code,head,M,S,L,out,mm=(1,2,5),tm="1 घंटा 30 मिनट",n=1,tips=None,board=None):
    for x in M: assert 1<=x[2]<=4 and len(x[1])==4,x[0]
    im=[dict(q=q,opts=o,ans_html=f'<b>उत्तर: ({"ABCD"[a-1]}) {o[a-1]}</b><br>{h}',chap=c,tip=t,m=mm[0],d=d) for q,o,a,c,h,t,d in M]
    i2=[dict(q=q,ans_html=ol(s),chap=c,tip=t,m=mm[1],d=d) for q,c,s,t,d in S]
    i3=[dict(q=q,ans_html=ol(s),chap=c,tip=t,m=mm[2],d=d) for q,c,s,t,d in L]
    order=[]
    for x in M+S+L:
        c=x[3] if x in M else x[1]
        if c not in order: order.append(c)
    w=OrderedDict((c,[0,0,0]) for c in order)
    for x in M: w[x[3]][0]+=1
    for x in S: w[x[1]][1]+=1
    for x in L: w[x[1]][2]+=1
    a,b,c3=len(M)*mm[0],len(S)*mm[1],len(L)*mm[2]; tot=a+b+c3
    P=dict(cls=str(cls),board=board or ("मैट्रिक परीक्षा विशेष" if cls==10 else "वार्षिक परीक्षा विशेष"),
     tag=f"BIHAR BOARD PATTERN · MODEL PAPER {n} · SOLVED",
     title_hi="माध्यमिक स्कूल परीक्षा — अभ्यास मॉडल प्रश्न-पत्र हल" if cls==10 else f"कक्षा {cls} वार्षिक परीक्षा — अभ्यास मॉडल प्रश्न-पत्र हल",
     sub_hi=sub_hi,sub_en=sub_en,code=code,
     qcount=f"{len(M)} + {len(S)} + {len(L)} = {len(M)+len(S)+len(L)}",total=f"{tot} (अभ्यास पेपर)",time=tm,session="2026–27",
     head=f"{head} • Class {cls} • Model Paper {n}",
     features=["<b>100% हल:</b> हर प्रश्न का चरण-दर-चरण हल, जैसा परीक्षा में पूरे अंक पाने के लिए लिखा जाता है।","<b>सूत्र और संकेत:</b> हर प्रश्न के साथ प्रयुक्त सूत्र या विधि का संकेत।","<b>टिप्स और सामान्य गलतियाँ:</b> हर प्रश्न के नीचे सावधानी का बॉक्स।","<b>नोट:</b> यह Bihar Board के पैटर्न पर बना अभ्यास पेपर है। इसके प्रश्न असली बोर्ड पेपर के नहीं हैं।"],
     instr=[f"खण्ड – अ (वस्तुनिष्ठ): {len(M)} प्रश्न, प्रत्येक {mm[0]} अंक = {a} अंक। सही विकल्प चुनिए।",f"खण्ड – ब (लघु उत्तरीय): {len(S)} प्रश्न, प्रत्येक {mm[1]} अंक = {b} अंक।",f"खण्ड – स (दीर्घ उत्तरीय): {len(L)} प्रश्न, प्रत्येक {mm[2]} अंक = {c3} अंक।",f"कुल अंक: {a} + {b} + {c3} = {tot} · समय: {tm} (अभ्यास के लिए)।","<b>स्मार्ट रणनीति:</b> पहले ख़ुद हल कीजिए, फिर हल से मिलाइए। जहाँ अटकें, उसी अध्याय का वीडियो दोबारा देखिए।"],
     weight=[(c,*v) for c,v in w.items() if sum(v)],
     sections=[dict(title=f"खण्ड – अ : {len(M)} वस्तुनिष्ठ प्रश्न (Section-A: Objective)",sub=f"प्रत्येक प्रश्न {mm[0]} अंक · सही विकल्प चुनिए",count=len(M),items=im,label="MCQ",group=False),
      dict(title=f"खण्ड – ब : {len(S)} लघु उत्तरीय प्रश्न (Section-B: Short Answer)",sub=f"प्रत्येक प्रश्न {mm[1]} अंक · हल सहित",count=len(S),items=i2,label="लघु उत्तरीय · खण्ड ब",group=False),
      dict(title=f"खण्ड – स : {len(L)} दीर्घ उत्तरीय प्रश्न (Section-C: Long Answer)",sub=f"प्रत्येक प्रश्न {mm[2]} अंक · पूरे चरण लिखिए",count=len(L),items=i3,label="दीर्घ उत्तरीय · खण्ड स",group=False)],
     tips=tips or ["उन्हीं प्रश्नों का उत्तर दें जिनके बारे में आप निश्चित हों।","दीर्घ प्रश्न में हर चरण लिखिए, क्योंकि चरणों के अंक अलग से मिलते हैं।","उत्तर के साथ इकाई ज़रूर लिखिए।","पहले आसान प्रश्न हल कीजिए, फिर कठिन की ओर बढ़िए।","समय बचाकर अंत में उत्तर दोबारा जाँचिए।"])
    make_pdf(P,out); return out
