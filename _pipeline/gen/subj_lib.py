from gen_lib import *

def run(CH, pre, cls, sub, ssay, book, bookname, boardline=None, total=None):
    """CH = [(n, title, title_en, nxt, hero, items, exam), ...]; सबसे आख़िरी अध्याय पर last=True।"""
    N = total or max(c[0] for c in CH)
    for (n, t, en, nxt, hero, items, exam) in CH:
        story = ("📚", f"आज का पाठ: {t}",
                 [f"अध्याय {n}: {t}", bookname, f"बिहार बोर्ड कक्षा {cls}", "आसान भाषा में, उदाहरण के साथ"],
                 f"आज की क्लास में {ssay} का अध्याय {n}। {t}। इसे हम सरल उदाहरणों से समझेंगे।")
        kw = dict(pre=pre, cls=cls, sub=sub, ssay=ssay)
        if n == N:
            chap(n, t, en, nxt, hero, story, items, exam, last=True, book=book, **kw)
        else:
            chap(n, t, en, nxt, hero, story, items, exam, **kw)
