from voice2 import *
for k,s in(('citroends','Sitron D S'),('visagti','Sitron Visa')):
    for p,t in(('qc',f'What colour was the {s}?'),('qa',f'What came straight after the {s}?')):
        q,y,h=take(t,'a',[t.replace(s,'Citron'+s[6:])],.2,1.04,6);save(y,f'{p}_{k}',.14);print(p,k,round(q,2),h)
