# House-colour painter for the image tools (Python copy of library/painter.js).
# The *_house*.png files were retired on 20 Dec 2026, so pictures are now painted on the spot:
#   from house_paint import car_image;  car_image('p1800','white')  /  car_image('p1800','master')
import json, os
import numpy as np
from PIL import Image
LIB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','library')
D=json.load(open(os.path.join(LIB,'colours.json')))
def _hsv1(r,g,b):
    mx,mn=max(r,g,b),min(r,g,b); d=mx-mn+1e-9
    h=(4+(r-g)/d)/6 if mx==b else (2+(b-r)/d)/6 if mx==g else (((g-b)/d/6)%1)
    return h%1,((mx-mn)/(mx+1e-9) if mx>0 else 0),mx
def car_image(key,colour):
    """colour: a house colour name, a #hex code, 'master' or 'blue-original'."""
    c=D['cars'][key]; load=lambda *p: Image.open(os.path.join(LIB,*p))
    if colour=='blue-original': return load('heads',c['blue']).convert('RGBA')
    if colour=='master': return load('heads',c['master']['file']).convert('RGBA')
    hx=D['house'].get(colour,colour); tr,tg,tb=[int(hx[i:i+2],16)/255 for i in (1,3,5)]
    th,ts,tv=_hsv1(tr,tg,tb)
    if ts<0.05: th=0.6
    im=load('heads',c['blue']).convert('RGBA'); a=np.asarray(im).astype(float)
    m=load('maps',c['map']).convert('RGB').resize(im.size); w=np.asarray(m)[:,:,0:1]/255.0
    rgb=a[:,:,:3]/255; v=rgb.max(2); s=np.where(v>0,(v-rgb.min(2))/(v+1e-9),0)
    ns=np.clip(ts*s/c['rs'],0,1); nv=np.clip(tv*(v/c['rv'])**0.6 if tv>0.8 else tv*v/c['rv'],0,1)
    i=int(th*6)%6; f=th*6-int(th*6); p=nv*(1-ns); q=nv*(1-f*ns); t=nv*(1-(1-f)*ns)
    n=np.stack([(nv,t,p),(q,nv,p),(p,nv,t),(p,q,nv),(t,p,nv),(nv,p,q)][i],2)
    a[:,:,:3]=np.round((rgb*(1-w)+n*w)*255)
    return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
