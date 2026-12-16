import os,sys,json,re,hashlib,random,colorsys,numpy as np,cv2
from PIL import Image,ImageDraw
os.chdir('/home/claude/site')
src=open('/tmp/paint.py').read().split("paint('xjs'")[0]; exec(src)
new='reference/cards/sixteen/img/'; os.makedirs(new,exist_ok=True)
P={'astondb6':('#24503f',dict(gl=.65)),'astondbs':('#e3a81a',{}),'bmw850':('#5e1220',dict(gl=.6)),'defender':('#4a6b52',dict(gl=.7)),
'discovery4':('#53575d',dict(gl=.65)),'evoque':('#eceeee',dict(con=.85)),'freelander':('#a3402a',dict(gl=.7)),'m1':('#e8611a',{}),'nsx1':('#c2141c',dict(gl=.65)),
'r390':('#16336f',dict(gl=.65)),'rrclassic':('#c79a4e',{}),'sd1':('#2f7a5c',dict(gl=.7)),'xj220':('#aab1b7',dict(con=1.35)),'daytona':('#d40a0c',dict(gl=.6)),'dino246':('#d40a0c',dict(gl=.6))}
R={'viper':('#b9101a',dict(gl=.65)),'mc20':('#eef0ee',dict(con=.85)),'xk150':('#ebe0c4',{}),'dinospider':('#b5141c',dict(gl=.65))}
def trim(im):
    a=np.array(im)[...,3]>40; ys=np.where(a.sum(1)>a.shape[1]*.01)[0]; xs=np.where(a.sum(0)>2)[0]; return (xs[0],ys[0],xs[-1]+1,ys[-1]+1)
def do(k,c,kw,o):
    global out; out='/tmp/'; paint(k,c,**kw)
    im=Image.open(f'/tmp/p_{k}.png').convert('RGBA')
    im.crop(trim(im)).save(f'{o}{k}.webp',quality=94)
if __name__=='__main__':
    for k,(c,kw) in P.items(): do(k,c,kw,new)
    for k,(c,kw) in R.items(): do(k,c,kw,'reference/cards/rest/img/')
    im=Image.open(H+'bristolfighter_blue.png').convert('RGBA'); im.crop(trim(im)).save(new+'bristolfighter.webp',quality=94)
    im=Image.open(H+'fordgt_blue.png').convert('RGBA'); im.crop(trim(im)).save('reference/cards/rest/img/fordgt.webp',quality=94)
    K=[new+k for k in sorted(list(P)+['bristolfighter'])]+['reference/cards/rest/img/'+k for k in list(R)+['fordgt']]
    S=Image.new('RGB',(6*420,4*370),'#9aa1ac')
    for i,k in enumerate(K):
        im=Image.open(k+'.webp').convert('RGBA'); im.thumbnail((405,340)); S.paste(im,((i%6)*420+8,(i//6)*370+22),im); ImageDraw.Draw(S).text(((i%6)*420+5,(i//6)*370+4),k.split('/')[-1],fill='black')
    S.save('/tmp/p16.png')
