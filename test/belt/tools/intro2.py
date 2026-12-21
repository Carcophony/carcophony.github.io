from voice2 import *
import re
rest=", sir. Twenty cars will go by. Do watch closely. When the doors shut, you will be tested. And you will not know how until then."
best=None
for sp in ("Carvayer","Carvayor","Carveyer"):
    for s in range(1,7):
        x,_=pocket("Welcome to "+sp+rest,REF['a'][0],REF['a'][1],seed=s)
        y=tidy(x,.25,1.0);h=hear(y);w=re.search(r'welcome to (.*?), sir',h.lower())
        nm=w.group(1) if w else ''
        ok=(' ' not in nm.strip() and '-' not in nm) and ('vay' in nm or 'vey' in nm or 'veyor' in nm or 'vayer' in nm or 'vayor' in nm) and 'veer' not in nm
        rest_ok=difflib.SequenceMatcher(None,n(h.split('sir',1)[-1]),n(rest)).ratio()
        print(sp,s,'|',nm,'|',round(rest_ok,2),flush=True)
        if ok and rest_ok>.9 and (best is None or rest_ok>best[0]): best=(rest_ok,y,sp,s,nm)
    if best: break
save(best[1],'s_intro',.14);print('KEPT',best[2:])
