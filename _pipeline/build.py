#!/usr/bin/env python3
"""Lesson video builder: scenes (slide + Hindi narration) -> MP4.
Usage: python3 build.py c10_sci_ch1  [--frames-only]
"""
import importlib, json, os, re, subprocess, sys, html
from pathlib import Path
import wave, shutil
from piper import PiperVoice
from playwright.sync_api import sync_playwright

sys.path.insert(0, "/home/claude/dco/_pipeline/anim")
from anim_lib import ANIMS
name = sys.argv[1]
frames_only = "--frames-only" in sys.argv
mod = importlib.import_module(name)
META, SCENES = mod.META, mod.S
OUT = Path(f"/home/claude/videos/out_{name}")
KOK = os.path.exists(os.environ.get("KOKORO_FLAG", "/home/claude/videos/voices/KOKORO_ON")) and not mod.META.get("voice")
_mk = ".kok" if KOK else ".piper2"
if OUT.exists() and not (OUT / _mk).exists():
    shutil.rmtree(OUT)  # आवाज़ बदली: पुरानी ऑडियो/वीडियो दोबारा बनेगी
OUT.mkdir(exist_ok=True); (OUT / _mk).write_text("1")
if KOK:
    from kokoro_onnx import Kokoro
    import numpy as _np, soundfile as _sf
    _K = Kokoro("/home/claude/kk/kokoro-v1.0.onnx", "/home/claude/kk/voices-v1.0.bin")
    _KV = open(os.environ.get("KOKORO_FLAG", "/home/claude/videos/voices/KOKORO_ON")).read().strip() or "hf_alpha"
_vn = "pratham" if (sum(map(ord, name)) % 2 == 0) else "rohan"
# META["voice"] = "ur_fasih" | "ar_kareem" | "fa_amir" | "bn_google" (उर्दू/अरबी/फ़ारसी/बांग्ला); नहीं दिया तो हिंदी आवाज़
if KOK:
    VOICE = None
elif META.get("voice"):
    _vn = META["voice"]; VOICE = PiperVoice.load(f"/home/claude/videos/voices/{_vn}.onnx")
else:
    VOICE = PiperVoice.load(f"/home/claude/videos/voices/hi_{_vn}.onnx")
print("voice:", _vn)
from piper import SynthesisConfig
_wpm = 118 if _vn == "pratham" else 105
FONTS = "/home/claude/videos/fonts"
CHAR = os.path.exists("/home/claude/dco/_pipeline/char/on")
CHARCSS = ".wrap{right:410px!important;top:118px!important}.row .pic img{max-height:340px}"
ITEMS_JS = """() => { const q='.pts li, table tr, .words, .eqbox, .note, .big, .sub2, .q, .ans, .cmp .card, .bal .pan, .anim, .gal .pic';
  return [...document.querySelectorAll(q)].map(e=>{const r=e.getBoundingClientRect(); return {y:r.top+r.height/2, x1:r.right, text:(e.innerText||'').trim().slice(0,200)}}); }"""
W, H, FPS = 1280, 720, 30
MO_E, MO_X, MO_FR = 20, 6, 12  # motion: entrance/exit frames at 12 fps

def chem(s):
    s = html.escape(s, quote=False).replace("&lt;br&gt;", "<br>")
    return re.sub(r"(?<=[A-Za-z\)])(\d+)", r"<sub>\1</sub>", s)

def txt(s):
    return html.escape(s, quote=False).replace("&lt;br&gt;", "<br>")

