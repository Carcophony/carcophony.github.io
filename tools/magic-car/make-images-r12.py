# Round 12's images. Run from anywhere: python3 tools/magic-car/make-images-r12.py
import os, sys, runpy
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from PIL import Image
src=open(os.path.join(HERE,'make-images-example.py')).read()
# reuse the helpers from the example (everything above the "# single-car rows" line, plus hidden())
helpers=src.split('# single-car rows')[0]
hid=src[src.index('def hidden'):src.index("hidden('alfasz'")]
exec(helpers); exec(hid)
from house_paint import LIB
# black cab is black only (no blue original): use its master drawing
_orig=car_image
def car_image2(key,col):
    if key=='blackcab': return Image.open(os.path.join(LIB,'heads','blackcab_black.png')).convert('RGBA')
    return _orig(key,col)
car_image=car_image2
for k,c,name in [('blackcab','black','r12_blackcab_black_t'),('veyron','blue','r12_veyron_blue_t'),('puma','green','r12_puma_green_t')]:
    save(fit(body(k,c)),name)
for k,c,name in [('dawn','purple','r12_dawn_purple'),('elise2','pink','r12_elise_pink'),('transit','brown','r12_transit_brown'),('rs2','teal','r12_rs2_teal'),
                 ('288gto','red','r12_288gto_red'),('testarossa','white','r12_testarossa_white'),('dino246','yellow','r12_dino_yellow'),('sf90','lime','r12_sf90_lime')]:
    save(canvas(fit(body(k,c))),name)
hidden('facel','orange','r12_facel',0.09,0.61,0.09,0.155)
