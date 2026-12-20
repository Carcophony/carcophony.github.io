import sys,os;sys.path.insert(0,'/home/claude/work')
from table import *
from PIL import Image
import json
H='/home/claude/carcophony.github.io/library/heads/';O='/home/claude/carcophony.github.io/test/belt/c/';os.makedirs(O,exist_ok=True)
S={};t=0
for k in CARS:
    for c in COLS:
        i=Image.open(f'{H}{k}_house{c}.png').convert('RGBA'); a=i.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); i=i.crop(a)
        w=480;h=round(i.height*w/i.width)
        if h>400: w=round(w*400/h);h=400
        i=i.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA'); f=f'{O}{k}_{c}.webp'; i.save(f,quality=62,method=4,alpha_quality=80); t+=os.path.getsize(f)
        S.setdefault(k,(w,h))
json.dump(S,open('/home/claude/work/size.json','w')); print(t/1e6,'MB')
