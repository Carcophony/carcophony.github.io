// Every sound is made here on the spot; there are no sound files. build(ctx) also works offline so the levels can be measured.
function soundKit(ac,dest){
 const comp=ac.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=5;const out=ac.createGain();out.gain.value=.8;comp.connect(out).connect(dest);
 const len=ac.sampleRate*2,noise=ac.createBuffer(1,len,ac.sampleRate),nd=noise.getChannelData(0);for(let i=0;i<len;i++)nd[i]=Math.random()*2-1;
 const ir=ac.createBuffer(2,ac.sampleRate*1.8,ac.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,3.2)}
 const rev=ac.createConvolver();rev.buffer=ir;const wet=ac.createGain();wet.gain.value=.32;rev.connect(wet).connect(comp);
 const env=(t,a,peak,d)=>{const g=ac.createGain();g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+d);return g};
 const hiss=(t,f,q,peak,d,f2,type='bandpass',a=.002,w=0)=>{const s=ac.createBufferSource();s.buffer=noise;const b=ac.createBiquadFilter();b.type=type;b.Q.value=q;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+a+d);const g=env(t,a,peak,d);s.connect(b).connect(g).connect(comp);if(w)g.connect(rev);s.start(t,Math.random());s.stop(t+a+d+.05)};
 const tone=(t,f,peak,d,{f2,type='sine',a=.003,w=0,cut}={})=>{const o=ac.createOscillator();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+a+d);const g=env(t,a,peak,d);let n=o;if(cut){const l=ac.createBiquadFilter();l.type='lowpass';l.frequency.setValueAtTime(cut*.35,t);l.frequency.linearRampToValueAtTime(cut,t+a+.06);o.connect(l);n=l}n.connect(g).connect(comp);if(w)g.connect(rev);o.start(t);o.stop(t+a+d+.05)};
 const brass=(t,f,d,p=.09)=>{for(const k of[.996,1,1.005])tone(t,f*k,p,d,{type:'sawtooth',a:.03,w:1,cut:2600})};
 return{
  deal:t=>{hiss(t,2600,1.1,.5,.07,900);hiss(t+.045,500,1,.25,.05)},
  flip:t=>{hiss(t,1500,.9,.4,.06,3800);tone(t+.05,190,.12,.06)},
  pick:t=>tone(t,520,.16,.07,{f2:760}),unpick:t=>tone(t,620,.13,.07,{f2:400}),
  chuck:t=>{hiss(t,700,.7,.6,.22,3600,'bandpass',.04);tone(t+.18,120,.35,.12,{f2:60})},
  chips:t=>{for(const d of[0,.05,.085,.14]){const f=3100+Math.random()*900;tone(t+d,f,.07,.05,{w:1});tone(t+d,f*1.52,.045,.04);hiss(t+d,5200,2,.1,.02)}},
  slam:t=>{tone(t,150,.95,.75,{f2:34,w:1});hiss(t,900,.5,.55,.35,120,'lowpass',.002,1);brass(t,110,.9,.1);brass(t,164.8,.9,.08);brass(t,220,.9,.07)},
  whoosh:t=>hiss(t,260,.8,.4,.1,2800,'bandpass',.3,1),
  beat:t=>{tone(t,74,.75,.16,{f2:44});tone(t+.19,66,.5,.16,{f2:40})},
  tick:(t,k=0)=>{tone(t,420*Math.pow(1.122,k),.14,.1,{type:'triangle',w:1});hiss(t,2000,1,.22,.04)},
  lead:t=>{tone(t,880,.11,.12,{w:1});tone(t+.07,1318.5,.11,.2,{w:1})},
  roll:(t,d=2)=>{for(let x=0,i=0;x<d;x+=.046,i++)hiss(t+x,330+(i%2)*60,1.2,.1+.34*x/d,.05,180,'bandpass',.002,i%3==0)},
  win:t=>{[[0,261.6],[.15,329.6],[.3,392]].forEach(([d,f])=>brass(t+d,f,.22,.1));[261.6,329.6,392,523.3].forEach(f=>brass(t+.47,f,1.5,.075));tone(t+.47,98,.6,.8,{f2:65,w:1});hiss(t+.47,6000,.6,.2,1.2,3000,'highpass',.01,1);[1046.5,1318.5,1568,2093].forEach((f,i)=>tone(t+.62+i*.09,f,.06,.7,{w:1}))},
  lose:t=>{brass(t,220,.35,.07);brass(t+.3,207.7,.35,.07);brass(t+.6,174.6,1.1,.075)},
  table:t=>{[[0,392],[.14,392],[.28,392],[.42,523.3],[.84,466.2],[.98,523.3]].forEach(([d,f])=>{brass(t+d,f,.2,.085);brass(t+d,f/2,.2,.07)});[261.6,392,523.3,659.3,784].forEach(f=>brass(t+1.14,f,2.4,.065));tone(t+1.14,98,.7,1.2,{f2:49,w:1});for(let i=0;i<10;i++)tone(t+1.3+i*.11,1046.5*Math.pow(2,[0,4,7,12,16][i%5]/12),.05,.6,{w:1})},
  room:t=>{ // a low hum of people in a big room, looping quietly underneath
   const s=ac.createBufferSource();s.buffer=noise;s.loop=true;const b=ac.createBiquadFilter();b.type='bandpass';b.frequency.value=310;b.Q.value=.5;const g=ac.createGain();g.gain.value=.022;const l=ac.createOscillator(),lg=ac.createGain();l.frequency.value=.13;lg.gain.value=.008;l.connect(lg).connect(g.gain);s.connect(b).connect(g).connect(comp);s.start(t);l.start(t);return g}}}
const SND={on:true,kit:null,ac:null,
 wake(){if(!this.ac)try{this.ac=new(window.AudioContext||window.webkitAudioContext)();this.master=this.ac.createGain();this.master.connect(this.ac.destination);this.kit=soundKit(this.ac,this.master);this.kit.room(this.ac.currentTime);this.set(this.on)}catch(e){}if(this.ac&&this.ac.state!='running')this.ac.resume().catch(()=>{})},
 set(v){this.on=v;if(this.master)this.master.gain.value=v?1:0},
 play(n,...a){if(this.on&&this.kit&&this.ac.state=='running')try{this.kit[n](this.ac.currentTime+.01,...a)}catch(e){}}};
document.addEventListener('visibilitychange',()=>{if(SND.ac)document.hidden?SND.ac.suspend():SND.ac.resume().catch(()=>{})});
