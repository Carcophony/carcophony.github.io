# 2 Jan 2027: 20 cars (500 = Saab 99 Turbo). Run from car-library-private, then copy master/index.html to the site and run tools/publish.py.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 2 Jan 2027 (BHP and top speed filled at creation, sourced)
'db5':('Aston Martin','DB5',None,0,['4.0 straight-six','282 bhp','8.0 sec','145 mph',N,'1,059']),
'db4gtz':('Aston Martin','DB4 GTZ','DB4 GT Zagato',2,['3.7 straight-six','314 bhp','6.1 sec','154 mph','£5,470','19']),
'one77':('Aston Martin','One-77',None,0,['7.3 V12','750 bhp',N,'220 mph',N,'77']),
'xk120':('Jaguar','XK120','XK120 Roadster',0,['3.4 straight-six','160 bhp','10.0 sec','125 mph','£1,263','7,606']),
'xjc':('Jaguar','XJ-C','XJ 5.3C',0,['5.3 V12','285 bhp','7.6 sec','147 mph',N,'1,873']),
'elan':('Lotus','Elan','Elan Sprint',0,['1.6 twin-cam four','126 bhp','6.6 sec','123 mph',N,'1,353']),
'europa':('Lotus','Europa','Europa Special',0,['1.6 twin-cam four','126 bhp','6.6 sec','123 mph',N,'3,130']),
'elite74':('Lotus','Elite','Elite (Type 75)',0,['2.0 four','155 bhp','7.8 sec','125 mph',N,'2,398']),
'gordonkeeble':('Gordon-Keeble','GK1',None,0,['5.4 V8','300 bhp',N,N,'£2,798','100']),
'mgf':('MG','MGF','MGF 1.8i',0,['1.8 four','120 bhp','8.5 sec','120 mph',N,N]),
'morgan3w':('Morgan','3-Wheeler',None,0,['2.0 V-twin','81 bhp','4.5 sec','115 mph',N,N]),
'phantom8':('Rolls-Royce','Phantom','Phantom VIII',0,['6.75 turbo V12','563 bhp','5.3 sec','155 mph',N,N]),
'rrsport':('Range Rover','Sport','Sport (L320)',0,['Supercharged 4.2','385 bhp','7.1 sec','130 mph',N,N]),
'seriesiia':('Land Rover','Series IIa',None,0,['2.25 four','72 bhp',N,N,N,N]),
'senna':('McLaren','Senna',None,0,['4.0 twin-turbo V8','789 bhp','2.8 sec','208 mph','£750,000','500']),
'alfaarna':('Alfa Romeo','Arna','Arna 1.3 Ti',0,['1.3 flat-four','85 bhp',N,'106 mph',N,N]),
'ladaniva':('Lada','Niva',None,0,['1.6 four','75 bhp',N,'81 mph',N,N]),
'saab99turbo':('Saab','99 Turbo',None,2,['2.0 turbo four','143 bhp','9.2 sec','124 mph',N,N]),
'vivabrabham':('Vauxhall','Viva','Viva Brabham',0,['1.2 four','78 bhp',N,'92 mph',N,N]),
'p356':('Porsche','356 B','356 B 1600',0,['1.6 flat-four','60 bhp','16.5 sec','97 mph',N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/thirtyone/img/';os.makedirs(out,exist_ok=True);D='2 Jan 2027'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(31)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../thirtyone/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