CSS = f"""
@font-face{{font-family:B;src:url(file://{FONTS}/baloo-2/files/baloo-2-devanagari-600-normal.woff2);font-weight:600;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}}
@font-face{{font-family:B;src:url(file://{FONTS}/baloo-2/files/baloo-2-devanagari-800-normal.woff2);font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}}
@font-face{{font-family:B;src:url(file://{FONTS}/baloo-2/files/baloo-2-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:B;src:url(file://{FONTS}/baloo-2/files/baloo-2-latin-800-normal.woff2);font-weight:800}}
*{{box-sizing:border-box;margin:0}}
@font-face{{font-family:AR;src:url(file://{FONTS}/fontsource-noto-naskh-arabic-5.3.1/files/noto-naskh-arabic-arabic-600-normal.woff2);font-weight:400 700;unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F}}
@font-face{{font-family:BN;src:url(file://{FONTS}/fontsource-noto-sans-bengali-5.3.1/files/noto-sans-bengali-bengali-600-normal.woff2);font-weight:400 700;unicode-range:U+0980-09FF}}
li,.head,.big,.q,.ans,.card p,.card h3,.eqbox,.words,.note,.sub2,.title h1,.title .en{{unicode-bidi:plaintext}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:B,AR,BN,sans-serif;font-weight:600;color:#1f2a44;
  background:linear-gradient(135deg,#eef4ff 0%,#f4fbf8 55%,#fff6ea 100%);position:relative}}
.top{{position:absolute;left:0;right:0;top:0;height:58px;display:flex;align-items:center;justify-content:space-between;padding:0 34px;
  background:linear-gradient(90deg,#4f6f9f,#5d8a9c 60%,#6b9a92);color:#fff;font-size:21px}}
.top b{{font-weight:800}}
.blob{{position:absolute;border-radius:50%;filter:blur(8px);opacity:.45}}
.b1{{width:340px;height:340px;background:#dbe7fb;right:-90px;bottom:-110px}}
.b2{{width:220px;height:220px;background:#fde9c9;left:-70px;bottom:40px}}
.wrap{{position:absolute;left:70px;right:70px;top:96px;bottom:50px;display:flex;flex-direction:column;justify-content:center}}
.head{{font-size:50px;font-weight:800;color:#2f4f86;display:flex;align-items:center;gap:18px;margin-bottom:26px;line-height:1.2}}
.ic{{font-size:62px;line-height:1}}
.pts{{list-style:none;padding:0;font-size:38px;line-height:1.5}}
.pts li{{margin:8px 0;padding:10px 22px;background:rgba(255,255,255,.75);border-left:8px solid #6b9a92;border-radius:14px}}
.pts li:nth-child(2n){{border-color:#c9a96a}} .pts li:nth-child(3n){{border-color:#8a7cc4}}
.eqbox{{font-size:56px;font-weight:800;color:#1f3d70;background:#fff;border:3px solid #b9cbe0;border-radius:22px;padding:26px 30px;text-align:center;
  box-shadow:0 10px 30px rgba(47,79,134,.12);letter-spacing:1px;margin:14px 0}}
.eqbox sub{{font-size:.6em}}
.words{{font-size:34px;color:#44536e;text-align:center}}
.note{{font-size:30px;color:#5b6b80;text-align:center;margin-top:14px}}
.note sub,.words sub{{font-size:.65em}}
.big{{font-size:60px;font-weight:800;text-align:center;color:#2f4f86;line-height:1.35}}
.sub2{{font-size:34px;text-align:center;color:#5b6b80;margin-top:22px}}
.cmp{{display:grid;grid-template-columns:1fr 1fr;gap:34px}}
.card{{background:#fff;border-radius:24px;padding:30px;text-align:center;box-shadow:0 10px 26px rgba(47,79,134,.12);border-top:10px solid #6b9a92}}
.card:nth-child(2){{border-color:#c98a6a}}
.card .ic{{font-size:86px}} .card h3{{font-size:44px;font-weight:800;margin:10px 0;color:#2f4f86}} .card p{{font-size:32px;color:#44536e;line-height:1.45}}
.q{{font-size:54px;font-weight:800;text-align:center;color:#2f4f86;line-height:1.35}}
.q sub{{font-size:.6em}}
.ans{{margin:34px auto 0;font-size:46px;font-weight:800;color:#1e7a4f;background:#e6f6ee;border:3px solid #9fd8bb;border-radius:22px;padding:18px 34px;text-align:center;width:fit-content}}
.ans sub{{font-size:.6em}}
.think{{margin:34px auto 0;font-size:34px;color:#8a6a2a;text-align:center}}
.bal{{display:flex;justify-content:center;gap:120px;margin-top:22px}}
.pan{{font-size:40px;font-weight:800;background:#fff;border-radius:18px;padding:16px 34px;box-shadow:0 8px 20px rgba(0,0,0,.08)}}
.pan.bad{{color:#b45a3c;border:3px solid #f1c4b4}} .pan.ok{{color:#1e7a4f;border:3px solid #9fd8bb}}
table{{margin:12px auto 0;border-collapse:collapse;font-size:38px;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 8px 20px rgba(0,0,0,.08)}}
td{{padding:8px 30px;border-bottom:2px solid #e3e8ee;text-align:center}} tr:first-child td{{background:#4f6f9f;color:#fff;font-weight:800}}
.title{{text-align:center}}
.title .k{{font-size:34px;color:#5b7db1;font-weight:800;letter-spacing:1px}}
.title h1{{font-size:78px;font-weight:800;color:#2f4f86;line-height:1.2;margin:18px 0 6px}}
.title .en{{font-size:38px;color:#5b6b80}}
.title .sch{{margin-top:40px;font-size:30px;color:#44536e}}
.title .sch b{{color:#8a5a1a}}
.row{{display:flex;gap:34px;align-items:center}}.row .pts{{flex:1.25;font-size:33px}}.row .pts li{{margin:6px 0;padding:8px 18px}}
.pic{{flex:1;min-width:0;text-align:center}}.pic img{{width:100%;height:auto;max-height:430px;border-radius:20px;box-shadow:0 10px 28px rgba(47,79,134,.22);border:6px solid #fff;object-fit:contain;background:#fff}}
.pic .cap{{font-size:25px;color:#5b6b80;margin-top:10px}}
.gal{{display:flex;gap:26px;justify-content:center;align-items:flex-start}}.gal .pic{{flex:1}}.gal .pic img{{max-height:410px}}
.anim svg{{width:100%;height:auto;max-height:470px;display:block;margin:0 auto}}.anim .cap{{font-size:26px;color:#5b6b80;text-align:center;margin-top:6px}}
.foot{{position:absolute;bottom:14px;right:34px;font-size:18px;color:#8090a8}}
"""


