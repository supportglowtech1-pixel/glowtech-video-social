// Motore dei video GlowTech: ogni fotogramma è costruito dal tempo t e dal copione.
const W = 1080, H = 1920;
const T = { hookEnd: 2.3, xStart: 2.6, clEnd: 7.6, trA: 7.35, trB: 8.25, gt: 8.1, gtEnd: 17.2, cta: 17.0, end: 20.5 };
const cl = (x) => Math.max(0, Math.min(1, x));
const seg = (t, a, b) => cl((t - a) / (b - a));
const eo = (x) => 1 - Math.pow(1 - x, 3);
const eio = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = (x) => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const esc = (s) => String(s ?? '');
const popS = (t, a, from = 60, d = .35) => { const k = seg(t, a, a + d); return `opacity:${k};transform:translateY(${(1 - back(k)) * from}px) scale(${.92 + .08 * back(k)})`; };
const fade = (t, a, b, f = .3) => seg(t, a, a + f) * (1 - seg(t, b - f, b));
const hi = (s) => esc(s).replace(/\[(.+?)\]/g, '<b>$1</b>').replace(/\n/g, '<br>');

// ─── sfondi ──────────────────────────────────────────────
function gtBg(t) {
  const st = [300, 1100, 1650].map((top, i) => { const p = ((t * .35 + i * .33) % 1); return `<div class="streak" style="top:${top}px;opacity:${Math.sin(p * Math.PI)};translate:${(p - .5) * 700}px 0"></div>`; }).join('');
  return `<div class="glow" style="left:-500px;top:-500px;background:radial-gradient(circle,rgba(59,130,246,.55),transparent 65%)"></div>
  <div class="glow" style="right:-500px;bottom:-400px;background:radial-gradient(circle,rgba(139,92,246,.55),transparent 65%)"></div>${st}`;
}

