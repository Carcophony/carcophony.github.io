import numpy as np,soundfile as sf,subprocess,sys
from pk import words
SR=24000
def cut(r,a,b,id):
    w,sr=sf.read(f'rec/r{r}.wav');w=w-w.mean();x=w[int(a*sr):int(b*sr)];win=int(sr*.02);e=np.sqrt(np.convolve(x*x,np.ones(win)/win,'same'));m=e.max()
    on=np.where(e>m*.07)[0];t=np.where(e>m*.035)[0];x=x[max(0,on[0]-int(sr*.05)):min(len(x),t[-1]+int(sr*.16))].copy()
    sp=e[max(0,on[0]-int(sr*.05)):min(len(e),t[-1]+int(sr*.16))]>m*.07
    x=x/np.sqrt(np.mean(x[sp]**2))*.12;x=np.where(abs(x)>.95,np.tanh(x/.95)*.95,x)
    f=int(sr*.008);x[:f]*=np.linspace(0,1,f);g=int(sr*.05);x[-g:]*=np.linspace(1,0,g)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f64le','-ar',str(sr),'-ac','1','-i','-','-af','highpass=f=70','-b:a','64k',f'bloke_final/{id}.mp3'],input=x.astype('f8').tobytes(),check=True)
    print(id,round(len(x)/sr,2),words(x.astype('f4'),sr)[0])
cut(2,11.55,12.75,'eb02_05');cut(2,12.75,14.2,'eb02_06');cut(2,14.25,15.9,'eb_corblimey');cut(8,45.3,49.2,'eb08_16')