MOTION_CSS = """
@keyframes inX{from{opacity:0;transform:translate(var(--dx,0),var(--dy,0)) scale(var(--s,1)) rotate(var(--r,0deg))}60%{opacity:1}to{opacity:1;transform:none}}
@keyframes popI{0%{transform:scale(0) rotate(-40deg)}70%{transform:scale(1.35) rotate(8deg)}100%{transform:scale(1)}}
@keyframes outX{to{opacity:0;transform:translate(var(--ex,-110%),var(--ey,0)) scale(var(--es,1))}}
@keyframes glow{from{box-shadow:0 0 0 rgba(255,193,7,0)}to{box-shadow:0 0 28px rgba(255,193,7,.75)}}
.m0{--hx:-115%;--hy:0;--ix:115%;--iy:0;--is:1;--ex:-110%;--ey:0}
.m1{--hx:0;--hy:-130%;--ix:-115%;--iy:0;--is:1;--ex:110%;--ey:0}
.m2{--hx:0;--hy:0;--hs:.2;--ix:0;--iy:0;--is:.3;--ex:0;--ey:0;--es:.2}
.m3{--hx:115%;--hy:0;--ix:0;--iy:140%;--is:1;--ex:0;--ey:-120%}
.m4{--hx:0;--hy:140%;--ix:115%;--iy:0;--is:1;--ex:-110%;--ey:0}
.m5{--hx:-115%;--hy:0;--ix:0;--iy:-140%;--is:.6;--ex:0;--ey:120%}
.mo .head{--dx:var(--hx);--dy:var(--hy);--s:var(--hs,1);animation:inX .75s cubic-bezier(.2,.9,.3,1) both}
.mo .head .ic{display:inline-block;animation:popI .8s .45s both}
.mo .pts li,.mo .q,.mo .words,.mo .ans,.mo .think,.mo .note,.mo .pic,.mo table tr,.mo .big,.mo .sub2{--dx:var(--ix);--dy:var(--iy);--s:var(--is);animation:inX .62s cubic-bezier(.2,.9,.3,1) both}
.mo .eqbox{--dx:var(--ix);--dy:var(--iy);--s:var(--is);animation:inX .7s cubic-bezier(.2,.9,.3,1) .3s both,glow 1.1s .9s 1 alternate both}
.mo .cmp .card:nth-child(1){--dx:-115%;--dy:0;--s:1;animation:inX .7s cubic-bezier(.2,.9,.3,1) .35s both}
.mo .cmp .card:nth-child(2){--dx:115%;--dy:0;--s:1;animation:inX .7s cubic-bezier(.2,.9,.3,1) .55s both}
.mo .cmp .card .ic{display:inline-block;animation:popI .7s .9s both}
.mo .pts li:nth-child(1),.mo table tr:nth-child(1){animation-delay:.35s}
.mo .pts li:nth-child(2),.mo table tr:nth-child(2){animation-delay:.5s}
.mo .pts li:nth-child(3),.mo table tr:nth-child(3){animation-delay:.65s}
.mo .pts li:nth-child(4),.mo table tr:nth-child(4){animation-delay:.8s}
.mo .pts li:nth-child(5),.mo table tr:nth-child(5){animation-delay:.95s}
.mo .pts li:nth-child(n+6),.mo table tr:nth-child(n+6){animation-delay:1.05s}
.mo .words,.mo .q{animation-delay:.3s}.mo .note,.mo .sub2,.mo .ans,.mo .think{animation-delay:.9s}.mo .big{animation-delay:.35s}
body.exiting .inner{animation:outX .45s cubic-bezier(.6,0,.9,.4) both}
body.exiting .inner *{animation:none!important}
body.exiting .inner .cmp .card,body.exiting .inner .pts li{opacity:1;transform:none}
"""

