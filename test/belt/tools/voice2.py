# Livelier delivery: Pocket TTS (Kyutai, CC BY 4.0) speaking in the voice of our own Kokoro Bloke / Auctioneer. Each line is listened back to; a bad take is done again.
import sys,re,difflib,subprocess,os
from pocket import *
from table import *
import soundfile as sf,sherpa_onnx
OUT='/home/claude/carcophony.github.io/test/belt/a/';SR=24000
d='/home/claude/sherpa-onnx-whisper-small.en/small.en-'
A=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
def hear(w):
    n=int(len(w)*16000/SR);x=np.interp(np.arange(n)*SR/16000,np.arange(len(w)),w).astype('f4');s=A.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(3000,'f4'),x,np.zeros(8000,'f4')]));A.decode_stream(s);return s.result.text
NUMS={'twelve':'12','eleven':'11','seven':'7','four':'4','one':'1','two':'2','three':'3','six':'6','eight':'8','ten':'10','nine':'9','ninety':'90','hundred':'100','fifty':'50','sixty':'60','sixteen':'16','favourite':'favorite','colour':'color'}
def n(s): return re.sub(r'[^a-z0-9]','',' '.join(NUMS.get(re.sub(r"[^a-z0-9']",'',x),x) for x in s.lower().replace('-',' ').split()))
def tidy(w,gap,speed):
    w=w/max(.05,abs(w).max())*.7;e=np.convolve(abs(w),np.ones(480)/480,'same');on=np.where(e>.012)[0];w=w[max(0,on[0]-700):on[-1]+1500];e=np.convolve(abs(w),np.ones(480)/480,'same')
    q=e<.010;out=[];i=0;m=int(gap*SR)          # shorten the pauses that make it sound read out
    while i<len(w):
        j=i
        while j<len(w) and q[j]==q[i]: j+=1
        seg=w[i:j]
        if q[i] and len(seg)>m and i>0 and j<len(w): h=m//2;a,b=seg[:h].copy(),seg[-h:].copy();a[-120:]*=np.linspace(1,0,120);b[:120]*=np.linspace(0,1,120);seg=np.concatenate([a,b])
        out.append(seg);i=j
    w=np.concatenate(out)
    if speed!=1: w=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={speed}','-f','f32le','-'],input=w.astype('f4').tobytes(),capture_output=True).stdout,'f4').copy()
    return w
def save(w,id,rms,out=OUT):
    w=w*rms/np.sqrt((w**2).mean());w=np.tanh(w*1.2)/1.2;w=w*min(1.4,.82/abs(w).max());w[:100]*=np.linspace(0,1,100);w[-500:]*=np.linspace(1,0,500)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','48k',out+id+'.mp3'],input=w.astype('f4').tobytes(),check=True)
REF={};
for k,v in(('b','bm_lewis'),('a','bm_george')): REF[k]=sf.read(f'try/ref_{v}.wav')
def take(t,who,want=None,gap=.13,speed=1.0,tries=7,ref=None):
    w0,sr=ref if ref is not None else REF[who];best=(-1,None,'')
    for s in range(1,tries+1):
        x,_=pocket(t,w0,sr,seed=s)
        if len(x)<SR*.25 or abs(x).max()<.03: continue
        y=tidy(x,gap,speed)
        if len(y)/SR>.55+.1*len(t): continue
        h=hear(y);q=max(difflib.SequenceMatcher(None,n(z),n(h)).ratio() for z in([t]+(want or [])))
        if q>best[0]: best=(q,y,h)
        if q>=.93: break
    return best
def call(t,ref,want=None,tries=8,lead='Oh, look at that one, then. '):
    best=(-1,None,'')
    for s in range(1,tries+1):
        x,_=pocket(lead+t,ref[0],ref[1],seed=s);x=x/max(.05,abs(x).max())*.7
        e=np.convolve(abs(x),np.ones(480)/480,'same');q=e<.012;cut=[];i=0
        while i<len(x):
            j=i
            while j<len(x) and q[j]==q[i]: j+=1
            if q[i] and j-i>.09*SR and .5*SR<i and j<len(x)-.35*SR: cut.append((j-i,(i+j)//2,j))
            i=j
        if not cut: continue
        _,c,j=max(cut);y=tidy(x[max(c,j-1200):],.1,1.0)
        if not .4<len(y)/SR<2.6: continue
        h=hear(y);z=max(difflib.SequenceMatcher(None,n(k),n(h)).ratio() for k in([t]+(want or [])))
        if z>best[0]: best=(z,y,h)
        if z>=.95: break
    return best
SPELL=dict(multipla='Multipla',diablo='Diablo',imprezagc8='Impreza',scimitar='Scimitar',rapide='Rapeed',firenza='Firenza',sagaris='Sagaris',evora='Evora',avantime='Avon Team',camargue='Camargue',boxsterspyder='Boxster',marcos='Marcos',puma='Puma',miura='Miura',countach='Koontash',lagonda='Lagonda',thema832='Tayma',purosangue='Puro Sangway',facel='Fassel Vayga',velsatis='Vel Satis',mini='Mini',minicoopers='Mini',rs2='Audi R S two',arnage='Arnarge',dinocoupe='Dino Coopay',sec='Mercedes S E C')
if __name__=='__main__':
    os.makedirs('ok2',exist_ok=True);jobs=[]
    R=lambda t:t.replace('HOW','How').replace('MOT?','M O T?')
    for i,t in enumerate(BLOKE): jobs.append((f'b{i}',R(t),'b',[]))
    for i,o in enumerate(OWN): jobs.append((f'o{i}',R(o.split('|')[1]),'b',[]))
    for nm,L in(('r',RIGHT),('w',WRONG)):
        for i,t in enumerate(L): jobs.append((f'{nm}{i}',t,'a',[]))
    for k,t in SAY.items(): jobs.append(('s_'+k,t.replace('{mˈʌltɪpləz}','Multiplas'),'a',['How many multipliers, sir?']))
    for c in COLS: jobs.append((f'n_{c}',f'How many were {c}, sir?','a',[]))
    for k,x in NAT.items(): jobs.append((f'n_{k}',f'How many were {x}, sir?','a',[]))
    for k,c in CARS.items():
        s=SPELL.get(k,c['sp'] if '{' not in c['sp'] else c['n'])
        for p,q in(('qc',f'What colour was the {s}?'),('qa',f'What came straight after the {s}?')): jobs.append((f'{p}_{k}',q,'a',[q.replace(s,c['n'])]))
    ALT={'o215':['Essex 1982'],'o217':['1990s yuppie that'],'o324':['Wardrobe doing 150']}
    for id,t,who,want in jobs:
        want=want+ALT.get(id,[])
        if os.path.exists('ok2/'+id): continue
        q,y,h=take(t,who,want,*((.12,1.08) if who=='b' else (.2,1.04)))
        if y is None or q<.6: open('ok2/'+id,'w').write(f'KEPT OLD {q:.2f} {t} => {h}');continue
        save(y,id,.15 if who=='b' else .14);open('ok2/'+id,'w').write(f'{q:.2f} {len(y)/SR:.2f} {t} => {h}')
    print('done',len(jobs))
