// One against one. Cards, robots, sound and rules are shared with the six-player game.
{
const LIVE=window.SOC_LIVE||null; // set only on EB's own site; without it there are only the robots
const $=s=>document.querySelector(s),app=$('#app'),room=$('#room'),handEl=$('#hand'),go=$('#go'),hint=$('#hint'),callEl=$('#call'),show=$('#show'),foeEl=$('#foe'),end=$('#end'),slam=$('#slam');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,WINS=3;

const ROB=['doris','pete','rosso','vic','prof'].map(id=>({...ROBOTS.find(r=>r.id==id),tag:DUEL[id]}));
let live=null,foe=ROB[4],wins=[0,0],caller=1,opener=1,rd,picks=new Set,stage='',fast=1,firstHand,midHand,outs=[],rec={};const YOU=1; // 0 is the robot, 1 is you
try{rec=JSON.parse(localStorage.getItem('soc-duel')||'{}')||{};SND.on=localStorage.getItem('soc-sound')!='off'}catch(e){}
const sleep=ms=>new Promise(r=>setTimeout(r,ms/fast));
const nm=c=>`${c[1]} ${c[2]}`,PIC={},src=c=>PIC[c[0]]||'',cols=c=>`--p:${c[3]};--hi:${c[4]};--lo:${c[5]};--ink:${c[6]}`;
const preload=cs=>Promise.race([Promise.all(cs.map(c=>{const i=new Image;i.src=src(c);return i.decode().catch(()=>{})})),new Promise(r=>setTimeout(r,2500))]);
// all the pictures come in ten packs; the first holds the five on the front door
const pack=n=>fetch(`pack${n}.json${LIVE?.packs?"?v="+LIVE.packs:""}`).then(r=>{if(!r.ok)throw 0;return r.json()}).then(a=>{for(const[id,b]of a){const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);PIC[id]=URL.createObjectURL(new Blob([u],{type:'image/webp'}))}got++;onGot()});
const sure=async(n,k=4)=>{for(;;)try{return await pack(n)}catch(e){if(!--k)throw e;await new Promise(r=>setTimeout(r,900))}};
let got=0,onGot=()=>{},loaded;
const B='<svg viewBox="0 0 100 60"><text x="50" y="47" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="56" fill="#fff">EB</text></svg>';
function cardHTML(c,down=1){return`<div class="face"><span class="mk">${esc(c[1])}</span><span class="md"><span>${esc(c[2]).toUpperCase()}</span></span><img alt="" src="${src(c)}"><span class="strip"></span></div><div class="back">${B}</div>`}
function makeCard(c,down=true){const e=document.createElement('button');e.className='card'+(down?' down':'');e.style.cssText=cols(c);e.innerHTML=cardHTML(c);e.setAttribute('aria-label',nm(c));return e}
function fit(e){ // make each name as big as its card allows, on one line or two
 const box=e.querySelector('.md'),s=box.firstElementChild,W=box.clientWidth,H=box.clientHeight;if(!W)return;const t=s.textContent,size=h=>{s.style.fontSize='100px';s.innerHTML=h;const r=s.getBoundingClientRect(),k=e.getBoundingClientRect().width/e.offsetWidth||1;return Math.min(100*W/(s.offsetWidth),100*H/(s.offsetHeight))};
 let best=esc(t),z=size(best);const w=t.split(' ');for(let i=1;i<w.length;i++){const h=esc(w.slice(0,i).join(' '))+'<br>'+esc(w.slice(i).join(' ')),n=size(h);if(n>z*1.12){z=n;best=h}}
 s.innerHTML=best;s.style.fontSize=z*.98+'px'}
const strip=(e,c,open)=>{const u=ST[rd.call.st];e.querySelector('.strip').innerHTML=open?(rd.call.st=='built'?`<span class="num">${short(val(c,rd.call),'built')}</span><small>built</small>`:`<span class="num">${full(val(c,rd.call),rd.call.st)}</span>`):`<small>${u.lab}</small><span class="q">???</span>`};

function buttonSound(){$('#snd').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="#fff"/>${SND.on?'<path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>':'<path d="M17 9l5 6M22 9l-5 6"/>'}</svg>`;$('#snd').setAttribute('aria-pressed',SND.on)}
$('#snd').onclick=()=>{SND.wake();SND.set(!SND.on);buttonSound();try{localStorage.setItem('soc-sound',SND.on?'on':'off')}catch(e){}};

/* a card flying across the table */
function fly(from,to,{ms=330,c=null,spin=200}={}){if(calm)return Promise.resolve();const a=from.getBoundingClientRect(),b=to.getBoundingClientRect(),e=document.createElement('div');e.style.cssText=`position:fixed;z-index:30;width:58px;height:70px;left:${a.left+a.width/2-29}px;top:${a.top+a.height/2-35}px;border-radius:8px;border:2px solid #fff;box-shadow:0 10px 18px #0008;background:${c?c[3]:'#0b1f7a repeating-linear-gradient(45deg,#ffffff18 0 4px,#0000 4px 8px)'}`;document.body.append(e);
 return e.animate([{transform:'none'},{transform:`translate(${b.left+b.width/2-a.left-a.width/2}px,${b.top+b.height/2-a.top-a.height/2}px) rotate(${spin}deg) scale(.7)`,opacity:.9}],{duration:ms/fast,easing:'cubic-bezier(.2,.7,.3,1)'}).finished.catch(()=>{}).then(()=>e.remove())}

