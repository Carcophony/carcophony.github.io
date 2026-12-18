import re,json,hashlib,random
from PIL import Image
src=open('reference/cards/tools/new18.py').read();i=src.index("P={");j=src.index("\ndef trim");ns={};exec(src[i:j],ns);P={**ns['P'],'griffith':('#5b1c86',{})}
N='Not known'
C={ # key: make, name, full, split, six facts
'aero8':('Morgan','Aero 8',None,0,['4.4 V8','286 bhp','4.8 sec','160 mph','£49,950',N]),
'mgxpowersv':('MG','XPower SV',None,2,['4.6 V8','320 bhp','5.3 sec','165 mph','£65,000',N]),
'wiesmann':('Wiesmann','GT MF5',None,2,['5.0 V10','500 bhp','3.9 sec','193 mph','€178,900','About 56']),
'bristol411':('Bristol','411','411 Series 3',0,['6.3 V8','335 bhp','7.0 sec','138 mph',N,'287']),
'beaufighter':('Bristol','Beaufighter',None,0,['5.9 turbo V8','Adequate','5.9 sec','150 mph','£37,999',N]),
'civicfk2':('Honda','Civic Type R',None,0,['2.0 turbo four','306 bhp','5.7 sec','167 mph','£29,995',N]),
'evora':('Lotus','Evora',None,0,['3.5 V6','276 bhp','4.9 sec','162 mph','£47,500',N]),
'manta400':('Opel','Manta 400',None,2,['2.4 sixteen-valve','144 bhp','7.5 sec','130 mph',N,'245']),
'z3mcoupe':('BMW','Z3 M','Z3 M Coupe',0,['3.2 straight-six','321 bhp','4.9 sec','155 mph','£40,595','6,291']),
'rs2':('Audi','RS2','RS2 Avant',0,['2.2 turbo five','311 bhp','4.8 sec','163 mph','£45,705','2,891']),
'm3e46':('BMW','M3','M3 (E46)',0,['3.2 straight-six','338 bhp','4.8 sec','155 mph','£38,500',N]),
'diablo':('Lamborghini','Diablo',None,0,['5.7 V12','485 bhp','4.5 sec','202 mph',N,'2,884']),
'corrado':('Volkswagen','Corrado','Corrado VR6',0,['2.9 VR6','187 bhp','6.4 sec','146 mph','£19,895','97,521']),
'240z':('Datsun','240Z',None,0,['2.4 straight-six','151 bhp','8.0 sec','125 mph','£2,288',N]),
'm2cs':('BMW','M2 CS',None,0,['3.0 twin-turbo six','444 bhp','4.2 sec','174 mph','£75,320','2,200']),
'griffith':('TVR','Griffith','Griffith 500 SE',0,['5.0 V8','340 bhp','4.1 sec','169 mph',N,'100']),
'cliov6':('Renault','Clio V6',None,2,['3.0 V6','227 bhp','6.2 sec','146 mph','£26,675','1,513']),
'clkdtm':('Mercedes','CLK DTM',None,2,['5.4 blown V8','574 bhp','3.9 sec','199 mph','£180,000','100']),
'vanquish':('Aston Martin','Vanquish',None,0,['5.9 V12','460 bhp','4.8 sec','190 mph','£158,000',N]),
'facel':('Facel Vega','HK500',None,0,['6.3 V8','360 bhp','8.4 sec','147 mph','£4,739','490']),
'2002turbo':('BMW','2002 Turbo',None,1,['2.0 turbo four','170 bhp','6.9 sec','130 mph','18,720 marks','1,672']),
'daimlersov':('Daimler','Sovereign',None,0,['4.2 straight-six',N,'8.8 sec','124 mph',N,'11,620']),
'thesis':('Lancia','Thesis',None,0,['3.0 V6','212 bhp','8.9 sec','145 mph',N,'16,000']),
'roverp6':('Rover','P6','P6 3500 V8',0,['3.5 V8','144 bhp','9.5 sec','117 mph','£1,801','81,057']),
'marcos':('Marcos','Martina',None,0,['2.8 V6',N,N,N,N,N]),
'astravxr':('Vauxhall','Astra VXR',None,2,['2.0 turbo four','237 bhp','6.2 sec','152 mph','£18,995',N]),
'z1':('BMW','Z1',None,0,['2.5 straight-six','168 bhp','7.9 sec','140 mph','£36,925','8,000'])}
assert set(C)==set(P)
rgb=lambda h:[int(h[i:i+2],16) for i in(1,3,5)];hx=lambda c:'#%02x%02x%02x'%tuple(max(0,min(255,round(x))) for x in c);mix=lambda c,w:[x+(255-x)*w for x in c]
def tones(h):
    c=rgb(h);l=(.3*c[0]+.59*c[1]+.11*c[2])/255
    return dict(p=hx([x*.92 for x in c]),hi=hx([x*.96 for x in mix(c,.7 if l>.55 else .42)]),lo=hx([x*(.71 if l>.55 else .48) for x in c]),ink='#15171b' if l>.55 else '#fff')
p='reference/cards/master/index.html';t=open(p).read()
i=t.index('const CARS=[')+len('const CARS=[');j=t.index('\n];',i) if '\n];' in t[i:] else t.index(']',t.rindex('"img"'))
rows=[r.rstrip(',') for r in t[i:t.index('];',i)].strip().split('\n')];cars=[json.loads(r) for r in rows];print(len(cars))
cars=[c for c in cars if c['img'] not in C];random.seed(18)
for k in C:
    mk,nm,full,two,f=C[k];b=open(f'reference/cards/eighteen/img/{k}.webp','rb').read();w,h=Image.open(f'reference/cards/eighteen/img/{k}.webp').size
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(b).hexdigest()[:8],'w':w,'h':h,**tones(P[k][0]),'f':f,'d':'../eighteen/img/','new':'18 Dec 2026'}
    if full:o['full']=full
    for _ in range(200): # mixed in, never next to the same make
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and not cars[n-1].get('new')=='18 Dec 2026' and not cars[n].get('new')=='18 Dec 2026':break
    cars.insert(n,o)
for c in cars:
    if c['img']=='allegro':c['full']='Allegro Estate'
e=t.index('];',i);t=t[:i]+'\n '+',\n '.join(json.dumps(c,ensure_ascii=False) for c in cars)+t[e:]
t=re.sub(r'All \d+ cards',f'All {len(cars)} cards',t);open(p,'w').write(t);print(len(cars))
p='reference/index.html';t=open(p).read();assert 'The master set (126 cards)' in t;open(p,'w').write(t.replace('The master set (126 cards)',f'The master set ({len(cars)} cards)'))
