import json,re
from table import *
S=json.load(open('size.json'))
cars={k:[c['n'],c['c'],*S[k]] for k,c in CARS.items()}
own={}
for i,o in enumerate(OWN): k,t=o.split('|'); own.setdefault(k,[]).append([f'o{i}',t])
D=dict(cars=cars,bloke=[[f'b{i}',t] for i,t in enumerate(BLOKE)],own=own,right=RIGHT,wrong=WRONG,crowd=CROWD,bl=BL,say=SAY)
open('/home/claude/carcophony.github.io/test/belt/data.js','w').write('/* Built by work files: car names, countries, picture sizes and every line anyone says */\nvar BELT='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n')
