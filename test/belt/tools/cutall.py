import json,numpy as np,soundfile as sf,subprocess,os
from pk import words
P=json.load(open('plan4.json'));R=json.load(open('script_recs.json'));WS=json.load(open('words.json'))
FIX={'8-16':(45.0,49.2),'2-26':(52.1,53.55)}
O='bloke_clips/';os.makedirs(O,exist_ok=True);rep=[];meta=[]
import re,difflib
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','0':'zero'}
def n(s): s=s.lower();s=re.sub(r'\d',lambda m:' '+NUM[m[0]]+' ',s);return re.sub(r'[^a-z]','',s)
for r in range(1,11):
    w,sr=sf.read(f'rec/r{r}.wav');w=w-w.mean();win=int(sr*.015);e=np.sqrt(np.convolve(w*w,np.ones(win)/win,'same'))
    fl=np.percentile(e,10);th=max(fl*3.5,np.percentile(e,75)*.06)
    W=WS[str(r)];starts=[x[1] for x in W]
    for j,item in enumerate(R[r-1]):
        key=f'{r}-{j}';a,lastw,nxt,prev,sc,t=P[key]
        last_tok=lastw-.08
        if key in FIX: a,b=FIX[key]
        else:
            nb=nxt if nxt else len(w)/sr
            b=min(nb-.04,last_tok+.9)
            # walk back from b to where speech actually stops
            i=int(b*sr)
            while i>int((last_tok+.1)*sr) and e[i]<th: i-=int(sr*.005)
            b=min(nb-.02,i/sr+.12)
        lo=(prev+.02) if prev else 0
        a=max(lo,a-.15)
        i=int(a*sr)
        while i<int((a+.25)*sr) and e[i]<th: i+=int(sr*.005)
        a=max(lo,i/sr-.06)
        x=w[int(a*sr):int(b*sr)].copy()
        x=x/ (np.sqrt(np.mean(x[e[int(a*sr):int(b*sr)]>th]**2)) if (e[int(a*sr):int(b*sr)]>th).any() else 1)*.12
        pk=np.abs(x).max()
        if pk>.95: x=np.tanh(x/.95*1.0)*.95
        f=int(sr*.012);x[:f]*=np.linspace(0,1,f);g=int(sr*.06);x[-g:]*=np.linspace(1,0,g)
        id=f'eb{r:02d}_{j:02d}'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f64le','-ar',str(sr),'-ac','1','-i','-','-af','highpass=f=70','-b:a','64k',O+id+'.mp3'],input=x.astype('f8').tobytes(),check=True)
        h,_=words(x,sr);s=difflib.SequenceMatcher(None,n(h),n(item[3])).ratio()
        meta.append([id,item[1],item[2],item[3],round(b-a,2),round(s,2),h.strip()])
        if s<.7: rep.append(f'{id} {s:.2f} {b-a:.1f}s | {item[3]} | {h.strip()}')
    print(r,flush=True)
json.dump(meta,open('clips.json','w'),ensure_ascii=False)
print('\n'.join(rep));print(len(rep),'doubtful')
d=[m[4] for m in meta];print('len avg %.2f max %.2f min %.2f'%(sum(d)/len(d),max(d),min(d)))
