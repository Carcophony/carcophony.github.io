# The Bloke, voice 3: gruffer, and a better run-up so no first word is swallowed
from voice2 import *
import soundfile as sf
os.makedirs('ok4',exist_ok=True)
if not os.path.exists('gruff.wav'):
    from kokoro_onnx import Kokoro
    K=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin');M="Cor, look at that! Blimey, I ain't seen one of them in years. My mate had one. Lovely thing, never started. Cost him a fortune, it did."
    w,sr=K.create(M,voice='bm_lewis',speed=1.1,lang='en-gb');w=np.interp(np.arange(int(len(w)/.88))*.88,np.arange(len(w)),w);x,_=pocket(M,w,sr,seed=3,steps=8);sf.write('gruff.wav',x/abs(x).max()*.7,SR)
G=sf.read('gruff.wav');R=lambda t:t.replace('HOW','How').replace('MOT?','M O T?')
ALT={'o215':['Essex 1982'],'o217':['1990s yuppie that'],'o324':['Wardrobe doing 150']}
for id,t in [(f'b{i}',R(t)) for i,t in enumerate(BLOKE)]+[(f'o{i}',R(o.split('|')[1])) for i,o in enumerate(OWN)]:
    if os.path.exists('ok4/'+id): continue
    q,y,h=take(t,None,ALT.get(id,[]),.12,1.0,8,G)
    if q<.93:
        q2,y2,h2=call(t,G,ALT.get(id,[]),5)
        if q2>q: q,y,h=q2,y2,h2
    if y is not None and q>=.6: save(y,id,.16)
    open('ok4/'+id,'w').write(f'{q:.2f} {t} => {h}')
print('bloke done')
