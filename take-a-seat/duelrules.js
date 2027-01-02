// One against one: who calls, what a robot calls from its own cards, and a pack that avoids cars you have just seen.
const FULL=CARDS.filter(c=>[8,9,10,11].every(k=>c[k]!=null)); // either player may call any number, so every car needs all four
const seen=[];
function newDuel(){let p=shuffle(FULL.filter(c=>!seen.includes(c[0])));const pack=p,hands=[pack.splice(0,5),pack.splice(0,5)];return{call:null,pack,hands}}
function remember(rd){seen.push(...rd.hands.flat().map(c=>c[0]));while(seen.length>110)seen.shift()}
// a robot looks at its own five and calls whatever it thinks they are best at
function robotCall(r,hand){let b=-1,call=CALLS[0];for(const c of CALLS){const s=hand.map(x=>good(x,c)+gauss()*r.know).sort((x,y)=>y-x),v=s[0]+s[1]+.8*s[2]+.5*s[3]+.5*s[4];if(v>b){b=v;call=c}}return call}
const DUEL={doris:'Easiest',pete:'Fairly easy',rosso:'Middling',vic:'Harder',prof:'Hardest'};