def pic(img, cap=""):
    pth = img if img.startswith("/") else f"/home/claude/videos/img/{img}"
    if not os.path.exists(pth):
        raise SystemExit(f"image missing: {pth}")
    import base64
    ext = pth.rsplit(".", 1)[-1].lower()
    mime = "image/png" if ext == "png" else "image/jpeg"
    uri = f"data:{mime};base64," + base64.b64encode(open(pth, "rb").read()).decode()
    return f'<div class="pic"><img src="{uri}"><div class="cap">{txt(cap)}</div></div>' if cap else f'<div class="pic"><img src="{uri}"></div>'

MOTION_IDX = 0
def slide_html(sc, reveal=True):
    k = sc["kind"]
    top = f'<div class="top"><span><b>{META["cls"]}</b> · {META["subject"]} · {META["chapter"]}</span><span>Upgraded High School, Dhamuchak</span></div>'
    deco = '<div class="blob b1"></div><div class="blob b2"></div>'
    head = lambda: f'<div class="head">{("<span class=ic>"+sc["icon"]+"</span>") if sc.get("icon") else ""}{txt(sc["head"])}</div>'
    if k == "title":
        body = f'''<div class="title"><div class="k">🙏 उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक के बच्चों, आपका स्वागत है!</div>
          <div class="sch" style="margin-top:22px">आज हम शुरू करते हैं · {META["cls"]} · {META["subject"]}</div>
          <h1>📘 {META["chapter"]}: {txt(META["title"])}</h1>
          <div class="en">{txt(META["title_en"])}</div>
          <div class="sch">चलिए, शुरू करते हैं! · Created by <b>Ankush Sir</b></div></div>'''
    elif k == "end":
        body = f'''<div class="title"><div class="k">ONLINE CLASSES · {META["cls"]} · {META["subject"]}</div>
          <h1>🌟 {META["chapter"]}: {txt(META["title"])}</h1>
          <div class="en">{txt(META["title_en"])}</div>
          <div class="sch">{"<b>शाबाश!</b> अगला अध्याय जल्द · " if k=="end" else ""}Upgraded High School, Dhamuchak · उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक<br>Created by <b>Ankush Sir</b></div></div>'''
    elif k in ("content", "list"):
        ul = "<ul class=pts>" + "".join(f"<li>{chem(p)}</li>" for p in sc["points"]) + "</ul>"
        if sc.get("img"):
            body = head() + f'<div class="row">{ul}{pic(sc["img"], sc.get("cap",""))}</div>'
        else:
            body = head() + ul
    elif k == "anim":
        av = f'<div class="pic anim">{ANIMS[sc["anim"]][0]}' + (f'<div class="cap">{txt(sc["cap"])}</div>' if sc.get("cap") else "") + '</div>'
        if sc.get("points"):
            body = head() + '<div class="row"><ul class=pts>' + "".join(f"<li>{chem(p)}</li>" for p in sc["points"]) + f'</ul>{av}</div>'
        else:
            body = head() + av
    elif k == "photo":
        imgs = sc["img"] if isinstance(sc["img"], list) else [sc["img"]]
        caps = sc.get("cap", [""] * len(imgs))
        caps = caps if isinstance(caps, list) else [caps]
        body = head() + '<div class="gal">' + "".join(pic(i, c) for i, c in zip(imgs, caps)) + "</div>"
    elif k == "eq":
        body = head() + f'<div class="words">{chem(sc["words"])}</div><div class="eqbox">{chem(sc["eq"])}</div>' + (f'<div class="note">{chem(sc["note"])}</div>' if sc.get("note") else "")
    elif k == "big":
        body = head() + f'<div class="big">{txt(sc["big"])}</div>' + (f'<div class="sub2">{chem(sc["sub"])}</div>' if sc.get("sub") else "")
    elif k == "compare":
        c = lambda d: f'<div class="card"><div class="ic">{d["icon"]}</div><h3>{txt(d["t"])}</h3><p>{txt(d["d"])}</p></div>'
        body = head() + f'<div class="cmp">{c(sc["left"])}{c(sc["right"])}</div>'
    elif k == "question":
        body = head() + f'<div class="q">{chem(sc["q"])}</div>' + (f'<div class="ans">✅ {chem(sc["a"])}</div>' if reveal else '<div class="think">⏸️ सोचिए… (वीडियो रोककर कॉपी में लिखें)</div>')
    elif k == "balance":
        cls = "bad" if sc["tilt"] else "ok"
        body = head() + f'<div class="eqbox">{chem(sc["eq"])}</div><div class="bal"><div class="pan {cls}">बाएँ: {chem(sc["left"])}</div><div class="pan {cls}">दाएँ: {chem(sc["right"])}</div></div><div class="note">{chem(sc["note"])}</div>'
    elif k == "table":
        rows = "".join("<tr>" + "".join(f"<td>{chem(c)}</td>" for c in r) + "</tr>" for r in sc["rows"])
        body = head() + f'<div class="eqbox">{chem(sc["eq"])}</div><table>{rows}</table>'
    else:
        raise ValueError(k)
    return f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}{CHARCSS if (CHAR and k not in ('title','end')) else ''}{MOTION_CSS if (META.get('motion') and k not in ('title','end','anim')) else ''}</style></head><body class="{('mo m'+str(MOTION_IDX)) if (META.get('motion') and k not in ('title','end','anim')) else ''}">{deco}{top}<div class="wrap"><div class="inner">{body}</div></div><div class="foot">dhamuchakonline.github.io</div></body></html>'

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-1500:]); raise SystemExit(1)
    return r.stdout

