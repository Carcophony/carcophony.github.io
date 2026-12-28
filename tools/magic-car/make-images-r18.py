# Round 18's images. Run from anywhere: python3 tools/magic-car/make-images-example.py
# Cars are painted on the spot by tools/house_paint.py (the _house files were retired 20 Dec 2026).
import os, sys
from PIL import Image, ImageFilter, ImageDraw, ImageChops
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from house_paint import car_image
O=os.path.join(HERE,'..','..','magic-car','img','')
def body(key,col):
    im=car_image(key,col)
    a=im.split()[3].point(lambda v:255 if v>40 else 0)
    er=a.filter(ImageFilter.MinFilter(11))
    bb=er.getbbox(); full=a.getbbox()
    top=max(full[1],bb[1]-6) if key not in KEEP_TOP else full[1]
    im=im.crop((full[0],top,full[2],full[3]))
    return im.crop(im.getbbox())
KEEP_TOP=('noblem400',)   # cars whose thin top edge is a wing or rack, not an aerial
def fit(im,W=616,H=440):
    s=min(W/im.width,H/im.height)
    return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def canvas(im):
    c=Image.new('RGBA',(640,500));c.alpha_composite(im,((640-im.width)//2,497-im.height));return c
def save(im,name): im.save(O+name+'.webp',quality=90); print(name,im.size)

for k,c,name in [('supramk4','orange','r18_supra_orange_t'),('s2000','red','r18_s2000_red_t'),('espada','brown','r18_espada_brown_t')]:
    save(fit(body(k,c)),name)
for k,c,name in [('caterham7','yellow','r18_caterham_yellow'),('discovery4','black','r18_discovery_black'),('grosser600','purple','r18_grosser_purple'),('saab900','teal','r18_saab_teal'),
                 ('scirocco3','lime','r18_scirocco_lime'),('shamal','blue','r18_shamal_blue'),('bora','pink','r18_bora_pink'),('corrado','green','r18_corrado_green')]:
    save(canvas(fit(body(k,c))),name)
def hidden(key,col,base,cx,cy,rx,ry):
    car=body(key,col); al=car.split()[3]   # opening the outline takes off any leftover aerial
    core=al.point(lambda v:255 if v>40 else 0).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(13))
    car.putalpha(ImageChops.multiply(al,core)); car=fit(car); save(car,base+'_full_t')
    lag=Image.new('RGBA',(car.width+12,car.height+12)); lag.alpha_composite(car,(6,6))
    a=lag.split()[3].point(lambda v:255 if v>40 else 0)
    out=Image.new('RGBA',lag.size); ring=a.filter(ImageFilter.MaxFilter(9))
    out.paste(Image.new('RGBA',lag.size,(220,228,245,255)),(0,0),ring)
    out.paste(Image.new('RGBA',lag.size,(14,12,20,255)),(0,0),a)
    W,H=lag.size; cx,cy,rx,ry=W*cx,H*cy,W*rx,H*ry
    m=Image.new('L',lag.size,0); ImageDraw.Draw(m).ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255); m=ImageChops.multiply(m,a)
    rim=Image.new('L',lag.size,0); ImageDraw.Draw(rim).ellipse((cx-rx-5,cy-ry-5,cx+rx+5,cy+ry+5),fill=255); rim=ImageChops.multiply(rim,a)
    out.paste(Image.new('RGBA',lag.size,(220,228,245,255)),(0,0),rim); out.paste(lag,(0,0),m)
    save(out,base+'_hidden_t')
hidden('renault4','white','r18_r4',0.24,0.6,0.13,0.09)
