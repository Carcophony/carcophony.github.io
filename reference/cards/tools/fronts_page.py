# Builds reference/cards/fronts/: one clean picture per master card front (from /tmp/fronts/*.png made by fronts.py), plus a page to copy them from.
import json,os,html
from PIL import Image
os.chdir('/home/claude/site')
t=open('reference/cards/master/index.html').read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=json.loads('['+t[i:e]+']')
out='reference/cards/fronts/'
items=[]
for c in cars:
    src=f"/tmp/fronts/{c['img']}.png"
    if not os.path.exists(src): continue
    im=Image.open(src);im=im.resize((660,round(im.height*660/im.width)),Image.LANCZOS)
    im.save(out+c['img']+'.webp',quality=90,method=4)
    name=c['mk']+' '+c.get('full',c['nm'])
    items.append(f'<figure><img src="{c["img"]}.webp" alt="{html.escape(name)} card" width="330" height="462" loading="lazy"><figcaption>{html.escape(name)}</figcaption></figure>')
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Card fronts to copy</title>
<style>
@font-face{{font-family:Archivo;src:url(../fonts/archivo.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0}}
body{{background:#d3d7de;color:#16181d;font:500 20px/1.5 Archivo,Arial,sans-serif}}
.wrap{{max-width:1500px;margin:0 auto;padding:36px 22px 80px}}
h1{{font-size:clamp(38px,6vw,64px);line-height:1.02;font-weight:900;letter-spacing:-.02em}}
.how{{max-width:820px;margin-top:14px}}
.how b{{font-weight:800}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:34px 28px;margin-top:36px}}
figure img{{display:block;width:100%;height:auto}}
figcaption{{font-size:16px;font-weight:700;margin-top:8px}}
</style></head><body><div class="wrap">
<h1>Card fronts to copy</h1>
<p class="how">All {len(items)} master card fronts, each as a picture on its own with no background. On the Mac, <b>right-click a card</b> (or hold Control and click) and choose <b>Copy Image</b>, then paste it wherever you like. Choose <b>Save Image As</b> instead to keep it as a file.</p>
<div class="grid">
{chr(10).join(items)}
</div></div></body></html>'''
open(out+'index.html','w').write(page);print(len(items))
