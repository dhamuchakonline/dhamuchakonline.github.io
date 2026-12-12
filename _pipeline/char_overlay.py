#!/usr/bin/env python3
"""3D शिक्षक कैरेक्टर: वीडियो पर चढ़ाना। डंडा उसी पंक्ति पर जो उस पल पढ़ाई जा रही है।
उपयोग: make(final_mp4, timeline.json, out_mp4, crf, abr)
timeline: [{start, audio, kind, items:[{y,x1,text}], sents:[{t0,t1,idx}]}]  (समय सेकंड में, पूरे वीडियो का)
"""
import json, math, subprocess, sys
from pathlib import Path
import cv2, numpy as np

HERE = Path(__file__).parent
VW, VH, FR = 1280, 720, 30
TH = 380                       # कैरेक्टर की ऊँचाई (px)
GROUND = VH - 22               # पैरों की ज़मीन
TIPX = 884                     # डंडे की नोक का x (कॉलम का दायाँ किनारा)
IDLE_CX = 1130                 # बिना इशारे वाले पोज़ में शरीर का केंद्र
OFF_MIN, OFF_MAX = -190, 0    # ऊपर-नीचे सरकने की सीमा

def _load(path):
    im = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    h, w = im.shape[:2]
    a = im[:, :, 3] > 128
    band = a[int(h * .42):int(h * .75)]
    xs = np.nonzero(band.max(axis=0))[0]
    cx = (xs.min() + xs.max()) / 2
    ys, xs2 = np.nonzero(a); i = xs2.argmin(); tx, ty = xs2[i], ys[i]
    s = TH / h
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    al = im[:, :, 3:4].astype(np.float32) / 255
    pm = np.dstack([im[:, :, :3].astype(np.float32) * al, al[:, :, 0] * 255])
    return dict(img=pm, cx=cx * s, tipdx=(tx - cx) * s, tiph=(h - ty) * s)

class Pack:
    def __init__(self, who="male"):
        d = HERE / "char" / who
        self.P = {p.stem: _load(p) for p in d.glob("*.png")}
        # पोज़ समूह (नाम फ़ाइलों से): इशारा करने वाले, मुँह वाली तिकड़ी, बिना इशारे वाले
        self.point = [k for k in ("g01", "g04", "g02", "g03") if k in self.P]
        self.trio_ptr = ("g10", "g11", "g12")
        self.trio_exp = ("f09", "f10", "f11")
        self.idle_list = ["f09", "g06", "g07", "f02", "f06"]

def _sentences(say):
    import re
    out = [s.strip() for s in re.split(r"[।.?!]+", say.replace("...", ",")) if s.strip()]
    return out or [say]

def _words(s):
    import re
    return [w for w in re.split(r"[\s,;:()\-–—/=+×÷]+", s) if len(w) > 1]

def map_sentences(say, items):
    """हर वाक्य -> पंक्ति। क्रमानुसार (monotonic) मिलान: शब्द-मेल (दुर्लभ शब्दों का वज़न ज़्यादा) + अनुपात की स्थिति।
    लौटाता है [(शब्द_संख्या, idx)]"""
    sents = _sentences(say); K = len(sents); M = len(items)
    if M == 0: return []
    iw = [set(_words(it["text"])) for it in items]
    df = {}
    for st in iw:
        for w in st: df[w] = df.get(w, 0) + 1
    def sc(k, j):
        ws = set(_words(sents[k])); ov = sum(1.0 / df[w] for w in ws & iw[j] if df.get(w))
        pos = 1 - abs((k / max(1, K - 1)) - (j / max(1, M - 1)))
        return ov * 2.0 + 0.8 * pos
    NEG = -1e9
    dp = [[NEG] * M for _ in range(K)]; bk = [[0] * M for _ in range(K)]
    for j in range(M): dp[0][j] = sc(0, j) - 0.3 * j   # शुरू में पहली पंक्तियों की ओर झुकाव
    for k in range(1, K):
        for j in range(M):
            bj, bv = 0, NEG
            for jj in range(j + 1):
                v = dp[k - 1][jj] - (0.0 if jj == j else 0.15 * (j - jj - 1))
                if v > bv: bv, bj = v, jj
            dp[k][j] = bv + sc(k, j); bk[k][j] = bj
    j = max(range(M), key=lambda x: dp[K - 1][x]); path = [0] * K
    for k in range(K - 1, -1, -1):
        path[k] = j; j = bk[k][j]
    return [(max(1, len(sents[k].split())), path[k]) for k in range(K)]

