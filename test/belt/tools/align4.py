import json,re,difflib
from functools import lru_cache
R=json.load(open('script_recs.json'));WS=json.load(open('words.json'))
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','0':'zero'}
def n(s): s=s.lower();s=re.sub(r'\d',lambda m:' '+NUM[m[0]]+' ',s);return re.sub(r'[^a-z]','',s)
plan={};bad=[]
for r in range(1,11):
    L=[n(x[3]) for x in R[r-1]];RAW=[x[3] for x in R[r-1]];W=WS[str(r)];NW=[n(x[0]) for x in W];m=len(L);K=len(W);NEG=-1e9
    # f[j][e]: lines <j placed, last used word e
    f=[[NEG]*(K+1) for _ in range(m+1)];bk=[[None]*(K+1) for _ in range(m+1)];f[0][0]=0
    for j in range(m):
        lw=max(1,len(RAW[j].split()))
        for e0 in range(K+1):
            v=f[j][e0]
            if v==NEG: continue
            for s in range(e0,min(K,e0+30)):
                skip=s-e0
                for k in range(1,lw+4):
                    e=s+k
                    if e>K: break
                    t=''.join(NW[s:e]);sc=difflib.SequenceMatcher(None,t,L[j]).ratio() if t else 0
                    val=v+sc-skip*.03+s*.0005
                    if val>f[j+1][e]: f[j+1][e]=val;bk[j+1][e]=(e0,s)
    e=max(range(K+1),key=lambda x:f[m][x]);j=m
    while j>0:
        e0,s=bk[j][e];t=' '.join(x[0] for x in W[s:e]);sc=difflib.SequenceMatcher(None,n(t),L[j-1]).ratio()
        plan[f'{r}-{j-1}']=[W[s][1],W[e-1][2],W[e][1] if e<K else None,W[s-1][2] if s>0 else None,round(sc,2),t]
        if sc<.7: bad.append(f'R{r} #{j} {sc:.2f} | {RAW[j-1]} | heard: {t}')
        e=e0;j-=1
    print(r,'done',flush=True)
print('\n'.join(sorted(bad,key=lambda x:(int(x[1:x.index(' ')]),int(x.split('#')[1].split()[0])))));print(len(bad))
json.dump(plan,open('plan4.json','w'))
