import re,sys,subprocess,json
# usage: addp.py "script:name:label,script:name:label,..."  -> keeps existing photos, appends new
cur='/home/claude/dco/_pipeline/'
by={}
for it in sys.argv[1].split(','):
    s,n,l=it.split(':');by.setdefault(s,[]).append((n,l))
L=[]
for s,adds in by.items():
    t=open(f'{cur}scripts/{s}.py').read()
    have=set()
    for m in re.finditer(r'"img":\s*"([^"]*)\.jpg"[^}]*?"cap":\s*"([^"]*) ·',t,re.S):
        L.append(f'{s}||{m.group(1)}|x||{m.group(2)}');have.add(m.group(1))
    for n,l in adds:
        if n not in have:L.append(f'{s}||{n}|x||{l}')
open('/tmp/p_add.txt','w').write('\n'.join(L)+'\n')
print(subprocess.run(['python3',cur+'tools/e10/plan_apply.py','/tmp/p_add.txt'],capture_output=True,text=True).stdout[-300:])
print(' '.join(by))
