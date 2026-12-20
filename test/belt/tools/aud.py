from voice2 import *
from kokoro_onnx import Kokoro
K=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin')
O='/home/claude/carcophony.github.io/test/belt-voices/a/';os.makedirs(O,exist_ok=True)
rs=lambda w,f:np.interp(np.arange(int(len(w)/f))*f,np.arange(len(w)),w)
G="Oh, there you are! Come on in, love, sit yourself down. You would not believe the morning I've had. Honestly, it was brilliant!"
M="Cor, look at that! Blimey, I ain't seen one of them in years. My mate had one. Lovely thing, never started. Cost him a fortune, it did."
def ref(v,t,pitch=1):   # let the livelier system read a paragraph first, then use that as the example to copy
    w,sr=K.create(t,voice=v,speed=1.1,lang='en-gb');w=rs(w,pitch)
    x,_=pocket(t,w,sr,seed=3,steps=8);return (x/abs(x).max()*.7,SR)
R={'emma':ref('bf_emma',G),'isa':ref('bf_isabella',G),'dan':ref('bm_daniel',M),'fab':ref('bm_fable',M),'gruff':ref('bm_lewis',M,.88),'old':ref('bm_fable',M,.86)}
CALL=[('Red Audi!','rs2_red'),('Yellow Multipla!','multipla_yellow'),('Black Stag!','stag_black'),('Blue Cosworth!','escortcosworth_blue'),('White Countach!','countach_white'),('Green Range Rover!','rrclassic_green'),('Orange Capri!','capri_orange'),('Pink Beetle!','beetle_pink')]
QUIP=[('Head gasket.','b0'),('How much?','b2'),('Princess Anne had one of those.','o0'),("It's looking at me.",'o2'),('Nan had one.','b32'),('Oil leak.','b1'),('Bring a deckchair.','o9'),('Never starts.','b7')]
import json
D={}
def old(id,out):
    w=subprocess.run(['git','-C','/home/claude/carcophony.github.io','show',f'a515e5c:test/belt/a/{id}.mp3'],capture_output=True).stdout;open(O+out+'.mp3','wb').write(w)
who=['dan','emma','fab','isa']
for i,(t,id) in enumerate(CALL):
    old(id,f'A{i}')
    got=[]
    for j,v in enumerate([who[i%4]]+[x for x in who if x!=who[i%4]][:2]):
        q,y,h=call(t,R[v]);got.append(y);print('call',t,v,round(q,2),h)
    save(got[0],f'B{i}',.17,O)
    n=max(map(len,got))+2500;m=np.zeros(n)
    for y,d,g in zip(got,(0,700,1500),(1,.75,.7)): y=y/np.sqrt((y**2).mean());m[d:d+len(y)]+=y*g
    e=m.copy();e[2100:]+=m[:-2100]*.12;save(e,f'C{i}',.17,O)
    w=K.create(t.replace('Countach','Coontash'),voice=['bm_daniel','bf_emma','bm_fable','bf_isabella'][i%4],speed=1.1,lang='en-gb',trim=False)[0];save(tidy(w,.1,1.0),f'D{i}',.17,O)
for i,(t,id) in enumerate(QUIP):
    old(id,f'1{i}');open(O+f'2{i}.mp3','wb').write(open(OUT+id+'.mp3','rb').read())
    for n_,v in((3,'gruff'),(4,'old')):
        q,y,h=take(t,None,None,.12,1.0,8,R[v]);save(y,f'{n_}{i}',.16,O);print(n_,t,round(q,2),h)
json.dump([[c[0] for c in CALL],[q[0] for q in QUIP]],open('aud.json','w'))
