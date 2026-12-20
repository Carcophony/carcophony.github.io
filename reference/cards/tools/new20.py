# 20 December 2026: 22 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/site')
N='Not known'
C={ # key: make, name, full name, how the name splits, six facts
'reliantregal':('Reliant','Regal','Regal Supervan',0,['701cc four','29 bhp',N,'70 mph','£437','110,000']),
'fiat131abarth':('Fiat','131 Abarth',None,1,['2.0 sixteen-valve','138 bhp','7.7 sec','119 mph','9m lire','400']),
'fiat132':('Fiat','132','132 2000',0,['2.0 twin-cam','112 bhp','10.0 sec','105 mph','£4,425',N]),
'x19':('Fiat','X1/9','X1/9 1500',0,['1.5 four','85 bhp','10.8 sec','110 mph','£5,323','180,000']),
'alfasz':('Alfa Romeo','SZ',None,0,['3.0 V6','207 bhp','6.9 sec','152 mph','£40,000','1,036']),
'montreal':('Alfa Romeo','Montreal',None,0,['2.6 V8','200 bhp','7.6 sec','137 mph','£5,077','3,925']),
'ghibli2':('Maserati','Ghibli','Ghibli II',0,['2.8 twin-turbo V6','284 bhp','5.8 sec','161 mph',N,'About 2,300']),
'gwagen':('Mercedes','G-Wagen','280 GE G-Wagen',0,['2.8 straight-six','154 bhp',N,'96 mph',N,N]),
'landcruiser80':('Toyota','Land Cruiser','Land Cruiser 80',1,['4.2 turbo diesel','165 bhp','15.2 sec','103 mph',N,N]),
'ami6club':('Citroën','Ami 6','Ami 6 Club Break',0,['602cc flat-twin','35 bhp',N,'75 mph',N,'1,039,384']),
'p1800':('Volvo','P1800',None,0,['1.8 four','100 bhp','13.2 sec','104 mph','£1,836','39,414']),
'cortina2':('Ford','Cortina Mk2',None,2,['1.6 four','88 bhp','12.5 sec','98 mph',N,'1,159,389']),
'cortina3':('Ford','Cortina Mk3',None,2,['2.0 four','98 bhp','10.6 sec','105 mph',N,'1,126,559']),
'blenheim':('Bristol','Blenheim','Blenheim 3',0,['5.9 V8','Adequate','6.3 sec','150 mph','Not known',N]),
'cavaliersri':('Vauxhall','Cavalier SRi',None,2,['1.8 four','115 bhp','8.5 sec','114 mph',N,N]),
'r11turbo':('Renault','11 Turbo',None,1,['1.4 turbo four','104 bhp',N,'116 mph',N,N]),
'bxgti':('Citroën','BX GTi',None,0,['1.9 four','125 bhp','8.8 sec','123 mph',N,N]),
'bentayga':('Bentley','Bentayga',None,0,['6.0 twin-turbo W12','600 bhp','4.0 sec','187 mph','£160,200',N]),
'noblem400':('Noble','M400',None,0,['3.0 twin-turbo V6','425 bhp','3.5 sec','185 mph','£61,995','75']),
'tuscan':('TVR','Tuscan',None,0,['4.0 straight-six','360 bhp','4.2 sec','180 mph','£39,775','1,677']),
'930':('Porsche','930','930 Turbo',0,['3.3 turbo flat-six','300 bhp','5.4 sec','160 mph',N,'18,770']),
'blackcab':('London','Black Cab','Black Cab (TXII)',1,['2.4 turbo diesel','88 bhp','17.4 sec',N,N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twenty/img/';os.makedirs(out,exist_ok=True);D='20 Dec 2026 b'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(20)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twenty/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
