from voice2 import *
L=[('s_intro',"Welcome to Carveyor, sir. Twenty cars will go by. Do watch closely. When the doors shut, you will be tested. And you will not know how until then."),('s_open2',"Here they come, sir.")]
for id,t in L:
    q,y,h=take(t,'a',[],.25,1.0,10);save(y,id,.14);print(id,round(q,2),round(len(y)/SR,1),h)