def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).strip())


# ---- "जो स्क्रीन पर लिखा है वही बोलो": स्क्रीन-टेक्स्ट से narration; हिंदी हिस्सा hi, अंग्रेज़ी हिस्सा en-us में ----
_DEVR = re.compile(r"[\u0900-\u097F]"); _LATR = re.compile(r"[A-Za-z]")
_EMO = re.compile("[\U0001F000-\U0001FFFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200d\u2714\u2717\u2718\u00d7\u2194]")
def _clean_say(t):
    t = str(t)
    t = re.sub(r"<br\s*/?>", ". ", t); t = re.sub(r"<[^>]+>", "", t); t = re.sub("[\u2717\u2718\u274c]", " ग़लत, ", t); t = re.sub("[\u2714\u2705]", " सही, ", t); t = t.replace("\u00d7", " गुणा "); t = _EMO.sub("", t)
    t = t.replace("→", ", ").replace("=", " यानी ").replace("+", " plus ").replace("…", ".").replace("·", ", ")
    t = re.sub(r"[\"“”‘’*#_]", "", t)
    t = re.sub(r"(?<=[A-Za-z0-9])/(?=[A-Za-z0-9])", " or ", t).replace("/", ", ")
    t = re.sub(r"[()\[\]{}:;—–]", ", ", t); t = re.sub(r"(?<=\w)-(?=\w)", " ", t); t = re.sub(r"(?<![\w])-(?=\w)", "", t)
    t = re.sub(r"\s*,(\s*,)+", ",", t); t = re.sub(r"\s+", " ", t); t = re.sub(r"\s+,", ",", t).strip(" ,")
    return t
def screen_say(sc):
    k = sc["kind"]; h = sc.get("head", "")
    if k in ("content", "list"): parts_ = [h] + list(sc["points"])
    elif k == "table": parts_ = [h, sc.get("eq", "")] + [", ".join(r) for r in sc["rows"]]
    elif k == "compare": parts_ = [h, sc["left"]["t"], sc["left"]["d"], sc["right"]["t"], sc["right"]["d"]]
    elif k == "eq": parts_ = [h, sc.get("words", ""), sc["eq"], sc.get("note", "")]
    elif k == "big": parts_ = [h, sc["big"], sc.get("sub", "")]
    elif k == "question": return _clean_say(h + ". " + sc["q"]) + " ... " + _clean_say("उत्तर। " + sc["a"])
    else: return sc.get("say", "")
    return " ".join((_clean_say(x).rstrip(".!?।") + ".") for x in parts_ if x and _clean_say(x))