/* glitter */
const fx=$('#fx'),cx=fx.getContext('2d');let bits=[],raf=0;
function burst(n,cs,y=.25){if(calm)return;fx.width=innerWidth;fx.height=innerHeight;for(let i=0;i<n;i++)bits.push({x:innerWidth*(.5+(rnd()-.5)*.5),y:innerHeight*y,vx:(rnd()-.5)*15,vy:-rnd()*13-2,r:3+rnd()*6,a:rnd()*6,s:(rnd()-.5)*.35,c:cs[i%cs.length],l:150+rnd()*90});if(!raf)raf=requestAnimationFrame(tickFx)}
function tickFx(){cx.clearRect(0,0,fx.width,fx.height);bits=bits.filter(b=>b.l-->0&&b.y<fx.height+20);for(const b of bits){b.x+=b.vx;b.y+=b.vy;b.vy+=.28;b.vx*=.985;b.vy*=.985;b.a+=b.s;cx.save();cx.translate(b.x,b.y);cx.rotate(b.a);cx.fillStyle=b.c;cx.fillRect(-b.r,-b.r*.4*Math.abs(Math.cos(b.a*2)),b.r*2,b.r*.8*Math.abs(Math.cos(b.a*2))+1);cx.restore()}raf=bits.length?requestAnimationFrame(tickFx):(cx.clearRect(0,0,fx.width,fx.height),0)}


/* the robot across the table */
function table(){$('#score').innerHTML=`<span>${esc(foe.name)}</span> <b class="num">${wins[0]}</b><i>–</i><b class="num">${wins[1]}</b> You`;
 foeEl.innerHTML=`<div class="ic">${face(foe)}</div><div><div class="nm">${esc(foe.name)}</div><div class="did"></div></div><div class="backs">${'<u></u>'.repeat(5)}</div>`}
function did(t){const d=foeEl.querySelector('.did');d.innerHTML=t?`<span>${t}</span>`:'';if(t&&!calm)d.firstChild.animate([{transform:'scale(.4)'},{transform:'scale(1.1)'},{transform:'none'}],{duration:240})}

/* one round */
async function round(){
 fast=1;picks.clear();outs=[];end.hidden=show.hidden=true;app.style.visibility='';app.getAnimations().forEach(a=>a.cancel());room.className='';callEl.innerHTML='';hint.textContent='';go.hidden=false;go.disabled=true;go.textContent='Stick';$('#calls').hidden=true;handEl.innerHTML='';table();
 rd=newDuel();firstHand=rd.hands[YOU];await Promise.all([preload(firstHand),sleep(250)]);
 const els=firstHand.map(c=>{const e=makeCard(c);e.style.visibility='hidden';handEl.append(e);return e}),backs=[...foeEl.querySelectorAll('.backs u')];els.forEach(fit);backs.forEach(b=>b.classList.add('gone'));
 for(let k=0;k<5;k++){SND.play('deal');await fly(callEl,backs[k],{ms:170,spin:180});backs[k].classList.remove('gone');SND.play('deal');await fly(callEl,els[k],{ms:200,spin:360});els[k].style.visibility=''}
 await sleep(120);for(const e of els){e.classList.remove('down');SND.play('flip');await sleep(130)}await sleep(450);
 if(caller==YOU)rd.call=await yourCall();else{callEl.innerHTML=`<b style="font-size:clamp(28px,5.4vh,54px)">${foe.name}</b><span>to call</span>`;hint.textContent='';await sleep(1100);rd.call=robotCall(foe,rd.hands[0]);await sleep(250)}
 await theCall(caller==YOU?'You call':`${foe.name} calls`);
 els.forEach((e,i)=>strip(e,firstHand[i]));
 await choose(1,3);await robot(1);midHand=rd.hands[YOU];await choose(2,2);await robot(2);await reveal()}
