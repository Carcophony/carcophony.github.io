# The Auctioneer says the proper names, not my odd spellings
from voice2 import *
import re
os.makedirs('ok5',exist_ok=True)
W=dict(Capree='Capri',Citron='Citroen',Deeno='Dino',Corrahdo='Corrado',Renno='Renault',Cleeo='Clio',Daymler='Daimler',Espree='Esprit',Delorian='DeLorean',Alpeen='Alpine',Eevo='Evo',Abbart='Abarth',Evoke='Evoque',Corteena='Cortina',Mareena='Marina',Veesman='Wiesmann',Soobaroo='Subaru',Suzooki='Suzuki',Sahb='Saab',Spiker='Spyker',Maclaren='McLaren')
W['Bo-fighter']='Beaufighter';W['Guy-ardo']='Gallardo'
for k,c in CARS.items():
    if '{' in c['sp'] and k not in('rs2','dinocoupe'): continue
    s={'rs2':'Audi RS Two','dinocoupe':'Dino Coupe'}.get(k,c['sp']);o=s
    for a,b in W.items(): s=s.replace(a,b)
    s=re.sub(r'\b(?:[A-Z] )+[A-Z]\b',lambda m:m[0].replace(' ',''),s)
    if s==o and k not in('rs2','dinocoupe'): continue
    for p,t in(('qc',f'What colour was the {s}?'),('qa',f'What came straight after the {s}?')):
        id=f'{p}_{k}'
        if os.path.exists('ok5/'+id): continue
        q,y,h=take(t,'a',[t.replace(s,c['n'])],.2,1.04,6)
        if y is not None and q>=.85: save(y,id,.14)
        open('ok5/'+id,'w').write(f'{q:.2f} {t} => {h}')
print('auct done')
