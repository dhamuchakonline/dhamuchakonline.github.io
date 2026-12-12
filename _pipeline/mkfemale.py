#!/usr/bin/env python3
"""महिला शिक्षिका पैक: /home/claude/fem/raw/p01..p12.png (शीट 1 से कटे) -> char/female/*.png
इशारे वाले पोज़ (p04,p05,p06) शीट में दाएँ को इशारा करते हैं, इसलिए पलटे जाते हैं। मुँह की तिकड़ी (बंद/थोड़ा/पूरा) ड्रॉइंग से।"""
import cv2, numpy as np
from pathlib import Path
RAW = Path("/home/claude/fem/raw"); OUT = Path(__file__).parent / "char" / "female"; OUT.mkdir(parents=True, exist_ok=True)
S = 3
def load(k, flip=False):
    im = cv2.imread(str(RAW / f"p{k:02d}.png"), cv2.IMREAD_UNCHANGED)
    # सफ़ेद किनारा (halo) हटाने के लिए अल्फ़ा थोड़ा सिकोड़ें
    a = im[:, :, 3]; a = cv2.erode(a, np.ones((2, 2), np.uint8)); im[:, :, 3] = a
    im = cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    if flip: im = im[:, ::-1].copy()
    return im
def mouth(im, cx, cy, state):
    """(cx,cy) मूल (1x) पिक्सेल में मुँह का केंद्र; state: 0 बंद, 1 थोड़ा, 2 पूरा"""
    im = im.copy(); c = (int(cx * S), int(cy * S))
    pix = []
    for dx in (-14, 14):
        x0, y0 = c[0] + dx * S, c[1] - 3 * S
        blk = im[y0 - S: y0 + S, x0 - S: x0 + S]
        pix.append(blk[blk[:, :, 3] > 250][:, :3])
    skin = tuple(int(v) for v in np.median(np.vstack(pix), axis=0))
    ov = im[:, :, :3].copy()
    cv2.ellipse(ov, c, (int(9.8 * S), int(4.6 * S)), 0, 0, 360, skin, -1, cv2.LINE_AA)
    lip = (88, 70, 175); dark = (40, 22, 70)
    if state == 0:
        pts = np.array([[c[0] + int(dx * S), c[1] + int((0.2 + 0.035 * (7 - abs(dx)) ** 1.3 * 0.12 * 7) * S)] for dx in np.linspace(-7, 7, 25)], np.int32)
        pts[:, 1] = c[1] + (S * 1.6 * (1 - (np.linspace(-1, 1, 25)) ** 2)).astype(int) - S
        cv2.polylines(ov, [pts.reshape(-1, 1, 2)], False, lip, max(2, int(S * .9)), cv2.LINE_AA)
    elif state == 1:
        cv2.ellipse(ov, (c[0], c[1] + int(.3 * S)), (int(6.6 * S), int(2.9 * S)), 0, 0, 360, lip, -1, cv2.LINE_AA)
        cv2.ellipse(ov, (c[0], c[1] + int(.5 * S)), (int(5.6 * S), int(2.0 * S)), 0, 0, 360, dark, -1, cv2.LINE_AA)
    else:
        cv2.ellipse(ov, (c[0], c[1] + int(.8 * S)), (int(7.2 * S), int(5.0 * S)), 0, 0, 360, lip, -1, cv2.LINE_AA)
        cv2.ellipse(ov, (c[0], c[1] + int(1.0 * S)), (int(6.2 * S), int(4.0 * S)), 0, 0, 360, dark, -1, cv2.LINE_AA)
        cv2.ellipse(ov, (c[0], c[1] + int(3.0 * S)), (int(3.6 * S), int(1.8 * S)), 0, 0, 360, (110, 100, 220), -1, cv2.LINE_AA)
    # मुँह के आसपास की त्वचा-ढक्कन तक ही सीमित बदलाव
    m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, c, (int(10.6 * S), int(5.6 * S)), 0, 0, 360, 255, -1)
    m = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32)[:, :, None] / 255
    im[:, :, :3] = (ov * m + im[:, :, :3] * (1 - m)).astype(np.uint8)
    return im
def save(name, im): cv2.imwrite(str(OUT / f"{name}.png"), im)
# इशारा करने वाले (पलटे हुए): मुँह का x पलटकर = w-1-x
P4 = load(4, True); P5 = load(5, True); P6 = load(6, True)
w4 = P4.shape[1] // S; w5 = P5.shape[1] // S; w6 = P6.shape[1] // S
save("g04", P4); save("g01", P5); save("g02", P6); save("g03", P6)
for n, st in zip(("g10", "g11", "g12"), (0, 1, 2)): save(n, mouth(P4, w4 - 1 - 45, 51, st))
# समझाने वाले (खुले हाथ): p03
P3 = load(3)
for n, st in zip(("f09", "f10", "f11"), (0, 1, 2)): save(n, mouth(P3, 76, 50, st))
# निष्क्रिय (idle) पोज़
save("g06", load(7)); save("g07", load(9)); save("f02", load(10)); save("f06", load(1))
print(sorted(p.name for p in OUT.iterdir()))
