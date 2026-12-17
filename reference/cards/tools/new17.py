# 17 December 2026: 30 cars, plus the remade XJ-S. Same method as new16.py.
import os,numpy as np,cv2
from PIL import Image,ImageDraw
os.chdir('/home/claude/site')
src=open('reference/cards/tools/paint.py').read().split("paint('xjs'")[0]; exec(src)
new='reference/cards/seventeen/img/'
P={'190evo2':('#1c2431',dict(gl=.55)),'2cv':('#e9c62f',{}),'abarth500':('#b8161d',dict(gl=.65)),'abarth595':('#878d91',dict(gl=.75)),
'alfa164':('#a8121b',dict(gl=.6)),'allegro':('#c98a2a',{}),'astragte1':('#c0161c',dict(gl=.65)),'astragte2':('#eceeee',dict(con=.85)),
'avantime':('#143f3c',dict(gl=.62)),'beetle':('#ece5cf',dict(con=.85)),'dbx':('#1f4a3a',dict(gl=.6)),'delorean':('#b3b6b7',dict(con=1.35)),
'gtrnismo':('#eef0f0',dict(con=.85)),'imprezagc8':('#1f3f96',dict(gl=.7)),'marinatc':('#42204c',dict(gl=.6)),'mgmaestro':('#b1b6bb',dict(con=1.35)),
'monzagse':('#3a4048',dict(gl=.6)),'multipla':('#3f9088',dict(gl=.8)),'mx5':('#c5141c',dict(gl=.65)),'p405':('#eceeee',dict(con=.85)),
'p928':('#a88d5e',dict(gl=.8)),'panda4x4':('#2f5c3f',dict(gl=.65)),'puma':('#b0b6bc',dict(con=1.35)),'r5turbo':('#c5141c',dict(gl=.65)),
'rapide':('#50565d',dict(gl=.65)),'sec':('#1b1c20',dict(gl=.5)),'stag':('#dd9b27',{}),'tr7':('#1f8a58',dict(gl=.7)),'urquattro':('#b8141b',dict(gl=.6)),
'xjs':('#154a30',dict(gl=.6))}
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
def poly(k,pts): # put the clean glass back where paint got into a windscreen
    a=cv2.imread(f'/tmp/p_{k}.png',-1); b=cv2.imread(f'{H}{k}_blue.png',-1); m=np.zeros(a.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.array([(60+x/1.8,y/1.8) for x,y in pts],np.int32)],255); h,s,v=cv2.split(cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2HSV))
    m[(s>165)]=0; a[m>0]=b[m>0]; cv2.imwrite(f'/tmp/p_{k}.png',a)
def mxframe(): # the library's MX-5 house colours leave blue in the windscreen corners, so the recipe missed them
    f='/tmp/p_mx5.png'; a=cv2.imread(f,-1); h,s,v=cv2.split(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV)); m=(h>98)&(h<122)&(s>95); m[140:]=False
    q=a[...,:3].astype(np.float32); L=v.astype(np.float32)/225; red=np.array([28,20,197],np.float32); o=np.clip(red*np.minimum(L,1)[...,None]+np.clip((170-s.astype(np.float32))/170,0,1)[...,None]*110,0,255)
    q[m]=o[m]; a[...,:3]=q.astype(np.uint8); cv2.imwrite(f,a)
if __name__=='__main__':
    for k,(c,kw) in P.items():
        out='/tmp/'; paint(k,c,**kw)
        if k=='tr7': poly(k,[(195,62),(600,50),(1005,62),(1150,295),(900,283),(600,278),(300,283),(50,295)])
        if k=='urquattro': poly(k,[(212,36),(600,20),(988,36),(1138,303),(600,314),(66,303)])
        if k=='mx5': mxframe()
        im=Image.open(f'/tmp/p_{k}.png').convert('RGBA'); im.crop(trim(im)).save(new+k+'.webp',quality=94)
    im=Image.open(H+'cortina5_crystalgreen.png').convert('RGBA'); im.crop(trim(im)).save(new+'cortina5.webp',quality=94)
    K=sorted(list(P)+['cortina5']); S=Image.new('RGB',(8*420,4*370),'#9aa1ac')
    for i,k in enumerate(K):
        im=Image.open(new+k+'.webp').convert('RGBA'); im.thumbnail((405,340)); S.paste(im,((i%8)*420+8,(i//8)*370+22),im); ImageDraw.Draw(S).text(((i%8)*420+5,(i//8)*370+4),k,fill='black')
    S.save('/tmp/p17.png')
