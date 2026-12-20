import numpy as np,glob,os,random,subprocess
from concurrent.futures import ThreadPoolExecutor
SR=24000;OUT='/home/claude/carcophony.github.io/test/belt/a/'
def rs(w,f): m=int(len(w)/f); return np.interp(np.arange(m)*f,np.arange(len(w)),w)
def one(f):
    id=os.path.basename(f)[:-4];r=random.Random(id);w=np.load(f).astype('f4')/32767
    e=np.convolve(abs(w),np.ones(480)/480,'same');on=np.where(e>.012)[0];w=w[max(0,on[0]-300):on[-1]+900]
    w=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','atempo=1.27','-f','f32le','-'],input=w.astype('f4').tobytes(),capture_output=True).stdout,'f4').copy()
    w=rs(w,r.uniform(1.03,1.09));o=np.zeros(len(w)+3000);o[:len(w)]+=w
    for k,g in((.975,.3),(1.025,.25)): x=rs(w,k)[:len(w)];o[120:120+len(x)]+=x*g
    o=np.tanh(o*2.0);e=o.copy()
    for d,g in((1900,.13),(3300,.07)): e[d:]+=o[:-d]*g
    e=e*.17/np.sqrt((e**2).mean());e=np.tanh(e*1.2)/1.2;e*=min(1.4,.8/abs(e).max());e[-800:]*=np.linspace(1,0,800)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','40k',OUT+id+'.mp3'],input=e.astype('f4').tobytes(),check=True);return len(e)/SR
d=list(ThreadPoolExecutor(3).map(one,sorted(glob.glob('raw/*.npy'))));print(len(d),'avg %.2f max %.2f'%(sum(d)/len(d),max(d)))
