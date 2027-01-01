# 31 Dec 2026: 22 cars. Run from car-library-private, then copy master/index.html to the site and run tools/publish.py.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 31 Dec 2026
'p968cs':('Porsche','968 CS','968 Club Sport',2,['3.0 four','240 bhp',N,N,'£28,975','1,923']),
'rover800':('Rover','800','800 Mk1',0,[N,N,N,N,N,N]),
'rover200r8':('Rover','200','200 (R8)',0,[N,N,N,N,N,N]),
'rover75':('Rover','75',None,0,[N,N,N,N,N,N]),
'mgzt':('MG','ZT',None,0,[N,N,N,N,N,N]),
'xjrx308':('Jaguar','XJR','XJR (X308)',0,['Supercharged 4.0','370 bhp',N,'155 mph',N,N]),
'xtype':('Jaguar','X-Type',None,0,[N,N,N,N,N,N]),
'xjr15':('Jaguar','XJR-15',None,0,['6.0 V12','450 bhp','3.9 sec','191 mph','£500,000','53']),
'xj40':('Jaguar','XJ40','XJ6 (XJ40)',0,[N,N,N,N,N,N]),
'xk8':('Jaguar','XK8',None,0,['4.0 V8','290 bhp',N,'155 mph',N,N]),
'rrp38':('Range Rover','P38',None,0,[N,N,N,N,N,N]),
'rrl322':('Range Rover','L322',None,0,['4.4 V8 diesel','309 bhp','7.8 sec','130 mph',N,'293,494']),
'silverspirit':('Rolls-Royce','Silver Spirit',None,2,['6.75 V8','Adequate',N,N,N,N]),
'turbor':('Bentley','Turbo R',None,0,['6.75 turbo V8',N,N,N,N,N]),
'urus':('Lamborghini','Urus',None,0,['4.0 twin-turbo V8','641 bhp','3.6 sec','190 mph','£164,950',N]),
'mgzr':('MG','ZR',None,0,[N,N,N,N,N,N]),
'virage':('Aston Martin','Virage',None,0,['5.3 V8','330 bhp',N,N,N,N]),
'fiestarst':('Ford','RS Turbo','Fiesta RS Turbo',0,['1.6 turbo four','133 bhp',N,N,N,N]),
'atom':('Ariel','Atom',None,0,[N,N,N,N,N,N]),
'disco1':('Land Rover','Discovery','Discovery 1',0,[N,N,N,N,N,N]),
'noblem12':('Noble','M12','M12 GTO-3R',0,['3.0 twin-turbo V6','352 bhp','3.7 sec','170 mph','£52,500',N]),
'orionghia':('Ford','Orion','Orion 1.6 Ghia',0,['1.6 four',N,N,N,N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/twentynine/img/';os.makedirs(out,exist_ok=True);D='31 Dec 2026'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(29)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../twentynine/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