// ─── CLASSICO ───────────────────────────────────────────
function classicAgenda(t, s) {
  let g = '';
  for (let i = 0; i < 10; i++) g += `<div style="position:absolute;left:0;right:0;top:${i * 120}px;height:120px;border-top:1px solid #ccc"><div style="position:absolute;left:0;right:0;top:60px;border-top:1px dashed #e3e3e3"></div><span style="position:absolute;left:14px;top:8px;font-size:21px;color:#444">${String(9 + i).padStart(2, '0')}:00</span></div>`;
  for (let d = 0; d < 6; d++) g += `<div style="position:absolute;top:0;bottom:0;left:${90 + d * 160}px;border-left:1px solid #ccc"></div>`;
  (s.blocks || [[0, 1.5, 1, '10:30 PIEGA<br>rossi'], [2, .5, 1, '09:30 COLORE<br>bianchi'], [4, 5, 1, '14:00 TAGLIO<br>verdi'], [1, 6.5, 1, '15:30 PIEGA<br>russo']]).forEach(([d, h, len, txt, col]) => {
    g += `<div style="position:absolute;left:${92 + d * 160}px;width:156px;top:${h * 120 + 2}px;height:${len * 120 - 4}px;background:${col || '#fff7c2'};border:1px solid #c9b64a;font-size:17px;line-height:1.25;padding:5px 6px;overflow:hidden">${txt}</div>`;
  });
  const days = ['Lun', 'Mar', 'Mer', 'Gio', 'Ven', 'Sab'].map((d) => `<div style="flex:1;text-align:center;color:#3333aa;font-size:22px;padding-top:12px;border-left:1px solid #ccc">${d}</div>`).join('');
  return `<div class="L cl" style="transform:scale(${1 + .05 * seg(t, 0, 7.5)});transform-origin:50% 40%">
    <div style="position:absolute;left:30px;top:200px;display:flex;gap:16px">${['Nuovo', 'Modifica', 'Ricerca', 'Elimina'].map((b) => `<div style="width:170px;height:80px;border-radius:6px;background:linear-gradient(#1f7ae0,#0a4fb0);color:#fff;font-size:24px;display:grid;place-items:center;border:1px solid #063a85">${b}</div>`).join('')}</div>
    <div style="position:absolute;left:0;right:0;top:310px;height:64px;background:#e2e2e2;border-top:1px solid #bbb;border-bottom:1px solid #bbb;font-size:30px;color:#1a2a8a;padding:12px 24px">30 Nov - 05 Dic</div>
    <div style="position:absolute;left:90px;right:0;top:374px;height:60px;display:flex;background:#ececec;border-bottom:1px solid #bbb">${days}</div>
    <div style="position:absolute;left:0;right:0;top:434px;bottom:0;background:#fff">${g}</div></div>`;
}
function classicSheet(t, s) {
  const rows = (s.rows || []).map((r, i) => `<tr><td class="n">${i + 1}</td>${r.map((c) => `<td>${esc(c)}</td>`).join('')}</tr>`).join('');
  const cols = (s.rows?.[0] || []).map((_, i) => `<th>${'ABCDEF'[i]}</th>`).join('');
  return `<div class="L cl" style="transform:scale(${1 + .05 * seg(t, 0, 7.5)})"><div class="win"><div class="bar"><i></i><i></i><i></i>${esc(s.title || 'Foglio1.xls')}</div>
    <table class="sheet"><tr><th></th>${cols}</tr>${rows}</table></div></div>`;
}
function classicCost(t, s) {
  const rows = (s.rows || []).map(([a, b], i) => `<div style="display:flex;justify-content:space-between;padding:26px 0;border-bottom:2px dashed #ccc;font-size:40px;${popS(t, .3 + i * .25, 20)}"><span>${a}</span><b>${b}</b></div>`).join('');
  return `<div class="L cl" style="background:#e9e6df"><div style="position:absolute;left:100px;right:100px;top:420px;background:#fff;padding:40px 50px;box-shadow:0 20px 50px rgba(0,0,0,.15);font-family:'DejaVu Sans Mono',monospace">
    <div style="text-align:center;font-size:36px;letter-spacing:.2em;color:#666;margin-bottom:20px">${esc(s.title || 'SPESE')}</div>${rows}
    <div style="display:flex;justify-content:space-between;padding-top:30px;font-size:52px;font-weight:700"><span>TOTALE</span><span style="color:#e5484d">${esc(s.total || '')}</span></div></div></div>`;
}
function classicSocial(t, s) {
  const posts = Array.from({ length: 9 }, (_, i) => i < (s.posts || 3) ? `<div style="background:#d9d9d9;display:grid;place-items:center;color:#999;font-size:24px">${['foto', 'promo', 'auguri'][i % 3]}</div>` : `<div style="background:#f3f3f3"></div>`).join('');
  return `<div class="L" style="background:#fafafa;font-family:'DejaVu Sans',sans-serif;color:#222;transform:scale(${1 + .04 * seg(t, 0, 7.5)})">
    <div style="position:absolute;left:60px;right:60px;top:420px;display:flex;align-items:center;gap:40px"><div style="width:170px;height:170px;border-radius:50%;background:#ccc"></div>
    <div style="display:flex;gap:50px;font-size:30px;text-align:center"><div><b style="font-size:40px">${s.n1 || 23}</b><br>post</div><div><b style="font-size:40px">${s.n2 || 312}</b><br>follower</div><div><b style="font-size:40px">${s.n3 || 180}</b><br>seguiti</div></div></div>
    <div style="position:absolute;left:60px;right:60px;top:640px;font-size:30px">${esc(s.bio || 'Salone di bellezza · chiamaci per info')}</div>
    <div style="position:absolute;left:0;right:0;top:760px;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;height:1080px">${posts}</div>
    <div style="position:absolute;left:60px;top:720px;font-size:24px;color:#999">${esc(s.note || 'Ultimo post: 3 settimane fa')}</div></div>`;
}
function classicApps(t, s) {
  const apps = (s.apps || []).map(([ic, name, col], i) => `<div style="${popS(t, .2 + i * .15, 30)};display:flex;flex-direction:column;align-items:center;gap:14px"><div style="width:200px;height:200px;border-radius:44px;background:${col};display:grid;place-items:center;font-size:90px;color:#fff;box-shadow:0 10px 24px rgba(0,0,0,.15)">${ic}</div><span style="font-size:30px;color:#333">${name}</span></div>`).join('');
  return `<div class="L cl" style="background:#d9dde3"><div style="position:absolute;left:70px;right:70px;top:430px;display:grid;grid-template-columns:repeat(3,1fr);gap:50px 30px">${apps}</div></div>`;
}
function chatMsgs(t, msgs, style) {
  // altezza stimata per scorrere in fondo
  let h = 0, html = '';
  const est = (m) => (m.voice ? 120 + (m.tr ? 80 : 0) : 60 + Math.ceil(esc(m.text).length / 24) * 43) + 18;
  msgs.forEach((m) => {
    const vis = t >= m.at;
    if (m.from === 'n' && style === 'glw' && t >= m.at - .9 && t < m.at) {
      html += `<div class="typing">${[0, 1, 2].map((i) => `<i style="opacity:${.4 + .6 * Math.abs(Math.sin(t * 6 + i))}"></i>`).join('')}</div>`; h += 90;
    }
    if (!vis) return;
    const st = popS(t, m.at, 30, .3);
    if (m.from === 'sys') { html += `<div class="sys" style="${st}">${esc(m.text)}</div>`; h += 90; return; }
    const side = m.from === 'c' ? 'l' : 'r';
    let inner = '';
    if (m.voice) {
      const bars = Array.from({ length: 26 }, (_, i) => `<i style="height:${20 + 70 * Math.abs(Math.sin(i * 1.7))}%;background:${style === 'wa' ? '#8a8a8a' : 'rgba(255,255,255,.55)'}"></i>`).join('');
      inner = `<div class="voice"><div class="pl" style="background:${style === 'wa' ? '#25d366' : 'rgba(255,255,255,.15)'};color:#fff">▶</div><div class="wv">${bars}</div><span style="font-size:22px;opacity:.7">${m.voice}</span></div>${m.tr && t >= m.at + .8 ? `<span class="tr" style="${popS(t, m.at + .8, 10, .3)}">${esc(m.tr)}</span>` : ''}`;
    } else inner = `${m.who ? `<span class="who">${esc(m.who)}</span>` : ''}${esc(m.text)}`;
    html += `<div class="msg ${side}" style="${st}">${inner}<small>${esc(m.time || '')}${side === 'r' && style === 'wa' ? ' ✓✓' : ''}</small></div><div class="clr"></div>`;
    h += est(m);
    if (m.buttons) { html += `<div class="btns" style="${st}">${m.buttons.map((b, i) => `<span class="${m.press != null && t >= m.pressAt && i === m.press ? 'on' : ''}">${b}</span>`).join('')}</div><div class="clr"></div>`; h += 80; }
  });
  return { html, h };
}
function phone(t, s, style) {
  const { html, h } = chatMsgs(t, s.msgs || [], style);
  const vis = 1400 - 150 - 110 - 52;
  const off = Math.max(0, h - vis);
  const head = style === 'wa'
    ? `<div class="ph-head"><div class="ph-av" style="background:#9aa">${esc((s.name || 'G')[0])}</div><div><div class="ph-name">${esc(s.name || 'Giulia')}</div><div class="ph-sub">${esc(s.sub || 'online')}</div></div></div>`
    : `<div class="ph-head"><div class="ph-av" style="background:linear-gradient(135deg,#3b82f6,#8b5cf6)">${esc((s.name || 'G')[0])}</div><div style="flex:1"><div class="ph-name">${esc(s.name || 'Giulia')}</div><div class="ph-sub" style="color:#93c5fd">● Nova risponde per il salone</div></div></div>`;
  const badge = style === 'wa' && s.unread ? `<div class="badge">${Math.min(s.unread, (s.msgs || []).filter((m) => t >= m.at && m.from === 'c').length)}</div>` : '';
  return `<div class="phone ${style}" style="${style === 'wa' ? '' : ''}">${head}${badge}<div class="ph-body"><div class="ph-in" style="top:${-off}px">${html}</div></div><div class="ph-foot"><div>Scrivi un messaggio</div></div></div>`;
}
function classicScene(t, s) {
  const c = s.classic;
  let body = '';
  if (c.type === 'chat') body = `<div class="L" style="background:#cfd6d4">${phone(t, c, 'wa')}</div>`;
  else if (c.type === 'agenda') body = classicAgenda(t, c);
  else if (c.type === 'sheet') body = classicSheet(t, c);
  else if (c.type === 'cost') body = classicCost(t, c);
  else if (c.type === 'social') body = classicSocial(t, c);
  else if (c.type === 'apps') body = classicApps(t, c);
  const sat = 1 - .55 * seg(t, 2.6, 7);
  const blur = 8 * seg(t, 7.0, 7.6);
  const dim = .45 * (1 - seg(t, 2.2, 2.5)) + .32 * seg(t, 2.4, 2.7) * (1 - seg(t, 7.3, 7.6));
  const xs = (s.x || []).map((txt, i) => { const a = T.xStart + i * 1.1; const out = seg(t, 7.1, 7.4); const k = seg(t, a, a + .35); return t < a ? '' : `<div class="x" style="top:${820 + i * 135}px;opacity:${k * (1 - out)};transform:translate(${-out * 200}px,${(1 - back(k)) * 70}px) scale(${.9 + .1 * back(k)})"><em>✕</em>${esc(txt)}</div>`; }).join('');
  const hk = seg(t, .05, .35) * (1 - seg(t, 2.1, 2.3));
  const shake = t > .05 && t < .35 ? Math.sin(t * 120) * 8 : 0;
  return `<div class="L" style="filter:saturate(${sat}) blur(${blur}px)">${body}</div>
    <div class="L" style="background:#000;opacity:${dim}"></div>
    ${t > 2.3 ? `<div class="tag red" style="opacity:${fade(t, 2.4, 7.4)};transform:translateX(-50%)">${esc(s.classicLabel || 'GESTIONALE CLASSICO')}</div>` : ''}
    ${hk > 0 ? `<div class="hook" style="opacity:${hk};transform:translateX(${shake}px) scale(${1.25 - .25 * back(seg(t, .05, .4))}) rotate(-2deg)">${hi(s.hook)}</div>` : ''}${xs}`;
}

