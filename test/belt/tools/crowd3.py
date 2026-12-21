# The crowd, style D: one natural voice per call, four people taking turns, nothing added
import sys,os
from voice2 import *
from names import IPA
from kokoro_onnx import Kokoro
K=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin');V=['bm_daniel','bf_emma','bm_fable','bf_isabella']
os.makedirs('ok3',exist_ok=True)
col={c:K.tokenizer.phonemize(c,'en-gb').strip() for c in COLS}
for i,(k,c) in enumerate(CARS.items()):
    p=IPA.get(k) or (c['sp'].strip('{}') if c['sp'].startswith('{') else K.tokenizer.phonemize(c['sp'],'en-gb').strip())
    for j,co in enumerate(COLS):
        id=f'{k}_{co}'
        if os.path.exists('ok3/'+id) or (len(sys.argv)>1 and id not in sys.argv): continue
        w=K.create(f'{col[co]} {p}!',voice=(V[2+(j%2)] if k=='saab900' else V[(i+j)%4]),speed=1.1,is_phonemes=True,trim=False)[0]
        y=tidy(w,.1,1.0);save(y,id,.17);open('ok3/'+id,'w').close()
print('crowd done')
