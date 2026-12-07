import sys, subprocess, pathlib
sys.path.insert(0, "/home/claude/dco/_pipeline/anim")
from anim_lib import ANIMS
from playwright.sync_api import sync_playwright
name = sys.argv[1]; svg, secs = ANIMS[name]
out = pathlib.Path(f"/tmp/anim_{name}"); out.mkdir(exist_ok=True)
html = f'<!doctype html><body style="margin:0;background:linear-gradient(135deg,#eef4ff,#fff6ea);width:1280px;height:720px;display:flex;align-items:center;justify-content:center">{svg.replace("width=\"560\" height=\"420\"","width=\"760\" height=\"570\"")}</body>'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width":1280,"height":720})
    pg.set_content(html); pg.wait_for_timeout(200)
    n = int(secs*10)
    for k in range(n+1):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k*100}}})")
        pg.screenshot(path=str(out/f"f{k:03d}.png"))
    b.close()
from PIL import Image
ims=[Image.open(out/f"f{k:03d}.png").resize((427,240)) for k in (0,15,30,45,60)]
s=Image.new("RGB",(427*3,240*2),"white")
for i,im in enumerate(ims): s.paste(im,((i%3)*427,(i//3)*240))
s.save(out/"sheet.png"); print("ok")
