exec(open('redo22c.py').read().split('# 2)')[0])
T='Were you facing the right way, sir?'
best=(-9,None,'')
for txt in('Were you... facing? The right way, sir?','Were you... facing... the right way, sir?','Now, were you facing? the right way, sir?'):
    for s in range(1,9):
        x,_=pocket('Very well, then. '+txt,REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
        _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('were')];fc=[q for q in ws if q[0].lower().startswith('fac')]
        if not st or not fc: continue
        y0=st[0][1]-.06;y=tidy(x[int(y0*SR):],.45,1.0);h=hear(y)
        if difflib.SequenceMatcher(None,n(h),n(T)).ratio()<.86: continue
        _,w2=words(y,SR);fc=[q for q in w2 if q[0].lower().startswith('fac')]
        if not fc: continue
        a=int(fc[0][1]*SR);nx=[q for q in w2 if q[1]>fc[0][1]+.05];b=int((nx[0][1] if nx else fc[0][1]+.6)*SR)
        p=f0(y[a:b]);p=p[p>0]
        if len(p)<6: continue
        rise=np.median(p[-max(2,len(p)//3):])/np.median(p[:max(2,len(p)//3)]);dur=(b-a)/SR
        score=rise+.6*min(dur,.8)
        print(txt[:24],s,'rise %.2f dur %.2f score %.2f'%(rise,dur,score),h,flush=True)
        if score>best[0]: best=(score,y,txt)
save(best[1],'s_v0',.14);print('KEPT',best[2],round(best[0],2),hear(best[1]))
