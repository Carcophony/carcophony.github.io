from pk import *
import json
out={}
for r in range(1,11):
    w,sr=sf.read(f'rec/r{r}.wav');w=w-w.mean();W=[];step=25;ov=3;t0=0;N=len(w)/sr
    while t0<N:
        a=t0;b=min(N,t0+step+ov);_,ws=words(w[int(a*sr):int(b*sr)],sr)
        for x in ws:
            s=x[1]+a
            if (s>=t0 or t0==0) and (s<t0+step or b>=N) and not (W and s<=W[-1][1]+.01): W.append([x[0],s,x[2]+a])
        t0+=step
    out[r]=W;print(r,len(W),' '.join(x[0] for x in W)[:300],flush=True)
json.dump(out,open('words.json','w'))
