import numpy as np,subprocess,json,glob,os
SR=24000
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4').copy()
def env(x,w=.02): win=int(SR*w);return np.sqrt(np.convolve(x*x,np.ones(win)/win,'same'))
os.makedirs('bloke_final',exist_ok=True);L=[]
for f in sorted(glob.glob('bloke_clips/*.mp3')):
    x=load(f);e=env(x);m=e.max();on=np.where(e>m*.07)[0];a=max(0,on[0]-int(SR*.05));
    tail=np.where(e>m*.035)[0];b=min(len(x),tail[-1]+int(SR*.16))
    y=x[a:b].copy();f1=int(SR*.008);y[:f1]*=np.linspace(0,1,f1);g=int(SR*.05);y[-g:]*=np.linspace(1,0,g)
    id=os.path.basename(f)[:-4]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','64k','bloke_final/'+id+'.mp3'],input=y.astype('f4').tobytes(),check=True);L.append(len(y)/SR)
print('avg %.2f max %.2f min %.2f'%(np.mean(L),max(L),min(L)))
