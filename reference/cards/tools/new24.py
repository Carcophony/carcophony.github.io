# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/site')
N='Not known'
C={ # 22 Dec 2026 afternoon
'alpinab9':('Alpina','B9 3.5',None,0,['3.5 straight-six','241 bhp','6.6 sec','149 mph',N,'500']),
'csl':('BMW','3.0 CSL',None,0,['3.2 straight-six','206 bhp','6.8 sec','136 mph','£6,399','1,265']),
'z8':('BMW','Z8',None,0,['4.9 V8','394 bhp','4.7 sec','155 mph','£80,000','5,703']),
'e24':('BMW','6 Series','635CSi (E24)',2,['3.4 straight-six','215 bhp','7.4 sec','139 mph',N,'86,216']),
'm5e39':('BMW','M5','M5 (E39)',0,['4.9 V8','394 bhp','4.8 sec','155 mph',N,'20,482']),
'cygnet':('Aston Martin','Cygnet',None,0,['1.3 four','97 bhp','11.8 sec','106 mph','£30,995',N]),
'skyr32':('Nissan','GT-R R32',None,2,['2.6 twin-turbo six','276 bhp','5.6 sec','155 mph',N,'43,934']),
'hakosuka':('Nissan','Hakosuka','Hakosuka GT-R',0,['2.0 twin-cam six','158 bhp',N,'124 mph',N,'1,945']),
'kenmeri':('Nissan','Kenmeri','Kenmeri GT-R',0,['2.0 twin-cam six','158 bhp',N,'124 mph',N,'197']),
'skyr33':('Nissan','GT-R R33',None,2,['2.6 twin-turbo six','276 bhp',N,'155 mph',N,'16,520']),
'skyr34':('Nissan','GT-R R34',None,2,['2.6 twin-turbo six','276 bhp',N,'155 mph',N,'11,578']),
'cosmo':('Mazda','Cosmo','Cosmo Sport',0,['982cc twin-rotor','108 bhp',N,'115 mph',N,'1,176']),
'stelvio':('Autech','Stelvio','Stelvio AZ1',0,['3.0 twin-turbo V6','276 bhp',N,'150 mph',N,'104']),
'prius5':('Toyota','Prius',None,0,['2.0 hybrid','220 bhp','6.8 sec',N,N,N]),
'micrar':('Nissan','Micra R',None,2,['2.0 four','265 bhp','4.9 sec','149 mph','Never sold','1']),
'micra350sr':('Nissan','Micra 350SR',None,2,['3.5 V6','300 bhp',N,N,'Never sold','1']),
'marchnismo':('Nissan','March Nismo','March Nismo S',2,['1.5 four','114 bhp',N,N,N,N]),
'starletgt':('Toyota','Starlet GT','Starlet GT Turbo',2,['1.3 turbo four','133 bhp',N,N,N,N]),
'sunnygtir':('Nissan','Sunny GTI-R',None,2,['2.0 turbo four','217 bhp',N,N,N,N]),
'bellett':('Isuzu','Bellett GT-R',None,2,['1.6 twin-cam','118 bhp',N,'118 mph',N,'About 1,400']),
'stinger':('Kia','Stinger','Stinger 3.3 V6',0,['3.3 twin-turbo V6','365 bhp','4.7 sec','168 mph','£40,495',N]),
'p309gti':('Peugeot','309 GTi',None,0,['1.9 four','128 bhp','7.8 sec','127 mph',N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentythree/img/';os.makedirs(out,exist_ok=True);D='22 Dec 2026 b'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(20)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentythree/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
