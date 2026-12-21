# Makes Paint Shop pictures from the car library.
# Usage (from the repo folder): python3 tools/paint-shop/make-images.py xk150 etyperoadster xj220 styper -- green red blue white
# Writes paint-shop/img/<car>_<colour>.webp (640x360, car bottom-centred, aerial trimmed).
# Cars are painted on the spot by tools/house_paint.py (the _house files were retired 20 Dec 2026).
import os, sys
from PIL import Image, ImageFilter
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from house_paint import car_image
a=sys.argv[1:]; i=a.index('--'); cars, cols = a[:i], a[i+1:]
def body(car,col):
    im=car_image(car,col)
    al=im.split()[3].point(lambda v:255 if v>40 else 0)
    bb=al.filter(ImageFilter.MinFilter(11)).getbbox(); full=al.getbbox()
    im=im.crop((full[0],max(full[1],bb[1]-6),full[2],full[3])); return im.crop(im.getbbox())
for car in cars:
    for col in cols:
        im=body(car,col); s=min(600/im.width,340/im.height)
        im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
        c=Image.new('RGBA',(640,360)); c.alpha_composite(im,((640-im.width)//2,355-im.height))
        c.save(f'paint-shop/img/{car}_{col}.webp',quality=88); print('made',car,col)