def _runs(sent):
    toks = sent.split(); lab = []
    for t_ in toks: lab.append("hi" if _DEVR.search(t_) else ("en" if _LATR.search(t_) else None))
    cur = None
    for i, l_ in enumerate(lab):
        if l_ is None: lab[i] = cur
        else: cur = l_
    cur = next((l_ for l_ in lab if l_), "hi")
    for i, l_ in enumerate(lab):
        if l_ is None: lab[i] = cur
    runs = []
    for t_, l_ in zip(toks, lab):
        if runs and runs[-1][0] == l_: runs[-1][1].append(t_)
        else: runs.append([l_, [t_]])
    return [(l_, " ".join(w_)) for l_, w_ in runs]
def split_sents(t):
    return [x.strip() for x in re.split(r"(?<=[।?!])\s+|(?<=[A-Za-z0-9\)])\.\s+|\n", t) if x.strip()]
def mixed_create(sent):
    out_ = []; sr_ = 24000
    for l_, txt_ in _runs(sent):
        txt_ = txt_.strip(" ,.")
        if not re.search(r"\w", txt_): continue
        if l_ != "hi":
            try:
                import sys as _sys; _sys.path.insert(0, "/home/claude/videos"); import ipa2dev; ipa2dev.LETTERS = bool(META.get('letters')); from ipa2dev import en2dev
                txt_ = en2dev(txt_)
            except Exception as _e:
                print("en2dev fail", _e)
        a_, sr_ = _K.create(txt_, voice=_KV, speed=0.97, lang="hi")
        out_ += [a_, _np.zeros(int(sr_ * 0.07), dtype=a_.dtype)]
    return _np.concatenate(out_), sr_

# 1) parts: each scene -> 1 or 2 parts (question: before/after "...")
parts = []
OPEN = (f"उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक के बच्चों, आपका स्वागत है! "
        f"आज हम {META['subject_say']} का {META['chapter_say']}, {META.get('title_say', META['title'])}, शुरू करते हैं। तो चलिए, शुरू करते हैं!")
for i, sc in enumerate(SCENES):
    say = screen_say(sc) if (META.get("speak_screen") and sc["kind"] not in ("title", "end", "anim")) else sc["say"]
    if sc["kind"] == "title":
        say = OPEN + (" " + say if say else "")
    if sc["kind"] == "question" and "..." in say:
        a, b = say.split("...", 1)
        parts.append(dict(i=i, reveal=False, say=a.strip(), pause=sc.get("pause", 2.5)))
        parts.append(dict(i=i, reveal=True, say=b.strip(), pause=1.0))
    else:
        parts.append(dict(i=i, reveal=True, say=say.replace("...", ","), pause=1.0 if sc["kind"] != "title" else 1.5))

# 2) slides
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = br.new_page(viewport={"width": W, "height": H})
    for n, pt in enumerate(parts):
        png = OUT / f"s{n:03d}.png"
        MOTION_IDX = pt["i"] % 6
        _mo = bool(META.get("motion")) and SCENES[pt["i"]]["kind"] not in ("title", "end", "anim")
        pg.set_content(slide_html(SCENES[pt["i"]], pt["reveal"]), wait_until="load")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(120)
        if _mo: pg.evaluate("document.getAnimations().forEach(a=>a.finish())")
        pg.evaluate("""() => { const w = document.querySelector('.wrap'), i = document.querySelector('.inner');
          let z = 1; while (i.scrollHeight * z > w.clientHeight && z > 0.5) { z -= 0.04; i.style.zoom = z; } }""")
        sc_ = SCENES[pt["i"]]
        pt["items"] = pg.evaluate(ITEMS_JS) if (CHAR and sc_["kind"] not in ("title", "end")) else []
        if sc_["kind"] == "anim":
            secs = ANIMS[sc_["anim"]][1]; nfr = int(secs * 10)
            for k_ in range(nfr + 1):
                pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k_*100}}})")
                pg.screenshot(path=str(OUT / f"s{n:03d}_f{k_:03d}.png"))
            pt["anim_frames"] = True
            (OUT / f"s{n:03d}.png").write_bytes((OUT / f"s{n:03d}_f{nfr:03d}.png").read_bytes())
        else:
            pg.screenshot(path=str(png))
        if _mo:
            _first = not (n > 0 and parts[n - 1]["i"] == pt["i"]); _last = not (n + 1 < len(parts) and parts[n + 1]["i"] == pt["i"])
            pt["mo"] = (_first, _last)
            if _first:
                for k_ in range(MO_E):
                    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k_*1000//MO_FR}}})")
                    pg.screenshot(path=str(OUT / f"s{n:03d}_e{k_:03d}.png"))
            if _last:
                pg.evaluate("document.getAnimations().forEach(a=>a.finish()); document.body.classList.add('exiting')")
                for k_ in range(MO_X):
                    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k_*1000//MO_FR}}})")
                    pg.screenshot(path=str(OUT / f"s{n:03d}_x{k_:03d}.png"))
    br.close()
