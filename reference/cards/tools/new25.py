# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/site')
N='Not known'
C={ # 25 Dec 2026
'venturi':('Venturi','400 GT',None,0,['3.0 twin-turbo V6','400 bhp','4.7 sec','180 mph',N,'About 15']),
'aztek':('Pontiac','Aztek',None,0,['3.4 V6','185 bhp',N,N,N,N]),
'bmaybach':('Mercedes','B-Class Maybach','B Maybach',2,[N,N,N,N,'Never sold','1']),
'deltaevo':('Lancia','Delta Evo',None,2,['2.0 turbo four','207 bhp','5.7 sec','137 mph',N,N]),
'rs1600i':('Ford','RS1600i','Escort RS1600i',0,['1.6 four','113 bhp','8.7 sec','116 mph',N,N]),
'gt40':('Ford','GT40',None,0,['4.7 V8','335 bhp',N,'164 mph',N,'About 105']),
'rx7fd':('Mazda','RX-7','RX-7 (FD)',0,['1.3 twin-turbo rotary','237 bhp','5.3 sec','156 mph',N,N]),
'eb110':('Bugatti','EB110','EB110 GT',0,['3.5 quad-turbo V12','553 bhp','3.4 sec','212 mph',N,N]),
'rs6c6':('Audi','RS6','RS6 Avant (C6)',0,['5.0 twin-turbo V10','572 bhp','4.6 sec','155 mph',N,N]),
'ferrariff':('Ferrari','FF',None,0,['6.3 V12','651 bhp','3.7 sec','208 mph',N,N]),
'giuliaqv':('Alfa Romeo','Giulia QV',None,2,['2.9 twin-turbo V6','503 bhp','3.9 sec','191 mph',N,N]),
'ct5v':('Cadillac','CT5-V',None,0,['6.2 supercharged V8','668 bhp','3.7 sec','200 mph',N,N]),
'c63coupe':('Mercedes','C63','C63 S Coupe',0,['4.0 twin-turbo V8','503 bhp','3.9 sec','180 mph',N,N]),
'cxgti':('Citroën','CX GTi',None,2,['2.4 four','128 bhp',N,'118 mph',N,N]),
'c6':('Citroën','C6',None,0,['3.0 V6','211 bhp',N,N,N,N]),
'r25':('Renault','25',None,0,['2.7 V6',N,N,N,N,N]),
'scorpio2':('Ford','Scorpio','Scorpio 24v',0,['2.9 V6 24v','204 bhp',N,N,N,N]),
'strada130tc':('Fiat','Strada 130TC',None,2,['2.0 twin-cam four','128 bhp','7.9 sec','118 mph',N,N]),
'unoturbo':('Fiat','Uno Turbo',None,2,['1.3 turbo four','104 bhp','8.3 sec','124 mph',N,N]),
'maestroturbo':('MG','Maestro Turbo',None,2,['2.0 turbo four','150 bhp','6.9 sec','129 mph',N,'505']),
'fuegoturbo':('Renault','Fuego Turbo',None,2,['1.6 turbo four','130 bhp',N,N,N,N]),
'alpinegta':('Alpine','GTA','GTA V6 Turbo',0,['2.5 turbo V6','197 bhp',N,'149 mph',N,N]),
's8d3':('Audi','S8','S8 (D3)',0,['5.2 V10','444 bhp','5.1 sec','155 mph',N,N]),
'mantab2gte':('Opel','Manta GT/E','Manta B GT/E',2,['2.0 four','108 bhp',N,'116 mph',N,N]),
'yetilk':('Skoda','Yeti','Yeti 1.8 TSI L&K',0,['1.8 turbo four','158 bhp','8.4 sec','124 mph',N,N]),
'f308gts':('Ferrari','308 GTS',None,2,['2.9 V8','252 bhp','6.5 sec','154 mph',N,N]),
'f355':('Ferrari','F355','F355 Berlinetta',0,['3.5 V8','375 bhp','4.7 sec','183 mph',N,N]),
'f458':('Ferrari','458 Italia',None,2,['4.5 V8','562 bhp','3.4 sec','202 mph',N,N]),
'f250gto':('Ferrari','250 GTO',None,2,['3.0 V12','296 bhp',N,'174 mph',N,'36']),
'f275gtb4':('Ferrari','275 GTB/4',None,2,['3.3 V12','296 bhp',N,'166 mph',N,N]),
'f250california':('Ferrari','California','250 California',0,['3.0 V12','276 bhp',N,N,N,N]),
'f250swb':('Ferrari','250 SWB','250 GT SWB',2,['3.0 V12','276 bhp',N,N,N,N]),
'f360':('Ferrari','360 Modena',None,2,['3.6 V8','394 bhp','4.5 sec','183 mph',N,N]),
'f550':('Ferrari','550','550 Maranello',0,['5.5 V12','478 bhp','4.4 sec','199 mph',N,N]),
'mondialt':('Ferrari','Mondial t',None,2,['3.4 V8','296 bhp',N,'158 mph',N,N]),
'f599':('Ferrari','599 GTB',None,2,['6.0 V12','611 bhp','3.7 sec','205 mph',N,N]),
'f12':('Ferrari','F12','F12berlinetta',0,['6.3 V12','730 bhp','3.1 sec','211 mph',N,N]),
'f488':('Ferrari','488 GTB',None,2,['3.9 twin-turbo V8','661 bhp','3.0 sec','205 mph',N,N]),
'f296':('Ferrari','296 GTB',None,2,['3.0 V6 hybrid','819 bhp','2.9 sec','205 mph',N,N]),
'dino308gt4':('Ferrari','308 GT4','Dino 308 GT4',2,['2.9 V8','247 bhp',N,'154 mph',N,N]),
'zonda':('Pagani','Zonda','Zonda F',0,['7.3 V12','594 bhp','3.6 sec','214 mph',N,'25']),
'jesko':('Koenigsegg','Jesko',None,0,['5.0 twin-turbo V8','1,262 bhp',N,N,N,'125']),
'ftypesvr':('Jaguar','F-Type SVR',None,2,['5.0 supercharged V8','567 bhp','3.5 sec','200 mph',N,N]),
'beetlersi':('Volkswagen','Beetle RSi',None,2,['3.2 VR6','221 bhp',N,N,N,'250']),
'mclarengt':('McLaren','GT',None,0,['4.0 twin-turbo V8','612 bhp','3.1 sec','203 mph',N,N]),
'amggtbs':('Mercedes','AMG GT','GT Black Series',2,['4.0 twin-turbo V8','720 bhp','3.2 sec','202 mph',N,N]),
'fissoremagnum':('Fissore','Magnum','Magnum VIP',0,['2.5 V6','158 bhp',N,N,N,'About 120']),
'ftypep7':('Jaguar','Project 7','F-Type Project 7',2,['5.0 supercharged V8','567 bhp','3.8 sec','186 mph',N,'250']),
'ghost2':('Rolls-Royce','Ghost','Ghost Series II',0,['6.6 twin-turbo V12','563 bhp','4.8 sec','155 mph',N,N]),
'e32750':('BMW','750i E32',None,2,['5.0 V12','296 bhp','7.4 sec','155 mph',N,N]),
'e38750':('BMW','750i E38',None,2,['5.4 V12','322 bhp','6.6 sec','155 mph',N,N]),
'grosser600':('Mercedes','600','600 Grosser',0,['6.3 V8','247 bhp','9.7 sec','127 mph',N,'2,677']),
'sel69':('Mercedes','6.9','450 SEL 6.9',0,['6.9 V8','282 bhp','7.4 sec','140 mph',N,'7,380']),
'slc450':('Mercedes','450 SLC',None,2,['4.5 V8','222 bhp','9.0 sec','134 mph',N,N]),
'g700widestar':('Brabus','G700','G700 Widestar',0,['4.0 twin-turbo V8','690 bhp',N,N,N,N]),
'sl73s':('Brabus','SL 7.3S',None,2,['7.3 V12','518 bhp',N,N,N,N]),
'sl500r129':('Mercedes','SL 500','SL 500 (R129)',2,['5.0 V8','322 bhp','6.3 sec','155 mph',N,N]),
'opelgt':('Opel','GT',None,0,['1.9 four','89 bhp',N,'115 mph',N,'103,463']),
'mantaa':('Opel','Manta A',None,2,['1.9 four','89 bhp',N,N,N,'498,553']),
'senatorb':('Vauxhall','Senator','Senator B 3.0',0,['3.0 straight-six','177 bhp',N,N,N,N]),
'calibra4x4':('Vauxhall','Calibra','Calibra 4x4',0,['2.0 turbo four','201 bhp','6.8 sec','152 mph',N,N]),
'xkrx150':('Jaguar','XKR',None,0,['5.0 supercharged V8','503 bhp','4.6 sec','155 mph',N,N]),
'jagmk2':('Jaguar','Mk2','Mk2 3.8',0,['3.8 straight-six','220 bhp','8.5 sec','125 mph',N,N]),
'jagmk10':('Jaguar','Mk10','Mk10 4.2',0,['4.2 straight-six','265 bhp','9.9 sec','120 mph',N,N]),
'focusrs3':('Ford','Focus RS','Focus RS Mk3',2,['2.3 turbo four','345 bhp','4.7 sec','165 mph',N,N]),
'rx8':('Mazda','RX-8',None,0,['1.3 rotary','228 bhp','6.4 sec','146 mph',N,N]),
'mx6':('Mazda','MX-6','MX-6 2.5i V6',0,['2.5 V6','163 bhp',N,N,N,N]),
'cougar':('Ford','Cougar','Cougar 2.5 V6',0,['2.5 V6','168 bhp','8.1 sec','140 mph',N,N]),
'kadettaero':('Opel','Kadett Aero',None,2,['1.2 four','59 bhp',N,N,N,'1,242']),
'diplomatb':('Opel','Diplomat','Diplomat B V8',0,['5.4 V8','227 bhp',N,'124 mph',N,N]),
'audi100coupe':('Audi','100 Coupé','100 Coupé S',2,['1.9 four','113 bhp',N,'112 mph',N,'30,687']),
'vwcamper':('Volkswagen','Camper','Camper (T1)',0,['1.5 flat-four',N,N,N,N,N]),
'citroengs':('Citroën','GS',None,0,['1.0 flat-four',N,N,N,N,N]),
'r16tx':('Renault','16 TX',None,0,['1.6 four','92 bhp',N,'108 mph',N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentyfour/img/';os.makedirs(out,exist_ok=True);D='25 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(20)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentyfour/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