// ─── GLOWTECH ───────────────────────────────────────────
function gtCards(tg, g) {
  return `<div class="col">${(g.cards || []).map((c) => {
    let inner = '';
    if (c.icon || c.label) inner += `<div class="row">${c.icon ? `<div class="ico">${c.icon}</div>` : ''}<div style="flex:1">${c.label ? `<div class="lbl">${esc(c.label)}</div>` : ''}${c.title ? `<div class="ttl">${hi(c.title)}</div>` : ''}</div>${c.side ? `<div style="font-size:30px;font-weight:800;color:#4ade80">${esc(c.side)}</div>` : ''}</div>`;
    else if (c.title) inner += `<div class="ttl">${hi(c.title)}</div>`;
    if (c.big) { const k = eo(seg(tg, c.at + .2, c.at + 1.4)); const num = c.count ? String(Math.round(c.count * k)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') : ''; inner += `<div style="margin-top:8px"><span class="big ${c.gradBig ? 'grad' : ''}">${c.count ? esc(c.big).replace('#', num) : esc(c.big)}</span>${c.up ? `<span class="up" style="opacity:${seg(tg, c.at + 1.3, c.at + 1.6)}">${esc(c.up)}</span>` : ''}</div>`; }
    if (c.bars) inner += `<div class="bars">${c.bars.map((v, i) => `<i style="height:${v * eo(seg(tg, c.at + .3 + i * .1, c.at + 1 + i * .1))}%"></i>`).join('')}</div>`;
    (c.lines || []).forEach((l) => inner += `<div class="line">${hi(l)}</div>`);
    if (c.chips) inner += `<div class="chips">${c.chips.map((ch, i) => { const [txt, cls] = Array.isArray(ch) ? ch : [ch, '']; return `<span class="${cls}" style="${popS(tg, c.at + .3 + i * .18, 16, .3)}">${esc(txt)}</span>`; }).join('')}</div>`;
    if (c.qr) inner += qr(tg, c.at);
    if (c.button) { const pr = c.pressAt != null && tg >= c.pressAt; inner += `<div class="btn" style="transform:scale(${pr ? (tg < c.pressAt + .15 ? .92 : 1) : 1});${pr ? 'box-shadow:0 0 0 8px rgba(96,165,250,.3),0 14px 34px rgba(99,102,241,.5)' : ''}">${esc(pr && c.buttonDone ? c.buttonDone : c.button)}</div>`; }
    return `<div class="card" style="${popS(tg, c.at, 90)}">${inner}</div>`;
  }).join('')}</div>`;
}
function qr(tg, at) {
  let cells = '';
  let seed = 7;
  const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
  for (let y = 0; y < 21; y++) for (let x = 0; x < 21; x++) {
    const corner = (x < 7 && y < 7) || (x > 13 && y < 7) || (x < 7 && y > 13);
    let on = rnd() > .5;
    if (corner) { const cx = x > 13 ? x - 14 : x, cy = y > 13 ? y - 14 : y; on = cx === 0 || cx === 6 || cy === 0 || cy === 6 || (cx > 1 && cx < 5 && cy > 1 && cy < 5); }
    if (on) cells += `<rect x="${x}" y="${y}" width="1" height="1"/>`;
  }
  return `<div style="display:flex;gap:30px;align-items:center;margin-top:18px"><svg viewBox="0 0 21 21" width="230" height="230" style="background:#fff;padding:12px;border-radius:20px;${popS(tg, at + .4, 20)}" fill="#0b1020">${cells}</svg>
    <div style="font-size:30px;line-height:1.5;color:#c7cde3">Scansiona in salone:<br><b style="color:#fff">usa solo una parte</b><br>e il resto rimane</div></div>`;
}
function gtGrowth(tg, g) {
  const days = g.plan || [];
  const plan = days.map(([d, txt], i) => `<div style="display:flex;gap:22px;align-items:center;padding:16px 0;border-top:1px solid rgba(255,255,255,.08);${popS(tg, .9 + i * .35, 20)}"><b style="width:90px;font-size:30px;color:#93c5fd">${d}</b><span style="font-size:31px">${esc(txt)}</span></div>`).join('');
  const pts = [8, 12, 11, 18, 22, 30, 41, 55, 72];
  const k = eo(seg(tg, 3.2, 5.6));
  const n = Math.max(2, Math.ceil(pts.length * k));
  const path = pts.slice(0, n).map((v, i) => `${i ? 'L' : 'M'}${i * 100},${200 - v * 2.4}`).join(' ');
  return `<div class="col">
    <div class="card" style="${popS(tg, .5, 90)}"><div class="lbl">Piano della settimana · scritto da Nova</div>${plan}</div>
    <div class="card" style="${popS(tg, 3.0, 90)}"><div class="lbl">Follower · obiettivo 1.000</div>
      <svg viewBox="0 0 800 220" width="100%" height="230" style="margin-top:12px"><defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="#60a5fa"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs>
      <line x1="0" x2="800" y1="40" y2="40" stroke="rgba(255,255,255,.2)" stroke-dasharray="10 10" stroke-width="3"/><path d="${path}" fill="none" stroke="url(#lg)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div class="chips"><span class="g" style="${popS(tg, 5.4, 10)}">+${Math.round(64 * k)}% in un mese</span><span class="b" style="${popS(tg, 5.7, 10)}">Reel: pubblica alle 19:00</span></div></div></div>`;
}
function gtCost(tg, g) {
  const k = eo(seg(tg, .6, 1.8));
  return `<div class="col" style="top:520px;text-align:center">
    <div class="card" style="${popS(tg, .3, 90)}"><div class="lbl">Receptionist</div><div class="big" style="color:#f87171;text-decoration:line-through;text-decoration-thickness:8px">${esc(g.old || '1.500 €')}</div><div class="line">al mese, con ferie e malattie</div></div>
    <div class="card" style="${popS(tg, 1.6, 90)};border-color:rgba(167,139,250,.6)"><div class="row" style="justify-content:center"><div class="orb"><span class="rg" style="transform:rotate(${tg * 2}rad)"></span><span class="co" style="transform:scale(${1 + .07 * Math.sin(tg * 4)})"></span></div><div class="lbl" style="font-size:34px">Nova · receptionist AI</div></div>
      <div class="big grad" style="font-size:150px">${Math.round(69 * k)} €</div><div class="line">al mese · sempre attiva</div>
      <div class="chips" style="justify-content:center">${(g.chips || []).map((c, i) => `<span class="b" style="${popS(tg, 2.6 + i * .3, 16)}">${esc(c)}</span>`).join('')}</div></div></div>`;
}
function gtOrb(tg, g) {
  const lines = (g.lines || []).map(([who, txt, at]) => tg < at ? '' : `<div class="card" style="${popS(tg, at, 50)};${who === 'tu' ? 'margin-left:120px;background:rgba(255,255,255,.08)' : 'margin-right:60px;border-color:rgba(167,139,250,.55)'}"><div class="lbl">${who === 'tu' ? 'Tu' : 'Hey Nova'}</div><div class="line" style="color:#eef2ff;font-size:36px">${esc(txt)}</div></div>`).join('');
  const talk = (g.lines || []).some(([who, , at]) => who === 'nova' && tg > at - .2 && tg < at + 1.6);
  const s = 1 + (talk ? .12 * Math.abs(Math.sin(tg * 9)) : .05 * Math.sin(tg * 3));
  return `<div style="position:absolute;left:50%;top:560px;width:300px;height:300px;margin-left:-150px">
    <div style="position:absolute;inset:0;border-radius:50%;background:conic-gradient(from ${tg * 120}deg,#5b8cff,#a78bfa,transparent 60%,#5b8cff);-webkit-mask:radial-gradient(closest-side,transparent 84%,#000 86%)"></div>
    <div style="position:absolute;inset:40px;border-radius:50%;transform:scale(${s});background:radial-gradient(circle at 35% 30%,#dbe4ff,#7c6cf6 45%,#2b4bcb);box-shadow:0 0 120px rgba(124,108,246,.9)"></div></div>
    <div class="col" style="top:940px">${lines}</div>`;
}
function gtPage(tg, g) {
  const prods = (g.products || []).map(([n, p], i) => `<div style="background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.12);border-radius:26px;padding:18px;${popS(tg, 1.6 + i * .3, 30)}"><div style="height:200px;border-radius:18px;background:linear-gradient(135deg,rgba(96,165,250,.35),rgba(167,139,250,.35))"></div><div style="font-size:26px;font-weight:700;margin-top:12px;color:#eef2ff">${n}</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><b style="font-size:30px;color:#fff">${p}</b><span style="padding:8px 16px;border-radius:999px;background:linear-gradient(135deg,#3b82f6,#8b5cf6);font-size:22px;font-weight:800;color:#fff">Acquista</span></div></div>`).join('');
  return `<div class="phone glw" style="top:440px;height:1390px"><div style="position:absolute;inset:0;overflow:hidden;color:#eef2ff">
    <div style="height:72px;display:flex;align-items:center;justify-content:center;font-size:24px;color:#9aa6c4;background:#0b0e1f">🔒 glowtech.it/${esc(g.slug || 'il-tuo-salone')}</div>
    <div style="height:330px;background:linear-gradient(135deg,#1e3a8a,#5b21b6);position:relative;${popS(tg, .4, 20)}"><div style="position:absolute;left:36px;bottom:30px"><div style="font-size:56px;font-weight:800">${esc(g.title || 'Il tuo salone')}</div><div style="font-size:28px;opacity:.85">${esc(g.sub || 'Parrucchiere · Matera')}</div></div></div>
    <div style="display:flex;gap:16px;padding:26px 30px;${popS(tg, 1.0, 20)}"><div style="flex:1;text-align:center;padding:20px;border-radius:999px;background:#25d366;font-size:28px;font-weight:800;color:#fff">WhatsApp</div><div style="flex:1;text-align:center;padding:20px;border-radius:999px;background:linear-gradient(135deg,#3b82f6,#8b5cf6);font-size:28px;font-weight:800;color:#fff">Prenota</div></div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:0 30px">${prods}</div></div></div>`;
}
function gtAgenda(tg, g) {
  const rowH = 150, top0 = 560;
  const hours = ['10:00', '10:30', '11:00', '11:30', '12:00'];
  const grid = hours.map((h, i) => `<div style="position:absolute;left:0;right:0;top:${i * rowH}px;border-top:1.5px solid rgba(255,255,255,.08)"><span style="position:absolute;left:24px;top:10px;font-size:26px;color:#6b7694">${h}</span></div>`).join('');
  const slide = eio(seg(tg, 2.4, 3.4));
  return `<div class="card" style="position:absolute;left:60px;right:60px;top:${top0 - 90}px;height:${hours.length * rowH + 130}px;padding:0;overflow:hidden;${popS(tg, .3, 90)}">
    <div style="padding:24px 34px" class="lbl">Agenda · sabato · Leo</div>
    <div style="position:absolute;left:0;right:0;top:90px;bottom:0">${grid}
      <div style="position:absolute;left:150px;right:40px;top:4px;height:${rowH * 0.66}px;border-radius:24px;background:linear-gradient(135deg,#3b82f6,#8b5cf6);padding:16px 22px;font-size:30px;font-weight:800;color:#fff">Colore · applicazione</div>
      <div style="position:absolute;left:150px;right:40px;top:${rowH * .66 + 8}px;height:${rowH * 1.2}px;border-radius:24px;border:3px dashed rgba(167,139,250,.6);background:repeating-linear-gradient(-45deg,rgba(139,92,246,.12) 0 18px,transparent 18px 36px);padding:16px 22px;font-size:28px;color:#c4b5fd;font-weight:700">Posa 35 min</div>
      <div style="position:absolute;left:${150 + (1 - slide) * 900}px;right:${40 - (1 - slide) * 900}px;top:${rowH * .66 + 50}px;height:${rowH * .55}px;border-radius:22px;background:linear-gradient(135deg,#10b981,#059669);padding:12px 22px;font-size:28px;font-weight:800;color:#fff;box-shadow:0 14px 34px rgba(16,185,129,.45);opacity:${seg(tg, 2.3, 2.5)}">Taglio uomo 15 min · Marco</div>
      <div style="position:absolute;left:150px;right:40px;top:${rowH * 1.9 + 12}px;height:${rowH * 0.6}px;border-radius:24px;background:linear-gradient(135deg,#3b82f6,#8b5cf6);padding:16px 22px;font-size:30px;font-weight:800;color:#fff">Colore · risciacquo e piega</div>
    </div></div>
    <div style="position:absolute;left:60px;right:60px;top:1420px;display:flex;gap:18px;justify-content:center">${(g.chips || []).map((c, i) => `<div class="chips"><span class="g" style="${popS(tg, 3.8 + i * .4, 16)};font-size:34px;padding:14px 26px">${esc(c)}</span></div>`).join('')}</div>`;
}
function gtDash(tg, g) {
  const k = eo(seg(tg, .5, 2.0)), m = Math.round((g.money || 2340) * k);
  return `<div class="col">
    <div class="card" style="${popS(tg, .3, 90)}"><div class="lbl">Incassi questa settimana</div><div><span class="big">€ ${String(m).replace(/\B(?=(\d{3})+(?!\d))/g, '.')}</span><span class="up" style="opacity:${seg(tg, 2, 2.3)}">▲ +18%</span></div>
      <div class="bars">${[52, 70, 45, 88, 100, 76].map((v, i) => `<i style="height:${v * eo(seg(tg, .6 + i * .12, 1.3 + i * .12))}%"></i>`).join('')}</div>
      <div class="chips"><span style="${popS(tg, 2.2, 10)}">Scontrino medio 58 €</span></div></div>
    ${(g.tips || []).map(([who, txt, plus, at]) => `<div class="card" style="${popS(tg, at, 90)};border-color:rgba(167,139,250,.5)"><div class="lbl" style="color:#c4b5fd">Consiglio di Nova · ${esc(who)}</div><div class="ttl">${hi(txt)}</div><div style="margin-top:12px;font-size:34px;font-weight:800;color:#4ade80">${esc(plus)}</div></div>`).join('')}</div>`;
}
function gtScene(tg, s) {
  const g = s.gt;
  let body = '';
  if (g.type === 'chat') body = phone(tg, g, 'glw');
  else if (g.type === 'cards') body = gtCards(tg, g);
  else if (g.type === 'growth') body = gtGrowth(tg, g);
  else if (g.type === 'cost') body = gtCost(tg, g);
  else if (g.type === 'orb') body = gtOrb(tg, g);
  else if (g.type === 'page') body = gtPage(tg, g);
  else if (g.type === 'agenda') body = gtAgenda(tg, g);
  else if (g.type === 'dash') body = gtDash(tg, g);
  const caps = s.caps || [];
  const span = 9 / Math.max(1, caps.length);
  const ci = Math.min(caps.length - 1, Math.floor(tg / span));
  const ca = ci * span;
  const capHtml = caps.length && tg >= 0 ? `<div class="cap" style="opacity:${seg(tg, ca, ca + .3) * (1 - seg(tg, ca + span - .2, ca + span))};transform:scale(${.85 + .15 * back(seg(tg, ca, ca + .35))})">${hi(caps[ci])}</div>` : '';
  return `${gtBg(tg)}<div class="tag gt" style="opacity:${fade(tg, 0, 8.8)};transform:translateX(-50%)">GLOWTECH</div>${body}${capHtml}${s.demo ? '<div class="demo">dati di esempio</div>' : ''}`;
}

