/* Decides what goes on the belt and what gets asked. No pictures or sound in here, so robots can test it. */
var GAME=(function(){
const C=BELT.cars,COLS=['red','blue','green','yellow','orange','purple','pink','brown','black','white'];
const NAT={IT:'Italian',DE:'German',FR:'French',JP:'Japanese',GB:'British'};
const NUM=['none','one','two','three','four','five','six','seven','eight','nine','ten'];
const R=n=>Math.floor(Math.random()*n),pick=a=>a[R(a.length)];
const mix=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=R(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
/* Two cars the crowd would call by the same name never share a belt */
function cars(n,recent,not){const seen=new Set((not||[]).map(k=>C[k][0])),o=[];
 const all=mix(Object.keys(C).filter(k=>k!='multipla')),late=new Set(recent||[]);
 for(const k of [...all.filter(k=>!late.has(k)),...all.filter(k=>late.has(k))]){if(o.length==n)break;if(seen.has(C[k][0]))continue;seen.add(C[k][0]);o.push(k)}return o}
function belt(recent,n=20){
 const pal=mix(COLS).slice(0,6),counts=[5,4,4,3,2,2];let cols=[];pal.forEach((c,i)=>{for(let j=0;j<counts[i];j++)cols.push(c)});
 for(let t=0;t<300;t++){cols=mix(cols);if(!cols.some((c,i)=>i>1&&c==cols[i-1]&&c==cols[i-2]))break}
 const two=Math.random()<.12,keys=cars(n-(two?2:1),recent,['multipla']);
 const at=3+R(n-6);keys.splice(at,0,'multipla');
 if(two){let b=at<n/2?at+4+R(4):at-4-R(3);b=Math.max(1,Math.min(n-2,b));keys.splice(b,0,'multipla');
  const m=keys.map((k,i)=>k=='multipla'?i:-1).filter(i=>i>=0);if(cols[m[0]]==cols[m[1]]){const j=cols.findIndex((c,i)=>c!=cols[m[0]]&&!m.includes(i));[cols[m[1]],cols[j]]=[cols[j],cols[m[1]]]}}
 const b=keys.map((k,i)=>({k,c:cols[i],i}));
 /* The crowd gets one or two colours wrong, always with a colour that really is on the belt */
 const ok=b.filter(x=>b.filter(y=>y.k==x.k).length==1&&x.i>1);mix(ok).slice(0,1+R(2)).forEach(x=>x.lie=pick(pal.filter(c=>c!=x.c)));
 /* The Bloke miscounts one colour once */
 const big=pick(pal.slice(0,4)),of=b.filter(x=>x.c==big),from=of[Math.max(1,of.length-1-R(2))],n0=of.filter(x=>x.i<=from.i).length;
 from.count={c:big,n:Math.max(1,n0+(n0>1&&Math.random()<.5?-1:1))};
 return b}
const nums=n=>{let a=Math.max(0,n-R(4));if(a+3<n)a=n-3;return[0,1,2,3].map(i=>a+i)};
function questions(b,n=5){
 const used=new Set(),pal=[...new Set(b.map(x=>x.c))],one=b.filter(x=>b.filter(y=>y.k==x.k).length==1),nm=k=>C[k][0],q=[];
 const free=()=>mix(one.filter(x=>!used.has(x.k)));
 const count=c=>{const n=b.filter(x=>x.c==c).length,m=b.find(x=>x.count&&x.count.c==c);return{t:'num',id:'n_'+c,q:`How many were ${c.toUpperCase()}?`,opts:nums(n),ans:n,trap:m&&m.count.n!=n?m.count.n:null,trapBy:'bloke',tell:`There ${n==1?'was':'were'} ${NUM[n]}.`}};
 const colour=x=>{used.add(x.k);const o=mix(pal.filter(c=>c!=x.c&&c!=x.lie)).slice(0,x.lie?2:3);if(x.lie)o.push(x.lie);return{t:'col',id:'qc_'+x.k,q:`What colour was the ${nm(x.k)}?`,show:x,hide:1,opts:mix([...o,x.c]),ans:x.c,trap:x.lie||null,trapBy:'crowd',tell:`It was ${x.c}.`}};
 const notbelt=()=>{if(q.some(z=>z.id=='s_notbelt')&&!q.some(z=>z.id=='s_onbelt'))return onbelt();const on=free().slice(0,3);on.forEach(x=>used.add(x.k));const k=cars(1,[],b.map(x=>x.k))[0],f={k,c:pick(pal)};return{t:'car',id:'s_notbelt',q:'Which was NOT on the belt?',opts:mix([...on,f]),ans:f,tell:`Never saw a ${nm(k)}.`}};
 const onbelt=()=>{const x=free()[0];used.add(x.k);const f=cars(3,[],b.map(y=>y.k)).map(k=>({k,c:pick(pal)}));return{t:'car',id:'s_onbelt',q:'Which WAS on the belt?',opts:mix([...f,x]),ans:x,tell:`It was the ${nm(x.k)}.`}};
 const after=()=>{const x=free().find(x=>x.i<b.length-1&&!used.has(b[x.i+1].k)&&one.includes(b[x.i+1]));if(!x)return notbelt();const y=b[x.i+1];used.add(x.k);used.add(y.k);const o=free().filter(z=>Math.abs(z.i-x.i)<8).slice(0,3);if(o.length<3)return notbelt();return{t:'car',id:'qa_'+x.k,q:`What came straight after the ${nm(x.k)}?`,opts:mix([...o,y]),ans:y,tell:`It was the ${nm(y.k)}.`}};
 const end=w=>()=>{const x=w=='last'?b[b.length-1]:b[0];if(used.has(x.k))return notbelt();used.add(x.k);const o=(w=='last'?b.slice(-6,-1):b.slice(1,6)).filter(y=>!used.has(y.k)&&one.includes(y));if(o.length<3)return notbelt();return{t:'car',id:'s_'+w,q:`Which was the ${w.toUpperCase()} car through?`,opts:mix([...mix(o).slice(0,3),x]),ans:x,tell:`It was the ${nm(x.k)}.`}};
 const nation=()=>{const o=mix(Object.keys(NAT)).find(N=>b.filter(x=>C[x.k][1]==N).length>1&&!(/GB|DE/.test(N)&&b.some(x=>C[x.k][1]=='?')));if(!o)return null;const n=b.filter(x=>C[x.k][1]==o).length;return{t:'num',id:'n_'+o,q:`How many were ${NAT[o].toUpperCase()}?`,opts:nums(n),ans:n,tell:`There were ${NUM[n]||n}.`}};
 const multi=()=>{const n=b.filter(x=>x.k=='multipla').length;return{t:'num',id:'s_multi',q:'How many MULTIPLAS?',opts:[0,1,2,3],ans:n,tell:n==2?'There were two. Two!':'Just the one, thankfully.'}};
 const lie=b.find(x=>x.lie),mis=b.find(x=>x.count);
 if(b.filter(x=>x.k=='multipla').length>1||Math.random()<.06)q.push(multi());
 if(lie&&Math.random()<.65)q.push(colour(lie));
 if(Math.random()<.65)q.push(count(mis.count.c));
 const N=Math.random()<.75&&nation();if(N)q.push(N);
 const bag=mix([notbelt,onbelt,after,end('last'),end('first'),()=>colour(free()[0]),()=>{const c=mix(pal).find(c=>!q.some(x=>x.id=='n_'+c));return count(c)}]);
 while(q.length<n)q.push(bag.pop()());
 return mix(q.slice(0,n))}
/* The wall: twelve cars at a time, some from the belt and some that never were */
function wall(b){const pal=[...new Set(b.map(x=>x.c))],yes=mix(b).map(x=>({...x,yes:1})),no=cars(24,[],b.map(x=>x.k)).map(k=>({k,c:pick(pal)})),all=[...yes,...no];
 return{yes,no,all,first(){return mix([...yes.splice(0,5),...no.splice(0,7)])},next(left){/* never leaves you with nothing to find */const y=left<4?yes:Math.random()<.42?yes:no;return(y.length?y:no.length?no:yes).shift()||null}}}
return{C,COLS,NAT,NUM,R,pick,mix,belt,questions,wall}})();
if(typeof module!='undefined')module.exports=GAME;
