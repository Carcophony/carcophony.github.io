# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/site')
N='Not known'
C={ # 22 Dec 2026: four Astons
'v8zagato':('Aston Martin','V8 Zagato',None,2,['5.3 V8','432 bhp','4.8 sec','186 mph','£87,000','52']),
'valhalla':('Aston Martin','Valhalla',None,0,['4.0 V8 hybrid','1,064 bhp','2.5 sec','217 mph','£850,000','999']),
'vantagev600':('Aston Martin','Vantage V600',None,2,['5.3 blown V8','600 bhp','3.9 sec','200 mph','£233,682','81']),
'vulcan':('Aston Martin','Vulcan',None,0,['7.0 V12','820 bhp',N,N,'£1.8 million','24'])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentytwo/img/';os.makedirs(out,exist_ok=True);D='22 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(20)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentytwo/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