function yourCall(){callEl.innerHTML='<b>Your call</b><span>What are your five best at?</span>';hint.textContent='';go.hidden=true;const box=$('#calls'),G=[['sec','0–60'],['cc','Engine'],['bhp','BHP'],['mph','Top speed']];
 box.innerHTML=G.map(([st,t])=>`<div><h3>${t}</h3>${CALLS.map((c,i)=>c.st==st?`<button data-c="${i}">${c.a.replace(' built','')}</button>`:'').join('')}</div>`).join('');box.hidden=false;SND.play('chips');
 return new Promise(ok=>box.onclick=e=>{const b=e.target.closest('button');if(!b)return;box.onclick=null;SND.play('pick');box.hidden=true;go.hidden=false;ok(CALLS[+b.dataset.c])})}
async function theCall(by){const c=rd.call;room.classList.add('hush');SND.play('whoosh');await sleep(360);slam.innerHTML=`<em>${esc(by)}</em><b style="font-size:min(${Math.min(21,106/c.a.length)}vw,190px)">${c.a}</b><span>${c.b}</span>`;slam.hidden=false;SND.play('slam');room.classList.remove('hush');const big=slam.querySelector('b');
 if(!calm){big.animate([{transform:'scale(3.4)',opacity:0},{transform:'scale(.94)',opacity:1,offset:.5},{transform:'scale(1)'}],{duration:330,easing:'ease-in'});slam.lastChild.animate([{opacity:0,transform:'translateY(30px)'},{opacity:0,transform:'translateY(30px)',offset:.45},{opacity:1,transform:'none'}],{duration:620});app.animate([{transform:'none'},{transform:'translate(-5px,7px)'},{transform:'translate(5px,-4px)'},{transform:'none'}],{duration:260,delay:170});app.style.transition='opacity .2s'}app.style.opacity=.2;
 await sleep(1650);app.style.opacity=1;callEl.innerHTML=`<b>${c.a}</b><span>${c.b}</span>`;if(!calm)slam.animate([{opacity:1},{opacity:0,transform:'scale(.6) translateY(-20%)'}],{duration:200});await sleep(190);slam.hidden=true}
function choose(n,max){stage='pick';picks.clear();const els=[...handEl.children];els.forEach(e=>e.classList.remove('fresh'));
 const upd=()=>{const k=picks.size;go.disabled=false;go.textContent=k?`Chuck ${['','one','two','three'][k]}`:'Stick';go.classList.toggle('hot',!!k);hint.textContent=k?(k==max?'That’s your limit':'Tap another, or go'):n==1?'Tap up to three to chuck':'Last chance. Tap up to two'};
 els.forEach((e,i)=>e.onclick=()=>{if(stage!='pick')return;if(picks.has(i)){picks.delete(i);e.classList.remove('pick');SND.play('unpick')}else if(picks.size<max){picks.add(i);e.classList.add('pick');SND.play('pick')}else if(!calm)go.animate([{transform:'none'},{transform:'translateX(-6px)'},{transform:'translateX(6px)'},{transform:'none'}],{duration:180});upd()});upd();
 return new Promise(done=>go.onclick=async()=>{if(stage!='pick')return;stage='';go.disabled=true;hint.textContent=picks.size?'':'You stick';const idx=[...picks].sort();
  const old=rd.hands[YOU],swap=live?live.go(n,idx):change(rd,YOU,idx);if(!live)saw(idx.map(i=>old[i]));
  if(!idx.length){SND.play('chips');await swap}else{SND.play('chuck');await Promise.all(idx.map(i=>{const e=els[i];e.style.visibility='hidden';return fly(e,callEl,{c:old[i],spin:-260,ms:360})}));await swap;await preload(idx.map(i=>rd.hands[YOU][i]));
   for(const i of idx){const c=rd.hands[YOU][i],e=makeCard(c);els[i].replaceWith(e);els[i]=e;fit(e);strip(e,c);e.style.visibility='hidden';SND.play('deal');await fly(callEl,e,{ms:230,spin:360});e.style.visibility='';await sleep(90)}
   await sleep(140);for(const i of idx){els[i].classList.remove('down');els[i].classList.add('fresh');SND.play('flip');await sleep(260)}await sleep(450)}
  done()})}
async function robot(n){hint.textContent=`${foe.name} is thinking`;await sleep(500+rnd()*700);const k=robotPick(foe,rd.hands[0],rd.call,n),b=[...foeEl.querySelectorAll('.backs u')];
 if(k.length){SND.play('chuck');k.forEach(i=>{b[i].classList.add('gone');fly(b[i],callEl,{ms:260})});change(rd,0,k);did(`Chucks ${['','one','two','three'][k.length]}`);await sleep(420);for(const i of k){SND.play('deal');await fly(callEl,b[i],{ms:190});b[i].classList.remove('gone')}}else{SND.play('chips');did('Sticks')}
 await sleep(n==2?1100:900);if(n==1)did('')}

