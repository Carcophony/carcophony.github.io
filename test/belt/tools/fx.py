import numpy as np,subprocess
from scipy.signal import butter,sosfilt
SR=24000;O='/home/claude/carcophony.github.io/test/belt/a/';r=np.random.default_rng(7)
def bp(x,a,b,n=2): return sosfilt(butter(n,[a,b],'band',fs=SR,output='sos'),x)
def save(w,id,pk=.8): 
    w=w/abs(w).max()*pk; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','56k',O+id+'.mp3'],input=w.astype('f4').tobytes(),check=True)
t=lambda d:np.arange(int(SR*d))/SR
def room(x,s=.5):
    n=int(SR*s);h=r.standard_normal(n)*np.exp(-np.arange(n)/SR*9/s*.7);h=bp(h,200,5000);return x+np.convolve(x,h/np.sqrt((h**2).sum()),'full')[:len(x)]*.35
# doors: rolling whoosh + clunk
a=t(1.5);w=bp(r.standard_normal(len(a)),120,900)*np.interp(a,[0,.15,.9,1.12,1.5],[0,1,.8,.1,0])*(1+.35*np.sin(2*np.pi*17*a));c=np.zeros(len(a));i=int(1.1*SR);k=t(.35);c[i:i+len(k)]=np.sin(2*np.pi*70*k)*np.exp(-k*16)*3+bp(r.standard_normal(len(k)),300,2500)*np.exp(-k*55)*3
save(room(w+c),'fx_door')
# gavel: two knocks
a=t(.9);g=np.zeros(len(a))
for s,v in((0,1),(.26,.85)):
    k=t(.4);i=int(s*SR);g[i:i+len(k)]+=v*(sum(np.sin(2*np.pi*f*k)*np.exp(-k*d)*q for f,d,q in((310,38,1),(820,55,.6),(1730,80,.35)))+bp(r.standard_normal(len(k)),500,6000)*np.exp(-k*160)*1.2)
save(room(g),'fx_gavel',.9)
# applause: 70 people clapping out of time
a=t(4.5);w=np.zeros(len(a)+4000)
for p in range(70):
    rate=r.uniform(3.6,5.4);s=r.uniform(0,.5);f=r.uniform(700,1900);v=r.uniform(.3,1);k=t(.03);stop=r.uniform(2.6,4.3)
    while s<stop:
        x=bp(r.standard_normal(len(k)),f*.6,min(f*2.2,9000),1)*np.exp(-k*r.uniform(130,220))*v;i=int(s*SR);w[i:i+len(k)]+=x;s+=1/rate*r.uniform(.88,1.12)
save(room(w[:len(a)]*np.interp(a,[0,.3,2.5,4.5],[.2,1,.8,0]),.7),'fx_clap',.8)
a=t(.5);save(np.tanh(3*(np.sign(np.sin(2*np.pi*98*a))+np.sign(np.sin(2*np.pi*104*a))))*np.interp(a,[0,.01,.42,.5],[0,1,1,0]),'fx_buzz',.5)
# belt: seamless low rumble with roller clicks
n=SR*2;x=np.fft.irfft(np.fft.rfft(r.standard_normal(n))*np.array([0 if f<45 or f>320 else 1/np.sqrt(f) for f in np.fft.rfftfreq(n,1/SR)]),n);x/=abs(x).max();k=t(.03)
for j in range(8): i=int(j*n/8);x[i:i+len(k)]+=bp(r.standard_normal(len(k)),900,2600)*np.exp(-k*170)*.35
save(x,'fx_rumble',.45)
# crowd noises from the voices themselves
from kokoro_onnx import Kokoro
K=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin');V=['bf_alice','bf_emma','bf_isabella','bf_lily','bm_daniel','bm_fable','bm_george','bm_lewis']
def mob(ph,id,d,bend,n=26,hiss=0):
    L=int(SR*d);o=np.zeros(L);src=[]
    for v in V:
        for s in(.75,.95): w=K.create(ph,voice=v,speed=s,is_phonemes=True)[0];i=np.where(abs(w)>.015)[0];src.append(w[i[0]:i[-1]])
    for j in range(n):
        w=src[j%len(src)];f=r.uniform(.84,1.2);m=int(len(w)/f);p=np.linspace(0,1,m);rate=f*(1+bend*(p-.5));idx=np.cumsum(rate);x=np.interp(idx,np.arange(len(w)),w,right=0);i=int(r.uniform(0,.22)*SR);x=x[:L-i];o[i:i+len(x)]+=x*r.uniform(.5,1)/np.sqrt((w**2).mean())
    save(np.tanh(room(o,.6)/abs(o).max()*1.6),id,.8)
mob('ˈuːːːː!','fx_ooh',2.2,.18);mob('ˈɔːːːː.','fx_aww',2.2,-.3);mob('jˈeɪːːːː!','fx_cheer',2.6,.1,34)
