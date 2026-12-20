# 20 December 2026: Renault Vel Satis, in the bluey-grey EB asked for. Same method as new18.py; also saves the library colour file so the two agree.
import os; os.chdir('/home/claude/site')
src=open('reference/cards/tools/new18.py').read().split("if __name__")[0]; exec(src)
import hashlib,json,re
k,c='velsatis','#728cab'
paint(k,c,con=1.15); im=Image.open(f'/tmp/p_{k}.png').convert('RGBA'); im.save(f'library/heads/{k}_bluegrey.png')
im=im.crop(trim(im)); f=f'reference/cards/nineteen/img/{k}.webp'; im.save(f,quality=94)
add=open('reference/cards/tools/add18.py').read(); exec(add[add.index('rgb=lambda'):add.index("p='reference/cards/master")])
p='reference/cards/master/index.html';t=open(p).read();i=t.index('const CARS=[')+12;e=t.index('];',i)
cars=[x for x in json.loads('['+t[i:e]+']') if x['img']!=k]
n=next(j for j in range(8,len(cars)) if 'Renault' not in(cars[j-1]['mk'],cars[j]['mk']))
cars.insert(n,{'mk':'Renault','nm':'Vel Satis','two':1,'img':k,'v':hashlib.md5(open(f,'rb').read()).hexdigest()[:8],'w':im.width,'h':im.height,**tones(c),'ink':'#fff','f':['3.5 V6','238 bhp','8.0 sec','146 mph','Not known','62,201'],'d':'../nineteen/img/','new':'20 Dec 2026'})
t=t[:i]+'\n '+',\n '.join(json.dumps(x,ensure_ascii=False) for x in cars)+t[e:]
open(p,'w').write(re.sub(r'All \d+ cards',f'All {len(cars)} cards',t))
p='reference/index.html';t=open(p).read();open(p,'w').write(re.sub(r'The master set \(\d+ cards\)',f'The master set ({len(cars)} cards)',t))
print(len(cars),n,cars[n])
