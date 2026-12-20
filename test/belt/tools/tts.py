import sys,os,random,hashlib,subprocess,io
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from table import *
OUT='/home/claude/carcophony.github.io/test/belt/a/'; os.makedirs(OUT,exist_ok=True)
K=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin'); SR=24000
CV=['bf_alice','bf_emma','bf_isabella','bf_lily','bm_daniel','bm_fable']
def trim(w):
    i=np.where(abs(w)>.003)[0]; return w[max(0,i[0]-360):i[-1]+2200] if len(i) else w
def rs(w,f): n=int(len(w)/f); return np.interp(np.arange(n)*f,np.arange(len(w)),w)
def save(w,id,peak=.8,rms=.14):
    w=w*rms/np.sqrt((w**2).mean()+1e-9); w=np.tanh(w*1.2)/1.2; w=w*min(1.4,peak/abs(w).max()); w[:120]*=np.linspace(0,1,120); w[-600:]*=np.linspace(1,0,600)
    p=subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','40k',OUT+id+'.mp3'],input=w.astype('f4').tobytes()); assert p.returncode==0
import re
def speak(t,v,s=1.0):
    if '{' not in t: return trim(K.create(t,voice=v,speed=s,lang='en-gb',trim=False)[0])
    o=''
    for i,p in enumerate(re.split(r'\{(.*?)\}',t)):
        if i%2: o=o.rstrip()+' '+p
        elif p.strip(): q=K.tokenizer.phonemize(p.strip(),'en-gb').strip(); o=(o+(''if p.strip() in'?!.' else ' ')+(p.strip() if p.strip() in '?!.' else q)).strip()
    return trim(K.create(o,voice=v,speed=s,is_phonemes=True,trim=False)[0])
def shout(t,id):
    os.makedirs('raw',exist_ok=True)
    r=random.Random(id); v=r.choice(CV); w=speak(t,v,r.uniform(.95,1.05)); np.save('raw/'+id,(w*32767).astype('i2'))
    w=rs(w,r.uniform(1.0,1.07)); o=np.zeros(len(w)+5000); o[:len(w)]+=w
    for f,g in((.975,.3),(1.025,.25)):
        x=rs(w,f)[:len(w)]; o[120:120+len(x)]+=x*g
    o=np.tanh(o*2.0); e=o.copy()
    for d,g in((1900,.13),(3300,.07)): e[d:]+=o[:-d]*g
    save(e,id,rms=.17)
def bloke(t,id): save(rs(speak(t,'bm_lewis',1.12),.97),id,rms=.15)
def quip(t,id): save(rs(speak(t,'bm_lewis',1.22),.97),id,rms=.15)
def auct(t,id): save(speak(t,'bm_george',1.0),id)
jobs=[]
for k,c in CARS.items(): jobs.append((auct,f"What colour was the {c['sp']}?",f'qc_{k}')); 
for i,t in enumerate(BLOKE): jobs.append((bloke,t,f'b{i}'))
for i,o in enumerate(OWN): jobs.append((quip,o.split('|')[1].replace('HOW','How'),f'o{i}'))
for c in COLS:
    jobs.append((auct,f'How many were {c}, sir?',f'n_{c}'))
    for n in range(1,9): jobs.append((bloke,f"That's {NUM[n]} {c} one{'s' if n>1 else ''}.",f'm_{c}_{n}'))
for k,n in NAT.items(): jobs.append((auct,f'How many were {n}, sir?',f'n_{k}'))
for nm,L in(('r',RIGHT),('w',WRONG),('lc',CROWD),('lb',BL)):
    for i,t in enumerate(L): jobs.append((auct,t,f'{nm}{i}'))
for k,t in SAY.items(): jobs.append((auct,t,'s_'+k))
if sys.argv[1]=='all':
    for k,c in CARS.items(): jobs.append((auct,f"What came straight after the {c['sp']}?",f'qa_{k}'))
    for k,c in CARS.items():
        for col in COLS: jobs.append((shout,f"{col.title()} {c['sp']}!",f'{k}_{col}'))
only=set(sys.argv[2:])
for f,t,id in jobs:
    if only and not(id in only or any(id.endswith('_'+o) or id.startswith(o+'_') for o in only)): continue
    if not only and os.path.exists('ok/'+id): continue
    f(t,id); open('ok/'+id,'w').close()
print('done',len(jobs))
