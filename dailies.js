/* ============================================================
   DAILY BLUES — the list of daily games.
   Add a new daily by copying one line.
   link: leave empty "" until the daily is ready (shows "Coming soon").
   id: optional; lets the game report today's result back to this panel.
   ============================================================ */
const DAILIES = [
  {name:"EB Racing",            icon:"🏎️", link:"play/eb-racing/index.html",   blurb:"Hold to go, lift to slow. A new circuit every day.", id:"racing"},
  {name:"Supercar Battleships", icon:"🚢", link:"play/battleships/index.html", blurb:"Find today's hidden squads."},
  {name:"Car Sudoku",           icon:"🔢", link:"play/car-sudoku/index.html",  blurb:"One fresh grid a day.",        id:"sudoku"},
  {name:"CarJong",              icon:"🀄", link:"play/carjong/index.html#daily", blurb:"Today's board, same for all.", id:"carjong"},
  {name:"Reveal",               icon:"🧩", link:"play/reveal/index.html",      blurb:"Name the mystery car.",        id:"reveal"}
];

/* Draws the Daily Blues tiles into any element with id="daily-blues" */
(function(){
  const box = document.getElementById('daily-blues'); if(!box) return;
  const now = new Date();
  const today = now.getFullYear()+'-'+(now.getMonth()+1)+'-'+now.getDate();
  const todayPad = now.getFullYear()+'-'+String(now.getMonth()+1).padStart(2,'0')+'-'+String(now.getDate()).padStart(2,'0');
  const dateText = now.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'});
  let played = {};
  try { const s = JSON.parse(localStorage.getItem('dailyBlues')||'{}'); if(s.day===today) played = s.played||{}; } catch(e){}
  const save = () => { try { localStorage.setItem('dailyBlues', JSON.stringify({day:today, played})); } catch(e){} };

  const css = document.createElement('style');
  css.textContent = `
  .db{background:linear-gradient(135deg,#0d2a6e,#0b1430 70%);border:1px solid rgba(41,182,255,.45);border-radius:20px;padding:22px 20px 20px;box-shadow:0 0 40px rgba(30,107,255,.25)}
  .db-top{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:6px 16px;margin-bottom:16px}
  .db-title{font-family:'Bebas Neue',sans-serif;font-size:40px;letter-spacing:2px;line-height:1}
  .db-title span{color:#29b6ff;text-shadow:0 0 12px rgba(41,182,255,.8)}
  .db-sub{color:#8fa3cc;font-size:14px}
  .db-date{color:#ffd166;font-weight:700;font-size:14px}
  .db-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}
  .db-tile{display:flex;flex-direction:column;gap:6px;padding:16px;border-radius:14px;background:rgba(6,11,26,.6);border:1px solid rgba(41,182,255,.25);color:#f2f6ff;text-decoration:none;transition:transform .15s,border-color .15s}
  a.db-tile:hover{transform:translateY(-3px);border-color:#29b6ff}
  .db-tile .i{font-size:30px}
  .db-tile b{font-size:16px}
  .db-tile small{color:#8fa3cc;font-size:13px;flex:1}
  .db-tile .go{margin-top:4px;align-self:flex-start;padding:7px 12px;border-radius:8px;background:#29b6ff;color:#04122e;font-weight:700;font-size:12px;letter-spacing:.5px}
  .db-tile.done .go{background:#1f7a4d;color:#fff}
  .db-tile.soon{opacity:.5;border-style:dashed}
  .db-tile.soon .go{background:transparent;color:#ffd166;padding:7px 0}`;
  document.head.appendChild(css);

  box.innerHTML = `<div class="db">
    <div class="db-top">
      <div><div class="db-title">DAILY <span>BLUES</span></div>
      <div class="db-sub">Fresh every morning. Same puzzles for everyone.</div></div>
      <div class="db-date">${dateText}</div>
    </div>
    <div class="db-row">${DAILIES.map((d,i)=>{
      const base = box.dataset.base || '';
      if(!d.link) return `<div class="db-tile soon"><div class="i">${d.icon}</div><b>${d.name}</b><small>${d.blurb}</small><span class="go">Coming soon</span></div>`;
      let result = null;
      if (d.id) { try { const r = JSON.parse(localStorage.getItem('ebDailyResult:' + d.id) || 'null'); if (r && r.day === todayPad) result = r.text; } catch(e){} }
      const done = played[d.name] || result;
      return `<a class="db-tile${done?' done':''}" data-n="${i}" href="${base+d.link}"><div class="i">${d.icon}</div><b>${d.name}</b><small>${d.blurb}</small><span class="go">${result ? '✓ ' + result : done ? '✓ Played today' : 'Play today’s'}</span></a>`;
    }).join('')}</div></div>`;

  box.querySelectorAll('a.db-tile').forEach(a => a.addEventListener('click', () => { played[DAILIES[a.dataset.n].name] = true; save(); }));
})();
