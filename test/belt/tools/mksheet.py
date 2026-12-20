import json,html,os
secs=json.load(open('script.json'))
flat=[(n,i) for n,items in secs for i in items];N=10;size=-(-len(flat)//N)
recs=[flat[i:i+size] for i in range(0,len(flat),size)]
json.dump([[[it[0],*it[1]] for it in r] for r in recs],open('script_recs.json','w'),ensure_ascii=False)
h=['''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>The Bloke: reading sheet</title><style>
*{box-sizing:border-box;margin:0}body{background:#fdf3da;color:#1c130d;font-family:Arial,Helvetica,sans-serif;max-width:900px;margin:0 auto;padding:24px 22px 80px}
h1{font:900 44px/1.05 "Arial Black",Arial;color:#9c3f0c}h2{font:900 34px/1.1 "Arial Black",Arial;background:#3a1505;color:#ffe14d;padding:18px 20px;border-radius:16px;margin:56px 0 8px}
.how{font-size:25px;line-height:1.4;margin-top:16px}.how li{margin:8px 0 8px 30px}.sv{font-size:23px;margin:0 0 18px;color:#5a3a20;font-weight:700}
.l{display:flex;gap:16px;align-items:baseline;padding:16px 4px;border-bottom:2px solid #e8d5ae}.l i{flex:none;width:48px;font:700 20px Arial;color:#b08a5c;font-style:normal}
.l div{font:800 38px/1.18 Arial}.l small{display:block;font:700 19px Arial;color:#b4480f;text-transform:uppercase;letter-spacing:.04em;margin-bottom:3px}
.end{font:900 30px "Arial Black";text-align:center;margin-top:24px;color:#17a34a}</style></head><body>
<h1>The Bloke: reading sheet</h1><ol class="how">
<li>There are 10 short recordings below, each 2 or 3 minutes long. Do them in one sitting or spread them out, whatever suits you.</li>
<li>For each one, press the red button in QuickTime, read the lines, then press it again to stop.</li>
<li>Read each line once, then <b>count two in your head</b> before the next. The gaps are how I tell the lines apart.</li>
<li>If you fluff one, just say it again. I'll keep your last go.</li>
<li>Changing a word or two is fine. Be him, not a newsreader.</li>
<li>Save each recording with the name shown, such as <b>bloke1</b>, and drag them all in here when you're done.</li>
<li>The car names in small orange letters are for you. Don't read them out.</li></ol>''']
n=0
for r,items in enumerate(recs,1):
    h.append(f'<h2>Recording {r} of {len(recs)}</h2><p class="sv">Save as <b>bloke{r}</b></p>')
    for sec,(k,name,t) in items:
        n+=1;h.append(f'<div class="l"><i>{n}</i><div>{"<small>"+html.escape(name)+"</small>" if name else ""}{html.escape(t)}</div></div>')
    h.append(f'<p class="end">Stop. Save as bloke{r}.</p>')
h.append('</body></html>')
open('/home/claude/carcophony.github.io/test/belt-script/index.html','w').write('\n'.join(h))
print([len(r) for r in recs],n)
