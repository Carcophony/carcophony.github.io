/* Buy, Borrow, Flog or Scrap, the working copy, from Reference Game 2: the rules. No pictures in here, so it can be tested on its own.
   Every car you have, bought or borrowed, sits in a space and you want it to go up.
   A borrowed car costs 10% now, and the owner gets the price of the day you took it when you flog it.
   You hear something, you decide, and the paper tells you there and then. Same turn as the Reference Game. */
(function(root){
/* key: [price in £1,000s (made up for the game), type, temperament: 0 hardly ever goes wrong, 1 average, 2 a bit more] */
const T=`2000gt 250 X 1|205gti 14 R 1|288gto 300 P 1|300sl 280 X 1|512bb 170 X 2|812 190 P 1|911targa 65 C 0|930turbo 110 X 1|959 290 P 1|alfa164sw 8 R 2|alfa75 9 C 2|alfa8c 180 P 1|alfaspider 26 C 2|alpine 85 C 1|arnage 30 P 2|astonv8 140 X 2|az1 16 R 1|boxsterspyder 75 P 0|camargue 55 X 1|capri 20 C 1|citroends 35 C 2|citroensm 48 C 2|corvette_c1 75 C 1|countach 180 P 2|countachlp400 240 X 2|cullinan 210 P 0|dawn 170 P 1|db7 32 P 2|dinocoupe 38 C 2|dinospider 95 X 2|dolomite 12 C 2|enzo 320 P 1|escortcosworth 70 C 1|esprits3 38 C 2|espritv8 40 P 2|etyperoadster 130 X 1|etypev12 75 C 2|evo6 42 C 1|f1 340 P 1|f40 260 P 1|f430 95 P 1|f50 310 P 1|ferrari400 45 X 2|fiat127 5 R 2|fiesta 6 R 1|fiestaxr2 12 R 1|fiestaxr2mk2 9 R 1|firenza 28 C 1|flyingspur 110 P 1|fordgt 230 P 0|frazertickford 7 R 2|gallardo 85 P 1|golfgti2 13 R 0|gt2rs 200 P 0|hondabeat 8 R 0|hondas800 30 C 1|hustler 8 R 2|interceptor 60 X 2|jimny 11 R 1|laferrari 330 P 1|lagonda 45 X 2|lfa 280 P 0|lm002 190 P 2|lotusomega 65 C 1|m3e30 72 C 0|m5touring 48 C 1|mc20 130 P 1|mercsl 28 C 0|mgb 11 C 1|mini 15 R 1|minicoopers 5 R 1|miura 270 X 2|mr2 9 R 0|nsx 120 P 0|peugeot104 4 R 1|peugeot504 45 C 1|polo 6 R 0|purosangue 240 P 1|quattroporte3 22 C 2|r5gtturbo 14 R 2|rclass 22 P 2|rcz 7 R 1|roverp5b 15 C 1|rs200 160 X 1|saab900 12 R 1|sagaris 60 P 2|sambar 5 R 0|scimitar 10 C 1|sierra 80 C 1|silvercloud 70 X 1|slr 190 P 1|sls 160 P 1|spyker 180 P 2|stiletto 7 R 2|stratos 210 X 2|streetwise 2 R 2|styper 9 C 2|thema832 18 C 2|tr6 22 C 2|transit 18 R 1|twingo 4 R 1|tz3 250 P 1|viper 70 P 1|visagti 8 R 2|volvo850 9 R 0|w116 24 C 0|w124estate 14 R 0|xj6 14 C 2|xjs 12 C 2|xk150 85 C 1|astondb6 250 X 1|astondbs 110 X 2|bmw850 28 C 2|bristolfighter 240 P 1|daytona 330 X 1|defender 38 C 1|dino246 280 X 1|discovery4 14 R 2|evoque 13 R 2|freelander 3 R 2|m1 320 X 1|nsx1 75 C 0|r390 340 P 1|rrclassic 32 C 2|sd1 13 C 2|xj220 320 P 2|190evo2 190 X 1|2cv 9 R 1|abarth500 28 C 1|abarth595 12 R 1|alfa164 7 R 2|allegro 3 R 2|astragte1 14 R 1|astragte2 18 R 1|avantime 5 R 2|beetle 11 R 0|cortina5 10 R 1|dbx 130 P 1|delorean 48 C 2|gtrnismo 125 P 0|imprezagc8 17 R 1|marinatc 6 R 2|mgmaestro 5 R 2|monzagse 15 C 1|multipla 2 R 1|mx5 6 R 0|p405 8 R 1|p928 26 C 2|panda4x4 9 R 1|puma 4 R 1|r5turbo 90 C 1|rapide 50 P 2|sec 27 C 1|stag 18 C 2|tr7 8 R 2|urquattro 58 C 1|aero8 55 P 1|mgxpowersv 45 P 2|wiesmann 160 P 1|bristol411 50 C 1|beaufighter 34 C 2|civicfk2 18 R 0|evora 32 P 1|manta400 90 C 1|z3mcoupe 38 C 1|rs2 48 C 1|m3e46 24 C 1|diablo 230 X 2|corrado 11 C 2|240z 42 C 1|m2cs 58 P 0|griffith 36 C 2|cliov6 44 C 1|clkdtm 240 P 1|vanquish 75 P 2|facel 130 X 1|2002turbo 95 C 1|daimlersov 13 C 2|thesis 4 C 2|roverp6 10 C 1|marcos 14 C 2|astravxr 5 R 1|z1 52 C 1`;
const CAR={};T.split('|').forEach(r=>{const[k,p,b,t]=r.split(' ');CAR[k]={p:p*1000,bay:b,t:+t}});
const BUY=['A','B','C'],LEND=['X','Y'],BAYS=[...BUY,...LEND],START=100000,CARDS=10,SCRAP=500,FEE=.1;
/* How often a car goes wrong, by temperament. Only one thing goes wrong in a turn, and a car that's been wrong has had its go. */
const WRONG=[.05,.17,.25],SOFT=.7;
const feeOn=p=>Math.max(100,Math.round(p*FEE/100)*100);
function rnd(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const tidy=n=>n<20000?Math.max(500,Math.round(n/500)*500):n<100000?Math.round(n/1000)*1000:Math.round(n/5000)*5000;
const small=n=>n<2000?Math.max(100,Math.round(n/100)*100):n<20000?Math.round(n/500)*500:Math.round(n/1000)*1000;
const TRUTH={bloke:.3,auct:.6,eb:.82};

/* out: the cars already seen in earlier games, oldest first. Dealt like a real pack. Leave it empty and the same seed always gives the same game. */
function newGame(seed,groups,out,story){
  const r=rnd(seed),g={seed,r,groups:groups||[],price:{},bays:{},cash:START,i:0,phase:'card',log:[],used:{},bits:{}};BAYS.forEach(b=>g.bays[b]=null);
  const U=(a,b)=>a+(b-a)*r(),pick=a=>a[Math.floor(r()*a.length)];g.U=U;g.pick=pick;
  for(const k in CAR)g.price[k]=CAR[k].p;
  const keys=Object.keys(CAR),seen=out||[],take=f=>{let l=keys.filter(k=>!g.used[k]&&f(CAR[k],k));const n=l.filter(k=>!seen.includes(k));l=n.length?n:l.sort((a,b)=>seen.indexOf(a)-seen.indexOf(b)).slice(0,Math.ceil(l.length/3));const c=pick(l);g.used[c]=1;return c};
  /* The two cars you start with can be anything from £4,000 to £40,000, and they're part of your £100,000 */
  put(g,'A',take(c=>c.p>=4000&&c.p<=14000),{own:1});put(g,'B',take(c=>c.p>14000&&c.p<=40000),{own:1});
  g.cash=START-g.price[g.bays.A.car]-g.price[g.bays.B.car];
  const bands=[c=>c.p<=20000,c=>c.p<=20000,c=>c.p<=20000,c=>c.p>20000&&c.p<=60000,c=>c.p>20000&&c.p<=60000,c=>c.p>60000&&c.p<=110000,c=>c.p>60000&&c.p<=110000,c=>c.p>110000&&c.p<=200000,c=>c.p>110000&&c.p<=200000,c=>c.p>200000];
  const dear=b=>bands.indexOf(b)>6,order=bands.map(b=>[b,r()]).sort((a,b)=>a[1]-b[1]);
  for(let j=0;j<2;j++)if(dear(order[j][0])){const m=order.findIndex((o,n)=>n>2&&!dear(o[0]));[order[j],order[m]]=[order[m],order[j]]}
  const who=['bloke','bloke','bloke','bloke','auct','auct','auct','eb','eb',pick(['bloke','auct','eb'])].map(w=>[w,r()]).sort((a,b)=>a[1]-b[1]).map(w=>w[0]);
  /* story(car) gives [who, up] if that car's got a story you haven't heard. He gets to tell it if it's his turn. */
  const left=[...who];g.deck=order.map(o=>({car:take(o[0])}));
  for(const d of g.deck.map(d=>[d,r()]).sort((a,b)=>a[1]-b[1]).map(x=>x[0])){const s=story&&story(d.car),n=s?left.indexOf(s[0]):-1;if(n<0||r()>.85)continue;left.splice(n,1);d.who=s[0];d.up=!!s[1];d.story=1}
  for(const d of g.deck){if(!d.who){d.who=left.pop();d.up=d.who=='auct'||r()<.6}d.run=d.up&&r()<.3}
  g.deck.filter(d=>CAR[d.car].p<=60000&&CAR[d.car].p>=3000).map(d=>[d,r()]).sort((a,b)=>a[1]-b[1]).slice(0,r()<.5?1:2).forEach(([d])=>d.bit=1);
  g.start=worth(g);deal(g);return g}
function put(g,b,k,o){g.bays[b]={car:k,paid:g.price[k],fee:0,turns:0,spent:0,...o}}
function deal(g){const d=g.deck[g.i];if(d.run){d.was=g.price[d.car];g.price[d.car]=tidy(d.was*g.U(1.15,1.35))}d.at=g.price[d.car];if(d.bit)g.bits[d.car]=Math.max(tidy(d.at*g.U(1.3,1.7)),d.at+500);g.phase='card'}

const bitsOf=(g,k)=>Math.max(SCRAP,g.bits[k]||0);
/* What a car would bring at the bell, and what's yours after the owner's had his */
const val=(g,c)=>c.mot?bitsOf(g,c.car):Math.max(g.price[c.car],g.bits[c.car]||0);
const yours=(g,c)=>val(g,c)-(c.lent?c.paid:0);
const cars=g=>BAYS.filter(b=>g.bays[b]);
const worth=g=>g.cash+cars(g).reduce((s,b)=>s+yours(g,g.bays[b]),0);
/* Everything a car has had out of you */
const inIt=c=>c.paid+c.fee+c.spent;

function can(g){const p=g.deck[g.i].at,fee=feeOn(p),fb=BUY.find(b=>!g.bays[b]),fl=LEND.find(b=>!g.bays[b]);
  return{fee,buy:!!fb&&p<=g.cash,borrow:!!fl&&fee<=g.cash,fullBuy:!fb,fullLend:!fl,short:Math.max(0,p-g.cash),feeShort:Math.max(0,fee-g.cash)}}
function call(g,what){const d=g.deck[g.i],c=can(g);if(g.phase!='card')return null;let b=null;
  if(what=='buy'){if(!c.buy)return null;b=BUY.find(b=>!g.bays[b]);g.cash-=d.at;put(g,b,d.car,{})}
  else if(what=='borrow'){if(!c.borrow)return null;b=LEND.find(b=>!g.bays[b]);g.cash-=c.fee;d.fee=c.fee;put(g,b,d.car,{lent:1,fee:c.fee})}
  d.no=c;d.call=what;d.out=land(g,d,d.car);shake(g,d);g.phase='news';return b||what}

/* Now and then something bigger moves a whole group of cars, one of yours among them */
function shake(g,d){const r=g.r,o=d.out;o.also=null;if(r()>=.35||!g.groups.length)return;const mine=cars(g).map(b=>g.bays[b].car);
  const live=g.groups.filter(x=>!g.used['ev'+x.id]&&(!x.after||g.used['ev'+x.after])&&mine.some(k=>k!=d.car&&(x.up.test(k)||x.down.test(k)))&&!x.up.test(d.car)&&!x.down.test(d.car));
  if(!live.length)return;const x=g.pick(live);g.used['ev'+x.id]=1;const u=g.U(1.2,1.45),w=g.U(.7,.86),mv=[];
  for(const k in g.price){const f=x.up.test(k)?u:x.down.test(k)?w:0;if(f){const a=g.price[k];g.price[k]=tidy(a*f);if(mine.includes(k))mv.push([k,a,g.price[k]])}}
  o.also={id:x.id,moves:mv}}
/* The walk round the garage: at most one thing goes wrong */
function round(g){if(g.phase!='news')return null;const r=g.r,U=g.U,L=cars(g);let ev=null;g.ask=null;
  for(const[b]of L.map(b=>[b,r()]).sort((a,b)=>a[1]-b[1])){const c=g.bays[b],v=g.price[c.car],t=CAR[c.car].t;c.turns++;
    if(ev)continue;
    if(c.stuck){ev={bay:b,car:c.car};if(r()<.5){c.stuck=0;ev.kind='part'}else ev.kind='stuck2';continue}
    if(c.mot)continue;
    if(!c.had&&r()<WRONG[t]){c.had=1;const y=r();ev={bay:b,car:c.car};
      if(y<.2&&CAR[c.car].bay!='P'&&c.turns>1&&v>=2000&&v<=40000){ev.kind='mot';ev.cost=small(v*U(.15,.7));c.mot=ev.cost;g.ask=ev}
      else if(y<.74){ev.kind='bill';ev.to=tidy(v*U(.7,.86));if(ev.to>=v)ev.to=Math.max(500,v-500);ev.cost=small(Math.max(200,(v-ev.to)*U(.35,1)));g.ask=ev}
      else if(y<.9){const n=tidy(v*U(.85,.95));ev.kind='rot';ev.lost=v-n;g.price[c.car]=n;if(!ev.lost)ev=null}
      else{ev.kind='stuck';c.stuck=1}}
    else if(r()<.13){const n=tidy(v*U(1.1,1.25));if(n>v){ev={bay:b,car:c.car,kind:'nice',won:n-v};g.price[c.car]=n}}}
  g.event=ev;g.phase='garage';return ev}
function decide(g,pay){const L=g.ask;if(!L)return null;const c=g.bays[L.bay];
  if(pay){if(g.cash<L.cost)return null;g.cash-=L.cost;c.spent+=L.cost;c.mot=0}
  else if(L.kind=='bill')g.price[L.car]=L.to;
  L.done=pay?'paid':L.kind=='mot'?'wait':'hit';g.ask=null;return L}
function payMot(g,b){const c=g.bays[b];if(!c||!c.mot||g.cash<c.mot)return 0;g.cash-=c.mot;c.spent+=c.mot;c.mot=0;return 1}

/* Turning the card: everything you heard comes true, or doesn't */
function land(g,t,k){const U=g.U,r=g.r,p=g.price[k],o={car:k,from:p};let m;o.truth=r()<TRUTH[t.who];
  if(r()<.07){o.kind='flat';m=1}
  else if(t.up&&o.truth){if(t.run&&r()<.65){o.kind='slip';m=U(.87,.95)}else if(r()<.28){o.kind='soar';m=U(1.6,2)}else{o.kind='up';m=U(1.18,1.45)}}
  else if(t.up){o.kind='down';m=t.run?U(.58,.72):U(.62,.82)}
  else if(o.truth){o.kind='down';m=U(.6,.8)}
  else{o.kind='up';m=U(1.18,1.5)}
  if(m>1)m=1+(m-1)*(p<=15000?2.1:p>200000?.6:p>100000?.8:1);else if(p>100000)m=1-(1-m)*SOFT;
  o.right=o.kind=='flat'?null:o.truth;o.to=m==1?p:tidy(p*m);if(o.to==p&&m!=1)o.to=Math.max(500,p+(m>1?500:-500));
  g.price[k]=o.to;return o}
const last=g=>g.i>=CARDS-1;
function next(g){if(g.phase!='garage'||g.ask||last(g))return 0;g.i++;deal(g);return 1}

/* Why you can't sell this one just now, or nothing if you can */
const busy=(g,b)=>!!g.ask&&g.ask.bay==b;
function stop(g,b,bits){const c=g.bays[b];if(!c||g.phase=='end')return'none';if(busy(g,b)&&!bits)return'busy';if(!bits&&c.mot)return'mot';if(!bits&&c.stuck)return'stuck';
  const v=bits?bitsOf(g,c.car):g.price[c.car];return c.lent&&g.cash+v<c.paid?'poor':''}
function sell(g,b,how){const c=g.bays[b];if(stop(g,b,how=='scrap'))return 0;if(busy(g,b)){g.ask.done='scrap';g.ask=null}
  const v=how=='scrap'?bitsOf(g,c.car):g.price[c.car];g.cash+=v-(c.lent?c.paid:0);g.bays[b]=null;const l={car:c.car,call:how,at:v,paid:c.paid,own:c.own,lent:c.lent,fee:c.fee,spent:c.spent,gain:v-inIt(c)};g.log.push(l);return l}
const flog=(g,b)=>sell(g,b,'flog'),scrap=(g,b)=>sell(g,b,'scrap');
function ring(g){if(g.phase=='end')return g.end;if(g.ask)return 0;const e={cash:g.cash,rows:cars(g).map(b=>{const c=g.bays[b];return{car:c.car,v:val(g,c),mine:yours(g,c),lent:c.lent,owner:c.lent?c.paid:0,mot:!!c.mot,bits:val(g,c)>g.price[c.car]}})};
  e.total=worth(g);e.profit=e.total-START;g.phase='end';return g.end=e}
/* What every car really made you. They add up to your profit. */
function tally(g){const m={};g.log.forEach(l=>m[l.car]={gain:l.gain,spent:l.spent,own:l.own,lent:l.lent});
  cars(g).forEach(b=>{const c=g.bays[b];m[c.car]={gain:val(g,c)-inIt(c),spent:c.spent,own:c.own,lent:c.lent}});return m}
const broke=g=>worth(g)<=0;
root.Dealer={CAR,BAYS,BUY,LEND,START,CARDS,TRUTH,newGame,worth,val,yours,inIt,cars,can,call,decide,payMot,round,last,next,stop,flog,scrap,tally,bitsOf,ring,broke,busy,rnd};
})(typeof module=='object'?module.exports:window);
