/* EB car painter — paints any library car in any colour, on the spot.
   The pictures on this site are small copies (480 wide); the originals are in the private repo car-library-private.
   Usage in a game:
     <script src="/library/painter.js"></script>
     const canvas = await EBPaint.car('xjs', 'red');        // a house colour by name
     const canvas = await EBPaint.car('xjs', '#2f4a34');    // any colour code
     const canvas = await EBPaint.car('xjs', 'master');     // the car's master colour
     const canvas = await EBPaint.car('xjs', 'blue-original'); // the blue drawing as is
   EBPaint.house  -> the 12 house colours {red:'#BC2127', ...}
   EBPaint.info(key) -> name, master colour etc.
   Every car needs: library/heads/<key>_blue.webp, library/maps/<key>.png, and its entry in library/colours.json. */
(function(){
  const ROOT='/library/';
  let data=null, loading=null; const imgCache={};
  function load(){ if(data) return Promise.resolve(data);
    if(!loading) loading=fetch(ROOT+'colours.json').then(r=>r.json()).then(d=>data=d); return loading; }
  function img(src){ if(!imgCache[src]) imgCache[src]=new Promise((ok,bad)=>{const i=new Image(); i.crossOrigin='anonymous'; i.onload=()=>ok(i); i.onerror=bad; i.src=src;}); return imgCache[src]; }
  function hsv(r,g,b){const mx=Math.max(r,g,b),mn=Math.min(r,g,b),d=mx-mn+1e-9;let h;
    if(mx===b)h=(4+(r-g)/d)/6;else if(mx===g)h=(2+(b-r)/d)/6;else h=(((g-b)/d/6)%1+1)%1;
    return [((h%1)+1)%1, mx>0?(mx-mn)/(mx+1e-9):0, mx];}
  function rgb(h,s,v){const i=Math.floor(h*6)%6,f=h*6-Math.floor(h*6),p=v*(1-s),q=v*(1-f*s),t=v*(1-(1-f)*s);
    return [[v,t,p],[q,v,p],[p,v,t],[p,q,v],[t,p,v],[v,p,q]][i];}
  function toCanvas(im){const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);return c;}
  async function car(key,colour){
    const d=await load(), c=d.cars[key]||(d.retired||{})[key]; if(!c) throw new Error('No car '+key);
    if(colour==='blue-original') return toCanvas(await img(ROOT+'heads/'+c.blue));
    if(colour==='master'){ if(c.master&&c.master.file) return toCanvas(await img(ROOT+'heads/'+c.master.file)); colour=c.master?c.master.hex:'blue-original';
      if(colour==='blue-original') return toCanvas(await img(ROOT+'heads/'+c.blue)); }
    const hex=d.house[colour]||colour;
    const [bi,mi]=await Promise.all([img(ROOT+'heads/'+c.blue),img(ROOT+'maps/'+c.map)]);
    const cv=toCanvas(bi), g=cv.getContext('2d'), W=cv.width, H=cv.height;
    const px=g.getImageData(0,0,W,H), a=px.data;
    const mc=document.createElement('canvas'); mc.width=W; mc.height=H; const mg=mc.getContext('2d'); mg.drawImage(mi,0,0,W,H);
    const m=mg.getImageData(0,0,W,H).data;
    let [th,ts,tv]=hsv(parseInt(hex.slice(1,3),16)/255,parseInt(hex.slice(3,5),16)/255,parseInt(hex.slice(5,7),16)/255);
    if(ts<0.05) th=0.6;
    const rs=c.rs, rv=c.rv, bright=tv>0.8;
    for(let i=0;i<a.length;i+=4){ const w=m[i]/255; if(w<=0) continue;
      const r=a[i]/255,gg=a[i+1]/255,b=a[i+2]/255, [,s,v]=hsv(r,gg,b);
      const ns=Math.min(1,Math.max(0,ts*s/rs)); const nv=Math.min(1,Math.max(0,bright?tv*Math.pow(v/rv,0.6):tv*v/rv));
      const n=rgb(th,ns,nv);
      a[i]=Math.round((r*(1-w)+n[0]*w)*255); a[i+1]=Math.round((gg*(1-w)+n[1]*w)*255); a[i+2]=Math.round((b*(1-w)+n[2]*w)*255); }
    g.putImageData(px,0,0); return cv;
  }
  window.EBPaint={car,load,info:async k=>(await load()).cars[k],get house(){return data&&data.house}};
  load();
})();
