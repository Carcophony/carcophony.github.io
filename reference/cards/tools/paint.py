import numpy as np, cv2
from PIL import Image
H='library/heads/'; out='reference/cards/dozen/img/'
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (5,3,1)],np.float32)/255  # bgr
def paint(n,top,bot=None,gl=.9,con=1.0,blue=None):
    b=cv2.imread(f'{H}{blue or n+"_blue"}.png',-1); c=cv2.imread(f'{H}{n}_housebrown.png',-1)
    if c.shape!=b.shape: c=cv2.resize(c,(b.shape[1],b.shape[0]))
    B=b[...,:3].astype(np.float32)/255; C=c[...,:3].astype(np.float32)/255
    h,s,v=cv2.split(cv2.cvtColor(B,cv2.COLOR_BGR2HSV))
    isb=(h>195)&(h<245); d=np.abs(B-C).max(2)
    w=np.clip((s-.10)/.22,0,1)*isb*np.clip((d-.03)/.07,0,1)
    core=(w>.9)&(s>.6)&(v>.4); mv,ms=np.median(v[core]),np.median(s[core])
    y=np.linspace(0,1,B.shape[0],dtype=np.float32)[:,None,None]
    t=rgb(top) if bot is None else rgb(top)*(1-np.clip((y-.42)/.45,0,1))+rgb(bot)*np.clip((y-.42)/.45,0,1)
    L=np.clip(v/mv,0,None)[...,None]
    shade=np.where(L<1,L**con,1.)
    hi=np.clip((L[...,0]-1)/(1/mv-1+1e-6),0,1)*.45+np.clip((ms-s)/ms,0,1)*(v>mv*.8)*gl
    hi=np.clip(hi,0,.92)[...,None]
    o=t*shade; o=o+(1-o)*hi
    r=B*(1-w[...,None])+o*w[...,None]
    if n in('rclass','camargue'):
        q=cv2.split(cv2.cvtColor(r.astype(np.float32),cv2.COLOR_BGR2HSV)); z=(q[0]>190)&(q[0]<250)&(q[1]>.22); r=np.where(z[...,None],r.mean(2,keepdims=True),r)
    im=np.dstack([np.clip(r*255,0,255),b[...,3]]).astype(np.uint8); cv2.imwrite(f'/tmp/p_{n}.png',im)
    Image.open(f'/tmp/p_{n}.png').save(f'{out}{n}.webp',quality=94); print(n,im.shape,round(float(mv),2),round(float(ms),2))
paint('xjs','#154a30',gl=.6)
paint('rclass','#26282d',gl=.55)
paint('sls','#b3b8be',con=1.35)
paint('camargue','#5d3823',gl=.6)
paint('db7','#a5101c',gl=.6)
paint('spyker','#ee6a12')
paint('2000gt','#f1efe8',con=.8)
paint('frazertickford','#c3c7cb','#5a5f66',con=1.3)
paint('lagonda','#6b1424',gl=.55)
paint('scimitar','#5f7f9c',gl=.8)
for a,b in (('sierra_moonstone','sierra'),('mini','mini')):
    Image.open(H+a+'.png').convert('RGBA').save(f'/tmp/p_{b}.png'); Image.open(H+a+'.png').save(f'{out}{b}.webp',quality=94); print(b,Image.open(H+a+'.png').size)
K='xjs rclass sls camargue db7 sierra spyker 2000gt mini frazertickford lagonda scimitar'.split()
S=Image.new('RGB',(4*500,3*430),'#9aa1ac')
for i,k in enumerate(K):
    im=Image.open(f'/tmp/p_{k}.png'); im.thumbnail((485,420)); S.paste(im,((i%4)*500+8,(i//4)*430+5),im)
S.save('/tmp/pp.png')
