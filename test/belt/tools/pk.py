import sherpa_onnx,numpy as np,soundfile as sf,time
d='/home/claude/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def words(x,sr):
    y=np.interp(np.arange(int(len(x)*16000/sr))*sr/16000,np.arange(len(x)),x).astype('f4');s=R.create_stream();s.accept_waveform(16000,np.concatenate([y,np.zeros(4000,'f4')]));R.decode_stream(s)
    r=s.result;W=[];cur=None
    for t,ts in zip(r.tokens,r.timestamps):
        if t.startswith((' ','▁')) or cur is None: cur=[t.strip(' ▁'),ts,ts+.08];W.append(cur)
        else: cur[0]+=t;cur[2]=ts+.08
    return r.text,W
if __name__=='__main__':
    w,sr=sf.read('rec/r4.wav');a=time.time();t,W=words(w[int(sr*60):int(sr*75)],sr);print(round(time.time()-a,1),t);print(W[:12])
