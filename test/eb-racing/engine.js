/* EB Racing engine: circuits, corner analysis and car physics.
   Works in the browser and in node (for testing). */
(function(root){

/* ---------- handling (v4 feel, plus graded slides) ---------- */
const T = {
  vmax: 270,      // top speed
  accel: 185,     // pull when holding
  brake: 110,     // slow-down when lifted
  drag: 0.06,
  grip: 440,      // cornering limit
  hardBand: 0.55, // more than 30% over the limit = instant off (hooligan)
  slideLimit: 0.18, // how much sliding you can build up before you're off
  slideGrowHold: 7, // sliding builds fast if you keep your foot in
  slideGrowLift: 1.5,// and slowly if you lift (saving it)
  slideRecover: 1.6, // how fast the slide calms once back under the limit
  scrub: 10,      // how quickly a slide scrubs speed off
  runWide: 1.5,   // how far below the corner speed a slide leaves you
  unsettledPull: 0.3,  // pull while the car settles after a slide
  unsettleBase: 0.12, // seconds unsettled after any slide
  unsettlePer: 9,   // extra seconds per unit over the limit
  offTime: 1.15,
};

/* ---------- seeded random ---------- */
function rngFrom(text){let h=1779033703^text.length;for(let i=0;i<text.length;i++){h=Math.imul(h^text.charCodeAt(i),3432918353);h=h<<13|h>>>19}
  let a=h>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

/* ---------- track geometry ---------- */
const STEP=2, TW=34, BOX={x0:40,y0:40,x1:960,y1:580};
function catmull(p0,p1,p2,p3,t){const t2=t*t,t3=t2*t;return [0,1].map(i=>.5*((2*p1[i])+(-p0[i]+p2[i])*t+(2*p0[i]-5*p1[i]+4*p2[i]-p3[i])*t2+(-p0[i]+3*p1[i]-3*p2[i]+p3[i])*t3))}
const angDiff=(a,b)=>{let d=b-a;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;return d};
function buildTrack(CP){
  const raw=[];
  for(let i=0;i<CP.length;i++){const p0=CP[(i-1+CP.length)%CP.length],p1=CP[i],p2=CP[(i+1)%CP.length],p3=CP[(i+2)%CP.length];
    for(let j=0;j<40;j++)raw.push(catmull(p0,p1,p2,p3,j/40))}
  const pts=[];{let acc=0;pts.push(raw[0]);for(let i=1;i<=raw.length;i++){const a=raw[i-1],b=raw[i%raw.length];let d=Math.hypot(b[0]-a[0],b[1]-a[1]);
    let pa=a;while(acc+d>=STEP){const f=(STEP-acc)/d;const q=[pa[0]+(b[0]-pa[0])*f,pa[1]+(b[1]-pa[1])*f];pts.push(q);d-=STEP-acc;acc=0;pa=q}acc+=d}}
  const N=pts.length, LEN=N*STEP;
  const ang=pts.map((p,i)=>{const q=pts[(i+1)%N];return Math.atan2(q[1]-p[1],q[0]-p[0])});
  const curvRaw=ang.map((a,i)=>angDiff(ang[(i-4+N)%N],ang[(i+4)%N])/(8*STEP));
  const curv=curvRaw.map((_,i)=>{let s=0;for(let k=-5;k<=5;k++)s+=curvRaw[(i+k+N)%N];return s/11});
  const at=s=>{s=((s%LEN)+LEN)%LEN;const f=s/STEP,i=Math.floor(f)%N,j=(i+1)%N,u=f-Math.floor(f);
    return {x:pts[i][0]+(pts[j][0]-pts[i][0])*u,y:pts[i][1]+(pts[j][1]-pts[i][1])*u,a:ang[i]+angDiff(ang[i],ang[j])*u,k:curv[i]}};
  return {CP,pts,ang,curv,N,LEN,at};
}

/* fastest safe speed at each point, looking ahead for braking */
function speedLimit(tr,s,margin){let m=1e9;for(let d=0;d<240;d+=3){const k=Math.abs(tr.at(s+d).k);const vl=Math.min(T.vmax,Math.sqrt(T.grip*(margin||1)/Math.max(k,1e-6)));
  m=Math.min(m,Math.sqrt(vl*vl+2*T.brake*d))}return m}

/* ---------- corners: find, classify, number ---------- */
function corners(tr){
  const arr=[];for(let s=0;s<tr.LEN;s+=4){arr.push({s,v:Math.min(T.vmax,Math.sqrt(T.grip/Math.max(Math.abs(tr.at(s).k),1e-6)))})}
  const n=arr.length,mins=[];
  for(let i=0;i<n;i++){const a=arr[(i-1+n)%n],b=arr[i],c=arr[(i+1)%n];if(b.v<a.v&&b.v<=c.v&&b.v<T.vmax*0.92)mins.push(b)}
  // merge minima that are close together into one corner (keep the slowest)
  mins.sort((a,b)=>a.s-b.s);const out=[];
  for(const m of mins){const last=out[out.length-1];if(last&&m.s-last.s<90){if(m.v<last.v)out[out.length-1]=m}else out.push(m)}
  if(out.length>1&&out[0].s+tr.LEN-out[out.length-1].s<90){if(out[0].v<out[out.length-1].v)out.pop();else out.shift()}
  return out.map((c,i)=>{const pct=c.v/T.vmax;const type=pct<0.52?'stop':pct<0.75?'lift':'feather';
    const p=tr.at(c.s);return {n:i+1,s:c.s,v:c.v,pct,type,x:p.x,y:p.y,dir:Math.sign(p.k)}});
}

/* ---------- daily circuit generator ---------- */
function overlaps(tr){
  // any two bits of track that are far apart along the lap but close on the map?
  const P=[];for(let s=0;s<tr.LEN;s+=8){const p=tr.at(s);P.push([s,p.x,p.y])}
  for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let ds=Math.abs(P[i][0]-P[j][0]);ds=Math.min(ds,tr.LEN-ds);
    if(ds<180)continue;if(Math.hypot(P[i][1]-P[j][1],P[i][2]-P[j][2])<TW+40)return true}
  return false;
}
function fitBox(cp){
  const xs=cp.map(p=>p[0]),ys=cp.map(p=>p[1]);const minX=Math.min(...xs),maxX=Math.max(...xs),minY=Math.min(...ys),maxY=Math.max(...ys);
  const sx=(BOX.x1-BOX.x0)/(maxX-minX),sy=(BOX.y1-BOX.y0)/(maxY-minY);
  return cp.map(p=>[BOX.x0+(p[0]-minX)*sx,BOX.y0+(p[1]-minY)*sy]);
}
function candidate(r){
  const n=9+Math.floor(r()*5);              // 9-13 control points
  const cx=500,cy=310,rx=430,ry=250,off=r()*Math.PI*2;
  const cp=[];
  for(let i=0;i<n;i++){
    const a=off+(i+(r()-.5)*0.55)/n*Math.PI*2;
    const pinch=r()<0.3?0.35+r()*0.25:0.65+r()*0.35;   // some points pulled in to make tight corners
    cp.push([cx+Math.cos(a)*rx*pinch,cy+Math.sin(a)*ry*pinch]);
  }
  return fitBox(cp).map(p=>[Math.round(p[0]),Math.round(p[1])]);
}
function lapTime(tr,policy){const DT=1/120;let s=0,v=0,t=0,st={slide:0};let offs=0,slides=0;
  while(s<tr.LEN&&t<90){const hold=policy(s,v);const ev=physics(st,{s,v},hold,tr,DT);s=ev.s;v=ev.v;
    if(ev.off){offs++;t+=T.offTime;v=0;st.slide=0}if(ev.sliding)slides++;t+=DT}
  return {t,offs,slideTime:slides*DT}}
function evaluate(tr){
  const cs=corners(tr);
  const stop=cs.filter(c=>c.type==='stop').length,lift=cs.filter(c=>c.type==='lift').length,feather=cs.filter(c=>c.type==='feather').length;
  return {cs,stop,lift,feather,total:cs.length};
}
function dailyCircuit(day){
  for(let k=0;k<1500;k++){
    const r=rngFrom('eb-circuit-'+day+'-'+k);
    const cp=candidate(r);const tr=buildTrack(cp);
    const e=evaluate(tr);
    if(e.total<5||e.total>7||e.stop<1||e.stop>2||e.lift<2||e.feather<1)continue;
    if(tr.LEN<2300||tr.LEN>3300)continue;
    const minPct=Math.min(...e.cs.map(c=>c.pct));if(minPct<0.38)continue; // nothing silly-tight
    if(overlaps(tr))continue;
    const good=lapTime(tr,(s,v)=>v<speedLimit(tr,s,0.97));
    if(good.t<14||good.t>22)continue;
    return {cp,tr,corners:e.cs,attempt:k,goodLap:good.t};
  }
  return null;
}

/* ---------- physics: one tick ----------
   Over the limit by a little = slide (wiggle, lose a little speed).
   Lift while sliding = you save it. Keep your foot in = slide grows = off.
   Way over the limit (hooligan) = straight off. */
function physics(st,car,hold,tr,DT){
  let {s,v}=car;const p=tr.at(s);const k=Math.abs(p.k);
  st.uns=Math.max(0,(st.uns||0)-DT); const settling=st.uns>0; // after a slide the car is unsettled and pulls weakly
  if(hold)v+=T.accel*DT*(1-v/(T.vmax*1.02))*(settling?T.unsettledPull:1);else v-=T.brake*DT;
  v-=T.drag*v*DT;v=Math.max(0,Math.min(T.vmax,v));
  const ratio=v*v*k/T.grip, over=ratio-1;let sliding=false;
  if(over>T.hardBand)return {s,v,off:true,ratio,p};
  if(over>0){
    sliding=true;
    // you run wide and scrub BELOW the corner's proper speed: the further over, the slower you come out
    const vl=Math.sqrt(T.grip/Math.max(k,1e-6)), vt=vl*Math.max(0.5,1-T.runWide*over);
    v-=(v-vt)*Math.min(1,T.scrub*DT);
    st.slide+=over*DT*(hold?T.slideGrowHold:T.slideGrowLift)*10;
    st.uns=Math.max(st.uns,T.unsettleBase+T.unsettlePer*over); // bigger slide, longer to settle
  } else st.slide=Math.max(0,st.slide-T.slideRecover*DT);
  if(st.slide>T.slideLimit)return {s,v,off:true,ratio,p};
  s+=v*DT;return {s,v,off:false,sliding,ratio,p};
}

root.EBR={T,rngFrom,buildTrack,corners,dailyCircuit,physics,speedLimit,lapTime,TW,STEP,angDiff};
})(typeof window!=='undefined'?window:globalThis);
