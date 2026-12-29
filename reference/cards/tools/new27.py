# 29 Dec 2026: 24 cars. Run from car-library-private (full-size card pictures there), then copy master/index.html to the site and run tools/publish.py for the small copies.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 29 Dec 2026
'p1':('McLaren','P1',None,0,['Hybrid 3.8 V8','903 bhp','2.8 sec','217 mph','£866,000','375']),
'deltaint':('Lancia','Integrale','Delta Integrale',0,['2.0 turbo four',N,N,N,N,N]),
't16':('Peugeot','205 T16','205 Turbo 16',2,['1.8 turbo four','197 bhp',N,'130 mph',N,'200']),
'ae86':('Toyota','AE86','Sprinter Trueno',0,['1.6 four','128 bhp',N,N,N,N]),
'golfgti1':('Volkswagen','Golf GTI','Golf GTI Mk1',2,['1.6 four','108 bhp',N,'110 mph',N,N]),
'sportquattro':('Audi','Sport quattro',None,2,['2.1 turbo five','302 bhp','4.8 sec',N,N,'214']),
'celicagt4':('Toyota','Celica GT-Four',None,2,['2.0 turbo four','239 bhp','6.1 sec','153 mph','£29,235',N]),
'escortrst':('Ford','RS Turbo','Escort RS Turbo',0,['1.6 turbo four','132 bhp',N,'125 mph',N,N]),
'merc500e':('Mercedes','500E',None,0,['5.0 V8','322 bhp',N,'155 mph',N,'10,479']),
'ro80':('NSU','Ro80',None,0,['Twin-rotor Wankel','113 bhp',N,'112 mph',N,'37,402']),
'trabant':('Trabant','601',None,0,['594cc two-stroke','26 bhp',N,'62 mph',N,'2,818,547']),
'smart':('Smart','ForTwo',None,0,[N,N,N,N,N,N]),
'w123':('Mercedes','W123',None,0,[N,N,N,N,N,N]),
'karmannghia':('Volkswagen','Karmann Ghia',None,2,['Flat-four',N,N,N,N,N]),
'p914':('Porsche','914/6',None,0,['2.0 flat-six','108 bhp','8.7 sec','125 mph',N,'3,338']),
'avengertiger':('Hillman','Avenger Tiger',None,2,['1.5 four',N,N,N,N,N]),
'morris1300':('Morris','1300','1300 Automatic',0,['1.3 four',N,N,N,N,N]),
'spitfire1500':('Triumph','Spitfire 1500',None,2,['1.5 four','71 bhp','13.2 sec','100 mph',N,N]),
'sunbeamlotus':('Talbot','Sunbeam Lotus',None,2,['2.2 four','150 bhp',N,N,'£6,900','2,308']),
'rapier':('Sunbeam','Rapier',None,0,['1.7 four',N,N,N,N,N]),
'maxi':('Austin','Maxi',None,0,[N,N,N,N,N,N]),
'phaeton':('Volkswagen','Phaeton','Phaeton W12',0,['6.0 W12','414 bhp','5.9 sec','155 mph','£68,260',N]),
'granada1':('Ford','Granada','Granada Mk1 3.0',0,['3.0 V6','138 bhp',N,N,N,N]),
'granada2est':('Ford','Granada','Granada Estate',0,['2.8 V6',N,N,N,N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentyseven/img/';os.makedirs(out,exist_ok=True);D='29 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(27)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentyseven/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
