from subj_lib import *
def mk(n,title,en,nxt,hero,pts,exam):
    items=[]
    for p in pts:
        ic,h,b=p[0],p[1],p[2]
        say=p[3] if len(p)>3 else h+"। "+"। ".join(b)+"।"
        items.append(C(ic,h,b,say))
    return (n,title,en,nxt,hero,items,exam)
