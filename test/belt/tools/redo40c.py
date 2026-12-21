exec(open('redo22c.py').read().split('# 2)')[0])
T='Were you facing the right way, sir?'
def pauses(y):
    e=np.convolve(abs(y),np.ones(240)/240,'same');q=e<.02;m=0;c=0
    i0=np.where(~q)[0];y_=q[i0[0]:i0[-1]]
    for v in y_: c=c+1 if v else 0;m=max(m,c)
    return m/SR
C=[]
for txt in('Were you facing the right way, sir?','Were you FACING the right way, sir?','Were you, er, facing the right way, sir?'):
    for s in range(1,11):
        x,_=pocket('Very well, then. '+txt,REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
        _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('were')]
        if not st: continue
        y=tidy(x[int((st[0][1]-.06)*SR):],.12,1.0);h=hear(y)
        if difflib.SequenceMatcher(None,n(h),n(T)).ratio()<.9: continue
        _,w2=words(y,SR);fc=[q for q in w2 if q[0].lower().startswith('fac')]
        if not fc: continue
        p=f0(y);v=p[p>0];med=np.median(v);a=int(fc[0][1]*100);fp=p[a:a+45];fp=fp[fp>0]
        end=p[-40:];end=end[end>0]
        if len(fp)<4 or len(end)<4: continue
        lift=np.percentile(fp,85)/med;q=np.median(end[-8:])/np.median(end[:12]);gap=pauses(y)
        # one flowing line: a clear but not silly lift on 'facing', a questioning end, no break
        score=-abs(lift-1.35)-.5*abs(q-1.25)-3*max(0,gap-.12)
        C.append((score,y,txt,s,lift,q,gap,h));print(txt[:26],s,'lift %.2f end %.2f gap %.2f score %.2f'%(lift,q,gap,score),h,flush=True)
C.sort(key=lambda c:-c[0]);b=C[0];save(b[1],'s_v0',.14);print('KEPT',b[2],b[3],'lift %.2f end %.2f gap %.2f'%b[4:7],b[7])
