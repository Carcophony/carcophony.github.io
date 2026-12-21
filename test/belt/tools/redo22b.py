from voice2 import *
import soundfile as sf
w,sr=sf.read('ref22.wav');REF22=(np.concatenate([w,np.zeros(int(sr*.3)),w]),sr)
for id,t,alt in[('s_clock','Forty-five seconds, sir. Which cars went by?',['45 seconds, sir. Which cars went by?']),('s_time','Time, sir!',[]),('r3','Sold!',[]),('w1','Alas, no, sir.',[]),('w4','Dear me, no.',[])]:
    q,y,h=call(t,REF22,alt,10,'Very well, then. ')
    save(y,id,.14);print(id,round(q,2),round(len(y)/SR,2),h,flush=True)
