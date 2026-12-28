# 28 Dec 2026: 54 cars. Run from car-library-private (full-size card pictures there), then copy master/index.html to the site and run tools/publish.py for the small copies.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 28 Dec 2026
'renault4':('Renault','4',None,0,['845cc four','34 bhp',N,'71 mph',N,'8,135,424']),
'accobra':('AC','Cobra 427',None,2,['7.0 V8','425 bhp','4.2 sec','164 mph',N,'About 350']),
'healey3000':('Austin-Healey','3000',None,0,['2.9 straight-six','150 bhp','9.8 sec','121 mph',N,'42,926']),
'ladariva':('Lada','Riva',None,0,['1.5 four','74 bhp',N,'93 mph',N,N]),
'lancia037':('Lancia','037','037 Stradale',0,['Supercharged 2.0','205 bhp',N,'137 mph',N,'About 200']),
'sp3':('Ferrari','Daytona SP3',None,2,['6.5 V12','829 bhp','2.9 sec','211 mph','£1.7m','599']),
'f12cilindri':('Ferrari','12Cilindri',None,0,['6.5 V12','819 bhp','2.9 sec','211 mph','£336,500',N]),
'f575m':('Ferrari','575M','575M Maranello',0,['5.7 V12','508 bhp','4.2 sec','202 mph','£154,350','2,064']),
'f612':('Ferrari','612','612 Scaglietti',0,['5.7 V12','533 bhp','4.2 sec','199 mph','£170,500','About 3,000']),
'f365gtc4':('Ferrari','365 GTC/4',None,1,['4.4 V12','335 bhp','6.2 sec','162 mph',N,'505']),
'f250lusso':('Ferrari','250 Lusso','250 GT Lusso',1,['3.0 V12','240 bhp','7.0 sec','150 mph',N,'About 350']),
'f456gt':('Ferrari','456 GT',None,0,['5.5 V12','436 bhp','5.1 sec','188 mph','£145,999','1,548']),
'f348':('Ferrari','348',None,0,['3.4 V8','300 bhp','5.6 sec','171 mph',N,'8,844']),
'kitt':('Pontiac','KITT','Trans Am KITT',0,['5.0 V8','165 bhp',N,N,N,N]),
'bandit':('Pontiac','Trans Am','Trans Am Bandit',2,['6.6 V8','200 bhp',N,N,N,N]),
'mustang67':('Ford','Mustang','Mustang 1967',0,['4.7 V8','225 bhp',N,N,N,'472,121']),
'corvette63':('Chevrolet','Sting Ray',None,2,['5.4 V8',N,N,N,N,'10,594']),
'charger69':('Dodge','Charger','Charger R/T',0,['7.2 V8','375 bhp',N,N,N,N]),
'camaro69':('Chevrolet','Camaro Z/28',None,2,['5.0 V8','290 bhp',N,N,N,'20,302']),
'eldorado59':('Cadillac','Eldorado','Eldorado Biarritz',0,['6.4 V8','345 bhp',N,N,N,'1,320']),
'wrangler':('Jeep','Wrangler',None,0,['3.6 V6','281 bhp',N,N,N,N]),
'pacer':('AMC','Pacer',None,0,['4.2 straight-six',N,N,N,N,'About 280,000']),
'gremlin':('AMC','Gremlin',None,0,['3.8 straight-six',N,N,N,N,'671,475']),
'morrisminor':('Morris','Minor','Minor 1000',0,['1.1 four','48 bhp',N,'77 mph',N,'Over 1.6m']),
'teslas':('Tesla','Model S','Model S Plaid',0,['Tri-motor electric','1,006 bhp','2.1 sec','200 mph',N,N]),
'daf55':('DAF','55 Marathon',None,2,['1.1 four','63 bhp',N,'96 mph',N,N]),
'bluebirdt12':('Nissan','Bluebird','Bluebird Turbo',0,['1.8 turbo four','133 bhp',N,N,N,N]),
'cooperss':('Morris','Cooper S','Mini Cooper S',0,['1.3 four','76 bhp','10.9 sec','96 mph',N,N]),
'vx220':('Vauxhall','VX220',None,0,['2.2 four','145 bhp','5.6 sec','136 mph','£22,995','About 7,000']),
'chevettehs':('Vauxhall','Chevette HS',None,2,['2.3 four','135 bhp','8.5 sec','115 mph',N,'About 400']),
'novagsi':('Vauxhall','Nova GSi',None,2,['1.6 four','100 bhp',N,N,N,N]),
'cavaliergsi':('Vauxhall','Cavalier GSi',None,2,['2.0 four','150 bhp','8.0 sec','134 mph',N,N]),
'monarovxr':('Vauxhall','Monaro VXR',None,2,['5.7 V8',N,'5.4 sec',N,N,N]),
'gto3000':('Mitsubishi','3000GT',None,0,['3.0 twin-turbo V6','282 bhp','5.8 sec','155 mph',N,N]),
'i8':('BMW','i8',None,0,['Hybrid 1.5 three','357 bhp','4.4 sec','155 mph','£99,845','20,465']),
'db9':('Aston Martin','DB9',None,0,['5.9 V12','450 bhp','4.9 sec','186 mph',N,'About 16,500']),
'supramk4':('Toyota','Supra Mk4',None,2,['3.0 twin-turbo six','326 bhp','4.6 sec','155 mph',N,N]),
'z300zx':('Nissan','300ZX',None,0,['3.0 twin-turbo V6','280 bhp',N,'155 mph',N,N]),
's2000':('Honda','S2000',None,0,['2.0 four','237 bhp','6.2 sec','150 mph',N,'About 110,000']),
'caterham7':('Caterham','Seven',None,0,['Various fours',N,N,N,N,N]),
'chimaera':('TVR','Chimaera',None,0,['4.0 V8','240 bhp','5.2 sec','152 mph',N,'Over 5,000']),
'cerbera':('TVR','Cerbera',None,0,['4.2 V8','360 bhp','4.2 sec','185 mph',N,'About 1,500']),
'giuliagta':('Alfa Romeo','Sprint GT','Giulia Sprint GT',2,['1.6 four','105 bhp',N,'112 mph',N,N]),
'corvettec3':('Chevrolet','Corvette C3',None,0,['5.7 V8',N,N,N,N,N]),
'corvettec8':('Chevrolet','Corvette Z06',None,2,['5.5 V8','670 bhp','2.6 sec','195 mph',N,N]),
'espada':('Lamborghini','Espada',None,0,['3.9 V12','325 bhp','6.5 sec','155 mph',N,'1,217']),
'urraco':('Lamborghini','Urraco',None,0,['2.5 V8','217 bhp',N,N,N,'About 790']),
'bora':('Maserati','Bora',None,0,['4.7 V8','310 bhp','6.5 sec','174 mph',N,'About 570']),
'ghibli67':('Maserati','Ghibli','Ghibli 1967',0,['4.7 V8','330 bhp',N,'154 mph',N,'About 1,300']),
'nevera':('Rimac','Nevera',None,0,['Four electric motors','1,888 bhp','1.9 sec','256 mph',N,'About 150']),
't50':('Gordon Murray','T.50',None,0,['3.9 V12','654 bhp',N,N,'£2.36m','100']),
'agerars':('Koenigsegg','Agera RS',None,0,['5.0 twin-turbo V8','1,160 bhp','2.8 sec','278 mph',N,'25']),
'dtype':('Jaguar','D-Type',None,0,['3.4 straight-six','250 bhp',N,N,N,N]),
'huracan':('Lamborghini','Huracán',None,0,['5.2 V10','631 bhp','3.2 sec','202 mph',N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentysix/img/';os.makedirs(out,exist_ok=True);D='28 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(26)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentysix/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
