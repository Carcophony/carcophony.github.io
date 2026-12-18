/* The Forecourt: the rules. No drawing and no jokes in here, so it can be tested on its own.
   Ten days. Morning: a car turns up, buy it or don't. Afternoon: a buyer walks in wanting something.
   Got it: they pay over the odds. Haven't: they offer under. What's left on day ten goes to auction for half price. */
(function(root){
const START=100000,DAYS=10,SPACES=6,AUCTION=.5,LOOKS=2,TOP=95000;
const s=x=>new Set(x.split(' '));
/* What every car is. Only things you can see, or that anybody who knows the car would agree with. */
const IS={
green:s('multipla twingo peugeot104 avantime stiletto alfa164sw tr7 panda4x4 cortina5 jimny xjs sd1 quattroporte3 alfaspider defender lotusomega escortcosworth corvette_c1'),
red:s('minicoopers fiesta mx5 rcz alfa164 alfa75 mr2 saab900 golfgti2 astragte1 az1 tr6 bmw850 abarth500 db7 dinocoupe ferrari400 lagonda urquattro viper nsx1 r5turbo f430 dinospider freelander mgb'),
blue:s('sambar polo scimitar xj6 r5gtturbo imprezagc8 thema832 citroends evo6 m5touring sierra alpine'),
yellow:s('hondabeat 2cv volvo850 dolomite capri hondas800 espritv8 gallardo etypev12 stag allegro rrclassic'),
brown:s('fiat127 hustler mercsl arnage camargue peugeot504 p928 rrclassic interceptor streetwise esprits3 allegro'),
white:s('p405 fiestaxr2mk2 beetle evoque transit astragte2 citroensm m3e30 boxsterspyder xk150'),
italian:s('multipla fiat127 alfa164 alfa164sw alfa75 panda4x4 abarth595 abarth500 thema832 quattroporte3 alfaspider dinocoupe ferrari400 gallardo f430 dinospider'),
french:s('twingo peugeot104 avantime rcz visagti p405 2cv r5gtturbo 205gti citroends peugeot504 citroensm alpine r5turbo'),
japanese:s('sambar mx5 hondabeat mr2 jimny az1 imprezagc8 hondas800 evo6 nsx1'),
german:s('polo beetle golfgti2 w124estate rclass w116 p928 sec mercsl bmw850 m5touring urquattro 911targa m3e30 boxsterspyder monzagse'),
jaguar:s('styper xjs xj6 etypev12 xk150'),
ford:s('puma fiesta fiestaxr2mk2 cortina5 fiestaxr2 transit capri escortcosworth sierra'),
roofless:s('mx5 hondabeat mgb 2cv tr6 alfaspider stag hondas800 mercsl peugeot504 corvette_c1 boxsterspyder dinospider 911targa'),
hatch:s('205gti fiestaxr2 fiestaxr2mk2 golfgti2 r5gtturbo visagti minicoopers frazertickford escortcosworth sierra astragte1 astragte2 r5turbo mgmaestro abarth595'),
v8:s('styper sd1 roverp5b thema832 stag quattroporte3 rclass w116 p928 sec mercsl arnage rrclassic espritv8 lagonda camargue interceptor corvette_c1 f430'),
turbo:s('volvo850 rcz saab900 abarth595 r5gtturbo az1 imprezagc8 esprits3 espritv8 evo6 urquattro lotusomega escortcosworth sierra r5turbo arnage'),
popup:s('mx5 tr7 mr2 p928 bmw850 esprits3 espritv8 nsx1 ferrari400 lagonda'),
tiny:s('twingo peugeot104 minicoopers fiat127 sambar polo fiesta stiletto frazertickford hondabeat visagti 2cv panda4x4 fiestaxr2mk2 fiestaxr2 abarth595 r5gtturbo 205gti mini az1 abarth500 hondas800 jimny mx5 allegro'),
roomy:s('multipla freelander sambar avantime alfa164sw volvo850 evoque w124estate discovery4 transit rclass rrclassic defender m5touring'),
posh:s('roverp5b w116 xj6 quattroporte3 arnage lagonda camargue silvercloud rapide citroends sec thema832 rrclassic'),
mud:s('freelander panda4x4 jimny evoque discovery4 rrclassic defender imprezagc8 evo6 urquattro escortcosworth')};
const WANTS=Object.keys(IS),fits=(k,w)=>IS[w].has(k);
function rnd(a){a=(a*2654435761)>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const tidy=n=>{const q=n<2000?50:n<20000?100:n<100000?500:1000;return Math.round(n/q)*q};
/* How often each of them is telling the truth about who's coming */
const TRUTH={bloke:.3,auct:.6,eb:.85};

function newGame(seed,price,out){
 const r=rnd(seed),pick=a=>a[Math.floor(r()*a.length)],U=(a,b)=>a+(b-a)*r(),used={},seen=out||[];
 const keys=Object.keys(price).filter(k=>price[k]<=TOP&&WANTS.some(w=>fits(k,w)));
 const take=f=>{let l=keys.filter(k=>!used[k]&&f(price[k]));const n=l.filter(k=>!seen.includes(k));l=n.length?n:l.sort((a,b)=>seen.indexOf(a)-seen.indexOf(b)).slice(0,Math.ceil(l.length/3));const c=pick(l);used[c]=1;return c};
 const g={seed,cash:START,lot:Array(SPACES).fill(null),day:0,ph:'am',sold:[],looks:LOOKS,shown:[],offer:null};
 [p=>p<=9000,p=>p>9000&&p<=20000,p=>p>12000&&p<=32000].forEach((f,i)=>{const k=take(f);g.lot[i]={car:k,paid:price[k],worth:price[k],own:1};g.cash-=price[k]});
 const bands=[p=>p<=10000,p=>p<=10000,p=>p<=12000,p=>p>9000&&p<=20000,p=>p>9000&&p<=20000,p=>p>12000&&p<=24000,p=>p>20000&&p<=50000,p=>p>20000&&p<=50000,p=>p>20000&&p<=50000,p=>p>45000];
 const order=bands.map(b=>[b,r()]).sort((a,b)=>a[1]-b[1]).map(b=>b[0]);
 const cars=order.map(take),pool=g.lot.filter(Boolean).map(c=>c.car),had=[];
 const wants=cars.map(c=>{pool.push(c);let l=WANTS;
  if(r()<.72){const k=pick(r()<.5?pool.slice(-4):pool);l=WANTS.filter(w=>fits(k,w))}
  const f=l.filter(w=>!had.includes(w));const w=pick(f.length?f:WANTS.filter(w=>!had.includes(w)));had.push(w);return w});
 const who=['bloke','bloke','bloke','bloke','auct','auct','auct','eb','eb','eb'].map(w=>[w,r()]).sort((a,b)=>a[1]-b[1]).map(w=>w[0]);
 g.days=cars.map((car,i)=>{const soon=wants.slice(i,i+3),w=who[i],right=r()<TRUTH[w];let t;
  if(right){const m=soon.filter(x=>fits(car,x));t=m.length&&r()<.75?pick(m):pick(soon)}
  else{const no=WANTS.filter(x=>!soon.includes(x)),m=no.filter(x=>fits(car,x));t=pick(m.length?m:no)}
  return{car,price:price[car],who:w,tip:t,right,want:wants[i],hi:U(1.12,1.42),lo:U(.68,.92),b:r()}});
 return g}
const today=g=>g.days[g.day],free=g=>g.lot.findIndex(x=>!x);
const can=g=>{const d=today(g);return{full:free(g)<0,short:Math.max(0,d.price-g.cash),buy:free(g)>=0&&d.price<=g.cash}};
/* Morning */
function buy(g){const d=today(g);if(g.ph!='am'||!can(g).buy)return null;const i=free(g);g.cash-=d.price;g.lot[i]={car:d.car,paid:d.price,worth:d.price};d.did='buy';g.ph='pm';return i}
function pass(g){if(g.ph!='am')return;today(g).did='pass';g.ph='pm'}
/* Afternoon: show them a car and they make an offer */
function show(g,i){const c=g.lot[i],d=today(g);if(g.ph!='pm'||!c||g.offer||g.looks<1||g.shown.includes(c.car))return null;
 const hit=fits(c.car,d.want);g.looks--;g.shown.push(c.car);let o=tidy(c.worth*(hit?d.hi:d.lo));if(hit&&o<=c.worth)o=c.worth+50;return g.offer={i,car:c.car,hit,gives:o,paid:c.paid,gain:o-c.paid}}
function sell(g){const o=g.offer;if(!o)return null;g.cash+=o.gives;g.lot[o.i]=null;g.sold.push({...o,day:g.day,want:today(g).want});g.offer=null;today(g).sold=o.car;g.ph='done';return o}
function refuse(g){if(!g.offer)return;g.offer=null;if(g.looks<1||!g.lot.some(c=>c&&!g.shown.includes(c.car)))g.ph='done'}
function sendOff(g){if(g.ph=='pm'&&!g.offer)g.ph='done'}
function next(g){if(g.ph!='done')return false;if(g.day>=DAYS-1){g.ph='end';return false}g.day++;g.ph='am';g.looks=LOOKS;g.shown=[];g.offer=null;return true}
/* The end: what's left goes to auction */
function finish(g){const left=g.lot.filter(Boolean).map(c=>({...c,gives:tidy(c.worth*AUCTION)})),total=g.cash+left.reduce((s,c)=>s+c.gives,0);return{cash:g.cash,left,total,profit:total-START}}
root.Forecourt={START,DAYS,SPACES,AUCTION,LOOKS,IS,WANTS,TRUTH,fits,tidy,newGame,today,can,buy,pass,show,sell,refuse,sendOff,next,finish};
if(typeof module!='undefined')module.exports=root.Forecourt;
})(typeof window!='undefined'?window:globalThis);