// ─── transizione e finale ───────────────────────────────
function tris(t) {
  if (t < T.trA || t > 8.7) return '';
  const k = eio(seg(t, T.trA, T.trB)), op = 1 - seg(t, 8.3, 8.7), S = 150;
  const C = [[0, 0, 'polygon(0 0,100% 0,0 100%)'], [W - S, 0, 'polygon(0 0,100% 0,100% 100%)'], [0, H - S, 'polygon(0 0,0 100%,100% 100%)'], [W - S, H - S, 'polygon(100% 0,100% 100%,0 100%)']];
  return C.map(([x1, y1, cp], i) => { const x0 = W / 2 - S / 2 + (i % 2 ? 10 : -10), y0 = H / 2 - S / 2 + (i < 2 ? -10 : 10); return `<div class="tri" style="clip-path:${cp};opacity:${op};transform:translate(${x0 + (x1 - x0) * k}px,${y0 + (y1 - y0) * k}px) scale(${.5 + .5 * k})"></div>`; }).join('');
}
function ctaScene(t, s) {
  const k = seg(t, T.cta + .2, T.cta + .6);
  const c = s.cta || {};
  const pulse = 1 + .04 * Math.sin((t - T.cta) * 6);
  return `${gtBg(t)}<div class="L" style="display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:${k};transform:scale(${.92 + .08 * back(k)})">
    <div style="display:flex;align-items:center"><div class="mark">G</div><div class="word">GLOWTECH</div></div>
    <div style="margin-top:56px;font-family:'Anton';font-size:${c.size || 92}px;line-height:1.05;text-align:center;color:#fff;text-transform:uppercase;padding:0 50px">${hi(c.title || 'Il gestionale con la [receptionist AI]')}</div>
    <div class="cmt" style="margin-top:60px;transform:scale(${pulse})">💬 Commenta <b>${esc(c.word || 'NOVA')}</b></div>
    <div style="margin-top:22px;font-size:34px;color:#c7cde3">${esc(c.sub || 'e ti mando la demo gratuita')}</div>
    <div class="cta" style="margin-top:60px">Prova gratis 3 giorni</div>
    <div style="margin-top:28px;font-size:38px;font-weight:700;letter-spacing:.04em;color:#eef2ff">glowtech.it</div></div>`;
}
function frame(s, t) {
  if (s.mode === 'montage') return montageFrame(s, t);
  let out = '';
  if (t < 7.9) out += `<div class="L">${classicScene(t, s)}</div>`;
  const gtOp = seg(t, 7.6, 8.1) * (1 - seg(t, T.cta - .1, T.cta + .2));
  if (t > 7.5 && gtOp > 0) out += `<div class="L gt" style="opacity:${gtOp}">${gtScene(t - T.gt, s)}</div>`;
  if (t > T.cta - .1) out += `<div class="L gt" style="opacity:${seg(t, T.cta - .1, T.cta + .2)}">${ctaScene(t, s)}</div>`;
  out += tris(t);
  return out;
}
// eventi sonori (per gli effetti)
function eventsOf(s) {
  if (s.mode === 'montage') return montageEvents(s);
  const ev = [['boom', .05]];
  (s.x || []).forEach((_, i) => ev.push(['err', T.xStart + i * 1.1]));
  if (s.classic.type === 'chat') (s.classic.msgs || []).forEach((m) => ev.push(['tick', m.at]));
  ev.push(['whoosh', 7.3], ['boom', 8.05]);
  const g = s.gt;
  if (g.type === 'chat') (g.msgs || []).forEach((m) => ev.push([m.from === 'sys' ? 'ok' : 'pop', T.gt + m.at]));
  if (g.type === 'cards') (g.cards || []).forEach((c) => { ev.push(['swish', T.gt + c.at]); if (c.pressAt != null) ev.push(['ok', T.gt + c.pressAt]); });
  if (g.type === 'orb') (g.lines || []).forEach(([, , at]) => ev.push(['pop', T.gt + at]));
  if (g.type === 'dash') (g.tips || []).forEach((tp) => ev.push(['ok', T.gt + tp[3]]));
  if (g.type === 'agenda') ev.push(['swish', T.gt + 2.4], ['ok', T.gt + 3.8]);
  (s.caps || []).forEach((_, i) => ev.push(['swish2', T.gt + i * 9 / s.caps.length]));
  ev.push(['whoosh', 16.85], ['chime', 17.25]);
  return ev;
}