// a heading that always stays on one line
function head(s){const h=show.querySelector('h2');h.style.fontSize='';h.textContent=s;const k=h.clientWidth/h.scrollWidth;if(k<1)h.style.fontSize=parseFloat(getComputedStyle(h).fontSize)*k*.98+'px'}
/* face to face: smallest numbers first, and whoever is losing turns first */
async function reveal(){const c=rd.call,st=c.st,res=live?live.result():result(rd),P=[foe,ME];if(!live)remember(rd);hint.textContent='';preload(rd.hands.flat());
 room.className='hush';SND.play('whoosh');if(!calm)await app.animate([{opacity:1},{opacity:0,transform:'translateY(20px)'}],{duration:260}).finished;app.style.visibility='hidden';
 const hs=rd.hands.map(h=>[...h].sort((a,b)=>val(a,c)-val(b,c))),sd=(p,top)=>{const hd=`<header>${face(P[p])}<b>${esc(P[p].name)}</b><span class="tot"><span class="num">0</span>${st=='built'?'':`<small>${ST[st].unit}</small>`}</span></header>`,f=`<div class="five">${'<div class="mini"></div>'.repeat(5)}</div>`;return`<div class="side${p?' me':''}" data-i="${p}">${hd+f}</div>`};
 $('#ring').innerHTML=sd(0)+'<div id="tug"><i style="left:50%;right:50%"></i></div>'+sd(1);$('#after').innerHTML='';show.hidden=false;head(`${c.a}${st=='built'?'':' '+c.b}`);const rule=s=>show.querySelector('.rule').textContent=s,asked=`${c.a}${st=='built'?'':' '+c.b}`;rule(WANT[st][c.hi?0:1]);
 const S=i=>$(`.side[data-i="${i}"]`),run=[0,0];let lead=-1;show.onclick=e=>{if(!e.target.closest('button'))fast=4};
 const better=()=>run[0]==run[1]?-1:(run[0]>run[1])==!!c.hi?0:1;
 const turn=(p,k)=>{document.querySelector('.mini.on')?.classList.remove('on');const x=hs[p][k],m=S(p).querySelectorAll('.mini')[k];m.style.cssText=cols(x);m.className='mini up on';m.innerHTML=`<i>${esc(x[2])}</i><img alt="" src="${src(x)}"><b class="num">${short(val(x,c),st)}</b>`;const t=m.querySelector('i');let z=parseFloat(getComputedStyle(t).fontSize);while(t.scrollWidth>t.clientWidth+1&&z>10)t.style.fontSize=(z-=.5)+'px';if(!calm)m.animate([{transform:'rotateY(90deg)'},{transform:'none'}],{duration:220});
  const from=run[p];run[p]=round1(from+val(x,c));count(S(p).querySelector('.tot .num'),from,run[p],st)};
 const weigh=()=>{const b=better(),d=Math.min(1,Math.abs(run[0]-run[1])/((run[0]+run[1])||1)*6)*48,i=$('#tug i');i.style.left=(b==0?50-d:50)+'%';i.style.right=(b==1?50-d:50)+'%';if(b>=0&&b!=lead){document.querySelector('.side.top')?.classList.remove('top');S(b).classList.add('top');if(lead>=0)SND.play('lead');lead=b}};
 await sleep(900);let first=1-caller;
 for(let k=0;k<4;k++){for(const p of[first,1-first]){turn(p,k);SND.play('tick',k*2);await sleep(820)}weigh();await sleep(k==3?1100:750);if(better()>=0)first=1-better()}
 head('Last card');rule(asked);if(!calm)show.querySelector('h2').animate([{transform:'scale(1.9)',opacity:0},{transform:'none',opacity:1}],{duration:260});SND.play('beat');await sleep(620);SND.play('beat');await sleep(620);SND.play('roll',2.9);
 turn(first,4);SND.play('tick',8);await sleep(1300);SND.play('beat');await sleep(1000);turn(1-first,4);SND.play('tick',10);weigh();await sleep(1100);
 document.querySelector('.mini.on')?.classList.remove('on');document.querySelector('.side.top')?.classList.remove('top');const w=res.win,you=w==YOU,stole=w!=caller;S(w).classList.add('won');S(1-w).classList.add('out');S(0).querySelector('svg').outerHTML=face(foe,you?'lose':'win');room.className=you?'party':'';
 rule(asked);head(res.tie?`Dead heat! Settled on ${res.tie}`:stole?(you?'You stole it!':`${foe.name} stole it!`):you?'You win!':`${foe.name} wins`);wins[w]++;const over=wins[w]==WINS;SND.play(you?(over?'table':'win'):'lose');if(you)burst(over?260:150,['#ffd257','#fff','#3d7bff','#ff7ab0'],.3);
 fast=1;show.onclick=null;const next=1-caller;await sleep(700);
 $('#after').innerHTML=`<p>${story(res)}</p><button class="big">${over?'See the result':next==YOU?'Your call next':`${foe.name} calls next`}</button>`;
 if(live)return live.after(over,you);
 if(over){rec[foe.id]=rec[foe.id]||[0,0];rec[foe.id][w]++;try{localStorage.setItem('soc-duel',JSON.stringify(rec))}catch(e){}}
 $('#after .big').onclick=()=>{SND.wake();SND.play('chips');caller=next;over?finish(you):round()}}
