// The game itself, with no pictures in it, so it can be tested thousands of times without a screen.
const ST={bhp:{i:8,lab:'BHP',unit:'bhp'},sec:{i:9,lab:'0–60',unit:'sec'},mph:{i:10,lab:'Top mph',unit:'mph'},cc:{i:12,lab:'Engine',unit:'litres'},built:{i:11,lab:'Built',unit:'built'}}; // built is not a call any more: EB, 2 Jan 2027
const CALLS=[
 {st:'sec',hi:0,a:'Quickest',b:'combined 0–60'},{st:'sec',hi:1,a:'Slowest',b:'combined 0–60'},
 {st:'cc',hi:1,a:'Biggest',b:'combined engine size'},{st:'cc',hi:0,a:'Smallest',b:'combined engine size'},
 {st:'bhp',hi:1,a:'Most',b:'combined BHP'},{st:'bhp',hi:0,a:'Least',b:'combined BHP'},
 {st:'mph',hi:1,a:'Highest',b:'combined top speed'},{st:'mph',hi:0,a:'Lowest',b:'combined top speed'}];
const rnd=Math.random,shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const gauss=()=>Math.sqrt(-2*Math.log(1-rnd()))*Math.cos(6.2831853*rnd());
const val=(c,call)=>c[ST[call.st].i],round1=v=>Math.round(v*100)/100,total=(h,call)=>round1(h.reduce((s,c)=>s+val(c,call),0));
const RANKS={};function ranks(st){if(RANKS[st])return RANKS[st];const k=ST[st].i,v=CARDS.filter(c=>c[k]!=null).sort((a,b)=>a[k]-b[k]),m=new Map;v.forEach((c,i)=>m.set(c[0],i/(v.length-1)));return RANKS[st]=m}
const good=(c,call)=>{const r=ranks(call.st).get(c[0]);return call.hi?r:1-r}; // 1 = perfect for this call, 0 = hopeless
function newRound(call,n=6){const k=ST[call.st].i,pack=shuffle(CARDS.filter(c=>c[k]!=null)),hands=Array.from({length:n},()=>pack.splice(0,5));return{call,pack,hands}}
// which cards a robot chucks: it judges each car as well as it is able, then drops the ones it thinks are poor
function robotPick(r,hand,call,go){
 const max=go==1?r.first:r.second,seen=hand.map((c,i)=>({i,c,g:good(c,call)+gauss()*r.know})).filter(x=>!(r.keeps&&r.keeps.test(x.c[1]))).sort((a,b)=>a.g-b.g);
 return seen.slice(0,max).filter(x=>r.always||x.g<(go==1?.72:.66)).map(x=>x.i)}
function change(rd,p,idx){const out=idx.map(i=>rd.hands[p][i]),h=[...rd.hands[p]];idx.forEach(i=>h[i]=rd.pack.shift());rd.hands[p]=h;return out}
const TIE=[['mph',1,'top speed'],['bhp',1,'BHP'],['cc',1,'engine size'],['sec',0,'0–60']];
function result(rd){const t=rd.hands.map(h=>total(h,rd.call)),best=rd.call.hi?Math.max(...t):Math.min(...t);let w=t.flatMap((v,i)=>v==best?[i]:[]),tie='';
 if(w.length>1){for(const[st,hi,txt]of TIE){if(st==rd.call.st||w.some(p=>rd.hands[p].some(c=>c[ST[st].i]==null)))continue;const c={st,hi},s=w.map(p=>total(rd.hands[p],c)),b=hi?Math.max(...s):Math.min(...s),k=w.filter((_,i)=>s[i]==b);tie=txt;w=k;if(k.length==1)break}
  if(w.length>1){w=[w[Math.floor(rnd()*w.length)]];tie='the toss of a coin'}}
 const win=w[0],order=t.map((_,i)=>i).sort((a,b)=>(b==win)-(a==win)||(rd.call.hi?t[b]-t[a]:t[a]-t[b]));return{t,win,order,tie}}
const comma=v=>v.toLocaleString('en-GB');
const lit=v=>v.toFixed(2).replace(/0$/,''); // 4.3, 6.75, 0.66
function short(v,st){if(st=='cc')return lit(v);if(st=='sec')return v.toFixed(1);if(st!='built')return comma(Math.round(v));return v>=1e6?(v/1e6).toFixed(v>=1e7?1:2)+'m':v>=1e4?Math.round(v/1e3)+'k':comma(v)}
const full=(v,st)=>(st=='sec'?v.toFixed(1):st=='cc'?lit(v):comma(v))+' '+ST[st].unit;
