# -*- coding: utf-8 -*-
import random, math
from fractions import Fraction as F
from mk import *
from gm10 import mc,fr,q_circle,q_cub,q_mean,q_prob,q_lin,q_pyth,q_cyl,s_prob,s_mean,s_lin
import m9
def q_sq(R):
    a,b=R.randint(2,9),R.randint(1,9);v=(a+b)**2
    o,i=mc(R,str(v),[str(a*a+b*b),str(a*a+b*b-2*a*b),str(v+2*a*b)]);return (f"(a + b)<sup>2</sup> का मान a = {a}, b = {b} पर है:",o,i,"बहुपद",f"({a} + {b})² = {a+b}² = {v}।","बीच का पद 2ab छूटना आम गलती है।","Easy")
def q_dsq(R):
    a=R.randint(6,15);b=R.randint(1,5);v=a*a-b*b;o,i=mc(R,str(v),[str((a-b)**2),str(a*a+b*b),str(a*a-2*b)]);return (f"{a}² − {b}² का मान (सर्वसमिका से) है:",o,i,"बहुपद",f"a² − b² = (a + b)(a − b) = {a+b} × {a-b} = {v}।","यह सर्वसमिका गणना आसान बनाती है।","Easy")
def q_ang(R):
    a,b=R.randint(30,80),R.randint(30,70);c=180-a-b;o,i=mc(R,f"{c}°",[f"{c+10}°",f"{360-a-b}°",f"{c-10}°"]);return (f"त्रिभुज के दो कोण {a}° और {b}° हैं। तीसरा कोण है:",o,i,"त्रिभुज",f"तीसरा कोण = 180° − ({a}° + {b}°) = {c}°।","त्रिभुज के कोणों का योग 180°।","Easy")
def q_tri(R):
    b,h=R.choice([(6,4),(8,5),(10,6),(12,7),(14,8),(9,4)]);A=b*h//2;o,i=mc(R,str(A),[str(b*h),str(b+h),str(A+b)]);return (f"आधार {b} सेमी और ऊँचाई {h} सेमी वाले त्रिभुज का क्षेत्रफल (वर्ग सेमी) है:",o,i,"क्षेत्रमिति",f"क्षेत्रफल = ½ × आधार × ऊँचाई = ½ × {b} × {h} = {A}।","½ गुणा करना न भूलिए।","Easy")
def q_rect(R):
    l,b=R.sample(range(3,16),2);p=2*(l+b);o,i=mc(R,str(p),[str(l*b),str(l+b),str(p+2)]);return (f"लंबाई {l} सेमी और चौड़ाई {b} सेमी वाले आयत का परिमाप (सेमी) है:",o,i,"चतुर्भुज",f"परिमाप = 2(l + b) = 2({l} + {b}) = {p}।","परिमाप की इकाई सेमी और क्षेत्रफल की वर्ग सेमी।","Easy")
def q_zero(R):
    a=R.randint(-6,9);t=f"x − {a}" if a>0 else (f"x + {-a}" if a<0 else "x");o,i=mc(R,str(a),[str(-a),str(a+1),"0"]);return (f"p(x) = {t} का शून्यक है:",o,i,"बहुपद",f"{t} = 0 से x = {a}।","शून्यक के लिए बहुपद = 0 रखिए।","Easy")
def q_exp(R):
    a=R.choice([2,3,5]);m,n=R.randint(2,5),R.randint(2,4);o,i=mc(R,f"{a}<sup>{m+n}</sup>",[f"{a}<sup>{m*n}</sup>",f"{a*a}<sup>{m+n}</sup>",f"{a}<sup>{m-n}</sup>"]);return (f"{a}<sup>{m}</sup> × {a}<sup>{n}</sup> बराबर है:",o,i,"संख्या पद्धति",f"आधार समान हो तो घात जुड़ती हैं: {a}<sup>{m}+{n}</sup> = {a}<sup>{m+n}</sup>।","घात गुणा नहीं, जोड़ी जाती है।","Easy")
