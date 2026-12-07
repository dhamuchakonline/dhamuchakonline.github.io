#!/usr/bin/env python3
"""Insert self-made animation scenes into existing scripts. Re-runnable (skips if that anim already in script)."""
import sys, json, importlib
sys.path.insert(0, "/home/claude/dco/_pipeline/scripts")
from pathlib import Path
A = {
 "ice_melt": dict(icon="🧊", head="बर्फ़ पिघलकर पानी बनती है", points=["ठोस बर्फ़", "गर्मी मिलती है", "द्रव पानी बन जाती है"], cap="ठोस → द्रव (गलन)",
   say="अब इसे चलती तस्वीर में देखिए। बर्फ़ को गर्मी मिलती है, तो उसके कण तेज़ हिलने लगते हैं। ठोस बर्फ़ धीरे-धीरे पिघलकर द्रव पानी बन जाती है। इसी को गलन कहते हैं।"),
 "evaporate": dict(icon="☀️", head="वाष्पन: पानी उड़ता है", points=["धूप से कण ऊर्जा लेते हैं", "सतह के कण भाप बनते हैं", "पानी धीरे-धीरे घटता है"], cap="द्रव → वाष्प",
   say="देखिए, धूप में रखा पानी बिना उबले भी धीरे-धीरे उड़ता रहता है। सतह के कण ऊर्जा लेकर भाप बन जाते हैं, इसलिए बर्तन में पानी कम होता जाता है। इसे वाष्पन कहते हैं।"),
 "paper_burn": dict(icon="🔥", head="काग़ज़ का जलना", points=["काग़ज़ जलकर राख बनता है", "धुआँ भी निकलता है", "राख से काग़ज़ वापस नहीं बनता"], cap="रासायनिक परिवर्तन",
   say="अब जलता हुआ काग़ज़ देखिए। जलने के बाद काग़ज़ राख और धुआँ बन जाता है। राख से वापस काग़ज़ नहीं बन सकता। नया पदार्थ बन गया, इसलिए जलना रासायनिक परिवर्तन है।"),
 "rust": dict(icon="🔩", head="लोहे पर जंग", points=["लोहा + ऑक्सीजन + नमी", "भूरी जंग जमती है", "जंग एक नया पदार्थ है"], cap="जंग लगना: रासायनिक परिवर्तन",
   say="लोहे की कील को हवा और नमी मिले, तो धीरे-धीरे उस पर भूरी जंग जम जाती है। जंग एक नया पदार्थ है, जो लोहे से अलग है। इसलिए जंग लगना भी रासायनिक परिवर्तन है।"),
 "bubbles": dict(icon="🫧", head="बुलबुले उठे: गैस बनी", points=["ज़िंक + तनु अम्ल", "सतह से बुलबुले उठते हैं", "ये हाइड्रोजन गैस के हैं"], cap="गैस का बनना: अभिक्रिया की पहचान",
   say="जब ज़िंक को तनु अम्ल में डालते हैं, तो उसकी सतह से बुलबुले उठने लगते हैं। ये बुलबुले हाइड्रोजन गैस के हैं। गैस का बनना, अभिक्रिया हुई है, इसकी एक पहचान है।"),
 "color_change": dict(icon="🎨", head="रंग का बदलना", points=["गुलाबी क्षारीय घोल", "अम्ल की बूँदें डालो", "रंग फीका होकर रंगहीन"], cap="रंग बदला: अभिक्रिया हुई",
   say="अब रंग का बदलना देखिए। गुलाबी रंग के क्षारीय घोल में जब अम्ल की बूँदें डालते हैं, तो घोल का रंग फीका पड़ते-पड़ते रंगहीन हो जाता है। रंग का बदलना भी रासायनिक अभिक्रिया की पहचान है।"),
}
# script: [(after_scene_index, anim), ...]
PLAN = {
 "c9_sci_ch1": [(16, "ice_melt"), (22, "evaporate")],
 "c9_sci_ch2": [(19, "paper_burn"), (19, "rust")],
 "c10_sci_ch1": [(2, "paper_burn"), (3, "bubbles"), (3, "color_change"), (17, "rust")],
 "c10_sci_ch2": [(7, "color_change")],
 "c9_sci_ch14": [(19, "evaporate")],
 "c11_phy_ch10": [(15, "ice_melt")],
 "c11_chem_ch7": [(15, "rust")],
}
def write(name, meta, S):
    p = Path(f"/home/claude/dco/_pipeline/scripts/{name}.py")
    p.write_text("META = " + json.dumps(meta, ensure_ascii=False) + "\nS = [\n" + ",\n".join(json.dumps(s, ensure_ascii=False) for s in S) + "\n]\n")
for name, ins in PLAN.items():
    m = importlib.import_module(name)
    S = list(m.S)
    if any(s.get("kind") == "anim" for s in S):
        print(name, "already has anim, skip"); continue
    # insert from the back; same index -> keep given order
    out = list(S); off = {}
    for idx, an in sorted(ins, key=lambda x: -x[0]) if False else ins:
        pass
    by = {}
    for idx, an in ins: by.setdefault(idx, []).append(an)
    out = []
    for i, s in enumerate(S):
        out.append(s)
        for an in by.get(i, []):
            d = dict(A[an]); out.append({"kind": "anim", "anim": an, **d})
    write(name, m.META, out)
    print(name, len(S), "->", len(out))
