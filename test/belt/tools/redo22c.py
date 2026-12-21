from voice2 import *
from pk import words
import soundfile as sf
w,sr=sf.read('ref22.wav');REF22=(np.concatenate([w,np.zeros(int(sr*.3)),w]),sr)
A='/home/claude/carcophony.github.io/test/belt/a/'
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').copy()
def f0(x):   # rough pitch track
    o=[];n=int(SR*.04);hop=int(SR*.01)
    for i in range(0,len(x)-n,hop):
        s=x[i:i+n]*np.hanning(n)
        if np.sqrt((s**2).mean())<.02: o.append(0);continue
        c=np.correlate(s,s,'full')[n-1:];lo,hi=int(SR/320),int(SR/70);k=lo+np.argmax(c[lo:hi])
        o.append(SR/k if c[k]>.3*c[0] else 0)
    return np.array(o)
def rise(x):
    p=f0(x);v=np.where(p>0)[0]
    if len(v)<10: return -9
    t=p[v];a=np.median(t[:len(t)//2]);b=np.median(t[-max(3,len(t)//5):]);return b/a
# 2) first part from the clip he likes, question re-made and picked for a rising end
old=load(A+'s_clock.mp3');_,W=words(old,SR);cut_at=[x for x in W if x[0].lower().startswith('which')][0][1]-.05
part1=old[:int(cut_at*SR)]
e=np.convolve(abs(part1),np.ones(240)/240,'same');last=np.where(e>.02)[0][-1];part1=part1[:last+int(SR*.12)]
best=(-9,None)
for s in range(1,13):
    x,_=pocket('Very well, then. Which cars went by?',REF22[0],REF22[1],seed=s);x=x/abs(x).max()*.7
    _,ws=words(x,SR);st=[q for q in ws if q[0].lower().startswith('which')]
    if not st: continue
    y=x[int((st[0][1]-.06)*SR):];y=tidy(y,.1,1.0);h=hear(y)
    if difflib.SequenceMatcher(None,n(h),n('Which cars went by?')).ratio()<.85: continue
    r=rise(y);print('take',s,round(r,2),h,flush=True)
    if r>best[0]: best=(r,y)
p1=part1/np.sqrt((part1**2).mean());p2=best[1]/np.sqrt((best[1]**2).mean())
save(np.concatenate([p1,np.zeros(int(SR*.32)),p2]),'s_clock',.14);print('clock rise',round(best[0],2))
# 32) "No, sir" lifted from "Alas, no, sir."
a=load(A+'w1.mp3');_,ws=words(a,SR);i=[q for q in ws if q[0].lower().startswith('no')][0][1]-.06
save(a[int(i*SR):]/np.sqrt((a[int(i*SR):]**2).mean()),'w0',.14);print('w0',hear(load(A+'w0.mp3')))
# 40) full "Were" with a run-up
q,y,h=call('Were you facing the right way, sir?',REF22,[],10,'Very well, then. ');save(y,'s_v0',.14);print('v0',q,h)
