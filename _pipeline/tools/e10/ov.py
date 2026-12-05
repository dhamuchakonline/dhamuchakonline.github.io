import sys,io,json,time,urllib.request,urllib.parse
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"dhamuchak-class/1.0 (educational, free classes)"}
IMG='/home/claude/videos/img/'
CR='/home/claude/dco/_pipeline/images/CREDITS.tsv'
def get(u,t=30):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
def one(line):
    time.sleep(3);name,q=line.strip().split('|')[:2]
    got=0
    try:
        u="https://api.openverse.org/v1/images/?"+urllib.parse.urlencode({"q":q,"license":"cc0,pdm,by,by-sa","page_size":20,"mature":"false"})
        R=json.loads(get(u))['results']
    except Exception as e:
        return name,'ERR '+str(e)[:50]
    out=[]
    for r in R:
        if got>=2:break
        if (r.get('width') or 0)<900:continue
        try:
            im=Image.open(io.BytesIO(get(r['url'],40))).convert('RGB')
        except Exception:continue
        if im.width<800:continue
        im.thumbnail((1100,1100));fn=f"{name}{'ab'[got]}"
        im.save(IMG+fn+'.jpg',quality=85)
        lic=(r['license']+' '+(r.get('license_version') or '')).upper().strip()
        open(CR,'a').write(f"{fn}\t{r.get('title','')}\t{r.get('creator') or 'अज्ञात'}\tCC {lic}\t{r.get('foreign_landing_url','')}\n")
        got+=1;out.append(fn)
    return name,out
if __name__=='__main__':
    L=[l for l in open(sys.argv[1]) if l.strip()]
    with ThreadPoolExecutor(1) as ex:
        for n,o in ex.map(one,L):print(n,o,flush=True)
