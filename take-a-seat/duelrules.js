// One against one: who calls, what a robot calls from its own cards, and a pack that avoids cars you have just seen.
const FULL=CARDS.filter(c=>[8,9,10,12].every(k=>c[k]!=null)); // either player may call any number, so every car needs all four
// every car you have seen lately, kept between visits, so nothing comes round again until most of the pack has been out
let seen=[];try{seen=JSON.parse(localStorage.getItem('soc-seen')||'[]').filter(i=>FULL.some(c=>c[0]==i))}catch(e){}
const SEEN=Math.max(40,Math.floor(FULL.length*.74));
function saw(cs){const ids=cs.map(c=>c[0]);seen=[...seen.filter(i=>!ids.includes(i)),...ids].slice(-SEEN);try{localStorage.setItem('soc-seen',JSON.stringify(seen))}catch(e){}}
function newDuel(){let p=shuffle(FULL.filter(c=>!seen.includes(c[0])));const pack=p,hands=[pack.splice(0,5),pack.splice(0,5)];return{call:null,pack,hands}}
function remember(rd){saw(rd.hands.flat())}
// a robot looks at its own five and calls whatever it thinks they are best at
function robotCall(r,hand){let b=-1,call=CALLS[0];for(const c of CALLS){const s=hand.map(x=>good(x,c)+gauss()*r.know).sort((x,y)=>y-x),v=s[0]+s[1]+.8*s[2]+.5*s[3]+.5*s[4];if(v>b){b=v;call=c}}return call}
const DUEL={doris:'Easiest',pete:'Fairly easy',rosso:'Middling',vic:'Harder',prof:'Hardest'};