function count(e,a,b,st){const t0=performance.now(),D=calm?1:380/fast;(function f(){const k=Math.min(1,(performance.now()-t0)/D),v=a+(b-a)*(1-(1-k)**3);e.textContent=st=='cc'?v.toFixed(1):short(st=='sec'?v:Math.round(v),st);if(k<1)requestAnimationFrame(f);else e.textContent=short(b,st)})()}
function gap(a,b,st){const d=Math.abs(round1(a-b));return st=='built'?`${short(d,'built')} cars`:st=='sec'?`${d.toFixed(1)} seconds`:st=='cc'?`${lit(d)} litres`:`${comma(d)} ${st}`}
// said in plain words, because the biggest number does not always win
const WANT={cc:['Most litres wins','Fewest litres wins'],bhp:['Most BHP wins','Least BHP wins'],sec:['Most seconds wins','Fewest seconds wins'],mph:['Most mph wins','Fewest mph wins'],built:['Most cars wins','Fewest cars wins']},
 OFF={cc:['short','too many'],bhp:['short','too many'],sec:['too quick','too slow'],mph:['too slow','too fast'],built:['short','too many']};
// one line only: the margin. EB found anything about chucked cards confusing
function story(res){const c=rd.call,g=gap(res.t[YOU],res.t[0],c.st);if(res.tie)return'Exactly the same total';return res.win==YOU?`You won by <b>${g}</b>`:`You were <b>${g}</b> ${OFF[c.st][c.hi?0:1]}`}
function finish(you,again){const r=live?live.s.won:rec[foe.id],s=`${wins[you?1:0]}–${wins[you?0:1]}`,n=esc(foe.name);
 end.innerHTML=`<div class="in"><div class="pic">${face(you?ME:foe,'win')}</div><h1>${you?`You beat ${n}`:`${n} wins`}</h1><p class="tally num">${s}</p><p class="what">${r[0]+r[1]==1?'':`All your matches: <b>You ${r[1]}, ${n} ${r[0]}</b>`}</p></div><div class="pair"><button class="big">Again</button><button class="big">${live?'Leave':'Someone else'}</button></div>`;
 end.hidden=false;show.hidden=true;{const h=end.querySelector('h1');let z=parseFloat(getComputedStyle(h).fontSize);while(h.scrollWidth>h.clientWidth+1&&z>18)h.style.fontSize=(z-=2)+'px'}const[a,b]=end.querySelectorAll('.big');a.onclick=()=>{SND.wake();SND.play('chips');again?again(a):start(foe)};b.onclick=()=>{SND.play('chips');live?leave():door()};
 if(!calm)end.querySelector('.pic').animate([{transform:'scale(.3) rotate(-12deg)'},{transform:'scale(1.1)'},{transform:'none'}],{duration:420})}
function start(r){foe=r;wins=[0,0];caller=opener;opener=1-opener;round()} // you call first in the first match, then it swaps

/* front door */
let doorUp=false;
async function door(){buttonSound();if(!got)try{await sure(0)}catch(e){}if(!loaded){loaded=Promise.all([1,2,3,4,5,6,7,8,9].map(n=>sure(n)));loaded.catch(()=>{})}
 const five=['f40','svx','bristolfighter','multipla','moke'].map(k=>CARDS.find(c=>c[0]==k)||CARDS.find(c=>c[0].includes(k)));
 end.innerHTML=`<div class="door"><div class="fan"></div><h1>Stick or Chuck</h1><p class="sub">One against one. Who do you fancy?</p><div class="pickone">${LIVE?`<button class="real" data-i="real"><svg viewBox="0 0 100 94" aria-hidden="true"><circle cx="34" cy="30" r="18"/><path d="M4 84c0-22 13-33 30-33s30 11 30 33z"/><circle cx="70" cy="36" r="15" opacity=".6"/><path d="M68 84c0-14-3-23-9-29 3-2 7-3 11-3 15 0 26 10 26 32z" opacity=".6"/></svg><span><b>A real person</b><small>Send them a link</small></span><em></em></button>`:''}${ROB.map((r,i)=>{const q=rec[r.id];return`<button data-i="${i}">${face(r)}<span><b>${r.name}</b><small>${r.tag}</small></span><em>${q?`You <b class="num">${q[1]}</b> – <b class="num">${q[0]}</b>`:''}</em></button>`}).join('')}</div></div>`;end.hidden=false;show.hidden=true;
 const fan=end.querySelector('.fan');five.forEach((c,i)=>{const e=makeCard(c,false);e.tabIndex=-1;e.style.pointerEvents='none';e.style.transform=`translateX(${(i-2)*(innerWidth<760?58:64)}%) translateY(${Math.abs(i-2)**2*4}%) rotate(${(i-2)*7}deg)`;fan.append(e);fit(e);e.querySelector('.strip').innerHTML='<span class="q">???</span>'});
 let busy=false;end.querySelector('.pickone').onclick=async e=>{const b=e.target.closest('button');if(!b||busy)return;busy=true;SND.wake();SND.play('chips');const t=b.querySelector('small');if(got<10)(onGot=()=>t.textContent=`Shuffling ${got*10}%`)();try{await loaded;onGot=()=>{};b.dataset.i=='real'?challenge():start(ROB[+b.dataset.i])}catch(x){t.textContent='No signal. Tap to retry';end.querySelector('.pickone').onclick=()=>location.reload()}}}

