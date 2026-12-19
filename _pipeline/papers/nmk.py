# -*- coding: utf-8 -*-
from mk import *
def ul(x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def notes(cls,sub_hi,sub_en,code,head,topics,out,tips=None):
    # topics: list of (chapter, [(topic, [points], tip)])
    secs=[];tot=0
    for ch,ts in topics:
        items=[dict(q=t,ans_html=ul(p),chap=ch,tip=tp,note=True,m=0) for t,p,tp in ts]
        tot+=len(items)
        secs.append(dict(title=f"📚 {ch}",sub="महत्वपूर्ण बिंदु, सूत्र और परीक्षा टिप",count=len(items),items=items,label="NOTES",group=False))
    P=dict(notes=True,cls=str(cls),board="परीक्षा नोट्स",tag="BIHAR BOARD PATTERN · EXAM NOTES",title_hi=f"कक्षा {cls} — परीक्षा के लिए संक्षिप्त नोट्स",sub_hi=sub_hi,sub_en=sub_en,code=code,
     qcount=f"{len(topics)} अध्याय · {tot} टॉपिक",total="रिवीज़न नोट्स",time="जल्दी दोहराने के लिए",session="2026–27",head=f"{head} • Class {cls} • Notes",
     features=["<b>संक्षिप्त नोट्स:</b> हर अध्याय के सबसे ज़रूरी बिंदु।","<b>सूत्र और परिभाषाएँ:</b> परीक्षा में सीधे पूछे जाने वाले।","<b>परीक्षा टिप:</b> हर टॉपिक के नीचे सावधानी का बॉक्स।","<b>नोट:</b> ये नोट्स अपने शब्दों में बनाए गए हैं, पाठ्यपुस्तक की नकल नहीं।"],
     instr=["हर अध्याय को पहले एक बार पढ़िए, फिर बिना देखे ख़ुद लिखकर दोहराइए।","सूत्र और परिभाषाएँ अलग कॉपी में लिखिए।","नोट्स पढ़ने के बाद मॉडल पेपर हल कीजिए।","जो टॉपिक कठिन लगे, उसका वीडियो साइट पर दोबारा देखिए।"],
     weight=[],sections=secs,tips=tips or ["रोज़ एक अध्याय के नोट्स दोहराइए।","सूत्रों को हर दिन एक बार लिखिए।","परीक्षा से पहले अंतिम दिन केवल नोट्स और मॉडल पेपर देखिए।","स्पष्ट हस्तलेख और साफ़ आकृति से अंक बढ़ते हैं।"])
    make_pdf(P,out); return out
