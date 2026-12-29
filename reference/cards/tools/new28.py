# 29 Dec 2026 evening: 25 cars. Run from car-library-private (full-size card pictures there), then copy master/index.html to the site and run tools/publish.py for the small copies.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 29 Dec 2026 (evening)
'rancho':('Matra','Rancho',None,0,['1.4 four','80 bhp',N,N,N,'56,457']),
'espace1':('Renault','Espace','Espace Mk1',0,['2.0 four',N,N,N,N,N]),
'p504dangel':('Peugeot','Dangel','504 Pick-Up 4x4',0,[N,N,N,N,N,N]),
'hvan':('Citroën','H Van',None,0,['1.6 four',N,N,N,N,'473,289']),
'mehari':('Citroën','Méhari',None,0,['602cc flat-twin',N,N,N,N,'144,953']),
'xm':('Citroën','XM','XM 3.0 V6 24v',0,['3.0 V6','197 bhp',N,N,N,'333,405']),
'moke':('Mini','Moke',None,0,['848cc four',N,N,N,N,N]),
'ampera':('Vauxhall','Ampera',None,0,['Range-extender EV',N,N,N,N,N]),
'a310':('Alpine','A310 V6',None,2,['2.7 V6',N,N,N,N,N]),
'cliowilliams':('Renault','Clio Williams',None,2,['2.0 four','148 bhp','7.8 sec','134 mph','£13,275','About 12,000']),
'p306gti6':('Peugeot','306 GTi-6',None,2,['2.0 four','165 bhp','8.5 sec','135 mph',N,N]),
'amceagle':('AMC','Eagle','Eagle Wagon',0,['4.2 straight-six',N,N,N,N,N]),
'chiron':('Bugatti','Chiron',None,0,['8.0 quad-turbo W16','1,479 bhp','2.4 sec','261 mph','£2.1m','500']),
'capri3000':('Ford','Capri 3000','Capri Mk1 3000',2,['3.0 V6','138 bhp',N,N,N,N]),
'saxovts':('Citroën','Saxo VTS',None,2,['1.6 four','118 bhp','7.8 sec','127 mph',N,N]),
'r5alpine':('Renault','5 Alpine',None,2,['1.4 four',N,N,N,N,N]),
'bagheera':('Matra','Bagheera',None,0,[N,N,N,N,N,'47,802']),
'p406coupe':('Peugeot','406 Coupé','406 Coupé V6',2,['3.0 V6',N,N,N,N,N]),
'meganer26r':('Renault','Mégane R26.R',None,2,['2.0 turbo four','227 bhp',N,'147 mph','£23,815','450']),
'cube':('Nissan','Cube',None,0,[N,N,N,N,N,N]),
'crx':('Honda','CR-X',None,0,[N,N,N,N,N,N]),
'insight':('Honda','Insight',None,0,['Hybrid 1.0 three',N,N,N,N,N]),
'legend':('Honda','Legend',None,0,[N,N,N,N,N,N]),
's80v8':('Volvo','S80 V8',None,2,['4.4 V8','311 bhp',N,'155 mph',N,N]),
'xantiaactiva':('Citroën','Xantia Activa','Xantia Activa V6',2,['3.0 V6',N,N,'143 mph',N,N]),
'p944turbo':('Porsche','944 Turbo',None,2,['2.5 turbo four','217 bhp','5.9 sec','152 mph',N,'25,245'])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentyeight/img/';os.makedirs(out,exist_ok=True);D='29 Dec 2026 b'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(28)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentyeight/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