// ─── MONTAGGIO VELOCE (mode: 'montage') ─────────────────
// Aggancio con contatore dei soldi persi, poi funzioni a raffica: ogni funzione
// aggiunge euro al contatore in alto. Totale, confronto col prezzo e CTA.
const M = { hookEnd: 2.5, f0: 3.0, fDur: 1.3, totA: 13.4, cta: 17.0 };
const euro = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
function mHook(t, s) {
  const k = eo(seg(t, .5, 2.2)), n = (s.lost || 2520) * k;
  const shake = t > .05 && t < .35 ? Math.sin(t * 120) * 10 : 0;
  const tickShake = t > .5 && t < 2.2 ? Math.sin(t * 70) * 3 : 0;
  const out = seg(t, 2.35, M.hookEnd);
  return `<div class="L" style="background:radial-gradient(900px 900px at 50% 62%,rgba(229,72,77,.35),transparent 70%),#07070c;opacity:${1 - out}">
    <div class="hook" style="top:330px;transform:translateX(${shake}px) scale(${1.25 - .25 * back(seg(t, .05, .4))}) rotate(-2deg)">${hi(s.hook)}</div>
    <div class="mcount" style="color:#ff5a5f;transform:translateX(${tickShake}px) scale(${1 + .04 * Math.sin(t * 20) * seg(t, .5, 2.2)});opacity:${seg(t, .4, .6)}">−${euro(n)} €</div>
    <div class="msub" style="${popS(t, 1.1, 30)}">${hi(s.hookSub || 'al mese · te lo dimostro in [15 secondi] 👇')}</div></div>`;
}
function mFeature(tf, f, i) {
  // tf: tempo dall'inizio di questa funzione
  const kin = eo(seg(tf, 0, .28)), kout = seg(tf, M.fDur - .18, M.fDur);
  const x = (1 - kin) * 1100 - kout * 1100;
  const plusK = seg(tf, .45, .7), fly = eio(seg(tf, .85, 1.15));
  return `<div class="mcard" style="transform:translateX(${x}px) rotate(${(1 - kin) * 6 - kout * 6}deg)">
      <div class="mnum">${String(i + 1).padStart(2, '0')}</div>
      <div class="mico">${f.icon}</div>
      <div class="mttl">${hi(f.title)}</div>
      <div class="mline">${hi(f.line)}</div>
      ${f.chips ? `<div class="chips" style="justify-content:center">${f.chips.map((c, j) => `<span class="b" style="${popS(tf, .2 + j * .12, 14, .25)}">${esc(c)}</span>`).join('')}</div>` : ''}
    </div>
    <div class="mplus" style="opacity:${plusK * (1 - fly)};transform:translate(-50%,${-fly * 980}px) scale(${(.6 + .5 * back(plusK)) * (1 - .5 * fly)})">+${euro(f.euro)} €</div>`;
}
function mTop(t, s) {
  // contatore in alto: cresce quando ogni "+€" arriva (fine del volo)
  let sum = 0;
  (s.features || []).forEach((f, i) => { const a = M.f0 + i * M.fDur + 1.0; sum += f.euro * eo(seg(t, a, a + .25)); });
  const bump = (s.features || []).some((_, i) => { const a = M.f0 + i * M.fDur + 1.0; return t > a && t < a + .2; });
  return `<div class="mtop" style="opacity:${seg(t, 2.9, 3.2)};transform:translateX(-50%) scale(${bump ? 1.08 : 1})"><span>SOLDI RECUPERATI AL MESE</span><b>+${euro(sum)} €</b></div>`;
}
function mDots(t, s) {
  const n = (s.features || []).length, cur = Math.floor((t - M.f0) / M.fDur);
  return `<div class="mdots">${Array.from({ length: n }, (_, i) => `<i class="${i < cur ? 'done' : i === cur ? 'on' : ''}"></i>`).join('')}</div>`;
}
function mTotal(tt, s) {
  const total = (s.features || []).reduce((a, f) => a + f.euro, 0);
  const k = eo(seg(tt, .2, 1.4));
  return `<div class="col" style="top:430px;text-align:center">
    <div class="lbl" style="font-size:40px;${popS(tt, 0, 30)}">${esc(s.totalLabel || 'Con GlowTech recuperi fino a')}</div>
    <div class="big grad" style="font-size:190px;margin:10px 0 0;${popS(tt, .1, 40)}">+${euro(total * k)} €</div>
    <div class="line" style="font-size:40px;${popS(tt, .3, 20)}">ogni mese</div>
    <div class="card" style="margin-top:60px;${popS(tt, 1.5, 90)}"><div class="lbl" style="font-size:34px">GlowTech costa</div><div class="big" style="font-size:120px">${esc(s.price || '69 €')}<span style="font-size:44px;color:#9aa6c4"> /mese</span></div></div>
    <div class="chips" style="justify-content:center;margin-top:10px">${(s.totalChips || []).map((c, j) => `<span class="g" style="${popS(tt, 2.2 + j * .35, 16)};font-size:38px;padding:16px 30px">${esc(c)}</span>`).join('')}</div></div>`;
}
function montageFrame(s, t) {
  let out = '';
  if (t < M.hookEnd + .05) out += mHook(t, s);
  if (t > M.hookEnd - .05 && t < M.cta + .2) {
    const op = seg(t, M.hookEnd - .05, M.hookEnd + .15) * (1 - seg(t, M.cta - .1, M.cta + .2));
    let body = '';
    const i = Math.floor((t - M.f0) / M.fDur);
    const feats = s.features || [];
    if (t >= M.f0 && i >= 0 && i < feats.length) body += mFeature(t - M.f0 - i * M.fDur, feats[i], i);
    if (t < M.f0) body += `<div class="cap" style="top:820px;font-size:100px;${popS(t, M.hookEnd, 60, .3)}">${hi(s.bridge || 'Ecco cosa fa\n[GlowTech]')}</div>`;
    if (t >= M.totA) body += mTotal(t - M.totA, s);
    const topOp = 1 - seg(t, M.totA - .1, M.totA + .2);
    out += `<div class="L gt" style="opacity:${op}">${gtBg(t)}<div class="tag gt" style="transform:translateX(-50%);opacity:${1 - topOp > .5 ? 1 : 0}">GLOWTECH</div>
      ${t >= 2.9 ? `<div style="opacity:${topOp}">${mTop(t, s)}${t >= M.f0 ? mDots(t, s) : ''}</div>` : ''}${body}
      <div class="demo" style="left:36px;right:auto">${esc(s.note || 'stima su un salone medio · dati di esempio')}</div></div>`;
  }
  // lampo bianco tra aggancio e funzioni
  const fl = Math.max(0, 1 - Math.abs(t - M.hookEnd) / .12);
  if (fl > 0) out += `<div class="L" style="background:#fff;opacity:${fl * .85}"></div>`;
  if (t > M.cta - .1) out += `<div class="L gt" style="opacity:${seg(t, M.cta - .1, M.cta + .2)}">${ctaScene(t, s)}</div>`;
  return out;
}
function montageEvents(s) {
  const ev = [['boom', .05]];
  for (let x = .55; x < 2.2; x += .12) ev.push(['tick', x]);
  ev.push(['whoosh', M.hookEnd - .2], ['boom', M.hookEnd]);
  (s.features || []).forEach((_, i) => { const a = M.f0 + i * M.fDur; ev.push(['swish', a], ['pop', a + .45], ['ok', a + 1.0]); });
  ev.push(['whoosh', M.totA - .2], ['boom', M.totA + .1]);
  for (let x = M.totA + .25; x < M.totA + 1.4; x += .1) ev.push(['tick', x]);
  ev.push(['ok', M.totA + 1.5], ['ok', M.totA + 2.2], ['whoosh', 16.85], ['chime', 17.25]);
  return ev;
}
