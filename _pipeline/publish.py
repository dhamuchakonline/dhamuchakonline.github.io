#!/usr/bin/env python3
"""Put a finished chapter video + auto notes on the live site.
Usage: python3 publish.py c9_sci_ch2 science 2 [minutes]
"""
import importlib, json, re, shutil, subprocess, sys
from pathlib import Path

name, subject, number = sys.argv[1], sys.argv[2], int(sys.argv[3])
subject = dict(eng="english", hin="hindi", san="sanskrit", sci="science", sst="social", math="maths", bio="biology", bus="business", chem="chemistry", eco="economics", geo="geography", his="history", phy="physics", pol="polsci").get(subject, subject)  # साइट वाले विषय-नाम
mod = importlib.import_module(name)
M, S = mod.META, mod.S
cls = re.sub(r"\D", "", M["cls"])
web = Path(f"/home/claude/videos/{name}_web.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(web)],
                           capture_output=True, text=True).stdout)
clean = lambda s: re.sub(r"<br>", " · ", s)

# नोट्स: हर स्लाइड का शीर्षक + मुख्य बातें
paras = []
for sc in S:
    k = sc["kind"]
    if k in ("title", "end") or (k == "question" and sc.get("head", "").startswith("अभ्यास")):
        continue
    h = sc.get("head", "")
    if k in ("content", "list"):
        body = "\n".join("• " + clean(p) for p in sc["points"])
    elif k == "eq":
        body = " · ".join(x for x in [clean(sc.get("words", "")), sc["eq"], clean(sc.get("note", ""))] if x)
    elif k == "big":
        body = clean(sc["big"]) + (" — " + clean(sc["sub"]) if sc.get("sub") else "")
    elif k == "compare":
        body = "\n".join(f"• {d['t']}: {clean(d['d'])}" for d in (sc["left"], sc["right"]))
    elif k == "question":
        body = f"{sc['q']} → {sc['a']}"
    elif k == "balance":
        body = f"{sc['eq']} — {sc['note']}"
    elif k == "table":
        body = sc["eq"] + "\n" + "\n".join(" | ".join(r) for r in sc["rows"])
    else:
        continue
    paras.append(f"{h}:\n{body}")
qs = [f"{sc['q']} → {sc['a']}" for sc in S if sc["kind"] == "question" and sc.get("head", "").startswith("अभ्यास")]
if qs:
    paras.append("अभ्यास प्रश्न:\n" + "\n".join(f"{i+1}. {q}" for i, q in enumerate(qs)))
notes = "\n\n".join(paras)

repo = Path("/home/claude/dco")
H = Path("/home/claude")
mb = lambda d: sum(f.stat().st_size for f in d.rglob("*.mp4")) / 1e6
src = repo / "chapters.json"
data = json.loads(src.read_text())
cid = f"c{cls}_{subject}_{number:02d}"
old = next((x for x in data if x["id"] == cid), None)
oldvid = old["video"] if old else ""
# repo चुनने का नियम (13 नवंबर 2026):
#   कक्षा 9 → class-9-a (≈850 MB तक), फिर class-9-b · 11 → class-11
#   12 विज्ञान (भौतिकी/रसायन/जीव/गणित) → class-12 · बाक़ी (10, 12 कला/वाणिज्य/भाषा) → मुख्य साइट repo
new_mb = web.stat().st_size / 1e6
POOL = {"9": ("class-9-a", "class-9-b", "class-9-c"),
        "10": ("class-10", "class-10-b", "class-10-c"),
        "11": ("class-11", "class-11-b", "class-11-c")}
if cls in POOL:
    # वही चैप्टर दोबारा: उसी repo में बदलो; नया चैप्टर: सबसे कम भरा repo (GitHub Pages सीमा 1 GB, हम ≈850 MB तक)
    same = next((r for r in POOL[cls] if oldvid.startswith(f"/{r}/")), None)
    if same:
        vrepo = H / same
    else:
        vrepo = min((H / r for r in POOL[cls] if (H / r).exists()), key=mb)
elif cls == "12" and subject in ("physics", "chemistry", "biology", "maths"):
    vrepo = H / "class-12"
elif cls == "12" and subject in ("english", "hindi") and number >= 50:
    vrepo = H / "class-10-b"   # कक्षा 12 ग्रामर: बाक़ी 12-repo भरे हैं, class-10-b में जगह है
elif cls == "12" and subject in ("computer", "multimedia", "yoga"):
    vrepo = H / "class-12-b"
