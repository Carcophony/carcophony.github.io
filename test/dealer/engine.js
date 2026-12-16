/* Buy, Borrow, Flog or Scrap: the rules. No pictures in here, so it can be tested on its own. */
(function(root){
/* key: [price in £1,000s (made up for the game), bay, temperament]
   bay: P prestige, C classic, R runabout, X a prestige classic (fits P or C)
   temperament: 0 never goes wrong, 1 average, 2 trouble */
const T=`2000gt 250 X 1|205gti 14 R 1|288gto 300 P 1|300sl 280 X 1|512bb 170 X 2|812 190 P 1|911targa 65 C 0|930turbo 110 X 1|959 290 P 1|alfa164sw 8 R 2|alfa75 9 C 2|alfa8c 180 P 1|alfaspider 26 C 2|alpine 85 C 1|arnage 30 P 2|astonv8 140 X 2|az1 16 R 1|boxsterspyder 75 P 0|camargue 55 X 1|capri 20 C 1|citroends 35 C 2|citroensm 48 C 2|corvette_c1 75 C 1|countach 180 P 2|countachlp400 240 X 2|cullinan 210 P 0|dawn 170 P 1|db7 32 P 2|dinocoupe 38 C 2|dinospider 95 X 2|dolomite 12 C 2|enzo 320 P 1|escortcosworth 70 C 1|esprits3 38 C 2|espritv8 40 P 2|etyperoadster 130 X 1|etypev12 75 C 2|evo6 42 C 1|f1 340 P 1|f40 260 P 1|f430 95 P 1|f50 310 P 1|ferrari400 45 X 2|fiat127 5 R 2|fiesta 6 R 1|fiestaxr2 12 R 1|fiestaxr2mk2 9 R 1|firenza 28 C 1|flyingspur 110 P 1|fordgt 230 P 0|frazertickford 7 R 2|gallardo 85 P 1|golfgti2 13 R 0|gt2rs 200 P 0|hondabeat 8 R 0|hondas800 30 C 1|hustler 8 R 2|interceptor 60 X 2|jimny 11 R 1|laferrari 330 P 1|lagonda 45 X 2|lfa 280 P 0|lm002 190 P 2|lotusomega 65 C 1|m3e30 72 C 0|m5touring 48 C 1|mc20 130 P 1|mercsl 28 C 0|mgb 11 C 1|mini 15 R 1|minicoopers 5 R 1|miura 270 X 2|mr2 9 R 0|nsx 120 P 0|peugeot104 4 R 1|peugeot504 45 C 1|polo 6 R 0|purosangue 240 P 1|quattroporte3 22 C 2|r5gtturbo 14 R 2|rclass 22 P 2|rcz 7 R 1|roverp5b 15 C 1|rs200 160 X 1|saab900 12 R 1|sagaris 60 P 2|sambar 5 R 0|scimitar 10 C 1|sierra 80 C 1|silvercloud 70 X 1|slr 190 P 1|sls 160 P 1|spyker 180 P 2|stiletto 7 R 2|stratos 210 X 2|streetwise 2 R 2|styper 9 C 2|thema832 18 C 2|tr6 22 C 2|transit 18 R 1|twingo 4 R 1|tz3 250 P 1|viper 70 P 1|visagti 8 R 2|volvo850 9 R 0|w116 24 C 0|w124estate 14 R 0|xj6 14 C 2|xjs 12 C 2|xk150 85 C 1`;
const CAR={};T.split('|').forEach(r=>{const[k,p,b,t]=r.split(' ');CAR[k]={p:p*1000,bay:b,t:+t}});
const BAYS=['P','C','R'],CARDS=10,OWE_MAX=2,FEE=.1;
/* Borrowing costs a one-off fee, paid up front */
const feeOn=p=>Math.max(100,Math.round(p*FEE/100)*100);
/* Real donors: [the car you break, the car that needs the part, the part] */
const PAIRS=[['citroensm','esprits3','gearbox'],['dinocoupe','stratos','engine'],['capri','scimitar','engine'],['visagti','205gti','engine'],['roverp5b','mgb','engine'],['xj6','etyperoadster','engine'],['xjs','etypev12','engine'],['lagonda','astonv8','engine'],['mini','hustler','everything']];
/* Cars that a man with a trailer might want for one good part */
const WANTED=[...PAIRS.map(p=>p[0]),'interceptor','ferrari400','fiestaxr2','stiletto','m5touring','rclass'];
/* An empty showroom looks bad, so somebody leaves one of these in it. You can't flog it until you've bought something. */
const HEAPS='streetwise peugeot104 twingo fiat127 fiesta polo sambar transit volvo850 saab900 dolomite styper'.split(' ').filter(k=>CAR[k]);
const RARE='rs200 lagonda hustler frazertickford lotusomega m5touring stratos firenza sagaris miura 2000gt camargue alfa8c'.split(' ');
const lift=p=>tidy(p*(p<30000?2.2:p<80000?1.6:p<150000?1.35:1.2));
/* A car can always use a posher bay than it needs, never a humbler one */
const FITS=k=>({X:['P','C'],P:['P'],C:['C','P'],R:['R','C','P']})[CAR[k].bay];

/* A random number machine that gives the same run for the same seed */
function rnd(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const tidy=n=>n<20000?Math.max(500,Math.round(n/500)*500):n<100000?Math.round(n/1000)*1000:Math.round(n/5000)*5000;
const small=n=>n<2000?Math.max(100,Math.round(n/100)*100):n<20000?Math.round(n/500)*500:Math.round(n/1000)*1000;

const TRUTH={bloke:.3,auct:.6,eb:.82};
function newGame(seed,groups,rumours){
  const r=rnd(seed),g={seed,r,groups:groups||[],rumours:rumours||[],price:{},bays:{P:null,C:null,R:null},owes:[],cash:100000,i:0,phase:'card',log:[],fees:0,used:{},bits:{}};
  const U=(a,b)=>a+(b-a)*r(),pick=a=>a[Math.floor(r()*a.length)];g.U=U;g.pick=pick;
  for(const k in CAR)g.price[k]=CAR[k].p;
  const keys=Object.keys(CAR),take=f=>{const c=pick(keys.filter(k=>!g.used[k]&&f(CAR[k],k)));g.used[c]=1;return c};
  put(g,'R',take(c=>c.bay=='R'&&c.p<=12000&&c.p>=4000),0);
  put(g,'C',take(c=>c.bay=='C'&&c.p>=10000&&c.p<=28000),0);
  /* Ten cards: a spread of cheap, middling and silly money, and nothing silly to start with */
  const bands=[c=>c.p<=20000,c=>c.p<=20000,c=>c.p<=20000,c=>c.p>20000&&c.p<=60000,c=>c.p>20000&&c.p<=60000,c=>c.p>60000&&c.p<=110000,c=>c.p>60000&&c.p<=110000,c=>c.p>110000&&c.p<=200000,c=>c.p>110000&&c.p<=200000,c=>c.p>200000];
  const order=bands.map(b=>[b,r()]);order.sort((a,b)=>a[1]-b[1]);
  for(let j=0;j<2;j++)if([bands[7],bands[8],bands[9]].includes(order[j][0])){const m=order.findIndex((o,n)=>n>2&&![bands[7],bands[8],bands[9]].includes(o[0]));[order[j],order[m]]=[order[m],order[j]]}
  const who=['bloke','bloke','bloke','bloke','auct','auct','auct','eb','eb',pick(['bloke','auct','eb'])].map(w=>[w,r()]).sort((a,b)=>a[1]-b[1]).map(w=>w[0]);
  g.deck=order.map((o,n)=>{const w=who[n],up=w=='auct'||r()<.62;return{car:take(o[0]),who:w,up,run:up&&r()<.35}});
  function half(g){ /* start with one half in the garage, and the other half among the first few cards */
    const ok=k=>(CAR[k].bay=='R'&&CAR[k].p<=12000)||(CAR[k].bay=='C'&&CAR[k].p<=28000),opt=[];
    for(const [a,b] of PAIRS){if(ok(a))opt.push([a,b]);if(ok(b))opt.push([b,a])}
    RARE.filter(ok).forEach(k=>opt.push([k,k],[k,k]));
    const [mine,other]=pick(opt),b=CAR[mine].bay;if(g.used[other]&&!g.deck.some(d=>d.car==other))return;if(mine==other&&g.used[mine])return;
    const slots=g.deck.map((x,n)=>n).filter(n=>n>0&&n<6),n=pick(slots);
    if(mine!=other)g.deck.forEach(d=>{if(d.car==mine||d.car==other){const c=keys.filter(k=>!g.used[k]&&k!=mine&&k!=other&&Math.abs(Math.log(CAR[k].p/CAR[d.car].p))<.4);const q=pick(c);g.used[q]=1;d.car=q}});
    delete g.used[g.deck[n].car];g.deck[n].car=other;g.used[other]=g.used[mine]=1;delete g.used[g.bays[b].car];put(g,b,mine,0)}
  /* About half the games have a donor and the car that needs it somewhere in the ten */
  if(r()<.5)half(g);else if(r()<.4){const [a,b]=pick(PAIRS);if(!g.used[a]&&!g.used[b]){const band=k=>bands.findIndex(f=>f(CAR[k])),done=[];
    for(const k of [a,b]){const j=g.deck.map((x,n)=>n).filter(n=>!done.includes(n)&&band(g.deck[n].car)==band(k));if(j.length){const n=pick(j);delete g.used[g.deck[n].car];g.deck[n].car=k;g.used[k]=1;done.push(n)}}}}
  /* Now and then a second one of something rare turns up a few cards later */
  const all=[...g.deck.map(d=>d.car),...BAYS.filter(b=>g.bays[b]).map(b=>g.bays[b].car)];
  if(new Set(all).size==12&&r()<.3){const a=g.deck.findIndex((d,n)=>n<6&&RARE.includes(d.car));if(a>=0){const j=g.deck.map((d,n)=>n).filter(n=>n>a&&n<a+5&&Math.abs(Math.log(CAR[g.deck[n].car].p/CAR[g.deck[a].car].p))<.9&&!PAIRS.some(p=>p.includes(g.deck[n].car)));if(j.length)g.deck[pick(j)].car=g.deck[a].car}}
  /* And sometimes there's one that's worth more in bits from the start */
  if(r()<.4){const w=g.deck.filter(d=>CAR[d.car].p<=40000&&CAR[d.car].t);if(w.length)pick(w).wreck=1}
  g.start=worth(g);deal(g);return g}
/* What a car makes in bits. Set once: bad news and rust don't touch it */
function bitsFor(g,k,wreck){const b=[[.25,.4],[.3,.5],[.4,.62]][CAR[k].t];return g.bits[k]=tidy(g.price[k]*(wreck?g.U(1.15,1.6):g.U(...b)))}
function put(g,b,k,paid){if(g.bits[k]==null)bitsFor(g,k);g.bays[b]={car:k,paid:paid||g.price[k],turns:0,stuck:0,mot:0,own:!paid}}
function deal(g){const d=g.deck[g.i];if(d.run){d.was=g.price[d.car];g.price[d.car]=tidy(d.was*g.U(1.15,1.35))}d.at=g.price[d.car];if(g.bits[d.car]==null)bitsFor(g,d.car,d.wreck);g.phase='card';
  /* Something on the telly. It comes true, or it doesn't, one or two cards later */
  if(!g.story&&g.i<CARDS-1&&g.r()<.7&&g.groups.length){const soon=[...mineOf(g),...g.deck.slice(g.i,g.i+3).map(x=>x.car)];
    const live=g.groups.filter(x=>!g.used['ev'+x.id]&&(!x.after||g.used['ev'+x.after]=='hit')&&soon.filter(k=>x.up.test(k)||x.down.test(k)).length>1);
    if(live.length){const x=g.pick(live);g.story={id:x.id,x,due:Math.min(CARDS-1,g.i+(g.r()<.6?0:1)),truth:g.r()<.75}}}}
const mineOf=g=>[...BAYS.filter(b=>g.bays[b]&&!g.bays[b].heap).map(b=>g.bays[b].car),...g.owes.map(x=>x.car)];
/* Which way the story says this car will go: 1 up, -1 down, 0 not in it */
const tagOf=(g,k)=>!g.story?0:g.story.x.up.test(k)?1:g.story.x.down&&g.story.x.down.test(k)?-1:0;

/* What a car in the garage would bring at the bell */
const val=(g,c)=>c.lock?0:c.mot?g.bits[c.car]:Math.max(g.price[c.car],g.bits[c.car]);
const worth=g=>g.cash+BAYS.reduce((s,b)=>s+(g.bays[b]?val(g,g.bays[b]):0),0)-g.owes.reduce((s,o)=>s+g.price[o.car],0);

function can(g){const d=g.deck[g.i],p=d.at,free=FITS(d.car).filter(b=>!g.bays[b]);
  return{bays:free,buy:p<=g.cash&&free.length>0,short:Math.max(0,p-g.cash),full:!free.length,borrow:g.owes.length<OWE_MAX,fee:feeOn(p)}}
/* Is this card the missing half of something you own? */
function match(g){const d=g.deck[g.i];
  const tw=BAYS.find(x=>g.bays[x]&&!g.bays[x].heap&&g.bays[x].car==d.car);
  if(tw&&!g.bays[tw].mot&&!g.used['built'+d.car])return{donor:d.car,rec:d.car,part:'twin',role:'donor',bay:tw,left:g.bits[d.car],from:g.price[d.car],to:lift(g.price[d.car]),ok:g.cash>=d.at,short:d.at-g.cash};
  for(const [a,b,part] of PAIRS){if(g.used['built'+b])continue;
    if(d.car==a){const w=BAYS.find(x=>g.bays[x]&&!g.bays[x].heap&&g.bays[x].car==b);if(w&&!g.bays[w].mot)return{donor:a,rec:b,part,role:'donor',bay:w,left:tidy(g.bits[a]/2),from:g.price[b],to:lift(g.price[b]),ok:g.cash>=d.at,short:d.at-g.cash}}
    if(d.car==b){const w=BAYS.find(x=>g.bays[x]&&!g.bays[x].heap&&g.bays[x].car==a);if(w&&!g.bays[w].big&&!busy(g,w)){const f=FITS(b),into=f.includes(w)?w:f.find(x=>!g.bays[x]),left=tidy(g.bits[a]/2);if(into)return{donor:a,rec:b,part,role:'rec',bay:w,into,left,from:d.at,to:lift(d.at),ok:g.cash+left>=d.at,short:d.at-g.cash-left}}}}
  return null}
/* Or have you got both halves in the garage already? */
function pairIn(g,b){const c=g.bays[b];if(!c||c.big||c.heap)return null;
  const tw=BAYS.find(x=>x!=b&&g.bays[x]&&!g.bays[x].heap&&g.bays[x].car==c.car);if(tw&&!g.bays[tw].mot&&!g.used['built'+c.car])return{donor:c.car,rec:c.car,part:'twin',left:g.bits[c.car],from:g.price[c.car],to:lift(g.price[c.car])};
  for(const [a,z,part] of PAIRS){if(a!=c.car||g.used['built'+z])continue;const w=BAYS.find(x=>g.bays[x]&&!g.bays[x].heap&&g.bays[x].car==z);if(w&&!g.bays[w].mot)return{donor:a,rec:z,part,left:tidy(g.bits[a]/2),from:g.price[z],to:lift(g.price[z])}}return null}
function donate(g,b){const m=pairIn(g,b);if(!m||!open(g)||busy(g,b))return null;g.cash+=m.left;g.bays[b]=null;g.price[m.rec]=m.to;g.used['built'+m.rec]=1;g.log.push({car:m.donor,call:'donor',at:m.left});return m}
function call(g,what,bay){const d=g.deck[g.i],c=can(g);if(g.phase!='card')return null;
  if(what=='buy'){if(!c.buy)return null;bay=c.bays.includes(bay)?bay:c.bays[0];g.cash-=d.at;put(g,bay,d.car,d.at)}
  else if(what=='borrow'){if(!c.borrow)return null;g.cash+=d.at-c.fee;g.fees+=c.fee;g.owes.push({car:d.car,got:d.at,fee:c.fee})}
  else if(what=='build'){const m=match(g);if(!m||!m.ok)return null;g.cash+=m.left-d.at;if(m.role=='rec'){g.bays[m.bay]=null;put(g,m.into,d.car,d.at)}g.used['built'+m.rec]=1;d.build=m}
  if(what=='buy'||what=='build')BAYS.forEach(b=>{if(g.bays[b]&&g.bays[b].lock)g.bays[b].lock=0});
  const before=worth(g);d.call=what;d.no={buy:c.short?'short':c.full?'full':'',borrow:!c.borrow};d.wfee=c.fee;d.fee=what=='borrow'?c.fee:0;return g.news=news(g,before)}

function news(g,before){const d=g.deck[g.i],U=g.U,r=g.r,p=d.at,o={};let m;
  o.truth=r()<TRUTH[d.who];
  if(r()<.07){o.kind='flat';m=1}
  else if(d.up&&o.truth){
    if(d.run&&r()<.65){o.kind='slip';m=U(.87,.95)}
    else if(r()<.28){o.kind='soar';m=U(1.6,2)}
    else{o.kind='up';m=U(1.18,1.45)}}
  else if(d.up){o.kind='down';m=d.run?U(.55,.7):U(.62,.82)}
  else if(o.truth){o.kind='down';m=U(.58,.8)}
  else{o.kind='up';m=U(1.18,1.5)}
  if(m>1)m=1+(m-1)*(p<=15000?2.1:p>200000?.6:p>100000?.8:1);
  o.right=o.kind=='flat'?null:o.truth;o.from=p;o.to=g.price[d.car]=m==1?p:tidy(p*m);
  if(o.to==p&&m!=1){o.to=g.price[d.car]=p+(m>1?500:p>500?-500:0)}
  
  /* What was on the telly comes true, or doesn't. Some cars shrug it off. */
  o.also=null;const s=g.story;
  if(s&&g.i>=s.due){g.used['ev'+s.id]=s.truth?'hit':'miss';const mv=[],u=U(1.25,1.55),w=U(.6,.78),mine=[...new Set(mineOf(g))];
    if(s.rum){const f=s.res=='hit'?u:s.res=='fall'?U(.72,.88):1;
      for(const k in g.price){if(!s.x.up.test(k))continue;const a=g.price[k],shrug=f!=1&&r()<.15;if(!shrug&&f!=1)g.price[k]=tidy(a*f);if(mine.includes(k)||k==d.car)mv.push([k,a,g.price[k],shrug])}}
    else if(s.truth)for(const k in g.price){const f=s.x.up.test(k)?u:s.x.down.test(k)?w:0;if(!f)continue;const a=g.price[k],shrug=r()<(f<1&&a>150000?.4:.15);if(!shrug)g.price[k]=tidy(a*f);if(mine.includes(k)||k==d.car)mv.push([k,a,g.price[k],shrug])}
    else mine.concat(d.car).forEach(k=>{if((s.x.up.test(k)||s.x.down.test(k))&&!mv.some(v=>v[0]==k))mv.push([k,g.price[k],g.price[k],false])});
    o.also={id:s.id,rum:s.rum,res:s.res,hit:s.rum?s.res!='flat':s.truth,moves:mv};g.story=null}
  if(d.build){const m=d.build;m.from=g.price[m.rec];m.to=g.price[m.rec]=lift(m.from)}
  o.end=g.price[d.car];o.before=before;o.after=worth(g);o.gain=o.after-before;d.out=o;g.phase='news';
  g.log.push({car:d.car,call:d.call,at:p,to:o.to,who:d.who,right:o.right});
  /* Just as you're about to flog it: a rumour about something in your garage. Half of them come true. */
  const own=BAYS.filter(b=>g.bays[b]&&!g.bays[b].heap).map(b=>g.bays[b].car);
  if(!g.story&&g.i<CARDS-1&&own.length&&g.rumours.length&&r()<.6){const k=d.call=='buy'?d.car:g.pick(own),l=g.rumours.filter(x=>x.up.test(k)&&!g.used['ru'+x.id]);
    if(l.length){const x=g.pick(l),y=r();g.used['ru'+x.id]=1;g.story={id:'ru'+x.id,rum:x.id,x,about:k,due:Math.min(CARDS-1,g.i+(r()<.65?1:2)),res:y<.5?'hit':y<.75?'flat':'fall'}}}
  return o}

/* The walk round the garage: a line on every car, one decision at most */
function round(g){const r=g.r,U=g.U,rep=[];let ask=null;
  if(g.i>=CARDS-1){g.phase='last';return g.rep={lines:[],ask:null,last:true}}
  const list=BAYS.filter(b=>g.bays[b]).sort((a,b)=>g.price[g.bays[b].car]-g.price[g.bays[a].car]);
  for(const b of list){const c=g.bays[b],v=g.price[c.car],t=CAR[c.car].t;c.turns++;
    const L={bay:b,car:c.car,kind:'fine'};
    if(c.heap){L.heap=1;L.kind='hfine';const x=r(),cost=small(U(500,2500));
      if(!c.gem&&x<.1){c.gem=1;L.kind='hgem';L.to=g.price[c.car]=tidy(U(14000,32000));L.lock=c.lock}
      else if(x<.78&&g.cash>cost){L.kind='hcost';L.cost=cost;g.cash-=cost}
      rep.push(L);continue}
    if(c.mot){L.kind='motwait'}
    else if(c.stuck){if(r()<.4){c.stuck=0;L.kind='part'}else{c.stuck++;L.kind='stuck2'}}
    else if(c.again&&!ask){L.kind='bill';L.again=1;bill(g,c,L);ask=L;c.again=0}
    else if(!ask&&!g.used.offer&&WANTED.includes(c.car)&&r()<.25){g.used.offer=1;L.kind='offer';L.pay=tidy(Math.max(v,g.bits[c.car])*U(1.2,1.5));ask=L}
    else{const x=r(),bad=[.08,.55,.78][t];
      if(x<bad){const y=r();
        if(y<.1&&!ask&&v>2000){L.kind='big';L.cost=small(v*U(.45,.95));c.mot=L.cost;c.big=1;ask=L}
        else if(y<.26&&CAR[c.car].bay!='P'&&!ask&&c.turns>1&&v<130000){L.kind='mot';L.cost=small(v<30000?v*U(.25,1.25):v*U(.15,.4));c.mot=L.cost;ask=L}
        else if(y<.68&&!ask){L.kind='bill';bill(g,c,L);ask=L}
        else if(y<.88){L.kind='rot';const n=tidy(v*U(.85,.95));L.lost=v-n;if(!L.lost){L.kind='fine'}else g.price[c.car]=n}
        else{L.kind='stuck';c.stuck=1}}
      else if(r()<.2){const n=tidy(v*U(1.1,1.25));L.kind='nice';L.won=n-v;g.price[c.car]=n;if(!L.won)L.kind='fine'}}
    rep.push(L)}
  g.ask=ask;g.phase='garage';
  rep.sort((a,b)=>BAYS.indexOf(a.bay)-BAYS.indexOf(b.bay));
  /* The cars you owe have a life of their own: up, down, or nothing, every turn after the one you borrowed them on */
  const mine=BAYS.filter(b=>g.bays[b]).map(b=>g.bays[b].car);
  for(const k of new Set(g.owes.map(o=>o.car))){if(k==g.deck[g.i].car||mine.includes(k))continue;
    const L={owe:1,car:k,kind:'oflat',from:g.price[k]},x=r();
    if(x<.8){const up=x<.4;g.price[k]=tidy(L.from*(up?U(1.08,1.32):U(.72,.93)));if(g.price[k]!=L.from)L.kind=up?'oup':'odown'}
    L.to=g.price[k];rep.push(L)}
  return g.rep={lines:rep,ask}}
/* A bill: pay (it might not be the end of it) or take the hit */
function bill(g,c,L){const v=g.price[c.car];L.to=tidy(v*g.U(.7,.86));if(L.to>=v)L.to=Math.max(500,v-500);L.cost=small((v-L.to)*g.U(.35,1.05));L.more=CAR[c.car].t==2?.4:.2}
function decide(g,pay){const L=g.ask;if(!L)return null;const c=g.bays[L.bay];
  if(L.kind=='offer'){if(pay){g.cash+=L.pay;g.bays[L.bay]=null;g.log.push({car:L.car,call:'scrap',at:L.pay,paid:c.paid})}}
  else if(L.kind=='mot'||L.kind=='big'){if(pay){if(g.cash<L.cost)return null;g.cash-=L.cost;c.mot=0;c.big=0;c.spent=(c.spent||0)+L.cost}}
  else if(pay){if(g.cash<L.cost)return null;g.cash-=L.cost;c.spent=(c.spent||0)+L.cost;if(g.r()<L.more)c.again=1}
  else g.price[L.car]=L.to;
  L.done=pay?'paid':'hit';g.ask=null;return L}
function payMot(g,b){const c=g.bays[b];if(!c||!c.mot||g.cash<c.mot)return 0;g.cash-=c.mot;c.spent=(c.spent||0)+c.mot;c.mot=0;c.big=0;return 1}
const busy=(g,b)=>g.ask&&g.ask.bay==b;
function flog(g,b){const c=g.bays[b];if(!c||c.lock||c.mot||c.stuck||busy(g,b)||!open(g))return 0;const v=g.price[c.car];g.cash+=v;g.bays[b]=null;g.log.push({car:c.car,call:'flog',at:v,paid:c.paid,own:c.own});return v}
function scrap(g,b){const c=g.bays[b];if(!c||c.heap||!open(g))return 0;if(busy(g,b)){g.ask.done='scrap';g.ask=null}const v=g.bits[c.car];g.cash+=v;g.bays[b]=null;g.log.push({car:c.car,call:'scrap',at:v,paid:c.paid});return v}
function giveBack(g,j){const o=g.owes[j];if(!o||!open(g)||g.cash<g.price[o.car])return 0;const v=g.price[o.car];g.cash-=v;g.owes.splice(j,1);g.log.push({car:o.car,call:'back',at:v,got:o.got});return v}
const net=(g,o)=>o.got-o.fee-g.price[o.car];
const open=g=>g.phase=='card'||g.phase=='garage'||g.phase=='news';
function next(g){if(g.phase!='garage'||g.ask)return 0;
  const inplay=[...BAYS.filter(b=>g.bays[b]&&!g.bays[b].heap).map(b=>g.bays[b].car),...g.owes.map(o=>o.car)];
  inplay.forEach(k=>g.price[k]=tidy(g.price[k]*g.U(.96,1.04)));
  g.i++;deal(g);g.arrived=null;
  if(!BAYS.some(b=>g.bays[b])&&(g.heaps||0)<3){const l=HEAPS.filter(k=>!g.used[k]&&!g.deck.some(d=>d.car==k)&&!g.owes.some(o=>o.car==k));
    if(l.length){const k=g.pick(l);g.used[k]=1;g.heaps=(g.heaps||0)+1;g.price[k]=g.pick([500,500,1000]);g.bits[k]=0;g.bays.R={car:k,paid:0,turns:0,stuck:0,mot:0,own:1,heap:1,lock:1};g.arrived=k}}
  return 1}
function ring(g){if(g.phase=='end')return g.end;if(g.phase=='card'&&g.i)return 0;const e={cash:g.cash,rows:[],early:g.i<CARDS-1||g.phase=='garage',left:CARDS-1-g.i};
  BAYS.forEach(b=>{const c=g.bays[b];if(c)e.rows.push({car:c.car,v:val(g,c),paid:c.paid,lock:c.lock,mot:!!c.mot||g.bits[c.car]>g.price[c.car],own:c.own})});
  g.owes.forEach(o=>e.rows.push({car:o.car,v:-g.price[o.car],got:o.got}));
  e.total=worth(g);g.phase='end';return g.end=e}
const broke=g=>worth(g)<=0;
root.Dealer={CAR,BAYS,HEAPS,CARDS,OWE_MAX,PAIRS,WANTED,FITS,match,tagOf,pairIn,donate,newGame,worth,val,can,call,round,decide,payMot,flog,scrap,giveBack,net,next,ring,broke,busy,open,rnd};
})(typeof module=='object'?module.exports:window);
