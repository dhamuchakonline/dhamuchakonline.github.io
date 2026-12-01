import os,sys,subprocess,shutil,re,json
H='/home/claude'
def sh(c,cwd=None,check=True):
    r=subprocess.run(c,shell=True,cwd=cwd,capture_output=True,text=True)
    if check and r.returncode: raise SystemExit(f'FAIL {c}\n{r.stdout[-500:]}{r.stderr[-800:]}')
    return r.stdout
def fresh(dst):
    d=f'{H}/{dst}'
    if os.path.exists(d+'/.git'): shutil.rmtree(d+'/.git')
    os.makedirs(d,exist_ok=True)
    sh('git init -q -b main && git remote add origin https://github.com/dhamuchakonline/%s && git fetch -q --depth 1 origin main && git reset -q --mixed origin/main'%dst,d)
    sh('git config user.email a@b.c; git config user.name Claude',d)
def move(src,dirs,dst,rename=None):
    """rename: {dir:newdir}"""
    ch=open(f'{H}/dco/chapters.json').read()
    for dname in dirs:
        nd=(rename or {}).get(dname,dname)
        s=f'{H}/{src}/{dname}'; t=f'{H}/{dst}/{nd}'
        if os.path.exists(t) and os.listdir(t): print('target exists, merge check',t)
        fresh(dst)
        os.makedirs(t,exist_ok=True)
        for f in os.listdir(s):
            if os.path.exists(f'{t}/{f}'): raise SystemExit('collision '+f)
            shutil.move(f'{s}/{f}',f'{t}/{f}')
        os.rmdir(s)
        sh(f'git add -A && git commit -q -m "वीडियो {nd} ({src} से)" && git push -q origin main',f'{H}/{dst}')
        ch=ch.replace(f'"/{src}/{dname}/',f'"/{dst}/{nd}/')
        open(f'{H}/dco/chapters.json','w').write(ch)
        shutil.rmtree(f'{H}/{dst}/.git')
        print('moved',src,dname,'->',dst,nd,flush=True)
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    move(src,sys.argv[3].split(','),dst)
