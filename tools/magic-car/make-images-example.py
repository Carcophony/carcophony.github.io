from PIL import Image, ImageFilter, ImageDraw, ImageChops
L='carcophony.github.io/library/heads/'
O='carcophony.github.io/magic-car/img/'
def body(src):
    im=Image.open(L+src+'.png').convert('RGBA')
    a=im.split()[3].point(lambda v:255 if v>40 else 0)
    er=a.filter(ImageFilter.MinFilter(11))
    bb=er.getbbox(); full=a.getbbox()
    im=im.crop((full[0],max(full[1],bb[1]-6),full[2],full[3]))
    return im.crop(im.getbbox())
def fit(im,W=616,H=440):
    s=min(W/im.width,H/im.height)
    return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def canvas(im):
    c=Image.new('RGBA',(640,500));c.alpha_composite(im,((640-im.width)//2,497-im.height));return c
def save(im,name): im.save(O+name+'.webp',quality=90); print(name,im.size)
for src,name in [('rs200_housewhite','r7_rs200_white_t'),('f40_housered','r7_f40_red_t'),('roverp5b_houseblack','r7_p5b_black_t')]:
    save(fit(body(src)),name)
for src,name in [('miura_houseorange','r7_miura_orange'),('dinocoupe_housered','r7_dino_red'),('2000gt_housewhite','r7_2000gt_white'),('peugeot504_houseblue','r7_504_blue'),
                 ('300sl_housered','r7_300sl_red'),('sls_housewhite','r7_sls_white'),('az1_houseblue','r7_az1_blue'),('countachlp400_houseyellow','r7_countach_yellow')]:
    save(canvas(fit(body(src))),name)
lag0=fit(body('citroends_houseyellow')); save(lag0,'r7_ds_full_t')
lag=Image.new('RGBA',(lag0.width+12,lag0.height+12)); lag.alpha_composite(lag0,(6,6))
a=lag.split()[3].point(lambda v:255 if v>40 else 0)
out=Image.new('RGBA',lag.size)
ring=a.filter(ImageFilter.MaxFilter(9))
out.paste(Image.new('RGBA',lag.size,(220,228,245,255)),(0,0),ring)
out.paste(Image.new('RGBA',lag.size,(14,12,20,255)),(0,0),a)
W,H=lag.size
m=Image.new('L',lag.size,0); d=ImageDraw.Draw(m)
cx,cy=W*0.78,H*0.56; rx,ry=W*0.13,H*0.10
d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255); m=ImageChops.multiply(m,a)
rim=Image.new('L',lag.size,0); ImageDraw.Draw(rim).ellipse((cx-rx-5,cy-ry-5,cx+rx+5,cy+ry+5),fill=255); rim=ImageChops.multiply(rim,a)
out.paste(Image.new('RGBA',lag.size,(220,228,245,255)),(0,0),rim); out.paste(lag,(0,0),m)
save(out,'r7_ds_hidden_t')