/* leaving: two taps, so nobody does it by accident. A live seat is kept, and the same link brings you back to it */
const leave=()=>{LIVE?location.href=location.pathname:location.reload()};
{const o=$('#out');let sure=0;o.onclick=()=>{if(Date.now()<sure)return leave();sure=Date.now()+2600;o.classList.add('ask');setTimeout(()=>o.classList.remove('ask'),2600)}}

/* ===== a real person in the other chair. The dealer is ours and online (server/ in the private store); this phone only ever knows its own five cards ===== */
const BY=new Map(CARDS.map(c=>[c[0],c])),byId=a=>a.map(i=>BY.get(i)),keep=(k,v)=>{try{return v===undefined?JSON.parse(localStorage.getItem(k)):localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}};
const TINT=['#ff8a3d','#24b47e','#e0529c','#8d6bff','#1aa6c9','#d9a514'];
const person=n=>{const ch=([...n.replace(/^@/,'')][0]||'?').toUpperCase(),k=[...n].reduce((a,c)=>a+c.codePointAt(0),0)%TINT.length;return{id:'live',name:n,art:()=>`<circle cx="50" cy="47" r="45" fill="#fff"/><circle cx="50" cy="47" r="39" fill="${TINT[k]}"/><text x="50" y="65" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="52" fill="#fff">${esc(ch)}</text>`}};
let offline=0;
async function ask(fn,args){for(let w=400;;w=Math.min(3000,w*1.7)){let x;try{x=await fetch(`${LIVE.url}/rest/v1/rpc/${fn}`,{method:'POST',headers:{apikey:LIVE.key,'content-type':'application/json'},body:JSON.stringify(args),cache:'no-store'})}catch(e){}
  if(x?.ok){offline=0;document.body.classList.remove('lost');return x.json()}
  if(x&&x.status>=400&&x.status<500&&x.status!=408&&x.status!=429){const e=await x.json().catch(()=>({}));throw new Error(e.message||'refused')}
  offline=offline||Date.now();if(Date.now()-offline>2500)document.body.classList.add('lost');await new Promise(r=>setTimeout(r,w))}}
/* one seat at one table: asks how things stand every second or so, one question at a time */
function seat(code,token,here=true){const q={p_code:code,p_token:token};let line=Promise.resolve(),waits=[],on=true;
 const L={code,s:null,here,get alive(){return on},stop(){on=false},
  say(fn,a){const p=line.then(()=>ask(fn,{...q,...a})).then(s=>(L.take(s),s));line=p.catch(()=>{});return p},
  take(s){if(!on)return;L.s=s;L.see?.(s);waits=waits.filter(w=>!(w.test(s)&&(w.ok(s),1)))},
  until(test){return L.s&&test(L.s)?Promise.resolve(L.s):new Promise(ok=>waits.push({test,ok}))}};
 (async()=>{while(on){if(!document.hidden||!L.s)await L.say('soc_state',{p_here:L.here}).catch(e=>{if(/gone|seat/.test(e.message)){on=false;L.dead?.()}});await new Promise(r=>setTimeout(r,L.here?1100:2500))}})();
 return L}
const screen=(h)=>{end.innerHTML=`<div class="door live"><h1>Stick or Chuck</h1>${h}</div>`;end.hidden=false;show.hidden=true;return end.firstElementChild};
const nameBox=`<label>Your name<input id="myname" maxlength="16" autocomplete="nickname" autocapitalize="words" spellcheck="false"></label>`;
function named(d){const i=d.querySelector('#myname');i.value=keep('soc-name')||'';return()=>{const v=i.value.trim();if(!v){i.focus();i.classList.add('need');return null}keep('soc-name',v);return v}}
function challenge(){const d=screen(`<p class="sub">Who shall we say is asking?</p><form>${nameBox}<button class="big">Get a link</button></form><button class="plain">Back</button>`),get=named(d);d.querySelector('.plain').onclick=door;
 d.querySelector('form').onsubmit=async e=>{e.preventDefault();const n=get();if(!n)return;SND.wake();SND.play('chips');const b=d.querySelector('.big');b.disabled=true;b.style.opacity=.6;try{const m=await ask('soc_new',{p_name:n}),all=keep('soc-seats')||{};all[m.code]=m.token;keep('soc-seats',all);history.replaceState(null,'',`?m=${m.code}`);waitRoom(m.code,m.token)}catch(x){b.disabled=false;b.style.opacity='';d.querySelector('.sub').textContent='That didn’t work. Try again in a minute.'}}}