print("slides:", len(parts))
if frames_only:
    raise SystemExit(0)

# 3) audio + scene files
_W = sum(len(pt["say"].split()) for pt in parts); _P = sum(pt["pause"] + 0.4 for pt in parts)
_big = [pt for pt in parts if len(pt["say"].split()) >= 25]
_smp = _big[:: max(1, len(_big) // 8)][:8] or parts[:3]
_sec = 0.0; _sw = 0
for pt in ([] if KOK else _smp):
    _bio = __import__("io").BytesIO()
    with wave.open(_bio, "wb") as _wf:
        VOICE.synthesize_wav(pt["say"], _wf)
    _bio.seek(0)
    with wave.open(_bio) as _rf:
        _sec += _rf.getnframes() / _rf.getframerate()
    _sw += len(pt["say"].split())
_spw = _sec / max(_sw, 1)
_scale = 1.0 if KOK else max(0.85, min(1.08, (18.8 * 60 - _P) / (_W * _spw)))
print(f"words {_W} pauses {_P:.0f}s sec/word {_spw:.3f} length_scale {_scale:.2f}")
CFG = SynthesisConfig(length_scale=_scale)
lst = []
total = 0
TL = []
for n, pt in enumerate(parts):
    mp3, scene = OUT / f"a{n:03d}.mp3", OUT / f"v{n:03d}.mp4"
    wav = OUT / f"a{n:03d}.wav"
    if not wav.exists():
        for t in range(6):
            try:
                raw = OUT / f"r{n:03d}.wav"
                if KOK:
                    _ss_ = bool(META.get("speak_screen")) and SCENES[pt["i"]]["kind"] not in ("title", "end", "anim")
                    _parts = split_sents(pt["say"]) if _ss_ else [x.strip() for x in re.split(r"(?<=[।?!])", pt["say"]) if x.strip()]
                    _aud = []; _lastt = 0.0
                    for _x in _parts:
                        _a, _sr = mixed_create(_x) if _ss_ else _K.create(_x, voice=_KV, speed=1.0, lang="hi")
                        _lastt = sum(len(_z) for _z in _aud) / _sr
                        _aud += [_a, _np.zeros(int(_sr * 0.22), dtype=_a.dtype)]
                    (OUT / f"a{n:03d}.last").write_text(f"{_lastt:.3f}")
                    _sf.write(str(raw), _np.concatenate(_aud), _sr)
                else:
                  with wave.open(str(raw), "wb") as wf:
                    VOICE.synthesize_wav(pt["say"], wf, CFG)
                run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-ar", "44100", "-ac", "1", str(wav)]); break
            except (Exception, SystemExit) as e:
                print("tts retry", n, e)
                if mp3.exists(): mp3.unlink()
                import time; time.sleep(20 * (t + 1))
        else:
            raise SystemExit("tts failed")
    mp3 = wav
    _alen = dur(mp3)
    d = _alen + pt["pause"] + 0.4
    if CHAR:
        sys.path.insert(0, "/home/claude/dco/_pipeline"); import char_overlay as _co
        _m = _co.map_sentences(pt["say"], pt["items"]) if pt["items"] else []
        _tw = sum(w for w, _ in _m) or 1; _c = 0; _ss = []
        for w, ix in _m:
            _ss.append(dict(t0=_alen * _c / _tw, t1=_alen * (_c + w) / _tw, idx=ix)); _c += w
        TL.append(dict(start=total, dur=d, audio=_alen, kind=SCENES[pt["i"]]["kind"], items=pt["items"], sents=_ss))
    total += d
    if not scene.exists():
        tmp = OUT / f"tmp_{n:03d}.mp4"
        if pt.get("mo"):
            _lines = []; _f, _l = pt["mo"]; _fr = 1.0 / MO_FR
            _nE = MO_E if _f else 0; _nX = MO_X if _l else 0
            _hold = max(0.2, d - (_nE + _nX) * _fr)
            for k_ in range(_nE): _lines += [f"file 's{n:03d}_e{k_:03d}.png'", f"duration {_fr:.4f}"]
            _lines += [f"file 's{n:03d}.png'", f"duration {_hold:.4f}"]
            for k_ in range(_nX): _lines += [f"file 's{n:03d}_x{k_:03d}.png'", f"duration {_fr:.4f}"]
            _lines.append(_lines[-2])
            (OUT / f"m{n:03d}.txt").write_text("\n".join(_lines) + "\n")
            _vin = ["-f", "concat", "-safe", "0", "-i", str(OUT / f"m{n:03d}.txt")]
            _vf = f"[0:v]fps={FPS},format=yuv420p,trim=duration={d:.3f},setpts=PTS-STARTPTS[v];"
        elif SCENES[pt["i"]]["kind"] == "anim":
            _vin = ["-framerate", "10", "-i", str(OUT / f"s{n:03d}_f%03d.png")]
            _vf = f"[0:v]fps={FPS},format=yuv420p,tpad=stop_mode=clone:stop_duration=600,trim=duration={d:.3f},fade=in:0:6[v];"
        else:
            _vin = ["-framerate", str(FPS), "-i", str(OUT / f"s{n:03d}.png")]
            _vf = f"[0:v]format=yuv420p,loop=-1:1,trim=duration={d:.3f},fade=in:0:6[v];"
        _MUS = "/home/claude/videos/music/intro.mp3"
        _usem = (n == 0 and SCENES[pt["i"]]["kind"] == "title" and os.path.exists(_MUS))
        _usee = (n == len(parts) - 1 and n > 0 and os.path.exists(_MUS))
        if _usee:
            _S = max(0.0, d - 8.0); _L = d - _S
            _fc = (_vf + f"[1:a]adelay=300|300,apad,atrim=duration={d:.3f},aresample=44100[va];"
                   f"[2:a]volume=0.6,afade=t=in:d=2.5,afade=t=out:st={max(0.0,_L-2.0):.3f}:d=2.0,atrim=duration={_L:.3f},"
                   f"adelay={int(_S*1000)}|{int(_S*1000)},apad,atrim=duration={d:.3f},aresample=44100[ma];"
                   f"[va][ma]amix=inputs=2:duration=first:normalize=0[a]")
            _extra = ["-ss", "1.9", "-stream_loop", "-1", "-i", _MUS]
        elif _usem:
            _lf = OUT / f"a{n:03d}.last"
            _T = (float(_lf.read_text()) if _lf.exists() else max(0.0, _alen - 2.4)) + 0.3
            _fd = min(4.0, max(1.5, d - _T - 0.1))
            _fc = (_vf + f"[1:a]adelay=300|300,apad,atrim=duration={d:.3f},aresample=44100[va];"
                   f"[2:a]volume=0.6,afade=t=in:d=0.3,afade=t=out:st={_T:.3f}:d={_fd:.3f},atrim=duration={d:.3f},aresample=44100[ma];"
                   f"[va][ma]amix=inputs=2:duration=first:normalize=0[a]")
            _extra = ["-ss", "1.9", "-stream_loop", "-1", "-i", _MUS]
        else:
            _fc = _vf + f"[1:a]adelay=300|300,apad,atrim=duration={d:.3f},aresample=44100[a]"; _extra = []
        run(["ffmpeg", "-y", "-v", "error", *_vin, "-i", str(mp3), *_extra,
             "-filter_complex", _fc,
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-ac", "1", str(tmp)])
        tmp.rename(scene)
    lst.append(f"file '{scene.name}'")
(OUT / "list.txt").write_text("\n".join(lst) + "\n")
final = Path(f"/home/claude/videos/{name}.mp4")
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(OUT / "list.txt"), "-c", "copy", "-movflags", "+faststart", str(final)])
print(f"done {final} {total/60:.1f} min, {final.stat().st_size/1e6:.1f} MB")
small = Path(f"/home/claude/videos/{name}_web.mp4")
if CHAR:
    (OUT / "timeline.json").write_text(json.dumps(TL, ensure_ascii=False))
    _hi = name.startswith(("c9", "c11", "c12"))
    _co.make(final, TL, small, "30" if _hi else "28", "40k" if _hi else "48k")
else:
  run(["ffmpeg", "-y", "-v", "error", "-i", str(final), "-c:v", "libx264", "-crf", ("30" if name.startswith(("c9", "c11", "c12")) else "28"), "-preset", "veryfast", "-tune", "stillimage",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", ("40k" if name.startswith(("c9", "c11", "c12")) else "48k"), "-ac", "1", "-movflags", "+faststart", str(small)])
print(f"web {small} {small.stat().st_size/1e6:.1f} MB")