elif cls == "12":
    POOL12 = ("class-12", "class-12-b", "class-11-c")   # 12 कला/वाणिज्य/भाषा: मुख्य repo भर गया (≈940 MB), इसलिए इनमें
    same = next((r for r in POOL12 if oldvid.startswith(f"/{r}/")), None)
    vrepo = H / same if same else min((H / r for r in POOL12 if (H / r).exists()), key=mb)
else:
    vrepo = None
if vrepo is not None and not vrepo.exists():
    raise SystemExit(f"repo {vrepo} clone नहीं है")
if vrepo is not None:
    vrel = (f"c12_{subject}" if cls == "12" and vrepo.name in ("class-11-c", "class-10-b") else subject) + f"/ch{number:02d}.mp4"
    (vrepo / vrel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(web, vrepo / vrel)
    rel = f"/{vrepo.name}/{vrel}"
    if mb(vrepo) > 950: print(f"चेतावनी: {vrepo.name} {mb(vrepo):.0f} MB — 1 GB के पास!")
else:
    rel = f"videos/c{cls}/{subject}/ch{number:02d}.mp4"
    (repo / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(web, repo / rel)
# पुराना वीडियो किसी दूसरी जगह था तो वहाँ से हटाओ (जगह बचे)
oldrepo = None
if oldvid and oldvid != rel:
    of = (H / oldvid.lstrip("/")) if oldvid.startswith("/") else (repo / oldvid)
    if of.exists():
        of.unlink()
        if oldvid.startswith("/"):
            oldrepo = H / oldvid.split("/")[1]

# कक्षा 10 विज्ञान: "तत्वों का आवर्त वर्गीकरण" (स्लॉट 14) किताब में अध्याय 5 है; पुराने स्लॉट 5–13 अध्याय 6–14 दिखेंगे
disp = number
if str(cls) == "10" and subject == "science": disp = {14: 5, 13: 15, 15: 14, 16: 16}.get(number) or (number + 1 if number >= 5 else number)
gram = subject in ("english", "hindi", "sanskrit", "maths", "science") and number >= 50
if gram: disp = number - 50
entry = {"id": cid, "class": cls, "subject": subject, "number": disp, "title": M["title"], "title_en": M["title_en"],
         "video": rel, "minutes": round(dur / 60), "notes": old["notes"] if old and old.get("keep_notes") else notes}
if gram: entry["group"] = "grammar"
if old and old.get("extra"): entry["extra"] = old["extra"]   # सर का भेजा रिवीज़न वीडियो
if old and old.get("pics"): entry["pics"] = old["pics"]   # PDF के फ़ोटो (tools/pics.py बनाता है)
data = [x for x in data if x["id"] != cid] + [entry]
data.sort(key=lambda x: (int(x["class"]), x["subject"], x["number"]))
src.write_text(json.dumps(data, ensure_ascii=False, indent=1))

def git(r, *a):
    x = subprocess.run(["git", "-C", str(r), *a], capture_output=True, text=True)
    if x.returncode: print(x.stdout, x.stderr); raise SystemExit(1)
    return x.stdout
msg = (f"Add {M['cls']} {M['subject']} {M['chapter']} video\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
       "Claude-Session: https://claude.ai/code/session_01JquLfAaPncL65Xbbyr2mSH")
for r in [x for x in (vrepo, repo, oldrepo) if x] if oldrepo != repo else [vrepo, repo]:   # नया वीडियो → chapters.json → पुराना हटाना
    if r is None: continue
    git(r, "add", "-A")
    if not git(r, "status", "--porcelain").strip(): continue
    git(r, "-c", "user.name=ankushaman3", "-c", "user.email=ankushaman3@users.noreply.github.com", "commit", "-q", "-m", msg)
    for t in range(3):                                   # push कभी-कभी अस्थायी रूप से फेल
        x = subprocess.run(["git", "-C", str(r), "-c", "push.negotiate=true", "push", "-q", "origin", "main"], capture_output=True, text=True)
        if x.returncode == 0: break
        print(x.stderr); __import__("time").sleep(10)
    else: raise SystemExit(1)
size = sum(mb(d) for d in [repo] + list(H.glob("class-*")))
print(f"published {cid}: {round(dur/60)} min · total videos {size:.0f} MB")
# जगह बचाने के लिए कच्ची फ़ाइलें हटाओ
shutil.rmtree(Path(f"/home/claude/videos/out_{name}"), ignore_errors=True)
Path(f"/home/claude/videos/{name}.mp4").unlink(missing_ok=True)
web.unlink(missing_ok=True)