async function invited(code){let m=null;try{m=await ask('soc_peek',{p_code:code})}catch(e){}
 if(!m||!m.free){const d=screen(`<p class="sub">${m?'Both seats at this table are taken.':'This table has gone.'}</p><button class="big">Play somebody else</button>`);d.querySelector('.big').onclick=leave;return}
 const d=screen(`<div class="pic">${face(person(m.host))}</div><p class="sub">${esc(m.host)} wants a game</p><form>${nameBox}<button class="big">Sit down</button></form>`),get=named(d);
 d.querySelector('form').onsubmit=async e=>{e.preventDefault();const n=get();if(!n)return;SND.wake();SND.play('chips');const b=d.querySelector('.big');b.disabled=true;b.style.opacity=.6;try{const j=await ask('soc_join',{p_code:code,p_name:n}),all=keep('soc-seats')||{};all[code]=j.token;keep('soc-seats',all);waitRoom(code,j.token)}catch(x){/taken|gone/.test(x.message)?invited(code):(b.disabled=false,b.style.opacity='')}}}
/* waiting for the other one. You can play a robot in the meantime, and a bar drops down when they arrive */
function waitRoom(code,token){const link=`${location.origin}${location.pathname}?m=${code}`,L=seat(code,token);let host=null;
 const d=screen(`<p class="sub" id="stand">One moment</p><div id="give" hidden><p>Send them this link. Whoever sits down first gets the other chair.</p><output>${esc(link.replace(/^https?:\/\//,''))}</output><div class="pair"><button class="big" id="send">Send it</button><button class="big" id="copy">Copy link</button></div><p>Then come back to this page. It deals as soon as they sit down.</p></div><button class="plain" id="robot">Play a robot while you wait</button>`);
 const st=d.querySelector('#stand'),say=s=>{if(s.phase!='open')return;d.querySelector('#give').hidden=!!s.them;st.textContent=!s.them?'The other chair is empty':s.around!=null&&s.around<12&&(s.away==null||s.away>8)?`${s.them} is playing a robot. They know you’re here`:`Waiting for ${s.them}`};
 L.see=say;L.dead=()=>invited(code);const sh=d.querySelector('#send');if(!navigator.share)sh.remove();else sh.onclick=()=>navigator.share({title:'Stick or Chuck',text:'Fancy a game?',url:link}).catch(()=>{});
 const cp=d.querySelector('#copy');cp.onclick=async()=>{let ok=1;try{await navigator.clipboard.writeText(link)}catch(e){const a=document.createElement('textarea');a.value=link;a.style.cssText='position:fixed;opacity:0';document.body.append(a);a.select();try{ok=document.execCommand('copy')}catch(x){ok=0}a.remove()}cp.textContent=ok?'Copied':'Hold the link to copy';setTimeout(()=>cp.textContent='Copy link',2200)};
 d.querySelector('#robot').onclick=()=>{SND.wake();L.here=false;lobby(L,code)};
 L.until(s=>s.phase!='open').then(async()=>{if(!L.here)return;SND.play('lead');try{await loaded}catch(e){}play(L)})}
