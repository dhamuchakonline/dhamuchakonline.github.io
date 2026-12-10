import sys; sys.path.insert(0, '/home/claude/dco/_pipeline/gen')
from lib import *
HN=["एक","दो","तीन","चार","पाँच","छह"]
def chap(n,title,title_en,nxt,hero,story,items,exam,last=False,pre="c10_homescience_ch",cls="10",sub="गृह विज्ञान (Home Science)",ssay="गृह विज्ञान",book="गृह विज्ञान की यह पूरी किताब"):
    # story: (head, points, say) ; items list of C/T/Q ; exam list of (q,a)
    heads=[ (i.get("head") if isinstance(i,dict) else None) for i in items]
    ex=[(q,a,f"अभ्यास प्रश्न {HN[k]}। {q} ... {a}।") for k,(q,a) in enumerate(exam)]
    keys=[q for q,a in exam]
    summ_pts=[a for q,a in exam[:4]]
    summ_say="अब पूरे अध्याय का सार। "+" ".join(a+"।" for q,a in exam[:4])+" इन बातों को याद रखिए।"
    prep_pts=["मुख्य परिभाषाएँ याद करें","सूची और उदाहरण लिखकर देखें","अभ्यास प्रश्न दोहराएँ","रोज़ के जीवन से जोड़ें"]
    prep_say="परीक्षा के लिए चार बातें पक्की कर लीजिए। मुख्य परिभाषाएँ याद कीजिए। सूचियाँ और उदाहरण लिखकर देखिए। अभ्यास प्रश्न दोहराइए। और हर बात को रोज़ के जीवन से जोड़िए।"
    hw=(["आज के अध्याय के मुख्य बिंदु लिखिए",f"{hero} की सीख घर पर बताइए","अपने घर में एक बात आज़माइए","अभ्यास प्रश्न बिना देखे दोबारा कीजिए"],
        "अब घर का काम। आज के अध्याय के मुख्य बिंदु लिखिए। कहानी की सीख घर पर सबको बताइए। अपने घर में एक बात आज़माकर देखिए। और अभ्यास प्रश्न बिना देखे दोबारा कीजिए।")
    close=(["कहानी की सीख याद रखें","सीखी बात घर में अपनाएँ","परिवार को भी बताएँ","रोज़ थोड़ा-थोड़ा दोहराएँ"],
           f"{hero} ने आज बहुत कुछ सीखा। आप भी जो सीखा उसे घर में अपनाइए और परिवार को बताइए। रोज़ थोड़ा दोहराइए।","🌟")
    kw=dict(esay=f"शाबाश बच्चों! {book} यहीं पूरी हुई। जो हिस्सा कठिन लगे, वीडियो पीछे करके दोबारा देखिए। धन्यवाद!") if last else {}
    intro=f"आज की क्लास में हम पढ़ेंगे, {title}। कॉपी और पेन पास रख लीजिए।"
    build(f"{pre}{n}",cls,sub,ssay,n,title,title_en,nxt,intro,story,items,(summ_pts,summ_say),(prep_pts,prep_say),ex,close,hw,**kw)
