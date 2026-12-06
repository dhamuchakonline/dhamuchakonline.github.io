#!/usr/bin/env python3
"""PDF के लिए हर चैप्टर के फ़ोटो: स्क्रिप्ट के "img" से छोटे थंबनेल बनाकर /home/claude/class-9/pdfimg में रखता है
और chapters.json में "pics":[{"u":..,"c":..}] जोड़ता है। बाद में commit/push करो (git -C class-9, और dco)।"""
import importlib, json, re, sys, os, glob
from pathlib import Path
from PIL import Image
sys.path.insert(0, "/home/claude/dco/_pipeline/scripts")
H = Path("/home/claude"); IMG = H / "videos/img"; OUT = H / "class-9/pdfimg"; OUT.mkdir(parents=True, exist_ok=True)
LONG = dict(eng="english", hin="hindi", math="maths", sci="science", sst="social", san="sanskrit", bio="biology", chem="chemistry",
            eco="economics", bus="business", geo="geography", his="history", phy="physics", pol="polsci")
chp = H / "dco/chapters.json"
data = json.loads(chp.read_text()); by = {x["id"]: x for x in data}
tot = n = 0
for f in sorted(glob.glob("/home/claude/dco/_pipeline/scripts/c*_*_ch*.py")):
    name = Path(f).stem
    m = re.match(r"c(\d+)_([a-z]+)_ch(\d+)$", name)
    if not m: continue
    cls, sk, num = m.group(1), m.group(2), int(m.group(3))
    cid = f"c{cls}_{LONG.get(sk, sk)}_{num:02d}"
    if cid not in by: continue
    try: S = importlib.import_module(name).S
    except Exception as e: print("skip", name, e); continue
    pics, seen = [], set()
    for sc in S:
        im = sc.get("img")
        if not im or im in seen: continue
        p = IMG / im
        if not p.exists(): p = IMG / (im + ".jpg")
        if not p.exists(): continue
        seen.add(im)
        k = len(pics) + 1
        dst = OUT / f"{cid}_{k}.jpg"
        if not dst.exists():
            try:
                x = Image.open(p).convert("RGB"); x.thumbnail((640, 640)); x.save(dst, "JPEG", quality=62, optimize=True)
            except Exception as e: print("bad", p, e); continue
        pics.append({"u": f"/class-9/pdfimg/{cid}_{k}.jpg", "c": sc.get("cap", "")})
        if len(pics) >= 4: break
    if pics:
        by[cid]["pics"] = pics; n += 1; tot += len(pics)
# फिर से पढ़ो (publish.py ने बीच में बदला हो सकता है) और सिर्फ़ pics मिलाओ
cur = json.loads(chp.read_text())
for x in cur:
    if x["id"] in by and by[x["id"]].get("pics"): x["pics"] = by[x["id"]]["pics"]
chp.write_text(json.dumps(cur, ensure_ascii=False, indent=1))
print("chapters with pics:", n, "photos:", tot, "entries:", len(cur), "size MB:", round(sum(p.stat().st_size for p in OUT.glob("*.jpg")) / 1e6, 1))
