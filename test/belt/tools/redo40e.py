exec(open('redo40c.py').read().split('C=[]')[0])
C=[]
for txt in('Were you facing the... er... right way, sir?',):
    for s in (10,5):
        x,_=pocket('Very well, then. '+txt,REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
        _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('were')]
        if not st: continue
        y=tidy(x[int((st[0][1]-.06)*SR):],.5,1.0)
        _,w2=words(y,SR);th=[q for q in w2 if q[0].lower().strip(',.') =='the'];rt=[q for q in w2 if q[0].lower().startswith('right')]
        if not th or not rt: continue
        h=hear(y);ok=difflib.SequenceMatcher(None,n(h.replace('uh','').replace('er','')),n(T)).ratio()
        if ok<.85: continue
        a=int((th[0][1]+.12)*SR);b=int(rt[0][1]*SR)
        mid=y[a:b];e=np.convolve(abs(mid),np.ones(240)/240,'same');voiced=(e>.03).sum()/SR
        if voiced<.15: continue          # needs an audible er
        # find the silence after the er and set it to ~0.28s
        on=np.where(e>.03)[0];erend=a+on[-1]+int(SR*.03)
        y2=np.concatenate([y[:erend],np.zeros(int(SR*.28)),y[b-int(SR*.02):]])
        early=y[:a];p=f0(early);gap=pauses(early) if len(early)>SR*.3 else 0
        score=-abs(voiced-.45)
        print(txt[:30],s,'er %.2f gap %.2f'%(voiced,gap),h,flush=True);C.append((score,y2,s,txt,h))
C.sort(key=lambda c:-c[0]);b=C[0];save(b[1],'s_v0',.14);print('KEPT',b[3],b[2],hear(b[1]))
