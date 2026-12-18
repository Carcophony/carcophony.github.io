# 18 December 2026: 27 cars. Same method as new17.py. EB picks nothing here: these are the colours each car is best known for, for him to change.
import os,numpy as np,cv2
from PIL import Image,ImageDraw
os.chdir('/home/claude/site')
src=open('reference/cards/tools/paint.py').read().split("paint('xjs'")[0]; exec(src)
new='reference/cards/eighteen/img/'
P={'aero8':('#1f4a34',dict(gl=.6)),'mgxpowersv':('#b3b7bc',dict(con=1.35)),'wiesmann':('#6a1522',dict(gl=.6)),'bristol411':('#5c1a24',dict(gl=.6)),
'beaufighter':('#b9a37c',dict(gl=.8)),'civicfk2':('#eef0f0',dict(con=.85)),'evora':('#dd5b14',{}),'manta400':('#eceeee',dict(con=.85)),
'z3mcoupe':('#1a4f9c',dict(gl=.7)),'rs2':('#1554b8',dict(gl=.7)),'m3e46':('#e8c024',{}),'diablo':('#f0c010',{}),
'corrado':('#174a35',dict(gl=.6)),'240z':('#dc5a1c',{}),'m2cs':('#1a78d0',dict(gl=.75)),'cliov6':('#9db3c2',dict(con=1.2)),
'clkdtm':('#1c1d21',dict(gl=.5)),'vanquish':('#8e949b',dict(con=1.2,gl=.75)),'facel':('#1b1c20',dict(gl=.5)),'2002turbo':('#eef0ee',dict(con=.85)),
'daimlersov':('#4a2a1e',dict(gl=.6)),'thesis':('#1a2a4c',dict(gl=.6)),'roverp6':('#b3702c',{}),'marcos':('#b8141b',dict(gl=.65)),
'astravxr':('#1b62bd',dict(gl=.75)),'z1':('#c5141c',dict(gl=.65))}
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
def fix(k): # four blemishes, by hand
    f=f'/tmp/p_{k}.png'
    if k not in('bristol411','cliov6','roverp6','2002turbo'): return
    a=cv2.imread(f,-1); b=cv2.imread(f'{H}{k}_blue.png',-1)
    s=cv2.split(cv2.cvtColor(b[...,:3].astype(np.float32)/255,cv2.COLOR_BGR2HSV))[1]
    def box(x0,y0,x1,y1): m=np.zeros(a.shape[:2],bool); m[y0:y1,x0:x1]=1; return m
    grey=lambda m,k_: a[...,:3].__setitem__(m,np.clip(b[...,:3][m].astype(np.float32).mean(1,keepdims=True)*k_,0,255).astype(np.uint8))
    if k=='bristol411': grey(box(350,50,431,79),1.0)                 # paint on the mirror
    if k=='roverp6': grey(box(148,318,224,402),1.15); grey(box(562,318,636,402),1.15)  # blue inner lamps
    if k=='cliov6': m=box(205,22,582,166)&(s<.62); a[m]=b[m]          # specks in the back window
    if k=='2002turbo':                                               # the lettering was white on blue, so it vanished on white
        for x0,x1 in((68,222),(548,690)):
            m=box(x0,500,x1,546); w=np.clip((.72-s)/.4,0,1)[...,None]*m[...,None]; c=np.array([150,62,28],np.float32)
            a[...,:3]=(a[...,:3]*(1-w)+c*w).astype(np.uint8)
    cv2.imwrite(f,a)
if __name__=='__main__':
    for k,(c,kw) in P.items():
        out='/tmp/'; paint(k,c,**kw); fix(k)
        im=Image.open(f'/tmp/p_{k}.png').convert('RGBA'); im.crop(trim(im)).save(new+k+'.webp',quality=94)
    im=Image.open(H+'griffith_purple.png').convert('RGBA'); im.crop(trim(im)).save(new+'griffith.webp',quality=94)
    K=list(P)+['griffith']; S=Image.new('RGB',(7*420,4*370),'#9aa1ac')
    for i,k in enumerate(K):
        im=Image.open(new+k+'.webp').convert('RGBA'); im.thumbnail((405,340)); S.paste(im,((i%7)*420+8,(i//7)*370+22),im); ImageDraw.Draw(S).text(((i%7)*420+5,(i//7)*370+4),k,fill='black')
    S.save('/tmp/p18.png')
