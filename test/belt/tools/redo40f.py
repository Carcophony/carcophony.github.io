exec(open('redo40c.py').read().split('C=[]')[0])
C=[]
for txt in('Were you facing the right way, sir?','Were you facing the right way, sir??'):
    for s in range(1,13):
        x,_=pocket('Very well, then. '+txt,REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
        _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('were')]
        if not st: continue
        y=tidy(x[int((st[0][1]-.06)*SR):],.1,1.0);h=hear(y)
        if difflib.SequenceMatcher(None,n(h),n(T)).ratio()<.95: continue
        p=f0(y);end=p[-45:];end=end[end>0];g=pauses(y)
        if len(end)<6 or g>.11: continue
        q=np.median(end[-8:])/np.median(end[:12])
        print(txt[-6:],s,'rise %.2f gap %.2f'%(q,g),h,flush=True);C.append((q,y,txt,s))
C.sort(key=lambda c:-c[0]);b=C[0];save(b[1],'s_v0',.14);print('KEPT',b[2],b[3],'rise %.2f'%b[0],hear(b[1]))
