from voice2 import *
import soundfile as sf
w,sr=sf.read('ref22.wav');REF22=(np.concatenate([w,np.zeros(int(sr*.3)),w]),sr)
J=[('s_clock','Forty-five seconds, sir. Which cars went by?'),('s_time','Time, sir!'),('s_multi','How many Multiplas, sir?')]
for c in 'red blue green yellow orange purple pink brown black white'.split(): J.append((f'n_{c}',f'How many were {c}, sir?'))
for k,v in(('IT','Italian'),('DE','German'),('FR','French'),('GB','British')): J.append((f'n_{k}',f'How many were {v}, sir?'))
J+=[('r3','Sold!'),('r4','Indeed it was, sir!'),('w0','No, sir.'),('w1','Alas, no, sir.'),('w4','Dear me, no.'),('s_v0','Were you facing the right way, sir?')]
for id,t in J:
    q,y,h=take(t,None,['How many multipliers, sir?'] if 'Multipla' in t else [],.2,1.0,8,REF22)
    save(y,id,.14);print(id,round(q,2),round(len(y)/SR,2),h,flush=True)
