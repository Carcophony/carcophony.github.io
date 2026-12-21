exec(open('redo22c.py').read().split('# 2)')[0])
T='Were you facing the right way, sir?'
best=(-9,None,'')
for txt in('Were you... FACING the right way, sir?','Were you — facing — the right way, sir?','Were you FACING the right way, sir?'):
    for s in range(1,9):
        x,_=pocket('Very well, then. '+txt,REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
        _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('were')];fc=[q for q in ws if q[0].lower().startswith('facing')]
        if not st or not fc: continue
        y=x[int((st[0][1]-.06)*SR):];y0=st[0][1]-.06
        h=hear(tidy(y,.3,1.0))
        if difflib.SequenceMatcher(None,n(h),n(T)).ratio()<.88: continue
        a,b=int((fc[0][1]-y0)*SR),int((fc[0][2]+.25-y0)*SR)
        p=f0(y);pf=p[a//240:b//240];pf=pf[pf>0];pa=p[p>0]
        if len(pf)<3: continue
        loud=np.sqrt((y[a:b]**2).mean())/np.sqrt((y**2).mean())
        score=np.percentile(pf,90)/np.median(pa)+.5*loud
        print(txt[:22],s,round(score,2),h,flush=True)
        if score>best[0]: best=(score,tidy(y,.3,1.0),txt)
save(best[1],'s_v0',.14);print('KEPT',best[2],round(best[0],2),hear(best[1]))
