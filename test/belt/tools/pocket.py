import sherpa_onnx as S,numpy as np,time,glob,os
D='/home/claude/tts/sherpa-onnx-pocket-tts-int8-2026-01-26.d/'
P=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(pocket=S.OfflineTtsPocketModelConfig(lm_flow=D+'lm_flow.int8.onnx',lm_main=D+'lm_main.int8.onnx',encoder=D+'encoder.onnx',decoder=D+'decoder.int8.onnx',text_conditioner=D+'text_conditioner.onnx',vocab_json=D+'vocab.json',token_scores_json=D+'token_scores.json'),num_threads=2,provider='cpu')))
def pocket(t,ref,sr,seed=1,steps=5,temp=.7):
    g=S.GenerationConfig();g.reference_audio=ref.astype('f4').tolist();g.reference_sample_rate=sr;g.num_steps=steps
    g.extra={'temperature':str(temp),'seed':str(seed),'max_reference_audio_len':'14'}
    a=P.generate(t,g);return np.array(a.samples),a.sample_rate
