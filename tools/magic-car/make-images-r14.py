# Round 14's images. Run from anywhere: python3 tools/magic-car/make-images-r14.py
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from PIL import Image
src=open(os.path.join(HERE,'make-images-example.py')).read()
helpers=src.split('# single-car rows')[0]
hid=src[src.index('def hidden'):src.index("hidden('alfasz'")]
exec(helpers); exec(hid)
for k,c,name in [('gt40','blue','r14_gt40_blue_t'),('deltaevo','red','r14_delta_red_t'),('aztek','purple','r14_aztek_purple_t')]:
    save(fit(body(k,c)),name)
for k,c,name in [('f50','yellow','r14_f50_yellow'),('twingo','pink','r14_twingo_pink'),('silvercloud','brown','r14_silvercloud_brown'),('a2','teal','r14_a2_teal'),
                 ('viper','green','r14_viper_green'),('cayman987','orange','r14_cayman_orange'),('stiletto','black','r14_stiletto_black'),('murcielago','lime','r14_murcielago_lime')]:
    save(canvas(fit(body(k,c))),name)
CX,CY,RX,RY=float(os.environ.get('CX',0.17)),float(os.environ.get('CY',0.56)),float(os.environ.get('RX',0.12)),float(os.environ.get('RY',0.1))
hidden('cosmo','white','r14_cosmo',CX,CY,RX,RY)
