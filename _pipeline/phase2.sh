#!/bin/bash
# दूसरा चरण: मौजूदा कतार खत्म होते ही नई आवाज़ (hf_alpha) + महिला टीचर से कक्षा 9 -> 12 सारे वीडियो दोबारा बनाना
V=/home/claude/videos; cd $V
while true; do
  # workers जीवित रखें
  if [ -s jobs.txt ] && [ $(pgrep -f worker.sh | wc -l) -lt 3 ]; then
    pkill -f worker.sh; rm -f jobs.stop
    for i in 1 2 3; do PYTHONPATH=$V/scripts setsid nohup bash worker.sh >/dev/null 2>&1 </dev/null & done
  fi
  # डिस्क कम हो तो स्थानीय इतिहास छोटा करें (रिमोट को छुए बिना)
  free=$(df --output=avail -m / | tail -1)
  if [ "$free" -lt 6000 ]; then ./cleanup.sh >/dev/null 2>&1; free=$(df --output=avail -m / | tail -1); fi
  if [ "$free" -lt 3500 ]; then
    for r in /home/claude/class-* /home/claude/dco; do
      [ -d $r/.git ] || continue
      flock /tmp/pub.lock bash -c "cd $r && git fetch -q --depth=1 origin main && git reflog expire --expire=now --all && git gc -q --prune=now" >/dev/null 2>&1
    done
  fi
  if [ ! -f phase2.started ] && [ ! -s jobs.txt ] && ! pgrep -f "build.py" >/dev/null; then
    echo hf_alpha > voices/KOKORO_ON; echo female > /home/claude/dco/_pipeline/char/who
    python3 - <<'PY'
import glob,re,os
out=[]
for l in glob.glob('/home/claude/videos/log_*.txt'):
    t=open(l,errors='ignore').read(); nm=os.path.basename(l)[4:-4]
    m=re.search(r'published (c(\d+)_([a-z0-9]+)_(\d+)):',t)
    if m and os.path.exists(f'/home/claude/videos/scripts/{nm}.py'): out.append((int(m.group(2)),m.group(3),int(m.group(4)),nm))
out.sort()
for c,s,k,nm in out:
    try: os.remove(f'/home/claude/videos/log_{nm}.txt')
    except: pass
open('/home/claude/videos/jobs.txt','a').write(''.join(f'{nm} {s} {k}\n' for c,s,k,nm in out))
print(len(out))
PY
    touch phase2.started
  fi
  sleep 90
done