def q_lp(R):
    x=R.choice([40,55,65,70,110,125]);o,i=mc(R,f"{180-x}°",[f"{90-x}°" if x<90 else f"{x}°",f"{360-x}°",f"{x}°"]);return (f"रैखिक युग्म में एक कोण {x}° है। दूसरा कोण है:",o,i,"रेखाएँ और कोण",f"रैखिक युग्म का योग 180° होता है: 180° − {x}° = {180-x}°।","रैखिक युग्म = संपूरक।","Easy")
def q_lin1(R):
    x=R.randint(2,9);a=R.randint(2,5);b=R.randint(1,9);c=a*x+b;o,i=mc(R,str(x),[str(x+1),str(x-1),str(c-b)]);return (f"समीकरण {a}x + {b} = {c} का हल है:",o,i,"दो चरों वाले रैखिक समीकरण",f"{a}x = {c} − {b} = {c-b}, अतः x = {x}।","पहले अचर पक्षांतरित कीजिए।","Easy")
def q_vol(R):
    a=R.randint(2,9);o,i=mc(R,str(a**3),[str(6*a*a),str(3*a),str(a*a)]);return (f"भुजा {a} सेमी वाले घन का आयतन (घन सेमी) है:",o,i,"क्षेत्रमिति",f"V = a³ = {a}³ = {a**3}।","आयतन = भुजा³।","Easy")
MCQ=[q_sq,q_dsq,q_ang,q_tri,q_rect,q_zero,q_exp,q_lp,q_lin1,q_vol,q_circle,q_cub,q_mean,q_prob,q_lin,q_pyth]
def s_fact(R):
    r1,r2=R.sample(range(1,9),2);b=r1+r2;c=r1*r2
    return (f"गुणनखंड कीजिए: x<sup>2</sup> + {b}x + {c}","बहुपद",[f"x<sup>2</sup> + {b}x + {c} = x<sup>2</sup> + {r1}x + {r2}x + {c}",f"= x(x + {r1}) + {r2}(x + {r1})",f"<b>= (x + {r1})(x + {r2})</b>"],"योग b और गुणनफल c वाले दो पद ढूँढिए।","Medium")
def s_pyth(R):
    t=R.choice([(5,12,13),(8,15,17),(9,12,15),(7,24,25)]);return (f"एक समकोण त्रिभुज का कर्ण {t[2]} सेमी और एक भुजा {t[0]} सेमी है। दूसरी भुजा ज्ञात कीजिए।","त्रिभुज",[f"दूसरी भुजा² = {t[2]}² − {t[0]}² = {t[2]**2} − {t[0]**2} = {t[1]**2}",f"<b>दूसरी भुजा = {t[1]} सेमी</b>"],"कर्ण से घटाइए।","Easy")
def s_circ(R):
    r=R.choice([7,14,21]);return (f"{r} सेमी त्रिज्या वाले वृत्त की परिधि और क्षेत्रफल ज्ञात कीजिए (π = 22/7)।","वृत्त",[f"परिधि = 2πr = 2 × 22/7 × {r} = <b>{44*r//7} सेमी</b>",f"क्षेत्रफल = πr² = 22/7 × {r} × {r} = <b>{22*r*r//7} वर्ग सेमी</b>"],"दोनों की इकाइयाँ अलग हैं।","Easy")
def s_ang(R):
    a=R.randint(35,80);b=R.randint(30,70);return (f"त्रिभुज ABC में ∠A = {a}° और ∠B = {b}° है। ∠C और बाह्य कोण (BC को बढ़ाने पर) ज्ञात कीजिए।","त्रिभुज",[f"∠C = 180° − {a}° − {b}° = <b>{180-a-b}°</b>",f"बाह्य कोण = ∠A + ∠B = {a}° + {b}° = <b>{a+b}°</b>","जाँच: बाह्य कोण + ∠C = 180° ✔"],"बाह्य कोण = दो आंतरिक सम्मुख कोणों का योग।","Medium")
