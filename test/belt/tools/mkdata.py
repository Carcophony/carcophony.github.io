import json,re
from table import *
S=json.load(open('size.json'))
cars={k:[c['n'],c['c'],*S[k]] for k,c in CARS.items()}
# The Bloke is EB himself now: lines from his ten recordings (script_recs.json), clips eb<rec>_<line>.mp3
R=json.load(open('script_recs.json'));own={};gen=[]
for r,items in enumerate(R,1):
    for j,(sec,k,name,t) in enumerate(items):
        id=f'eb{r:02d}_{j:02d}'
        if k=='any': gen.append([id,t])
        elif k!='blackcab': own.setdefault(k,[]).append([id,t])
gen.insert(5,['eb02_05','Cor!']) if False else None
gen.append(['eb_corblimey','Cor blimey!'])
print('generic',len(gen),'cars with lines',len(own),[k for k in CARS if k not in own])
P={}
src=open('/home/claude/carcophony.github.io/test/dealer-work/engine.js').read()+open('/home/claude/carcophony.github.io/test/dealer-work/new27.js').read()
for a,b in re.findall(r"(?:^|[`|])([a-z0-9_]+) (\d+) [A-Z] \d",src): P[a]=int(b)
print('no price',[k for k in CARS if k not in P])
for k in cars: p=P.get(k,30); cars[k].append(2 if p>=60 else 0 if p<22 else 1)
import subprocess,os
A='/home/claude/carcophony.github.io/test/belt/a/'
from concurrent.futures import ThreadPoolExecutor
ids=[g[0] for g in gen]+[l[0] for v in own.values() for l in v]+[f'{k}_{c}' for k in CARS for c in COLS]
dur=dict(zip(ids,ThreadPoolExecutor(4).map(lambda i:round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A+i+'.mp3'])),1),ids)))
call={k:[dur.pop(f'{k}_{c}') for c in COLS] for k in CARS}
D=dict(dur=dur,call=call,cars=cars,bloke=[[i,t,0 if t in NOT_DEAR else 2 if t in NOT_CHEAP else 1] for i,t in gen],own=own,right=RIGHT,wrong=WRONG,say=SAY)
open('/home/claude/carcophony.github.io/test/belt/data.js','w').write('/* Built by work files: car names, countries, picture sizes and every line anyone says */\nvar BELT='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n')