function lobby(L,code){door();const b=$('#bell');L.see=s=>{const up=s.them&&s.away!=null&&s.away<9;if(up&&b.hidden){b.textContent=`${s.them} is here`;b.hidden=false;SND.play('lead');document.title=`${s.them} is here`}else if(!up)b.hidden=true};b.onclick=()=>location.replace(`${location.pathname}?m=${code}`)}
/* the match itself, round after round */
async function play(L){live=L;let shown=-1,said=0;
 const swipe=(k,n)=>{const b=[...foeEl.querySelectorAll('.backs u')];if(k){SND.play('chuck');b.slice(0,k).forEach(x=>{x.classList.add('gone');fly(x,callEl,{ms:260});setTimeout(()=>{fly(callEl,x,{ms:190});x.classList.remove('gone')},420)})}did(k?`Chucks ${['','one','two','three'][k]}`:n==2?'Sticks':'Sticks')};
 L.see=s=>{L.slow?.(s);if(s.round!=shown||app.style.visibility=='hidden')return;if(s.theirgoes.length>said){said=s.theirgoes.length;swipe(s.theirgoes[said-1],said)}else if(s.away>20)did('Gone quiet');else if(foeEl.querySelector('.did')?.textContent=='Gone quiet')did('')};
 L.dead=leave;
 L.go=(n,idx)=>L.say('soc_go',{p_round:rd.n,p_go:n,p_idx:idx.map(i=>i+1)}).then(s=>{rd.hands[YOU]=byId(s.hand)});
 L.result=()=>{const t=rd.hands.map(h=>total(h,rd.call)),win=L.s.iwon?1:0;return{t,win,order:[win,1-win],tie:L.s.tie||''}};
 let onward;L.after=(over,you)=>{const n=rd.n;if(L.s.round>n)return onward();const b=$('#after .big'),ready=async el=>{el.disabled=true;el.style.cssText='opacity:.75;font-size:20px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap';const w=over?'Waiting':`Waiting for ${foe.name}`;el.textContent=w;L.slow=s=>el.textContent=s.away>20?'Gone quiet':w;await L.say('soc_next',{p_round:n}).catch(()=>{});await L.until(s=>s.round>n);L.slow=null;onward()};b.onclick=()=>{SND.wake();SND.play('chips');over?finish(you,ready):ready(b)}};
 for(;;){const s=L.s,done=/show|over/.test(s.phase),next=new Promise(r=>onward=r);foe=person(s.them);wins=[...s.score];if(done)wins[s.iwon?1:0]--;caller=s.mycall?1:0;rd={n:s.round,call:null,pack:[],hands:[[],byId(s.hand)]};said=s.theirgoes.length;
  fast=1;picks.clear();end.hidden=show.hidden=true;app.style.visibility='';app.getAnimations().forEach(a=>a.cancel());app.style.opacity=1;room.className='';callEl.innerHTML='';hint.textContent='';go.hidden=false;go.disabled=true;go.textContent='Stick';$('#calls').hidden=true;handEl.innerHTML='';table();shown=s.round;
  const mine=rd.hands[YOU];await preload(mine);const els=mine.map(c=>{const e=makeCard(c,s.phase=='call');handEl.append(e);return e});els.forEach(fit);
  if(s.phase=='call'){els.forEach(e=>e.style.visibility='hidden');const k5=[...foeEl.querySelectorAll('.backs u')];k5.forEach(b=>b.classList.add('gone'));for(let k=0;k<5;k++){SND.play('deal');await fly(callEl,k5[k],{ms:170,spin:180});k5[k].classList.remove('gone');SND.play('deal');await fly(callEl,els[k],{ms:200,spin:360});els[k].style.visibility=''}
   await sleep(120);for(const e of els){e.classList.remove('down');SND.play('flip');await sleep(130)}await sleep(350)}
  const pickUp=c=>CALLS.find(x=>x.st==c.st&&!!x.hi==c.hi);
  if(L.s.call&&L.s.round==rd.n)rd.call=pickUp(L.s.call);else if(caller==YOU){rd.call=await yourCall();L.say('soc_call',{p_round:rd.n,p_st:rd.call.st,p_hi:!!rd.call.hi}).catch(()=>{})}
  else{callEl.innerHTML=`<b style="font-size:clamp(28px,5.4vh,54px)">${esc(foe.name)}</b><span>to call</span>`;hint.textContent=`Waiting for ${foe.name}`;rd.call=pickUp((await L.until(x=>x.call)).call);hint.textContent=''}
  if(!done){if(s.mygoes.length)callEl.innerHTML=`<b>${rd.call.a}</b><span>${rd.call.b}</span>`;else await theCall(caller==YOU?'You call':`${foe.name} calls`);els.forEach((e,i)=>strip(e,mine[i]));
   if(L.s.mygoes.length<1)await choose(1,3);if(L.s.mygoes.length<2)await choose(2,2);hint.textContent=`Waiting for ${foe.name}`;go.hidden=true}
  const z=await L.until(x=>/show|over/.test(x.phase));if(!done)await sleep(700);rd.hands=[byId(z.theirhand),byId(z.hand)];await preload(rd.hands.flat());await reveal();await next}}
addEventListener('resize',()=>handEl.querySelectorAll('.card').forEach(fit));
const packs=async()=>{try{await sure(0)}catch(e){}loaded=Promise.all([1,2,3,4,5,6,7,8,9].map(n=>sure(n)));loaded.catch(()=>{})};
document.fonts.load('900 40px Archivo').catch(()=>{}).then(()=>{const m=LIVE&&new URLSearchParams(location.search).get('m');if(!m||!/^[0-9a-f]{6,40}$/i.test(m))return door();buttonSound();packs();const k=(keep('soc-seats')||{})[m.toLowerCase()];k?waitRoom(m.toLowerCase(),k):invited(m.toLowerCase())});
window.__soc={get live(){return live},get rd(){return rd},get stage(){return stage},get wins(){return wins},get caller(){return caller}};
}

