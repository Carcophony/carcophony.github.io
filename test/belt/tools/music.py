# Original light-entertainment tune, F major, swung, 152bpm
import pretty_midi as pm, numpy as np, random
random.seed(4)
B=60/152; m=pm.PrettyMIDI(initial_tempo=152)
I={n:pm.Instrument(p,name=n) for n,p in dict(tpt=56,tpt2=56,tbn=57,alto=65,tenor=66,xyl=13,glock=9,bass=32,pno=0,org=17,str=48).items()}; D=pm.Instrument(0,is_drum=True)
def sw(b): f=b%1; w=b-f; return (w+(f*4/3 if f<=.5 else 2/3+(f-.5)*2/3))*B   # swing eighths
def N(i,p,b,d,v=90): I[i].notes.append(pm.Note(int(min(127,v+random.randint(-5,5))),p,sw(b)+random.uniform(0,.008),sw(b+d)))
def drum(p,b,v): D.notes.append(pm.Note(int(v),p,sw(b),sw(b)+.1))
CH={'F6':(5,[0,4,7,9]),'D7':(2,[0,4,7,10]),'Gm7':(7,[0,3,7,10]),'C7':(0,[0,4,7,10]),'Bb6':(10,[0,4,7,9]),'Bdim':(11,[0,3,6,9]),'F7':(5,[0,4,7,10]),'A7':(9,[0,4,7,10]),'Dm7':(2,[0,3,7,10]),'G7':(7,[0,4,7,10])}
def voic(c,lo): r,iv=CH[c]; return sorted(next(p for p in range(lo,lo+12) if p%12==(r+x)%12) for x in iv)
def comp(bar,cs):   # cs: 4 chords per beat-pair => list of 2
    b0=bar*4
    for h,c in enumerate(cs):
        r,iv=CH[c]; root=next(p for p in range(33,45) if p%12==r)
        walk=[root,root+iv[1]] if h==0 else [root,root+(7 if iv[2]==7 else 6)]
        for j,p in enumerate(walk): N('bass',p,b0+h*2+j,.9,100)
        for p in voic(c,57): N('pno',p,b0+h*2+(.5 if h else 1),.4,62)
    for j in range(4):
        drum(51,b0+j,70 if j%2 else 58); drum(36,b0+j,45)
        if j%2: drum(51,b0+j+.5,48); drum(44,b0+j,70); drum(38,b0+j,52)
def mel(bar,seq,ins=('tpt','alto'),v=98,up=0):
    b=bar*4
    for p,d in seq:
        if p:
            for i in ins: N(i,p+up-(12 if i in('tenor','tbn') else 0)+(12 if i in('xyl','glock') else 0),b,d*.85,v-(14 if i in('xyl','glock') else 0))
        b+=d
def stab(bar,beat,c,d=.4,v=104):
    for i,lo in(('tbn',50),('tpt2',62),('tenor',55)): 
        for p in voic(c,lo)[-3:]: N(i,p,bar*4+beat,d,v-12)
    drum(49,bar*4+beat,70)
# intro fanfare 2 bars
for b,c in((0,'F6'),(1,'C7')): comp(b,[c,c])
mel(0,[(72,.5),(72,.5),(77,1),(81,.5),(84,1.5)]); mel(1,[(82,.5),(79,.5),(76,.5),(79,.5),(84,2)])
for b in(0,1.5,2.5): stab(0,b,'F6')
stab(1,0,'C7');stab(1,2,'C7',1.8)
Ach=[['F6','D7'],['Gm7','C7'],['F6','D7'],['Gm7','C7'],['F6','F7'],['Bb6','Bdim'],['F6','C7'],['F6','C7']]
Bch=[['Bb6','Bb6'],['Bb6','Bdim'],['F6','F6'],['D7','D7'],['G7','G7'],['G7','G7'],['Gm7','Gm7'],['C7','C7']]
A=[[(69,.5),(72,.5),(None,.5),(74,1),(72,.5),(69,1)],[(70,.5),(74,.5),(None,.5),(76,1),(74,.5),(70,1)],[(69,.5),(72,.5),(None,.5),(77,1),(76,.5),(74,1)],[(74,1),(73,.5),(74,.5),(76,1),(None,1)],
   [(77,.5),(77,.5),(None,.5),(81,1),(79,.5),(75,1)],[(74,.5),(77,.5),(None,.5),(82,1),(80,.5),(77,1)],[(81,1),(79,.5),(77,.5),(74,.5),(76,.5),(79,1)],[(77,1),(None,1),(72,.5),(72,.5),(77,1)]]
