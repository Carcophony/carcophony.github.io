/* The Forecourt, with the pad by the phone: the rules. No drawing and no jokes in here.
   A week. People ring up wanting something and go on the pad with what they've got to spend. Cars turn up two at a time.
   Buy what somebody's after, ring them, pick a price, and haggle. Sunday night the trade man takes what's left. */
(function(root){
const START=100000,DAYS=7,SPACES=6,TRADE=.8,PAD=5,TOP=95000,CUT=500,RENT=1500;
const PRICE={fair:1.08,cheeky:1.28,mick:1.55};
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

function newGame(seed,price,out,temper){
 const r=rnd(seed),pick=a=>a[Math.floor(r()*a.length)],U=(a,b)=>a+(b-a)*r(),used={},seen=out||[];
 const g={seed,r,U,pick,price,temper:temper||{},cash:START,lot:Array(SPACES).fill(null),day:0,pad:[],sold:[],lost:[],n:0,night:null};
 const keys=Object.keys(price).filter(k=>price[k]<=TOP&&WANTS.some(w=>fits(k,w)));
 const take=f=>{let l=keys.filter(k=>!used[k]&&f(price[k]));const n=l.filter(k=>!seen.includes(k));l=n.length?n:l.sort((a,b)=>seen.indexOf(a)-seen.indexOf(b)).slice(0,Math.ceil(l.length/3));const c=pick(l);used[c]=1;return c};
 [p=>p<=10000,p=>p>10000&&p<=24000].forEach((f,i)=>{const k=take(f);g.lot[i]={car:k,paid:price[k],worth:price[k],own:1};g.cash-=price[k]});
 const A=p=>p<=10000,B=p=>p>9000&&p<=20000,C=p=>p>18000&&p<=40000,E=p=>p>38000,mix=[A,A,A,A,B,B,B,B,C,C,C,C,E,E].map(b=>[b,r()]).sort((a,b)=>a[1]-b[1]).map(b=>b[0]);
 const cars=mix.map(take);
 /* Three in ten need work: cheaper, and you know it */
 g.days=Array.from({length:DAYS},(_,d)=>({cars:cars.slice(d*2,d*2+2).map(k=>{const w=price[k];if(r()<.3){const cost=tidy(w*U(.08,.18));return{car:k,worth:w,price:tidy(w*U(.62,.76)),fault:cost}}return{car:k,worth:w,price:tidy(w*U(.88,1.04))}})}));
 order(g);order(g);return g}
/* Somebody rings. Mostly they want something that's on your forecourt or about to turn up, so there's always a deal about */
function order(g){if(g.pad.length>=PAD)return null;const{r,U,pick}=g,have=g.lot.filter(Boolean).map(c=>c.car),soon=g.days.slice(g.day,g.day+3).flatMap(d=>d.cars.filter(c=>!c.done).map(c=>c.car)),x=r();
 const k=x<.62&&soon.length?pick(soon):x<.82&&have.length?pick(have):pick(Object.keys(g.price).filter(k=>g.price[k]<=TOP&&WANTS.some(w=>fits(k,w))));
 const had=g.pad.map(o=>o.want).concat(g.recent||[]);let l=WANTS.filter(w=>fits(k,w)&&!had.includes(w));if(!l.length)l=WANTS.filter(w=>!had.includes(w));const want=pick(l);g.recent=[...(g.recent||[]),want].slice(-8);
 const b=g.price[k]*U(.95,1.35),q=b<10000?500:b<30000?1000:5000;const o={id:g.n++,want,budget:Math.max(2000,Math.round(b/q)*q),since:g.day,until:g.day+1+Math.floor(r()*3),stretch:U(.88,1.15),keen:U(1.02,1.5),rung:-1};g.pad.push(o);return o}
const eff=c=>c.fault?c.worth*.72:c.worth,tradeFor=c=>tidy(eff(c)*TRADE),free=g=>g.lot.findIndex(x=>!x);
const can=(g,c)=>({full:free(g)<0,short:Math.max(0,c.price-g.cash),buy:!c.done&&free(g)>=0&&c.price<=g.cash});
function buy(g,n){const c=g.days[g.day].cars[n];if(!can(g,c).buy)return null;const i=free(g);g.cash-=c.price;c.done=1;g.lot[i]={car:c.car,paid:c.price,worth:c.worth,fault:c.fault||0};return i}
function mend(g,i){const c=g.lot[i];if(!c||!c.fault||c.hold||g.cash<c.fault)return false;g.cash-=c.fault;c.paid+=c.fault;c.spent=(c.spent||0)+c.fault;c.fault=0;return true}
function trade(g,i){const c=g.lot[i];if(!c||c.hold)return null;const v=tradeFor(c);g.cash+=v;g.lot[i]=null;g.sold.push({car:c.car,paid:c.paid,gives:v,gain:v-c.paid,how:'trade',day:g.day});return v}
/* Ringing somebody on the pad about a car: three prices */
const prices=c=>Object.fromEntries(Object.keys(PRICE).map(k=>[k,tidy(c.worth*PRICE[k])]));
const canRing=(g,o)=>o.rung!==g.day&&g.lot.some(c=>c&&!c.hold);
function ahead(g,o){const k=o.held,x=g.r(),up=(o.hit?.5:.25)-.1*k,dn=o.hit?.26:.4;o.next=x<up?'up':x<up+dn?'down':'walk';o.tell=g.r()<.78?o.next:['up','down','walk'][Math.floor(g.r()*3)]}
function deal(g,i,who,gives,was,why,hit){const c=g.lot[i],o={i,car:c.car,worth:eff(c),paid:c.paid,who,gives:tidy(gives),was:was||0,why,hit,held:0};if(was&&o.gives>=was)o.gives=Math.max(100,was-100);o.gain=o.gives-o.paid;ahead(g,o);return g.offer=o}
function ring(g,id,i,kind){const o=g.pad.find(x=>x.id==id),c=g.lot[i];if(!o||!c||c.hold||o.rung===g.day)return null;const{r,U}=g;o.rung=g.day;const ask=prices(c)[kind],hit=fits(c.car,o.want),lim=hit?Math.min(o.budget*o.stretch,c.worth*o.keen):c.worth*U(.7,.95);
 if(!hit){o.wrong=(o.wrong||0)+1;if(o.wrong>1||r()<.2){drop(g,o,'cross');return{how:'cross',ask}}if(r()<.5)return{how:'wrong',ask};return{how:'maybe',ask,offer:deal(g,i,o,lim*U(.85,1),0,'maybe',false)}}
 if(ask<=lim){if(c.fault?r()<.8:r()<.16)return{how:'look',ask,offer:deal(g,i,o,ask-c.worth*(c.fault?U(.14,.3):U(.04,.12)),ask,'look',true)};return{how:'yes',ask,sale:sell(g,i,ask,o,'pad')}}
 if(ask<=lim*1.35)return{how:'counter',ask,offer:deal(g,i,o,lim*U(.8,.96),0,'counter',true)};
 if(r()<.7){drop(g,o,'hung');return{how:'hung',ask}}
 return{how:'low',ask,offer:deal(g,i,o,lim*U(.62,.8),0,'low',true)}}
function drop(g,o,why){g.pad=g.pad.filter(x=>x!=o);g.lost.push({...o,why,day:g.day})}
function sell(g,i,v,o,how){const c=g.lot[i];g.cash+=v;g.lot[i]=null;const s={car:c.car,paid:c.paid,gives:v,gain:v-c.paid,how,day:g.day};g.sold.push(s);if(o&&o.id!=null)g.pad=g.pad.filter(x=>x!=o);return s}
function shake(g){const o=g.offer;if(!o)return null;g.offer=null;return sell(g,o.i,o.gives,o.who,o.who&&o.who.id!=null?'pad':'call')}
function hold(g){const o=g.offer;if(!o)return null;const was=o.gives,how=o.next,{U}=g,step=n=>Math.max(100,tidy(n));o.held++;
 if(how=='walk'){g.offer=null;if(o.who&&o.who.id!=null)drop(g,o.who,'walked');return{how,was}}
 o.gives=how=='up'?was+step(o.worth*(o.hit?U(.08,.26):U(.05,.15))):Math.max(100,was-step(o.worth*U(.06,.16)));if(o.gives==was)o.gives+=how=='up'?100:-100;o.gives=Math.max(100,o.gives);o.was=was;o.gain=o.gives-o.paid;ahead(g,o);return{how,was}}
const leave=g=>{g.offer=null};
/* Somebody gets in touch about a car you've got. More cars, more calls. A man with cash, or a woman who wants it on the monthly */
function enquiry(g){const l=g.lot.map((c,i)=>[c,i]).filter(x=>x[0]&&!x[0].hold);if(!l.length||g.r()>Math.min(.9,.16+.17*l.length))return g.enq=null;const[c,i]=g.pick(l),{U,r}=g;
 if(r()<.4&&!c.fault){const p=tidy(c.worth*U(1.06,1.2));return g.enq={kind:'finance',i,car:c.car,gives:p,cut:CUT,month:Math.max(40,Math.round(p*1.22/48/5)*5),ok:r()<.75}}
 return g.enq={kind:'cash',i,car:c.car,open:eff(c)*U(.86,1.16)}}
function takeCall(g){const e=g.enq;if(!e||e.kind!='cash')return null;g.enq=null;return deal(g,e.i,{},e.open,0,'call',true)}
function putThrough(g){const e=g.enq;if(!e||e.kind!='finance')return;g.lot[e.i].hold={...e};g.enq=null}
/* Overnight: finance comes back, people give up waiting, cars go wrong */
function shut(g){if(g.day>=DAYS-1){g.cash-=RENT;g.rent=(g.rent||0)+RENT;const news=settle(g);g.over=1;return{over:1,news}}
 g.cash-=RENT;g.rent=(g.rent||0)+RENT;const news=settle(g);g.day++;for(const o of g.pad.filter(o=>o.until<g.day)){drop(g,o,'bored');news.push({how:'bored',o})}
 g.enq=g.offer=g.night=null;const l=g.lot.map((c,i)=>c&&!c.hold&&!c.fault&&[i,[.03,.07,.13][g.temper[c.car]??1]]).filter(Boolean),sum=l.reduce((s,x)=>s+x[1],0);
 if(l.length&&g.r()<Math.min(.4,sum)){let x=g.r()*sum,i=l[0][0];for(const[j,p]of l){if(x<p){i=j;break}x-=p}const c=g.lot[i];c.fault=tidy(c.worth*g.U(.06,.18));g.night={i,car:c.car,cost:c.fault}}
 return{news}}
function settle(g){const news=[];g.lot.forEach((c,i)=>{if(c&&c.hold){const e=c.hold;c.hold=null;if(e.ok){const s=sell(g,i,e.gives+e.cut,null,'finance');news.push({how:'paid',car:e.car,s,e})}else news.push({how:'refused',car:e.car})}});return news}
/* Who rings today: one, sometimes two */
const rings=g=>g.day?(g.r()<.6?2:1):1;
function finish(g){const left=g.lot.filter(Boolean).map(c=>({...c,gives:tradeFor(c)})),total=g.cash+left.reduce((s,c)=>s+c.gives,0);return{cash:g.cash,left,total,profit:total-START}}
root.Forecourt={RENT,START,DAYS,SPACES,TRADE,PAD,PRICE,CUT,IS,WANTS,fits,tidy,newGame,order,can,buy,mend,trade,tradeFor,prices,canRing,ring,shake,hold,leave,enquiry,takeCall,putThrough,shut,rings,finish};
if(typeof module!='undefined')module.exports=root.Forecourt;
})(typeof window!='undefined'?window:globalThis);
