import re, json
P = '/home/claude/dco/_pipeline/scripts/'
NUM = {1:'एक',2:'दो',3:'तीन',4:'चार',5:'पाँच',6:'छह',7:'सात',8:'आठ',9:'नौ',10:'दस',11:'ग्यारह',12:'बारह',13:'तेरह',14:'चौदह',15:'पंद्रह'}
def fx(x):
    if isinstance(x, str): return re.sub(r'([A-Za-z])(\d)', lambda m: m.group(1) + '⁠' + m.group(2), x)
    if isinstance(x, list): return [fx(i) for i in x]
    if isinstance(x, dict): return {k: (fx(v) if k != 'kind' else v) for k, v in x.items()}
    return x
def C(i, h, p, s): return ("c", i, h, p, s)
def T(i, h, eq, rows, s): return ("t", i, h, eq, rows, s)
def Q(q, a, s): return ("q", q, a, s)
def V(i, h, l, r, s): return ("v", i, h, l, r, s)   # compare: l, r = (icon, title, text)
def build(name, cls, sub, sub_say, n, title, title_en, nxt, tsay, story, items, summary, prep, exam, close, homework, esay=None, anim=None):
    """story=(icon, head, points, say); summary/prep/close = (points, say); exam = [(q,a,say)]; homework=(points, say); nxt = अगला अध्याय (नाम)"""
    meta = {"cls": f"कक्षा {cls}", "subject": sub, "chapter": f"अध्याय {n}", "title": title, "title_en": title_en, "subject_say": sub_say, "chapter_say": f"अध्याय {NUM.get(n, n)}"}
    S = [{"kind": "title", "say": tsay}]
    S.append({"kind": "content", "icon": story[0], "head": story[1], "points": story[2], "say": story[3]})
    for it in items:
        k = it[0]
        if k == "c": S.append({"kind": "content", "icon": it[1], "head": it[2], "points": it[3], "say": it[4]})
        elif k == "t": S.append({"kind": "table", "icon": it[1], "head": it[2], "eq": it[3], "rows": it[4], "say": it[5]})
        elif k == "q": S.append({"kind": "question", "icon": "🤔", "head": "सोचिए", "q": it[1], "a": it[2], "pause": 4, "say": it[3]})
        elif k == "v":
            l, r = it[3], it[4]
            S.append({"kind": "compare", "icon": it[1], "head": it[2], "left": {"icon": l[0], "t": l[1], "d": l[2]}, "right": {"icon": r[0], "t": r[1], "d": r[2]}, "say": it[5]})
    S.append({"kind": "list", "icon": "📝", "head": "सार", "points": summary[0], "say": summary[1]})
    S.append({"kind": "content", "icon": "🎓", "head": "परीक्षा के लिए तैयारी", "points": prep[0], "say": prep[1]})
    for i, (q, a, s) in enumerate(exam, 1):
        S.append({"kind": "question", "icon": "❓", "head": f"अभ्यास प्रश्न {i}", "q": q, "a": a, "pause": 4, "say": s})
    S.append({"kind": "content", "icon": close[2] if len(close) > 2 else "🌟", "head": "कहानी का समापन", "points": close[0], "say": close[1]})
    S.append({"kind": "list", "icon": "📚", "head": "घर का काम", "points": homework[0], "say": homework[1]})
    S.append({"kind": "end", "say": esay or f"शाबाश बच्चों! आज की क्लास पूरी हुई। कोई हिस्सा कठिन लगे, तो वीडियो पीछे करके दोबारा देखिए। अगली क्लास में पढ़ेंगे, {nxt}। तब तक के लिए, धन्यवाद!"})
    S = [fx(s) for s in S]
    with open(P + name + '.py', 'w') as f:
        f.write("META = " + json.dumps(meta, ensure_ascii=False) + "\nS = [\n" + ",\n".join(json.dumps(s, ensure_ascii=False) for s in S) + "\n]\n")
    w = sum(len(s.get('say', '').split()) for s in S)
    print(name, len(S), 'scenes', w, 'words', f'~{w*0.45/60:.0f}min')
