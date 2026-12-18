import re
from phonemizer.backend import EspeakBackend
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path())
try: EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
except Exception: pass
_B = EspeakBackend("en-us", preserve_punctuation=False, with_stress=False)
CONS = [("tʃ","च"),("dʒ","ज"),("ʃ","श"),("ʒ","ज़"),("θ","थ"),("ð","द"),("ŋ","ंग"),("ɹ","र"),("r","र"),("ɾ","ट"),("t","ट"),("d","ड"),("p","प"),("b","ब"),("k","क"),("ɡ","ग"),("g","ग"),("f","फ़"),("v","व"),("s","स"),("z","ज़"),("h","ह"),("m","म"),("n","न"),("l","ल"),("w","व"),("j","य")]
VOW = [("aɪ","ाइ","आइ"),("aʊ","ाउ","आउ"),("eɪ","े","ए"),("oʊ","ो","ओ"),("ɔɪ","ॉय","ऑय"),("iː","ी","ई"),("uː","ू","ऊ"),("ɑː","ा","आ"),("ɔː","ॉ","ऑ"),("ɜː","र","अर"),
       ("æ","ै","ऐ"),("ɑ","ा","आ"),("ɔ","ॉ","ऑ"),("ɛ","े","ए"),("e","े","ए"),("ɪ","ि","इ"),("i","ी","ई"),("ʊ","ु","उ"),("u","ू","ऊ"),("ʌ","","अ"),("ə","","अ"),("ɐ","","अ"),("ᵻ","ि","इ"),("o","ो","ओ"),("a","ा","आ")]
def _tok(s):
    out=[];i=0
    items=[(k,("c",v)) for k,v in CONS]+[(k,("v",m,i_)) for k,m,i_ in VOW]
    items.sort(key=lambda x:-len(x[0]))
    while i<len(s):
        ch=s[i]
        if ch in "ˈˌː‿ ̃": i+=1; continue
        for k,v in items:
            if s.startswith(k,i): out.append(v); i+=len(k); break
        else: i+=1
    return out
def word2dev(ipa):
    # r-colouring: ɚ -> अर
    ipa=ipa.replace("ɚ","əɹ").replace("ɝ","ɜːɹ").replace("əl","əl")
    ipa=re.sub(r"ɹ(?![ɑɔɛeɪiʊuʌəɐæoaɜ])","र्" if False else "ɹ",ipa)
    t=_tok(ipa); res=""; prevc=False
    for x in t:
        if x[0]=="c":
            if prevc: res+="्"
            res+=x[1]; prevc=True
        else:
            res+= (x[1] if prevc else x[2]); prevc=False
    return res
OVR={"sin":"साइन","cos":"कॉस","tan":"टैन","cot":"कॉट","sec":"सेक","theta":"थीटा","log":"लॉग","pi":"पाई","ram":"राम","verb":"वर्ब","verbs":"वर्ब्स","shyam":"श्याम","ravi":"रवि","the":"द","a":"अ","i":"आई","is":"इज़","are":"आर","he":"ही","she":"शी","we":"वी","you":"यू","they":"दे","it":"इट","to":"टू","of":"ऑफ़","and":"एंड","not":"नॉट","no":"नो","or":"ऑर","but":"बट","in":"इन","on":"ऑन","at":"ऐट","by":"बाय","for":"फ़ॉर","with":"विद","was":"वाज़","were":"वर","has":"हैज़","have":"हैव","had":"हैड","be":"बी","been":"बीन","do":"डू","does":"डज़","did":"डिड","will":"विल","can":"कैन","may":"मे","must":"मस्ट","should":"शुड","would":"वुड","could":"कुड","my":"माय","me":"मी","him":"हिम","her":"हर","his":"हिज़","us":"अस","them":"देम","this":"दिस","that":"दैट","there":"देयर","what":"वॉट","who":"हू","whom":"हूम","which":"विच","when":"वेन","where":"वेयर","why":"व्हाय","how":"हाउ","if":"इफ़","so":"सो","as":"ऐज़","than":"दैन","too":"टू","very":"वेरी","one":"वन","two":"टू","three":"थ्री","four":"फ़ोर","five":"फ़ाइव","six":"सिक्स","ten":"टेन","plus":"प्लस"}
DIG=['ज़ीरो','वन','टू','थ्री','फ़ोर','फ़ाइव','सिक्स','सेवन','एट','नाइन']
NUM={10:'टेन',11:'इलेवन',12:'ट्वेल्व',20:'ट्वेंटी',50:'फ़िफ़्टी',100:'हंड्रेड'}
LETTERS=False
LN=dict(a='ए',b='बी',c='सी',d='डी',e='ई',f='एफ़',g='जी',h='एच',i='आई',j='जे',k='के',l='एल',m='एम',n='एन',o='ओ',p='पी',q='क्यू',r='आर',s='एस',t='टी',u='यू',v='वी',w='डब्ल्यू',x='एक्स',y='वाई',z='ज़ेड')
def en2dev(text):
    words=re.findall(r"[A-Za-z']+|\d+|[^\sA-Za-z\d]",text)
    out=[]
    for w in words:
        if LETTERS and w.isalpha() and w.isascii() and len(w)<=3 and w.lower() not in ('sin','cos','tan','cot','sec','log','the','of','is','or'): out.append(' '.join(LN[c] for c in w.lower()))
        elif re.match(r"[A-Za-z']+$",w) and w.lower() in OVR: out.append(OVR[w.lower()])
        elif re.match(r"[A-Za-z']+$",w):
            ph=_B.phonemize([w.lower()],strip=True)[0]
            out.append(word2dev(ph))
        elif w.isdigit(): out.append(" ".join(DIG[int(c)] for c in w) if len(w)>2 else (NUM.get(int(w)) or " ".join(DIG[int(c)] for c in w)))
        else: out.append(w)
    return " ".join(out)
if __name__=="__main__":
    for s in ["Ram","He plays cricket daily","article","has been writing","Subject plus Verb","Present Perfect","honest man","mathematics is","Although he is poor"]:
        print(s,"->",en2dev(s))