def make(final, timeline, out, crf="28", abr="48k"):
    tl = json.loads(Path(timeline).read_text()) if not isinstance(timeline, list) else timeline
    _wf = HERE / "char" / "who"
    pk = Pack(__import__("os").environ.get("CHAR_WHO") or (_wf.read_text().strip() if _wf.exists() else "male"))
    # आवाज़ का उतार-चढ़ाव (मुँह के लिए)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32); sp = 16000 // FR
    nfr = len(a) // sp
    env = np.sqrt((a[:nfr * sp].reshape(nfr, sp) ** 2).mean(axis=1) + 1)
    env = np.convolve(env / (np.percentile(env, 95) + 1), np.ones(3) / 3, "same")
    # समय -> (भाग, पंक्ति)
    def locate(t):
        for p in tl:
            if p["start"] <= t < p["start"] + p["dur"]:
                return p
        return None
    def target_of(p, t):
        """(पंक्ति का y या None, बोल रहे हैं?)"""
        if not p["items"] or p["kind"] in ("title", "end"):
            return None
        ta = t - p["start"] - 0.3
        idx = p["items"][0]
        sents = p["sents"]
        if ta < 0:
            return 0
        for s in sents:
            if s["t0"] <= ta < s["t1"]:
                return max(0, s["idx"])
        return max(0, sents[-1]["idx"]) if sents else 0
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(final), "-vf", f"fps={FR}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{VW}x{VH}", "-r", str(FR), "-i", "-", "-i", str(final),
                           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", abr, "-ac", "1", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    # स्थिति
    ycur = 0.0; vis = 0.0; cur = None; prev = None; tchg = -9; cur_item = (-1, -1); lastkey = None
    def blit(f, key, w, cxp, dy):
        P = pk.P[key]; c = P["img"]; h, wd = c.shape[:2]
        x = int(round(cxp - P["cx"])); y = int(round(GROUND - h + dy))
        x0, x1 = max(0, x), min(VW, x + wd); y0, y1 = max(0, y), min(VH, y + h)
        if x1 <= x0 or y1 <= y0: return
        cc = c[y0 - y:y1 - y, x0 - x:x1 - x]
        roi = f[y0:y1, x0:x1].astype(np.float32); A = (cc[:, :, 3:4] / 255) * w
        f[y0:y1, x0:x1] = np.clip(cc[:, :, :3] * w + roi * (1 - A), 0, 255).astype(np.uint8)
    i = 0
    while True:
        bb = rd.stdout.read(VW * VH * 3)
        if len(bb) < VW * VH * 3: break
        f = np.frombuffer(bb, np.uint8).reshape(VH, VW, 3).copy(); t = i / FR
        p = locate(t); ti = target_of(p, t) if p else None
        shown = 1.0 if ti is not None else 0.0
        vis += (shown - vis) * 0.12                      # धीरे-धीरे आना/जाना
        if p is not None and ti is not None and vis > 0.02:
            it = p["items"][min(ti, len(p["items"]) - 1)]
            ty = it["y"]
            point_scene = p["kind"] in ("content", "list", "anim", "table") and len(p["items"]) >= 1
            if point_scene:
                # सबसे नज़दीक वाला इशारा-पोज़
                best, bo = None, 1e9
                for k in pk.point:
                    off = ty - (GROUND - pk.P[k]["tiph"])
                    off_c = min(OFF_MAX, max(OFF_MIN, off))
                    cost = abs(off - off_c) * 3 + abs(off_c) * .15 - (12 if k == "g04" else 0)
                    if cost < bo: best, bo = k, cost
                want = best
                off = min(OFF_MAX, max(OFF_MIN, ty - (GROUND - pk.P[want]["tiph"])))
                cxp = TIPX - pk.P[want]["tipdx"]
            else:
                want = "ex"; off = 0; cxp = IDLE_CX
            # पोज़ बदलना (मिलाव)
            key_now = (p["start"], ti, want)
            if key_now != lastkey:
                if cur is not None and cur != want: prev = (cur, ycur); tchg = t
                cur = want; lastkey = key_now
            ycur += (off - ycur) * 0.16
            sp_amt = env[min(i, len(env) - 1)]
            def realkey(k):
                if k == "ex": return pk.trio_exp[0 if sp_amt < .25 else 1 if sp_amt < .7 else 2]
                if k in ("g04",) : return pk.trio_ptr[0 if sp_amt < .25 else 1 if sp_amt < .7 else 2]
                return k
            bob = math.sin(t * 2.2) * 2
            # छाया/मंच (पैरों के नीचे)
            fx = int(cxp); fy = int(GROUND - 8 + ycur + bob)
            sh = f.copy(); cv2.ellipse(sh, (fx, fy + 6), (95, 13), 0, 0, 360, (150, 120, 90), -1)
            f = cv2.addWeighted(sh, .22 * vis, f, 1 - .22 * vis, 0)
            w = (t - tchg) / 0.25
            if prev is not None and w < 1:
                pc = prev[0]; pcx = (TIPX - pk.P[pc]["tipdx"]) if pc != "ex" else IDLE_CX
                blit(f, realkey(pc), (1 - w) * vis, pcx, prev[1] + bob)
                blit(f, realkey(cur), w * vis, cxp, ycur + bob)
            else:
                blit(f, realkey(cur), vis, cxp, ycur + bob)
        wr.stdin.write(f.tobytes()); i += 1
    wr.stdin.close(); wr.wait()

if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2], sys.argv[3])
