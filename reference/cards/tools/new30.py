# 1 Jan 2027: 23 cars. Run from car-library-private, then copy master/index.html to the site and run tools/publish.py.
# 21 December 2026: 27 cars. The library now picks the colour: each card uses the library's master colour file exactly (library/colours.json). No painting here.
import os,json,re,random,hashlib
import numpy as np
from PIL import Image
os.chdir('/home/claude/car-library-private')
N='Not known'
C={ # 1 Jan 2027
'lexusisf':('Lexus','IS F',None,0,['5.0 V8','417 bhp','4.8 sec','168 mph',N,N]),
'gr86':('Toyota','GR86',None,0,['2.4 flat-four','231 bhp','6.3 sec','140 mph',N,N]),
'gryaris':('Toyota','GR Yaris',None,2,['1.6 turbo three','257 bhp','5.5 sec','143 mph',N,N]),
'leaf2':('Nissan','Leaf','Leaf (2nd gen)',0,['Electric motor','148 bhp','7.9 sec','89 mph',N,N]),
'svx':('Subaru','SVX',None,0,['3.3 flat-six',N,N,N,N,N]),
'impreza22b':('Subaru','22B','Impreza 22B STi',0,['2.2 turbo flat-four','276 bhp',N,N,N,'424']),
'pajeroevo':('Mitsubishi','Pajero','Pajero Evolution',0,['3.5 V6','276 bhp',N,N,N,N]),
'prelude3':('Honda','Prelude','Prelude (3rd gen)',0,[N,N,N,N,N,N]),
'integradc2':('Honda','Integra','Integra Type R',0,['1.8 four','187 bhp',N,N,N,N]),
'civicek9':('Honda','Civic EK9','Civic EK9 Type R',2,['1.6 four','182 bhp',N,N,N,N]),
'celicast185up':('Toyota','Celica ST185','ST185 lights up',2,['2.0 turbo four',N,N,N,N,N]),
'celicast185':('Toyota','Celica ST185','Celica ST185',2,['2.0 turbo four',N,N,N,N,N]),
'supramk3':('Toyota','Supra Mk3','Supra Mk3 (A70)',2,[N,N,N,N,N,N]),
'evo9':('Mitsubishi','Evo IX','Lancer Evo IX',0,['2.0 turbo four',N,N,N,N,N]),
'starion':('Mitsubishi','Starion',None,0,[N,N,N,N,N,N]),
'silvias13':('Nissan','Silvia','Silvia (S13)',0,[N,N,N,N,N,N]),
'legacyrs':('Subaru','Legacy','Legacy RS',0,['2.0 turbo flat-four',N,N,N,N,N]),
'cappuccino':('Suzuki','Cappuccino',None,0,['657cc turbo three','63 bhp',N,N,N,N]),
'copen':('Daihatsu','Copen',None,0,['659cc turbo four',N,N,N,N,N]),
'accord3':('Honda','Accord','Accord (3rd gen)',0,[N,N,N,N,N,N]),
'sj413':('Suzuki','SJ413',None,0,['1.3 four',N,N,N,N,N]),
'xfrsport':('Jaguar','XFR-S',None,0,['Supercharged 5.0','542 bhp','4.6 sec','186 mph',N,N]),
'xjrs':('Jaguar','XJR-S',None,0,[N,N,N,N,N,N])}
L=json.load(open('library/colours.json'))['cars']
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
out='reference/cards/thirty/img/';os.makedirs(out,exist_ok=True);D='1 Jan 2027'
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img'] not in C];random.seed(30)
for k,(mk,nm,full,two,f) in C.items():
    m=L[k]['master'];im=Image.open('library/heads/'+m['file']).convert('RGBA');im=im.crop(trim(im));w=out+k+'.webp';im.save(w,quality=94)
    o={'mk':mk,'nm':nm,'two':two,'img':k,'v':hashlib.md5(open(w,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(m['hex']),'f':f,'d':'../thirty/img/','new':D}
    if full:o['full']=full
    for _ in range(400):
        n=random.randrange(3,len(cars)-1)
        if mk not in(cars[n-1]['mk'],cars[n]['mk']) and D not in(cars[n-1].get('new'),cars[n].get('new')):break
    cars.insert(n,o)
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='/home/claude/site/reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t));print(len(cars))