def s_vol(R):
    l,b,h=R.sample(range(3,10),3);return (f"{l} सेमी × {b} सेमी × {h} सेमी वाले घनाभ का आयतन और संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए।","क्षेत्रमिति",[f"आयतन = l × b × h = {l} × {b} × {h} = <b>{l*b*h} घन सेमी</b>",f"संपूर्ण पृष्ठ = 2(lb + bh + hl) = 2({l*b} + {b*h} + {h*l})",f"<b>= {2*(l*b+b*h+h*l)} वर्ग सेमी</b>"],"पृष्ठीय क्षेत्रफल में छह फलक गिने जाते हैं।","Medium")
SH=[s_fact,s_pyth,s_circ,s_ang,s_vol,s_prob,s_mean,s_lin]
def l_age(R):
    y=R.randint(5,12);f=3*y;return (f"पिता की आयु पुत्र की आयु की तीन गुनी है और दोनों की आयु का योग {4*y} वर्ष है। दोनों की आयु ज्ञात कीजिए।","दो चरों वाले रैखिक समीकरण",["पुत्र की आयु x वर्ष, तब पिता की आयु 3x वर्ष",f"x + 3x = {4*y} ⟹ 4x = {4*y} ⟹ <b>x = {y}</b>",f"<b>पुत्र {y} वर्ष, पिता {3*y} वर्ष</b>",f"जाँच: {y} + {3*y} = {4*y} ✔"],"चर निश्चित करके समीकरण बनाइए।","Medium")
def l_room(R):
    l,b,h=R.choice([(8,6,3),(10,6,3),(9,7,4),(12,8,3)]);return (f"एक कमरे की लंबाई {l} मी, चौड़ाई {b} मी और ऊँचाई {h} मी है। चारों दीवारों का क्षेत्रफल और कमरे का आयतन ज्ञात कीजिए।","क्षेत्रमिति",[f"चारों दीवारों का क्षेत्रफल = 2h(l + b) = 2 × {h} × {l+b}",f"= <b>{2*h*(l+b)} वर्ग मीटर</b>",f"आयतन = {l} × {b} × {h} = <b>{l*b*h} घन मीटर</b>"],"दीवारों में फर्श/छत शामिल नहीं होते।","Medium")
def l_sum(R):
    a,b=R.randint(4,8),R.randint(1,3);return ("सिद्ध कीजिए कि त्रिभुज के तीनों कोणों का योग 180° होता है।","त्रिभुज",["दिया है: ΔABC। सिद्ध करना है: ∠A + ∠B + ∠C = 180°","रचना: A से BC के समांतर रेखा PQ खींचिए।","∠PAB = ∠B और ∠QAC = ∠C (एकांतर कोण)","रैखिक रेखा PQ पर ∠PAB + ∠A + ∠QAC = 180°","∠B + ∠A + ∠C = 180°। <b>इति सिद्धम्।</b>"],"आकृति और रचना ज़रूर बनाइए।","Medium")
def l_mean(R):
    xs=[R.randint(10,40) for _ in range(5)];
    while sum(xs)%5: xs[0]+=1
    m=sum(xs)//5;return (f"पाँच विद्यार्थियों के अंक {', '.join(map(str,xs))} हैं। माध्य अंक ज्ञात कीजिए। यदि एक और विद्यार्थी के {m+6} अंक जोड़े जाएँ तो नया माध्य क्या होगा?","सांख्यिकी",[f"योग = {sum(xs)}, माध्य = {sum(xs)}/5 = <b>{m}</b>",f"नया योग = {sum(xs)} + {m+6} = {sum(xs)+m+6}",f"नया माध्य = {sum(xs)+m+6}/6 = <b>{fr(F(sum(xs)+m+6,6))}</b>"],"नया माध्य निकालते समय संख्या 6 लीजिए।","Medium")
LG=[l_age,l_room,l_sum,l_mean]
def paper(n):
    R=random.Random(3000+n*53)
    M=[f(R) for f in R.sample(MCQ,16)]+[x for x in R.sample(m9.M,4)]
    S=[f(R) for f in R.sample(SH,6)];L=[f(R) for f in R.sample(LG,3)]
    return M,S,L
def build(n,out):
    M,S,L=paper(n);return make(9,"गणित","Mathematics","109","गणित",M,S,L,out,n=n)
if __name__=="__main__":
    import sys
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1): print(build(n,f'/home/claude/dco/exam/c9_maths_model{n}.pdf'))
