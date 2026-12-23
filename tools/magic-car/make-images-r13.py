# Round 13's images. Run from anywhere: python3 tools/magic-car/make-images-r13.py
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..'))
from PIL import Image
src=open(os.path.join(HERE,'make-images-example.py')).read()
# reuse the helpers from the example (everything above the "# single-car rows" line, plus hidden())
helpers=src.split('# single-car rows')[0]
hid=src[src.index('def hidden'):src.index("hidden('alfasz'")]
exec(helpers); exec(hid)
for k,c,name in [('csl','white','r13_csl_white_t'),('gt500','black','r13_gt500_black_t'),('montreal','green','r13_montreal_green_t')]:
    save(fit(body(k,c)),name)
for k,c,name in [('sambar','red','r13_sambar_red'),('675lt','orange','r13_675lt_orange'),('bentayga','brown','r13_bentayga_brown'),('jimny','yellow','r13_jimny_yellow'),
                 ('beaufighter','teal','r13_beaufighter_teal'),('vulcan','lime','r13_vulcan_lime'),('blenheim','blue','r13_blenheim_blue'),('valhalla','pink','r13_valhalla_pink')]:
    save(canvas(fit(body(k,c))),name)
CX,CY,RX,RY=0.32,0.625,0.11,0.065
hidden('cygnet','purple','r13_cygnet',CX,CY,RX,RY)