Bm=[[(82,1.5),(81,.5),(79,1),(77,1)],[(74,1),(77,1),(80,2)],[(81,1.5),(79,.5),(77,1),(72,1)],[(78,1),(81,1),(84,2)],[(83,1.5),(81,.5),(79,1),(74,1)],[(77,.5),(79,.5),(77,.5),(74,.5),(71,2)],[(70,1),(74,1),(77,1),(82,1)],[(84,.5),(None,.5),(84,.5),(None,.5),(84,1),(None,1)]]
bar=2
def secA(ins,riff):
    global bar
    for i in range(8):
        comp(bar,Ach[i]); mel(bar,A[i],ins)
        if riff and i%2: stab(bar,2.5,Ach[i][1]); stab(bar,3.5,Ach[i][1])
        bar+=1
def secB():
    global bar
    for i in range(8):
        comp(bar,Bch[i]); mel(bar,Bm[i],('alto','tenor'),92)
        for p in voic(Bch[i][0],60): N('str',p,bar*4,3.9,58)
        if i%2: mel(bar,[(None,2),(89,.5),(86,.5),(84,.5),(None,.5)],('glock',),80,-12)
        bar+=1
secA(('xyl','tpt'),False); secA(('tpt','alto','xyl'),True); secB(); secA(('tpt','alto','xyl'),True); secB(); secA(('tpt','tpt2','alto','xyl'),True)
comp(bar,['F6','F6']); stab(bar,0,'F6'); stab(bar,1.5,'C7'); stab(bar,2,'F6',2); mel(bar,[(81,.5),(None,1),(84,.5),(89,2)],('tpt','xyl'))
def out(mm,f): mm.instruments=[x for x in mm.instruments if x.notes]; mm.write(f)
m.instruments=list(I.values())+[D]; out(m,'work/belt.mid'); print('belt',m.get_end_time())
def sting(f,fn,bpmscale=1):
    global I,D
    I={n:pm.Instrument(x.program,name=n) for n,x in I.items()}; D=pm.Instrument(0,is_drum=True); fn(); q=pm.PrettyMIDI(initial_tempo=152); q.instruments=list(I.values())+[D]; out(q,f'work/{f}.mid')
def win(): comp(0,['F6','F6']);comp(1,['C7','F6']);mel(0,[(72,.5),(77,.5),(81,.5),(84,1),(81,.5),(84,1)],('tpt','xyl'));mel(1,[(82,.5),(79,.5),(84,1),(89,2)],('tpt','xyl'));[stab(0,x,'F6') for x in(0,2)];stab(1,0,'C7');stab(1,2,'F6',2)
def lose():
    for i,(p,d) in enumerate([(65,1),(64,1),(63,1),(62,3)]):
        for q in('tbn','tpt2'): N(q,p-(12 if q=='tbn' else 0),i*1.5,d*1.3,100)
    N('bass',38,4.5,3,100)
def right(): mel(0,[(84,.5),(89,1.2)],('glock','xyl'),100,-12)
def tick():  # 48s of nervous tick-tock with creeping bass
    for b in range(112):
        N('xyl',84 if b%2 else 79,b,.3,66)
        if b%4==0: N('bass',[41,44,46,47][(b//4)%4],b,1.2,84)
        if b%16==14: N('tpt2',72,b,.3,60);N('tpt2',71,b+.5,.8,60)
        if b>84: N('glock',72+(b-84)//4,b+.5,.2,70)
sting('win',win);sting('lose',lose);sting('right',right);sting('tick',tick)
