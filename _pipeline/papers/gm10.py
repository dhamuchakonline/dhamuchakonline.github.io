# -*- coding: utf-8 -*-
import random, math
from fractions import Fraction as F
from mk import *
def fr(x):
    x=F(x); return str(x.numerator) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
def mc(R,correct,wrong):
    ws=[]
    for w in wrong:
        if w!=correct and w not in ws: ws.append(w)
    k=1
    while len(ws)<3:
        c=str(int(correct)+k) if str(correct).lstrip('-').isdigit() else str(correct)+"'"*k
        if c!=correct and c not in ws: ws.append(c)
        k+=1
    ws=ws[:3]; pos=R.randint(0,3); o=ws[:]; o.insert(pos,correct); return o,pos+1
def q_hcf(R):
    g=R.choice([2,3,4,5,6,7,8,9]); a,b=R.sample([2,3,4,5,7,9,11],2); x,y=g*a,g*b
    ch=str(g); o,i=mc(R,ch,[str(x*y//g),str(g*2),str(abs(x-y)) ]); return (f"{x} और {y} का HCF है:",o,i,"वास्तविक संख्याएँ",f"{x} = {g} × {a} और {y} = {g} × {b}; {a}, {b} सह-अभाज्य हैं, इसलिए HCF = {g}।","HCF = साझा अभाज्य गुणनखंडों की न्यूनतम घात का गुणनफल।","Easy")
def q_lcm(R):
    a,b=R.choice([(4,6),(6,8),(12,18),(8,12),(10,15),(9,12),(15,20),(14,21)]);l=a*b//math.gcd(a,b)
    o,i=mc(R,str(l),[str(a*b),str(math.gcd(a,b)),str(l*2)]);return (f"{a} और {b} का LCM है:",o,i,"वास्तविक संख्याएँ",f"HCF = {math.gcd(a,b)}, इसलिए LCM = ({a}×{b})/{math.gcd(a,b)} = {l}।","LCM × HCF = दोनों संख्याओं का गुणनफल।","Easy")
def q_zsum(R):
    r1,r2=R.sample(range(-5,8),2); a=R.choice([1,2,3]); b=-a*(r1+r2); c=a*r1*r2
    s=F(r1+r2); o,i=mc(R,fr(s),[fr(-s),fr(F(c,a)),fr(-F(c,a))])
    def poly(a,b,c):
        t=("" if a==1 else str(a))+"x<sup>2</sup>"
        if b: t+=(" + " if b>0 else " − ")+(("" if abs(b)==1 else str(abs(b))))+"x"
        if c: t+=(" + " if c>0 else " − ")+str(abs(c))
        return t
    return (f"बहुपद {poly(a,b,c)} के शून्यकों का योग है:",o,i,"बहुपद",f"योग = −b/a = −({b})/{a} = {fr(s)}।","शून्यकों का योग −b/a और गुणनफल c/a होता है।","Medium")
def q_zprod(R):
    r1,r2=R.sample(range(-5,8),2); a=R.choice([1,2,4]); b=-a*(r1+r2); c=a*r1*r2
    p=F(c,a); o,i=mc(R,fr(p),[fr(-p),fr(F(-b,a)),fr(F(b,a))])
    t=("" if a==1 else str(a))+"x<sup>2</sup>"+(f" {'+' if b>=0 else '−'} {abs(b)}x" if b else "")+(f" {'+' if c>=0 else '−'} {abs(c)}" if c else "")
    return (f"बहुपद {t} के शून्यकों का गुणनफल है:",o,i,"बहुपद",f"गुणनफल = c/a = {c}/{a} = {fr(p)}।","गुणनफल = c/a (चिह्न बिना बदले)।","Medium")
def q_apn(R):
    a=R.randint(2,9);d=R.randint(2,7);n=R.randint(8,15);v=a+(n-1)*d
    o,i=mc(R,str(v),[str(v+d),str(v-d),str(a+n*d)]);return (f"AP {a}, {a+d}, {a+2*d}, … का {n}वाँ पद है:",o,i,"समांतर श्रेढ़ी",f"a = {a}, d = {d}, a<sub>{n}</sub> = a + ({n}−1)d = {a} + {(n-1)*d} = {v}।","aₙ = a + (n − 1)d में n − 1 ही गुणा होता है।","Easy")
def q_aps(R):
    a=R.randint(1,8);d=R.randint(2,5);n=R.choice([10,12,15,20]);s=n*(2*a+(n-1)*d)//2
    o,i=mc(R,str(s),[str(s+n),str(s-n),str(n*(a+(n-1)*d))]);return (f"AP {a}, {a+d}, {a+2*d}, … के पहले {n} पदों का योग है:",o,i,"समांतर श्रेढ़ी",f"Sₙ = n/2[2a + (n−1)d] = {n}/2[{2*a} + {(n-1)*d}] = {s}।","योग सूत्र में 2a लिखना न भूलिए।","Medium")
def q_dist(R):
    k=R.choice([1,2,3]);t=R.choice([(3,4,5),(5,12,13),(6,8,10),(8,15,17)]);x1,y1=R.randint(-3,3),R.randint(-3,3)
    x2,y2=x1+t[0]*k,y1+t[1]*k;d=t[2]*k
    o,i=mc(R,str(d),[str(t[0]*k+t[1]*k),str(d+1),str(d*d)]);return (f"बिंदुओं ({x1}, {y1}) और ({x2}, {y2}) के बीच की दूरी है:",o,i,"निर्देशांक ज्यामिति",f"दूरी = √[({t[0]*k})² + ({t[1]*k})²] = √{d*d} = {d}।","दूरी सूत्र में अंतर का वर्ग लीजिए।","Easy")
def q_mid(R):
    x1,y1,x2,y2=[R.randrange(-8,10,2) for _ in range(4)]
    m=f"({(x1+x2)//2}, {(y1+y2)//2})";w=[f"({x1+x2}, {y1+y2})",f"({(x1-x2)//2}, {(y1-y2)//2})",f"({(x1+x2)//2}, {(y1-y2)//2})"]
    o,i=mc(R,m,w);return (f"({x1}, {y1}) और ({x2}, {y2}) को मिलाने वाले रेखाखंड का मध्य बिंदु है:",o,i,"निर्देशांक ज्यामिति","मध्य बिंदु = ((x₁+x₂)/2, (y₁+y₂)/2)।","योग को 2 से भाग देना न भूलिए।","Easy")
def q_roots(R):
    r1,r2=R.sample(range(1,9),2);b=-(r1+r2);c=r1*r2
    s=f"x<sup>2</sup> {'−' if r1+r2>0 else '+'} {abs(b)}x + {c} = 0"
    o,i=mc(R,f"{r1} और {r2}",[f"−{r1} और −{r2}",f"{r1} और −{r2}",f"{r1+1} और {r2}"]);return (f"समीकरण {s} के मूल हैं:",o,i,"द्विघात समीकरण",f"गुणनखंड: (x − {r1})(x − {r2}) = 0, इसलिए x = {r1} या {r2}।","ऐसे गुणनखंड ढूँढिए जिनका योग −b और गुणनफल c हो।","Easy")
def q_disc(R):
    a,b,c=R.randint(1,3),R.randint(-6,6),R.randint(-3,4);D=b*b-4*a*c
    o,i=mc(R,str(D),[str(b*b+4*a*c),str(-D),str(b*b-2*a*c)])
    eq=f"{a if a>1 else ''}x<sup>2</sup> {'+' if b>=0 else '−'} {abs(b)}x {'+' if c>=0 else '−'} {abs(c)} = 0"
    return (f"समीकरण {eq} का विविक्तकर है:",o,i,"द्विघात समीकरण",f"D = b² − 4ac = {b*b} − 4×{a}×({c}) = {D}।","c ऋणात्मक हो तो −4ac धनात्मक हो जाता है।","Medium")
def q_trig(R):
    t=[("sin 30°","1/2",["1","√3/2","1/√2"]),("cos 60°","1/2",["√3/2","1","0"]),("tan 45°","1",["0","1/√3","√3"]),("sin 90°","1",["0","1/2","√3/2"]),("cos 0°","1",["0","1/2","√3/2"]),("tan 60°","√3",["1/√3","1","0"]),("sin 60°","√3/2",["1/2","1/√2","1"]),("cos 45°","1/√2",["1/2","√3/2","1"]),("tan 30°","1/√3",["√3","1","0"])]
    n,v,w=R.choice(t);o,i=mc(R,v,w);return (f"{n} का मान है:",o,i,"त्रिकोणमिति",f"मानक मान: {n} = {v}।","मान सारणी को पंक्ति में लिखकर याद कीजिए।","Easy")
def q_prob(R):
    n=R.choice([5,8,10,12,20]);k=R.randint(1,n-1);p=F(k,n)
    o,i=mc(R,fr(p),[fr(F(n-k,n)),fr(F(1,n)),fr(F(k,n+k))]);return (f"एक थैले में {n} गेंदें हैं, जिनमें {k} लाल हैं। एक गेंद यादृच्छिक निकालने पर लाल होने की प्रायिकता है:",o,i,"प्रायिकता",f"P = अनुकूल/कुल = {k}/{n} = {fr(p)}।","भिन्न को संक्षिप्त रूप में लिखिए।","Easy")
def q_circle(R):
    r=R.choice([7,14,21]);A=22*r*r//7
    o,i=mc(R,str(A),[str(2*22*r//7),str(A*2),str(22*r//7*r+r)]);return (f"{r} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल (π = 22/7) वर्ग सेमी में है:",o,i,"क्षेत्रमिति",f"A = πr² = 22/7 × {r} × {r} = {A}।","क्षेत्रफल में r² लीजिए, 2r नहीं।","Easy")
def q_cub(R):
    l,b,h=R.sample(range(2,9),3);v=l*b*h
    o,i=mc(R,str(v),[str(2*(l*b+b*h+h*l)),str(l+b+h),str(v+l)]);return (f"{l} सेमी × {b} सेमी × {h} सेमी वाले घनाभ का आयतन घन सेमी में है:",o,i,"क्षेत्रमिति",f"V = l × b × h = {l} × {b} × {h} = {v}।","आयतन की इकाई घन होती है।","Easy")
def q_mean(R):
    xs=[R.randint(2,20) for _ in range(5)]
    while sum(xs)%5: xs[0]+=1
    m=sum(xs)//5;o,i=mc(R,str(m),[str(m+1),str(m-1),str(sum(xs))]);return (f"प्रेक्षणों {', '.join(map(str,xs))} का माध्य है:",o,i,"सांख्यिकी",f"योग = {sum(xs)}, माध्य = {sum(xs)}/5 = {m}।","माध्य = योग ÷ संख्या।","Easy")
def q_simil(R):
    a,b=R.choice([(2,3),(3,4),(1,2),(2,5),(3,5)]);o,i=mc(R,f"{a*a} : {b*b}",[f"{a} : {b}",f"{b*b} : {a*a}",f"{a*a} : {b}"]);return (f"दो समरूप त्रिभुजों की संगत भुजाओं का अनुपात {a} : {b} है। उनके क्षेत्रफलों का अनुपात है:",o,i,"त्रिभुज",f"क्षेत्रफलों का अनुपात भुजाओं के अनुपात का वर्ग होता है: {a}² : {b}² = {a*a} : {b*b}।","क्षेत्रफल → वर्ग, आयतन → घन।","Medium")
def q_lin(R):
    x,y=R.randint(3,9),R.randint(1,6);s,d=x+y,x-y
    o,i=mc(R,f"x = {x}, y = {y}",[f"x = {y}, y = {x}",f"x = {x+1}, y = {y-1}",f"x = {s}, y = {d}"]);return (f"x + y = {s} और x − y = {d} का हल है:",o,i,"रैखिक समीकरण युग्म",f"जोड़ने पर 2x = {2*x}, x = {x}; फिर y = {s} − {x} = {y}।","हल को दोनों समीकरणों में रखकर जाँचिए।","Easy")
def q_cyl(R):
    r=7;h=R.choice([5,10,15,20]);c=2*22*r*h//7
    o,i=mc(R,str(c),[str(22*r*r*h//7),str(c*2),str(2*22*r//7)]);return (f"त्रिज्या 7 सेमी और ऊँचाई {h} सेमी वाले बेलन का वक्र पृष्ठीय क्षेत्रफल (π = 22/7) है:",o,i,"क्षेत्रमिति",f"वक्र पृष्ठ = 2πrh = 2 × 22/7 × 7 × {h} = {c} वर्ग सेमी।","आयतन πr²h और वक्र पृष्ठ 2πrh अलग हैं।","Medium")
def q_nterm(R):
    a=R.randint(2,9);d=R.randint(2,6);n=R.randint(8,20);l=a+(n-1)*d
    o,i=mc(R,str(n),[str(n+1),str(n-1),str(n+2)]);return (f"AP {a}, {a+d}, {a+2*d}, … , {l} में पदों की संख्या है:",o,i,"समांतर श्रेढ़ी",f"{l} = {a} + (n − 1)×{d} ⟹ n − 1 = {(l-a)//d} ⟹ n = {n}।","n निकालने के बाद 1 जोड़ना न भूलिए।","Medium")
def q_cd(R):
    a=R.randint(1,9);d=R.choice([-4,-3,-2,2,3,5,7]);o,i=mc(R,str(d),[str(-d),str(a+d),str(d*2)]);return (f"AP {a}, {a+d}, {a+2*d}, … का सार्व अंतर है:",o,i,"समांतर श्रेढ़ी",f"d = दूसरा पद − पहला पद = {a+d} − {a} = {d}।","सार्व अंतर ऋणात्मक भी हो सकता है।","Easy")
def q_pyth(R):
    t=R.choice([(3,4,5),(5,12,13),(8,15,17),(7,24,25)]);o,i=mc(R,str(t[2]),[str(t[0]+t[1]),str(t[2]+1),str(t[1])]);return (f"समकोण त्रिभुज की दो भुजाएँ {t[0]} सेमी और {t[1]} सेमी हैं। कर्ण है:",o,i,"त्रिभुज",f"कर्ण = √({t[0]}² + {t[1]}²) = √{t[0]**2+t[1]**2} = {t[2]}।","कर्ण सबसे लंबी भुजा होती है।","Easy")
MCQ=[q_hcf,q_lcm,q_zsum,q_zprod,q_apn,q_aps,q_dist,q_mid,q_roots,q_disc,q_trig,q_prob,q_circle,q_cub,q_mean,q_simil,q_lin,q_cyl,q_nterm,q_cd,q_pyth]
def ol_(R,l): return l
def s_fact(R):
    r1,r2=R.sample(range(1,9),2);b=r1+r2;c=r1*r2
    return (f"द्विघात बहुपद x<sup>2</sup> − {b}x + {c} के शून्यक ज्ञात कीजिए।","बहुपद",[f"x<sup>2</sup> − {b}x + {c} = x<sup>2</sup> − {r1}x − {r2}x + {c}",f"= x(x − {r1}) − {r2}(x − {r1}) = (x − {r1})(x − {r2})",f"<b>शून्यक: x = {r1} और x = {r2}</b>"],"मध्य पद ऐसे तोड़िए कि योग −b और गुणनफल c हो।","Medium")
def s_lin(R):
    x,y=R.randint(1,8),R.randint(1,8);a,b=R.choice([(2,3),(3,2),(1,2),(4,1)]);c=a*x+b*y
    return (f"हल कीजिए: x + y = {x+y} और {a}x + {b}y = {c}","रैखिक समीकरण युग्म",[f"x + y = {x+y} से x = {x+y} − y",f"{a}({x+y} − y) + {b}y = {c} ⟹ {a*(x+y)} + {b-a}y = {c}",f"{b-a}y = {c-a*(x+y)} ⟹ y = {y}" if b!=a else "",f"x = {x+y} − {y} = {x}",f"<b>उत्तर: x = {x}, y = {y}</b>"],"प्रतिस्थापन के बाद सरल करके जाँचिए।","Medium") if b!=a else s_lin(R)
def s_ap(R):
    a=R.randint(2,9);d=R.randint(2,6);n=R.randint(10,20);return (f"AP {a}, {a+d}, {a+2*d}, … का {n}वाँ पद और पहले {n} पदों का योग ज्ञात कीजिए।","समांतर श्रेढ़ी",[f"a = {a}, d = {d}, n = {n}",f"a<sub>{n}</sub> = a + ({n}−1)d = {a} + {(n-1)*d} = <b>{a+(n-1)*d}</b>",f"S<sub>{n}</sub> = n/2 (a + l) = {n}/2 × ({a} + {a+(n-1)*d})",f"<b>= {n*(2*a+(n-1)*d)//2}</b>"],"अंतिम पद पता हो तो योग सूत्र Sₙ = n/2 (a + l) सरल है।","Medium")
def s_dist(R):
    k=R.choice([1,2]);t=R.choice([(3,4,5),(5,12,13)]);x1,y1=R.randint(-4,2),R.randint(-4,2);return (f"बिंदु A({x1}, {y1}) और B({x1+t[0]*k}, {y1+t[1]*k}) के बीच की दूरी ज्ञात कीजिए।","निर्देशांक ज्यामिति",[f"AB = √[(x₂ − x₁)² + (y₂ − y₁)²]",f"= √[({t[0]*k})² + ({t[1]*k})²] = √{(t[0]**2+t[1]**2)*k*k}",f"<b>= {t[2]*k} इकाई</b>"],"अंतर का वर्ग लिया जाता है, इसलिए चिह्न का असर नहीं पड़ता।","Easy")
def s_prob(R):
    k=R.choice([2,3,4,5]);return (f"एक पासा एक बार फेंकने पर {k} से बड़ी संख्या आने की प्रायिकता ज्ञात कीजिए।","प्रायिकता",["कुल परिणाम = 6 (1, 2, 3, 4, 5, 6)",f"{k} से बड़ी संख्याएँ: {', '.join(str(i) for i in range(k+1,7))}, यानी {6-k} परिणाम",f"<b>P = {6-k}/6 = {fr(F(6-k,6))}</b>"],"प्रायिकता = अनुकूल ÷ कुल।","Easy")
def s_nature(R):
    a,b,c=R.choice([(1,-4,4),(1,-5,6),(2,-4,3),(1,2,5),(1,-6,9),(3,-6,2)]);D=b*b-4*a*c
    nat="दो बराबर वास्तविक मूल" if D==0 else ("दो भिन्न वास्तविक मूल" if D>0 else "कोई वास्तविक मूल नहीं")
    return (f"{'' if a==1 else a}x<sup>2</sup> {'+' if b>=0 else '−'} {abs(b)}x {'+' if c>=0 else '−'} {abs(c)} = 0 के मूलों की प्रकृति बताइए।","द्विघात समीकरण",[f"a = {a}, b = {b}, c = {c}",f"D = b² − 4ac = {b*b} − {4*a*c} = {D}",f"<b>D {'= 0' if D==0 else ('> 0' if D>0 else '< 0')}, अतः {nat}।</b>"],"D = 0, D > 0, D < 0 के तीनों मामले याद रखिए।","Medium")
def s_hcf(R):
    g=R.choice([2,3,4,6]);a,b=R.sample([2,3,5,7],2);x,y=g*a*a,g*b;h=math.gcd(x,y);l=x*y//h
    return (f"{x} और {y} का HCF और LCM ज्ञात कीजिए।","वास्तविक संख्याएँ",[f"HCF = {h} (साझा गुणनखंडों से)",f"HCF × LCM = {x} × {y}",f"LCM = {x*y}/{h} = <b>{l}</b>",f"<b>HCF = {h}, LCM = {l}</b>"],"HCF × LCM = a × b से जाँच कीजिए।","Medium")
def s_mean(R):
    xs=[R.randint(5,30) for _ in range(6)];
    while sum(xs)%6: xs[0]+=1
    return (f"प्रेक्षणों {', '.join(map(str,xs))} का माध्य ज्ञात कीजिए।","सांख्यिकी",[f"योग = {' + '.join(map(str,xs))} = {sum(xs)}",f"माध्य = {sum(xs)}/6 = <b>{sum(xs)//6}</b>"],"योग दोबारा जोड़कर जाँचिए।","Easy")
def s_trig(R):
    return ("मान ज्ञात कीजिए: sin 30° × cos 60° + tan 45°","त्रिकोणमिति",["sin 30° = 1/2, cos 60° = 1/2, tan 45° = 1","= 1/2 × 1/2 + 1","= 1/4 + 1 = <b>5/4</b>"],"गुणा पहले, जोड़ बाद में।","Easy")
SH=[s_fact,s_lin,s_ap,s_dist,s_prob,s_nature,s_hcf,s_mean,s_trig]
def l_cons(R):
    n=R.randint(3,12);a,b=n,n+1;p=a*b
    return (f"दो क्रमागत धनात्मक पूर्णांकों का गुणनफल {p} है। उन पूर्णांकों को ज्ञात कीजिए।","द्विघात समीकरण",["पहला पूर्णांक x, तो दूसरा x + 1",f"x(x + 1) = {p} ⟹ x<sup>2</sup> + x − {p} = 0",f"गुणनखंड: (x + {b})(x − {a}) = 0",f"x = {a} (धनात्मक), x = −{b} अमान्य",f"<b>पूर्णांक {a} और {b}</b>",f"जाँच: {a} × {b} = {p} ✔"],"ऋणात्मक मान को कारण सहित अस्वीकार कीजिए।","Medium")
def l_train(R):
    x=R.choice([20,30,40,60]);k=R.choice([5,10]);D=x*(x+k)//k
    while x*(x+k)%k: x+=1
    D=x*(x+k)//k
    return (f"एक रेलगाड़ी {D} किमी की दूरी एकसमान चाल से तय करती है। यदि चाल {k} किमी/घंटा अधिक होती तो यात्रा में 1 घंटा कम लगता। रेलगाड़ी की चाल ज्ञात कीजिए।","द्विघात समीकरण",["चाल x किमी/घंटा मान लीजिए।",f"समय का अंतर: {D}/x − {D}/(x + {k}) = 1",f"{D}·{k} = x(x + {k}) ⟹ x<sup>2</sup> + {k}x − {D*k} = 0",f"D = {k*k} + {4*D*k} = {k*k+4*D*k} = {(2*x+k)**2}, √D = {2*x+k}",f"x = (−{k} + {2*x+k})/2 = <b>{x}</b> (ऋणात्मक मान अस्वीकार्य)",f"<b>उत्तर: चाल {x} किमी/घंटा</b>"],"समय = दूरी/चाल, इसी से समीकरण बनता है।","Hard")
def l_ap(R):
    a=R.randint(2,8);d=R.randint(2,5);n=R.choice([12,15,20,25]);return (f"किसी AP का पहला पद {a} और सार्व अंतर {d} है। इसका {n}वाँ पद और पहले {n} पदों का योग ज्ञात कीजिए। साथ ही बताइए कि कौन-सा पद {a+9*d} है।","समांतर श्रेढ़ी",[f"a = {a}, d = {d}",f"a<sub>{n}</sub> = {a} + ({n}−1)×{d} = <b>{a+(n-1)*d}</b>",f"S<sub>{n}</sub> = {n}/2[2×{a} + ({n}−1)×{d}] = <b>{n*(2*a+(n-1)*d)//2}</b>",f"{a+9*d} = {a} + (n−1)×{d} ⟹ n − 1 = 9 ⟹ <b>n = 10, अर्थात् 10वाँ पद</b>"],"हर भाग का अलग उत्तर अंत में लिखिए।","Medium")
def l_hd(R):
    h=R.choice([20,25,30,40]);return (f"एक मीनार के आधार से {h} मीटर दूर बिंदु से मीनार के शीर्ष का उन्नयन कोण 45° है। मीनार की ऊँचाई ज्ञात कीजिए। यदि कोण 30° होता तो ऊँचाई क्या होती?","त्रिकोणमिति",["आकृति बनाइए: मीनार AB, आधार से दूरी BC।",f"tan 45° = AB/BC ⟹ 1 = AB/{h} ⟹ <b>AB = {h} मीटर</b>",f"कोण 30° हो तो tan 30° = AB/{h} ⟹ AB = {h}/√3",f"<b>AB ≈ {round(h/1.732,2)} मीटर (√3 = 1.732)</b>"],"आकृति बनाना और कोण का स्थान दिखाना अनिवार्य है।","Medium")
def l_rect(R):
    b=R.randint(4,12);d=R.choice([2,3,4,5]);l=b+d;return (f"एक आयत की लंबाई चौड़ाई से {d} मीटर अधिक है और परिमाप {2*(l+b)} मीटर है। आयत की भुजाएँ और क्षेत्रफल ज्ञात कीजिए।","रैखिक समीकरण युग्म",["चौड़ाई = x मीटर, लंबाई = x + "+str(d)+" मीटर",f"2(x + x + {d}) = {2*(l+b)} ⟹ 4x + {2*d} = {2*(l+b)}",f"4x = {2*(l+b)-2*d} ⟹ <b>x = {b}</b>",f"<b>चौड़ाई {b} मी, लंबाई {l} मी</b>",f"क्षेत्रफल = {l} × {b} = <b>{l*b} वर्ग मीटर</b>"],"परिमाप में दोनों भुजाओं का योग दोगुना होता है।","Easy")
LG=[l_cons,l_train,l_ap,l_hd,l_rect]
def paper(n):
    R=random.Random(1000+n*77)
    ms=R.sample(MCQ,20);M=[f(R) for f in ms]
    ss=R.sample(SH,8);S=[f(R) for f in ss]
    ls=R.sample(LG,3);L=[f(R) for f in ls]
    S=[(q,c,[x for x in st if x],t,d) for q,c,st,t,d in S]
    return M,S,L
def build(n,out):
    M,S,L=paper(n);return make(10,"गणित (अनिवार्य)","Mathematics (Compulsory)","110","गणित (अनिवार्य)",M,S,L,out,n=n)
if __name__=="__main__":
    import sys
    for n in range(1,int(sys.argv[1])+1):
        print(build(n,f'/home/claude/dco/exam/c10_maths_model{n}.pdf'))
