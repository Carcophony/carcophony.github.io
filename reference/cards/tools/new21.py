# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/site')
N='Not known'
C={ # 21 Dec 2026
'370znismo':('Nissan','370Z Nismo',None,2,['3.7 V6','339 bhp','5.2 sec','155 mph',N,N]),
'675lt':('McLaren','675LT',None,0,['3.8 twin-turbo V8','666 bhp','2.9 sec','205 mph','£259,500','500']),
'a2':('Audi','A2',None,0,['1.4 four','74 bhp','12.0 sec','107 mph',N,'176,377']),
'aventador':('Lamborghini','Aventador',None,0,['6.5 V12','691 bhp','2.9 sec','217 mph',N,N]),
'cayman987':('Porsche','Cayman S','Cayman S (987)',2,['3.4 flat-six','291 bhp','5.1 sec','171 mph',N,N]),
'elise2':('Lotus','Elise','Elise S2',0,['1.8 four','120 bhp','5.9 sec','124 mph',N,N]),
'f8':('Ferrari','F8 Tributo',None,1,['3.9 twin-turbo V8','710 bhp','2.9 sec','211 mph',N,N]),
'gt500':('Shelby','GT500','Mustang GT500',0,['7.0 V8','355 bhp',N,N,N,N]),
'isuzu117':('Isuzu','117 Coupé',None,1,['1.6 twin-cam','120 bhp',N,'118 mph',N,'86,192']),
'lc500':('Lexus','LC 500',None,0,['5.0 V8','471 bhp','4.4 sec','168 mph',N,N]),
'murcielago':('Lamborghini','Murciélago',None,0,['6.2 V12','572 bhp','3.8 sec','205 mph',N,'4,099']),
'p924':('Porsche','924',None,0,['2.0 four','125 bhp','9.6 sec','126 mph',N,N]),
'p996':('Porsche','911','911 (996)',0,['3.4 flat-six','296 bhp','5.2 sec','174 mph',N,N]),
'r30':('Renault','30','30 TS',0,['2.7 V6','129 bhp','11.6 sec','115 mph',N,N]),
'r8':('Audi','R8','R8 V8',0,['4.2 V8','414 bhp','4.6 sec','187 mph',N,N]),
'sc430':('Lexus','SC 430',None,0,['4.3 V8','282 bhp','6.4 sec','155 mph',N,N]),
'scirocco3':('Volkswagen','Scirocco','Scirocco Mk3',0,['2.0 turbo four','197 bhp','7.1 sec','147 mph',N,N]),
'sf90':('Ferrari','SF90','SF90 Stradale',0,['4.0 V8 hybrid','986 bhp','2.5 sec','211 mph',N,N]),
'sp2':('Volkswagen','SP2',None,0,['1.7 flat-four','75 bhp','16 sec','100 mph',N,'10,205']),
'speed12':('TVR','Speed 12',None,2,['7.7 V12','800 bhp','2.9 sec','240 mph','Never sold','3']),
'testarossa':('Ferrari','Testarossa',None,0,['4.9 flat-12','385 bhp','5.2 sec','180 mph',N,'7,177']),
'ttmk1':('Audi','TT','TT Mk1 225',0,['1.8 turbo four','222 bhp','6.4 sec','151 mph',N,N]),
'vanquishzagato':('Aston Martin','Vanquish Zagato',None,2,['6.0 V12','592 bhp','3.5 sec','201 mph',N,'99']),
'veyron':('Bugatti','Veyron','Veyron 16.4',0,['8.0 quad-turbo W16','987 bhp','2.5 sec','253 mph','£850,000','450']),
'volvo242gt':('Volvo','242 GT',None,1,['2.1 four','123 bhp',N,N,N,N]),
'volvo262':('Volvo','262C','262C Bertone',0,['2.7 V6','140 bhp','10.6 sec','112 mph',N,'6,622']),
'volvo480':('Volvo','480','480 Turbo',0,['1.7 turbo four','118 bhp','8.6 sec','124 mph',N,'76,375'])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentyone/img/';os.makedirs(out,exist_ok=True);D='21 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(20)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentyone/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
