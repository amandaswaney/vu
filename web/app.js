import { gemini, Mic, b64, liveSystem, liveAsk, writeAsk } from './ai.js';
const D = await fetch('data.json').then(r => r.json());
const $ = (s, r = document) => r.querySelector(s), app = $('#app'), over = $('#over');
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const NAMES = { L: 'Léa', I: 'Inès', T: 'Théo', B: 'Mme Bouchard', G: 'Gérard Lemieux', P: 'Pelletier Immobilier', S: 'Sofiane', D: 'Agente Dubé', R: 'Robert Simard', N: 'Nadia Benali', J: 'Julie Côté', C: 'Carlos Mendoza', E: 'Épicerie Leduc', M: 'Musée du Vieux-Port', H: 'Info-énergie', K: 'Messagerie', W: 'Le patron' };
const FACE = { E: 'M3', M: 'F3', H: 'M5', K: 'P', W: 'M4', N2: 'J', X: 'B' };
const POSTER = { N: ['Le Journal du Plateau', 'M2'] };
const face = w => `img/p_${FACE[w] || w}.webp`;
const STAGES = [['La porte d’entrée', 40, 'A fresh coat of green, and a light.'], ['Les fenêtres du premier', 60, 'Light in the first-floor windows.'], ['L’enseigne', 80, 'The shop gets its sign back.'], ['La vitrine', 100, 'Something to look at from the street.'], ['L’escalier', 120, 'No more missing steps.'], ['Les fenêtres du deuxième', 140, 'The whole building is awake.'], ['La brique', 160, 'A hundred winters, washed off.'], ['Les fleurs et le sapin', 180, 'Window boxes and a tree.'], ['Le grenier', 200, 'Curtains upstairs. Someone is home.'], ['La fête', 240, 'Lights, a bench, and a cat.']];
const blank = () => ({ v: 1, ep: 1, e: {}, done: [], cases: [], sellers: [], coins: 0, stage: 0, w: {}, tap: {}, heard: {}, cards: [], dry: 0, calls: {}, writes: {}, set: { key: '', notif: true }, seen: {}, shift: 0 });
let S; try { S = { ...blank(), ...JSON.parse(localStorage.disparue || '{}') }; } catch { S = blank(); }
const save = () => { localStorage.disparue = JSON.stringify(S); };
let tab = 'phone', seg = 'feed', view = null, timers = [];
const E = i => S.e[i] ||= { pins: [], n: {}, p: {}, miss: 0 };
const ep = () => D.eps[S.ep - 1], over8 = () => S.ep > D.eps.length;
const later = (f, ms) => { const t = setTimeout(f, ms); timers.push(t); return t; };
const buzz = n => { try { navigator.vibrate?.(n); } catch {} };
const shuffle = (a, seed) => { a = [...a]; let r = seed == null ? Math.random : () => ((seed = (seed * 9301 + 49297) % 233280) / 233280); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const I = { phone: '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>', building: '<path d="M5 21V5l7-2.5L19 5v16M3 21h18M9 9h1.5M13.500 9H15M9 13h1.500M13.500 13H15M10.500 21v-4h3v4"/>', shop: '<path d="M4 10v10h16V10M3 10l2-6h14l2 6M3 10a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0M10 20v-5h4v5"/>', wall: '<circle cx="6" cy="6" r="2.500"/><circle cx="18" cy="9" r="2.500"/><circle cx="9" cy="18" r="2.500"/><path d="M8.300 7l7.300 1.500M16.300 11l-5.600 5.200"/>', back: '<path d="M15 5l-7 7 7 7"/>', gear: '<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>', mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.500 11.500a6.500 6.500 0 0 0 13 0M12 18v3"/>', stop: '<rect x="7" y="7" width="10" height="10" rx="1.500" fill="currentColor"/>' };
const svg = (k, c = '') => `<svg viewBox="0 0 24 24" class="${c}" aria-hidden="true">${I[k]}</svg>`;
const go = '<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.500v15l12.500-7.500z"/></svg>', PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4.500h4.200v15H6zM13.800 4.500H18v15h-4.200z"/></svg>';

/* sound */
const au = new Audio(); let auKey = null, auDone = null;
function play(k, done) {
  if (!k) return done?.();
  if (auKey === k && !au.paused) { stopAudio(); return; }
  stopAudio(); auKey = k; auDone = done; fetch(`audio/${k}.mp3`).then(r => { if (!r.ok) throw new Error('missing'); return r.blob(); }).then(b => { if (auKey !== k) return; URL.revokeObjectURL(au.src); au.src = URL.createObjectURL(b); return au.play(); }).catch(e => { if (auKey !== k || e.name === 'AbortError') return; stopAudio(); tip('Le son ne passe pas. Touche encore une fois.'); }); mark();
}
function stopAudio() { au.pause(); auKey = null; auDone = null; mark(); }
au.onended = () => { const d = auDone; auKey = null; auDone = null; mark(); d?.(); };
const mark = () => document.querySelectorAll('[data-a]').forEach(b => { const on = b.dataset.a === auKey; (b.closest('.vn') || b).classList.toggle('playing', on); const g = b.querySelector('.pg'); if (g) g.innerHTML = on ? PAUSE : PLAY; });
let ac; function ding(up = 1) { try { ac ||= new AudioContext(); const t = ac.currentTime; [0, .09].forEach((d, i) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = 'triangle'; o.frequency.value = (up ? [523, 784] : [311, 233])[i]; g.gain.setValueAtTime(.0001, t + d); g.gain.exponentialRampToValueAtTime(.1, t + d + .012); g.gain.exponentialRampToValueAtTime(.0001, t + d + .22); o.connect(g).connect(ac.destination); o.start(t + d); o.stop(t + d + .25); }); } catch {} buzz(up ? 12 : [20, 40, 20]); }
let tipT; function tip(t, ms = 2600) { const e = $('#tip'); e.textContent = t; e.classList.add('on'); clearTimeout(tipT); tipT = setTimeout(() => e.classList.remove('on'), ms); }

/* text: every French line can be tapped for help, sound, or pinning */
const LN = new Map(); let lnId = 0;
const rich = o => esc(o.fr).replace(/\{([^|}]+)\|([^}]+)\}/g, (_, w, g) => `<span class="g" data-act="gloss" data-g="${g}">${w}</span>`);
const bare = o => o.fr.replace(/\{([^|}]+)\|[^}]+\}/g, '$1');
function ln(o, x = {}) { const k = 'l' + (++lnId); LN.set(k, { o, ...x }); return `<div class="ln ${x.pin && E(S.ep).pins.includes(o.id) ? 'pinned' : ''}" role="button" tabindex="0" data-act="line" data-k="${k}">${rich(o)}</div>`; }
const tools = (k, open) => { const { o, pin } = LN.get(k), on = pin && E(S.ep).pins.includes(o.id); return `<div class="tools"><p>${esc(o.en)}</p>${o.a || pin ? `<div>${o.a ? `<button class="tb" data-act="play" data-a="${o.a}">Écouter</button>` : ''}${pin ? `<button class="tb ${on ? 'on' : ''}" data-act="pin" data-k="${k}">${on ? 'Décrocher' : 'Épingler'}</button>` : ''}</div>` : ''}</div>`; };
const voice = o => `<div class="vn"><button class="pl" data-act="play" data-a="${o.a}" aria-label="Écouter le message vocal"><span class="pg">${PLAY}</span></button><span class="wave" aria-hidden="true">${[...o.a].concat([...o.a].reverse()).map(c => `<i style="height:${20 + parseInt(c, 16) * 5}%"></i>`).join('')}</span></div>`;

/* flow */
const coins = () => `<span class="coins" aria-label="${S.coins} dollars"><i></i>${S.coins}</span>`;
function earn(n, why) { S.coins += n; save(); if (n) tip(`+${n} $${why ? '  ' + why : ''}`); ding(1); }
const lock = { building: () => S.done.length >= 1, shop: () => S.done.length >= 2 };
function gate(n) { // the three places feed each other
  if (n === 3 && S.cases.length < 1) return { t: 'Mme Bouchard attend de voir si tu es fiable. Aide d’abord un locataire.', en: 'Help one tenant first.', to: 'building', b: 'Voir l’immeuble' };
  if (n === 5 && S.sellers.length < 2) return { t: 'Le brouillon parle de la brocante. Sers deux clients pour comprendre le métier.', en: 'Serve two customers in the shop first.', to: 'shop', b: 'Ouvrir la brocante' };
  if (n === 7 && S.cases.length < 3) return { t: 'L’agente Dubé veut parler à des voisins qui te font confiance. Règle trois affaires.', en: 'Close three building cases first.', to: 'building', b: 'Voir l’immeuble' };
}
let shown = '';
function render() {
  timers.forEach(clearTimeout); timers = []; LN.clear(); document.body.dataset.place = view?.place || tab; document.body.classList.toggle('deep', !!view);
  const was = over.firstElementChild, key = view && [view.v, view.id, view.step, view.i, !!view.res, !!view.t].join(), same = was && key === shown, sy = same ? was.scrollTop : 0, f = same && was.contains(document.activeElement) ? document.activeElement : null, sel = f?.id ? `#${f.id}` : f?.dataset.act ? `[data-act="${f.dataset.act}"]${f.dataset.i ? `[data-i="${f.dataset.i}"]` : ''}` : '', moved = was && view?.v === shown.split(',')[0]; shown = key || '';
  const y = view ? 0 : scrollY; app.innerHTML = PAGES[tab]() + nav(); over.innerHTML = view ? VIEWS[view.v]() : ''; app.inert = !!view; document.body.style.overflow = view ? 'hidden' : '';
  if (!view) scrollTo(0, y); else if (moved) { const n = over.firstElementChild; n.style.animation = 'none'; if (same) n.scrollTop = sy; (sel && $(sel, over) || n).focus({ preventScroll: true }); } mark(); view?.after?.();
}
const nav = () => `<nav class="nav" aria-label="Lieux">${[['phone', 'Téléphone'], ['building', 'Immeuble'], ['shop', 'Brocante'], ['wall', 'Mur']].map(([k, n]) => `<button data-act="tab" data-t="${k}" ${tab === k ? 'aria-current="page"' : ''}>${svg(k)}${n}${news(k) ? '<span class="dot" aria-label="nouveau"></span>' : ''}</button>`).join('')}</nav>`;
const news = k => k === 'phone' ? !over8() && !gate(S.ep) && tab !== 'phone' && unread().length > 0 : k === 'building' ? lock.building() && !S.seen.building || nextCase() && lock.building() && S.cases.length < 1 : k === 'shop' ? lock.shop() && !S.seen.shop : !over8() && E(S.ep).pins.length >= 2;
let from = '';
const open = (v, x = {}) => { stopAudio(); if (!view) { const a = document.activeElement?.dataset; from = a?.act ? `[data-act="${a.act}"]${a.id ? `[data-id="${a.id}"]` : ''}` : ''; } view = { v, ...x }; render(); over.firstElementChild?.focus?.(); };
const close = () => { stopAudio(); mic?.close(); mic = null; view = null; render(); if (from) $(from, app)?.focus({ preventScroll: true }); };
const full = (body, cls = '') => `<section class="full" role="dialog" aria-modal="true" tabindex="-1"><div class="page ${cls}">${body}</div></section>`;
const bar = (t, r = '') => `<div class="bar"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button><h3>${t}</h3>${r}</div>`;
const gear = `<button class="ico" data-act="settings" aria-label="Réglages">${svg('gear')}</button>`;
const locked = (t, s) => `<div class="page"><div class="head"><div><h1>${t}</h1></div>${gear}</div><div class="solid"><h2>C’est encore fermé</h2><p>${s}</p><button class="btn" data-act="tab" data-t="phone">Lire le téléphone</button></div></div>`;

/* chat log: what has been said so far, given the answers picked */
function log(e, c) {
  const st = E(e), out = []; let k = 0, wait = null;
  for (const s of c.s) { if (s.opt) { const p = st.p[c.id + k]; if (p == null) { wait = { opt: s.opt, k }; break; } k++; out.push({ me: 1, ...s.opt[p] }, ...s.opt[p].r); } else out.push(s); }
  return { out, wait };
}
const cleared = c => { const l = log(S.ep, c); return !l.wait && (E(S.ep).n[c.id] || 0) >= l.out.length; };
const unread = () => over8() ? [] : ep().chats.filter(c => !cleared(c));

const PAGES = {
  phone() {
    const g = !over8() && gate(S.ep), shown = over8() ? D.eps.length : g ? S.ep - 1 : S.ep, cur = !over8() && !g, un = cur ? unread().length : 0;
    const live = [...D.calls.map(c => ({ ...c, t: 'call' })), ...D.writes.map(c => ({ ...c, t: 'write' }))].filter(c => c.after <= S.done.length).sort((a, b) => a.after - b.after);
    const fresh = live.filter(c => !(c.t === 'call' ? S.calls : S.writes)[c.id]).length;
    let top = '';
    if (over8()) top = `<div class="solid"><h2>Affaire classée</h2><p>Léa est rentrée chez elle. Mais où est le vrai tableau ? Odette n’a pas tout dit.</p><button class="btn" data-act="tab" data-t="shop">Fouiller la brocante</button></div>`;
    else if (g) top = `<div class="solid"><h2>${esc(ep().title)}</h2><p>${g.t}</p><p class="small" lang="en">${g.en}</p><button class="btn" data-act="tab" data-t="${g.to}">${g.b}</button></div>`;
    else top = `<div class="solid"><h2>Nuit ${S.ep} : ${esc(ep().title)}</h2>${ln(ep().intro)}${ln(ep().ask)}${S.ep === 1 ? '<p class="small" lang="en" style="margin-top:10px">Tap any sentence for its meaning and sound. When one smells like a lie, pin it.</p>' : ''}</div>`;
    let b = '';
    if (seg === 'feed') b = D.eps.slice(0, shown).reverse().map(e => e.posts.map(p => post(p, e.id === S.ep)).join('')).join('');
    else if (seg === 'chats') { const th = new Map(); D.eps.slice(0, shown).forEach(e => e.chats.forEach(c => th.set(c.id, { c, e }))); b = `<div class="list">${[...th.values()].reverse().map(({ c, e }) => { const l = log(e.id, c), n = e.id === S.ep ? E(e.id).n[c.id] || 0 : l.out.length, last = l.out[Math.max(0, n - 1)], nw = e.id === S.ep && !cleared(c); return `<button class="row" data-act="chat" data-id="${c.id}"><img class="av" src="${c.id === 'groupe' ? face('R') : face(c.who)}" alt=""><div><h3>${esc(c.name)}${nw ? '<span class="dot" aria-label="non lu"></span>' : ''}</h3><p class="small one">${n && last ? (last.vn ? 'Message vocal' : esc(bare(last))) : 'Nouveau message'}</p></div>${go}</button>`; }).join('')}</div>`; }
    else b = live.length ? `<p class="sub">Ici, tu parles et tu écris pour vrai. Les gens te répondent.</p><div class="list">${live.map(c => { const d = (c.t === 'call' ? S.calls : S.writes)[c.id]; return `<button class="row" data-act="${c.t}" data-id="${c.id}"><img class="av" src="${c.t === 'call' ? face(c.voice) : `img/${{ w1: 'newspaper', w2: 'dinner', w3: 'condo' }[c.id]}.webp`}" alt=""><div><h3>${esc(c.title)}</h3><p class="small">${c.t === 'call' ? 'Appel' : 'Texte'} : ${esc(c.who)}${d ? ', terminé' : ''}</p></div>${go}</button>`; }).join('')}</div>` : `<div class="solid"><h2>Pas encore d’appel</h2><p>Avance dans l’histoire : après la nuit 2, tu pourras appeler les suspects toi-même.</p></div>`;
    const pins = cur ? E(S.ep).pins.length : 0;
    return `<main class="page"><div class="head"><div><h1>Le téléphone de Léa</h1></div>${gear}</div>${top}<div class="seg" role="tablist">${[['feed', 'Fil', 0], ['chats', 'Messages', un], ['live', 'En direct', fresh]].map(([k, n, d]) => `<button role="tab" aria-selected="${seg === k}" data-act="seg" data-s="${k}">${n}${d ? '<span class="dot" aria-label="nouveau"></span>' : ''}</button>`).join('')}</div>${b}${pins >= 2 ? '<div style="height:72px"></div>' : ''}</main>${pins >= 2 ? `<div class="pinbar"><button class="btn" data-act="tab" data-t="wall">Relier les indices</button></div>` : ''}`;
  },
  building() {
    if (!lock.building()) return locked('L’immeuble', 'Termine la première nuit au téléphone, et les locataires te feront une place.');
    S.seen.building = 1; const n = STAGES[S.stage], c = nextCase();
    return `<main class="page" style="padding-top:0"><div class="hero"><img class="swap" src="img/b${S.stage}.webp" alt="L’immeuble d’Odette, la nuit, sous la neige"><div class="top"><h1>L’immeuble</h1>${coins()}</div></div>
    ${n ? `<div class="solid"><h2>${n[0]}</h2><p lang="en">${n[2]}</p><button class="btn" data-act="fix" ${S.coins < n[1] ? 'disabled' : ''}>${S.coins < n[1] ? `Il manque ${n[1] - S.coins} $` : `Rénover pour ${n[1]} $`}</button></div>` : `<div class="solid"><h2>Tout est réparé</h2><p>Odette serait fière. Poutine aussi, mais il ne le dira pas.</p></div>`}
    <h2>Les locataires</h2><div class="list">
    ${c ? `<button class="row" data-act="case" data-id="${c.id}"><img class="av" src="${face(c.who)}" alt=""><div><h3>${esc(c.title)}</h3><p class="small">${NAMES[c.who]} a besoin de toi</p></div>${go}</button>` : ''}
    <button class="row" data-act="listen"><img class="av" src="img/hallway.webp" alt=""><div><h3>Les murs sont minces</h3><p class="small">Trois conversations à surprendre</p></div>${go}</button></div>
    ${S.cases.length ? `<h2>Affaires réglées</h2><div class="list">${D.cases.filter(x => S.cases.includes(x.id)).map(x => `<button class="row" data-act="case" data-id="${x.id}"><img class="av" src="${face(x.who)}" alt=""><div><h3>${esc(x.title)}</h3><p class="small">${NAMES[x.who]}</p></div>${go}</button>`).join('')}</div>` : ''}</main>`;
  },
  shop() {
    if (!lock.shop()) return locked('La brocante', 'Termine la deuxième nuit au téléphone pour trouver la clé de la boutique.');
    S.seen.shop = 1; const s = D.shop[S.sellers.length];
    return `<main class="page"><div class="head"><div><h1>La brocante</h1></div>${coins()}</div>
    ${s ? `<div class="solid"><div class="pair"><img class="big" src="img/o_${s.obj}.webp" alt=""><img class="wit" src="${face(s.v)}" alt=""></div><h2>${esc(s.label)}</h2><p>${esc(s.who)} attend au comptoir.</p><button class="btn" data-act="seller">Servir ce client</button></div>` : ''}
    <h2>Les commandes</h2><div class="list"><button class="row" data-act="orders"><img class="av" src="img/p_M3.webp" alt=""><div><h3>Six personnes font la file</h3><p class="small">Chacune cherche le bon mot</p></div>${go}</button></div>
    <h2>La vitrine</h2>${S.sellers.length ? `<div class="grid">${D.shop.filter(x => S.sellers.includes(x.obj)).map(x => `<div class="tile"><img src="img/o_${x.obj}.webp" alt=""><p>${esc(x.label)}</p></div>`).join('')}</div>` : '<p class="sub" style="margin:6px 0 28px">Ta vitrine est vide. Sers un client pour y mettre un premier objet.</p>'}
    <h2>Les cartes d’Odette</h2>${S.cards.length ? `<p class="sub">${S.cards.length} sur ${D.cards.length} retrouvées</p><div class="grid">${S.cards.map(i => `<button class="tile" data-act="card" data-i="${i}" aria-label="Lire la carte"><img src="img/${D.cards[i].scene}.webp" alt=""></button>`).join('')}</div>` : '<p class="sub" style="margin-top:6px">Odette cachait des cartes postales partout. Les clients en trouvent parfois une.</p>'}</main>`;
  },
  wall() {
    const cur = !over8() && !gate(S.ep), pins = cur ? E(S.ep).pins.map(byId) : [], v = wallSel;
    return `<main class="page"><div class="head"><div><h1>Le mur</h1></div>${gear}</div>
    ${cur ? `<div class="solid"><h2>${bare(ep().ask)}</h2><p>${pins.length < 2 ? 'Dans le téléphone, touche une phrase étrange, puis « Épingler ».' : 'Touche deux notes qui se contredisent.'}</p>${E(S.ep).miss >= 2 ? `<div style="margin-top:10px">${ln(ep().hint)}</div>` : ''}</div>` : ''}
    ${pins.length ? `<div class="notes" id="notes">${pins.map(p => `<button class="note ${v.includes(p.o.id) ? 'sel' : ''}" data-act="note" data-id="${p.o.id}" aria-pressed="${v.includes(p.o.id)}"><img class="av" src="${face(p.who)}" alt=""><div><h3>${POSTER[p.who]?.[0] || NAMES[p.who]}</h3><p>${esc(bare(p.o))}</p></div></button>`).join('')}</div><button class="btn" data-act="link" ${v.length === 2 ? '' : 'disabled'}>${v.length === 2 ? 'Relier ces deux notes' : 'Choisis deux notes'}</button>` : cur ? '<button class="btn" data-act="tab" data-t="phone">Chercher des indices</button>' : ''}
    ${S.done.length ? `<h2 style="margin-top:36px">Ce que tu sais</h2><div class="list" style="padding:4px 16px">${[...S.done].reverse().map((i, k) => `<div style="padding:10px 0;${k ? 'border-top:1px solid var(--line)' : ''}"><h3>${esc(D.eps[i - 1].title)}</h3>${ln(D.eps[i - 1].solve)}</div>`).join('')}</div>` : ''}</main>`;
  }
};
let wallSel = [];
function post(p, pin) { const [n, f] = POSTER[p.who] || [NAMES[p.who], null]; return `<article class="post"><div class="who"><img class="av" src="${f ? face(f) : face(p.who)}" alt=""><div><h3>${n}</h3><p class="small">${esc(p.when)}</p></div></div><img src="img/${p.scene}.webp" alt="" loading="lazy"><div class="txt">${p.likes !== '0' ? `<p class="n">${esc(p.likes)} j’aime</p>` : ''}${p.lines.map(l => ln(l, { pin })).join('')}${p.com.length ? `<div class="com">${p.com.map(c => `<p class="small">${NAMES[c.who]}</p>${ln(c, { pin })}`).join('')}</div>` : ''}</div></article>`; }
function byId(id) { for (const p of ep().posts) for (const o of [...p.lines, ...p.com]) if (o.id === id) return { o, who: o.who || p.who }; for (const c of ep().chats) for (const s of c.s) for (const o of s.opt ? s.opt.flatMap(x => x.r) : [s]) if (o.id === id) return { o, who: o.who }; }
const nextCase = () => D.cases.find(c => !S.cases.includes(c.id));

/* listening and word rounds pick themselves: missed first, then due, then new */
const DAY = 864e5, words = D.vocab.flatMap((t, ti) => t.w.map((w, i) => ({ ...w, id: ti + '.' + i, t: ti })));
function pickWords(n) {
  const now = Date.now(), due = words.filter(w => S.w[w.id] && S.w[w.id].due <= now).sort((a, b) => S.w[a.id].due - S.w[b.id].due).slice(0, n - 2);
  const cnt = D.vocab.map((_, t) => words.filter(w => w.t === t && S.w[w.id]).length), fresh = [];
  while (due.length + fresh.length < n) { const left = words.filter(w => !S.w[w.id] && !fresh.includes(w)); if (!left.length) break; const m = Math.min(...left.map(w => cnt[w.t])), t = shuffle([...new Set(left.filter(w => cnt[w.t] === m).map(w => w.t))])[0]; fresh.push(left.find(w => w.t === t)); cnt[t]++; }
  const more = shuffle(words.filter(w => !due.includes(w) && !fresh.includes(w))); while (due.length + fresh.length < n) due.push(more.pop());
  return shuffle([...due, ...fresh]);
}
function grade(id, ok) { const r = S.w[id] ||= { b: 0, due: 0, miss: 0 }; if (ok) { r.b = Math.min(6, r.b + 1); r.due = Date.now() + [0, .3, 1, 3, 7, 16, 35][r.b] * DAY; } else { r.b = Math.max(0, r.b - 2); r.miss++; r.due = Date.now() + 6e5; } save(); }
const kind = x => /^(le |la |les |l’|un |une )/.test(x) ? 'n' : /(er|ir|re)$/.test(x) ? 'v' : 'a', plain = x => x.replace(/^(le |la |les |l’|un |une )/, '');
const order = w => { const heard = (S.w[w.id]?.b || 0) >= 2, rest = shuffle(D.vocab[w.t].w.filter(x => x.w !== w.w)), other = shuffle(D.vocab.flatMap((v, t) => t === w.t ? [] : v.w)), same = x => kind(x.w) === kind(w.w), pool = [...rest.filter(same), ...other.filter(same), ...rest].slice(0, 3); return { w, heard, o: shuffle([w, ...pool]) }; };
const wrongSay = [['Je ne vois pas le rapport.', 'I don’t see the connection.'], ['Et alors ? Ça ne prouve rien.', 'So what? That proves nothing.'], ['Vous avez l’air fatigué, non ?', 'You look tired, don’t you?'], ['C’est intéressant. Et faux.', 'That’s interesting. And wrong.']];

const VIEWS = {
  chat() {
    const id = view.id; let h = '', cur = null;
    D.eps.slice(0, over8() ? D.eps.length : gate(S.ep) ? S.ep - 1 : S.ep).forEach(e => { const c = e.chats.find(c => c.id === id); if (!c) return; const now = e.id === S.ep, l = log(e.id, c), n = now ? E(e.id).n[id] || 0 : l.out.length; h += `<p class="sep">Nuit ${e.id}</p>`; let prev; h += l.out.slice(0, n).map(m => { const r = m.me ? `<div class="bub me">${esc(bare(m))}</div>` : `<div class="bub">${id === 'groupe' && m.who !== prev ? `<p class="n">${NAMES[m.who]}</p>` : ''}${m.vn ? voice(m) + (view.read?.[m.id] || !now ? ln(m, { pin: now }) : `<button class="lnk" data-act="read" data-id="${m.id}">Lire le texte</button>`) : ln(m, { pin: now })}</div>`; prev = m.who; return r; }).join(''); if (now) cur = { c, l, n }; });
    let foot = '';
    if (cur) { if (cur.n < cur.l.out.length) { h += '<div class="bub type" aria-label="écrit un message"><i></i><i></i><i></i></div>'; } else if (cur.l.wait) foot = `<div class="reply"><div>${cur.l.wait.opt.map((o, i) => `<button class="opt" data-act="say" data-c="${id}" data-k="${cur.l.wait.k}" data-i="${i}">${esc(bare(o))}</button>`).join('')}</div></div>`; else if (E(S.ep).pins.length >= 2) foot = '<div class="reply"><div><button class="btn" data-act="towall">Relier les indices</button></div></div>'; }
    const name = [...D.eps].reverse().flatMap(e => e.chats).find(c => c.id === id).name;
    view.after = () => { const f = $('.full'); f.scrollTop = view.y ?? f.scrollHeight; view.y = undefined; if (cur && cur.n < cur.l.out.length) { const nx = cur.l.out[cur.n]; later(() => { E(S.ep).n[id] = cur.n + 1; save(); if (!nx.me) buzz(6); render(); }, nx.me ? 0 : Math.min(1700, 450 + bare(nx).length * 13)); } };
    return `<section class="full" role="dialog" aria-modal="true" tabindex="-1" style="display:flex;flex-direction:column;animation:none">${bar(esc(name))}<div class="chat" style="flex:1">${h}</div>${foot}</section>`;
  },
  solve() {
    const e = D.eps[view.e - 1]; view.o ||= shuffle(e.concl, e.id * 7);
    return full(`<h1>Donc…</h1><div style="margin:16px 0 4px;font-size:20px">${ln(e.solve)}</div><p class="sub">Alors, qu’est-ce que ça veut dire ?</p><div class="opts">${view.o.map((o, i) => `<button class="opt ${view.no?.includes(i) ? 'no' : ''}" data-act="concl" data-i="${i}" ${view.no?.includes(i) ? 'disabled' : ''}>${esc(o.fr)}</button>`).join('')}</div>`, 'end');
  },
  end() {
    const e = D.eps[view.e - 1], last = view.e === D.eps.length;
    return full(`<img class="big" src="img/${e.posts[0].scene}.webp" alt=""><h1 style="margin:24px 0 8px">${last ? 'Fin de l’affaire' : `Fin de la nuit ${e.id}`}</h1><div style="font-size:20px">${ln(e.end)}</div>${view.e === 1 ? '<p class="sub" style="margin-top:12px">L’immeuble est maintenant ouvert.</p>' : view.e === 2 ? '<p class="sub" style="margin-top:12px">La brocante est maintenant ouverte, et tu peux appeler les gens dans « En direct ».</p>' : ''}<div class="acts"><button class="btn" data-act="goto" data-t="${view.e === 1 ? 'building' : view.e === 2 ? 'shop' : 'phone'}">${view.e === 1 ? 'Visiter l’immeuble' : view.e === 2 ? 'Ouvrir la brocante' : last ? 'Revenir au téléphone' : 'Lire la suite'}</button><button class="btn ghost" data-act="night">S’arrêter ici ce soir</button></div>`);
  },
  night() { return full(`<h1>Bonne nuit</h1><p class="sub" style="margin-top:12px;font-size:19px">${S.done.length < 8 ? 'Personne ne disparaît avant demain. En principe.' : 'Poutine garde la porte.'}</p><div class="acts"><button class="btn ghost" data-act="close">Rouvrir le téléphone</button></div>`, 'end'); },
  case() {
    const c = D.cases.find(x => x.id === view.id);
    if (view.step === 'win') return full(`<img class="wit" src="${face(c.wit)}" alt=""><h1>Affaire réglée</h1><div style="margin:14px 0 18px;font-size:19px">${ln(c.win)}</div>${c.after.map(a => `<div class="bub" style="max-width:100%;margin-bottom:8px"><p class="n">${NAMES[a.who]}</p>${ln(a)}</div>`).join('')}<div class="acts"><button class="btn" data-act="close">Revenir à l’immeuble</button></div>`);
    if (!view.step) return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button></div><img class="wit" src="${face(c.who)}" alt=""><h1>${esc(c.title)}</h1><div style="font-size:19px;margin:12px 0">${ln(c.intro)}</div><p class="sub">${NAMES[c.wit]} va dire quatre phrases. Une seule est fausse, et une preuve le montre.</p><div class="acts"><button class="btn" data-act="start">Écouter ${NAMES[c.wit]}</button></div>`);
    const s = c.say[view.i];
    return `<section class="full" role="dialog" aria-modal="true" tabindex="-1" style="animation:none">${bar(esc(c.title))}<div class="page" style="padding-top:20px"><img class="wit" src="${face(c.wit)}" alt="${NAMES[c.wit]}"><div class="quote">${ln(s)}</div><div class="steps"><button class="btn ghost slim" data-act="step" data-d="-1">Avant</button><span class="sub">Phrase ${view.i + 1} sur 4</span><button class="btn ghost slim" data-act="step" data-d="1">Après</button></div><p class="say" role="status">${view.msg ? `${view.msg[0]} <span class="small" lang="en">${view.msg[1]}</span>` : ''}</p><h2>Quelle preuve contredit cette phrase ?</h2><div class="evs">${c.ev.map(e => `<div class="ev"><h3>${esc(e.title)}</h3>${e.id === 'audio' && !view.read?.audio ? `<div class="vn"><button class="pl" data-act="play" data-a="${e.a}" aria-label="Écouter" style="background:#7b2430;color:#fff"><span class="pg">${PLAY}</span></button><span class="small">${NAMES[e.who]}</span></div><button class="lnk" style="color:#7b2430" data-act="read" data-id="audio">Lire le texte</button><br>` : ln(e)}<button class="tb ${view.tip === e.id ? 'on' : ''}" data-act="present" data-id="${e.id}">Montrer cette preuve</button></div>`).join('')}</div></div></section>`;
  },
  listen() {
    if (view.i >= view.q.length) return full(`<h1>Le couloir est calme</h1><p class="sub" style="font-size:19px;margin-top:12px">${view.ok} conversation${view.ok > 1 ? 's' : ''} sur ${view.q.length} bien comprise${view.ok > 1 ? 's' : ''}. Personne ne t’a vu.</p>${found()}<div class="acts"><button class="btn" data-act="close">Revenir à l’immeuble</button><button class="btn ghost" data-act="listen">Écouter encore</button></div>`, 'end');
    const d = view.q[view.i], a = view.a;
    return full(`${roundBar()}<img class="big" style="aspect-ratio:16/10" src="img/hallway.webp" alt=""><h2 style="margin-top:20px">${view.done || a != null ? esc(d.q) : 'Quelqu’un parle derrière la porte…'}</h2><div class="acts" style="margin-top:14px"><button class="btn ${view.done || a != null ? 'ghost' : ''}" data-act="hear">${view.playing ? 'Arrêter' : view.done || a != null ? 'Réécouter' : 'Coller l’oreille à la porte'}</button></div>${view.done || a != null ? `<div class="opts">${d.o.map((o, i) => `<button class="opt ${a != null ? (i === d.a ? 'ok' : i === a ? 'no' : '') : ''}" data-act="ans" data-i="${i}" ${a != null ? 'disabled' : ''}>${esc(o)}</button>`).join('')}</div>` : ''}${a != null ? `<div class="quote" style="font-size:17px;margin-top:20px;gap:8px">${d.lines.map(l => `<p>${esc(l.fr)}</p>`).join('')}</div><p class="sub" lang="en" style="margin-top:12px">${esc(d.e)}</p><div class="acts"><button class="btn" data-act="next">Continuer</button></div>` : ''}`);
  },
  orders() {
    if (view.i >= view.q.length) return full(`<h1>La file est vide</h1><p class="sub" style="font-size:19px;margin-top:12px">${view.ok} client${view.ok > 1 ? 's' : ''} content${view.ok > 1 ? 's' : ''} sur ${view.q.length}, et ${view.sum} $ dans la caisse.</p>${found()}<div class="acts"><button class="btn" data-act="close">Fermer la caisse</button><button class="btn ghost" data-act="orders">Servir six autres clients</button></div>`, 'end');
    const { w, heard, o } = view.q[view.i], a = view.a, S0 = esc(w.s), f = S0.replace(/\[([^\]]+)\]/, a != null ? '<span class="g">$1</span>' : '<span class="gap"></span>');
    return full(`${roundBar()}<img class="wit" src="${face(w.v)}" alt="">${heard && a == null ? `<h2 style="text-align:center">Qu’est-ce que cette personne veut dire ?</h2><div class="acts"><button class="btn" data-act="play" data-a="${w.a}">Écouter le client</button></div>` : `<p class="cloze">${f}</p>`}<div class="opts">${o.map((x, i) => `<button class="opt ${a != null ? (x.w === w.w ? 'ok' : i === a ? 'no' : '') : ''}" data-act="serve" data-i="${i}" ${a != null ? 'disabled' : ''} ${heard ? 'lang="en"' : ''}>${esc(heard ? x.g : a == null ? plain(x.w) : x.w)}</button>`).join('')}</div>${a != null ? `<p style="margin-top:18px"><b>${esc(w.w)}</b> : <span lang="en">${esc(w.g)}</span></p><p class="sub" lang="en">${esc(w.e)}</p><div class="acts"><button class="btn" data-act="next">Client suivant</button><button class="btn ghost" data-act="play" data-a="${w.a}">Écouter</button></div>` : ''}`);
  },
  seller() {
    const s = D.shop[view.n], pic = `<div class="pair"><img class="big" src="img/o_${s.obj}.webp" alt=""><img class="wit" src="${face(s.v)}" alt=""></div>`, li = s.say.findIndex(x => x.lie != null);
    if (view.step === 'out') return full(`${pic}<h1>${view.good ? 'Marché conclu' : 'Affaire conclue, trop cher'}</h1><div class="quote" style="margin-top:14px">${ln(s.out)}</div><div class="acts"><button class="btn" data-act="close">Mettre l’objet en vitrine</button></div>`);
    if (view.step === 'deal') return full(`${pic}<p class="sub">${view.line}</p><div class="quote" style="margin-top:12px">${ln(s.q)}</div><h2 style="margin-top:20px">Que réponds-tu ?</h2><div class="opts">${view.o.map((o, i) => `<button class="opt" data-act="deal" data-i="${i}">${esc(bare(o))}</button>`).join('')}</div>`);
    return `<section class="full" role="dialog" aria-modal="true" tabindex="-1" style="animation:none">${bar(esc(s.label))}<div class="page" style="padding-top:20px">${pic}<h2>${esc(s.who)}</h2>${s.say.map((l, i) => `<div class="bub" style="max-width:100%;margin-top:8px;display:flex;align-items:center;gap:10px"><div style="flex:1">${ln(l)}</div><button class="tb" data-act="lie" data-i="${i}" aria-label="Cette phrase est fausse">Faux !</button></div>`).join('')}<h2 style="margin:28px 0 8px">Ce que l’objet raconte</h2><div class="ev">${s.tags.map((t, i) => `<div ${i ? 'style="border-top:1px solid #7a645955"' : ''}>${ln(t)}</div>`).join('')}</div><div class="acts"><button class="btn" data-act="lie" data-i="-1">Je crois cette histoire</button></div></div></section>`;
  },
  card() { const c = D.cards[view.i]; return full(`<div class="card"><img src="img/${c.scene}.webp" alt=""><div>${ln(c)}<p class="small" style="color:#5d4a42;margin-top:8px">Odette</p></div></div><div class="acts"><button class="btn" data-act="close">Ranger la carte</button></div>`, 'end'); },
  call() {
    const c = D.calls.find(x => x.id === view.id), t = view.t;
    const brief = `<h1>${esc(c.title)}</h1><p class="sub" lang="en" style="margin:10px 0 18px">${esc(c.goal)}</p><div class="ev" style="margin-bottom:18px"><h3>L’annonce</h3><p>${esc(c.ad)}</p></div>`;
    if (!S.set.key) return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button></div>${brief}<p lang="en">To hear and answer you, this character needs your free Gemini key. You add it once.</p><div class="acts"><button class="btn" data-act="settings">Ajouter ma clé Gemini</button></div>`);
    if (view.res) return full(`<h1>Appel terminé</h1>${view.res}<div class="acts"><button class="btn" data-act="close">Revenir au téléphone</button></div>`);
    if (!t) return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button></div><img class="wit" src="${face(c.voice)}" alt="">${brief}<h3>Essaie de parler de :</h3><ul class="want">${c.want.map(w => `<li>${esc(w)}</li>`).join('')}</ul><div class="acts"><button class="btn" data-act="dial">Appeler</button></div>`);
    view.after = () => { const f = $('.full'); f.scrollTop = f.scrollHeight; };
    return `<section class="full" role="dialog" aria-modal="true" tabindex="-1" style="display:flex;flex-direction:column;animation:none">${bar(esc(c.who), t.length > 2 ? '<button class="btn ghost slim" data-act="hang">Raccrocher</button>' : '')}<div class="chat" style="flex:1"><ul class="want">${c.want.map((w, i) => `<li class="${view.got.has(i) ? 'ok' : ''}">${esc(w)}</li>`).join('')}</ul>${t.map(m => `<div class="bub ${m.me ? 'me' : ''}">${m.me ? '' : '<div style="padding:5px 0">'}${esc(m.x)}${m.me ? '' : '</div>'}</div>`).join('')}${view.busy ? '<div class="bub type" aria-label="réfléchit"><i></i><i></i><i></i></div>' : ''}</div><div class="reply"><div>${view.err ? `<p class="say" role="alert">${esc(view.err)}</p>` : ''}${view.type ? `<label for="ty">Ta réponse</label><textarea id="ty" style="min-height:90px"></textarea><button class="btn" data-act="sendt">Envoyer</button>` : `<button class="rec ${view.rec ? 'on' : ''}" data-act="rec" aria-label="${view.rec ? 'Arrêter et envoyer' : 'Parler'}" ${view.busy ? 'disabled' : ''}>${svg(view.rec ? 'stop' : 'mic')}</button><p class="sub" style="text-align:center">${view.rec ? 'Je t’écoute. Touche pour envoyer.' : 'Touche pour parler'}</p><button class="lnk" style="justify-content:center" data-act="typed">Écrire à la place</button>`}</div></div></section>`;
  },
  write() {
    const w = D.writes.find(x => x.id === view.id), d = S.writes[w.id], n = (view.text ?? S.draft?.[w.id] ?? d?.text ?? '').trim().split(/\s+/).filter(Boolean).length;
    if (view.res) return full(`<h1>C’est publié</h1>${view.res}<div class="acts"><button class="btn" data-act="close">Revenir au téléphone</button><button class="btn ghost" data-act="rewrite">Modifier mon texte</button></div>`);
    return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button></div><h1>${esc(w.title)}</h1><p class="sub" lang="en" style="margin:10px 0 18px">${esc(w.goal)}</p><div class="ev" style="margin-bottom:22px"><h3>${esc(w.who)}</h3><p>${esc(w.prompt)}</p></div><label for="wr">Ton texte</label><textarea id="wr" data-in="wr">${esc(view.text ?? S.draft?.[w.id] ?? d?.text ?? '')}</textarea><p class="small" id="wc" style="margin-top:8px">${n} mots sur ${w.min}</p>${view.err ? `<p class="say" role="alert">${esc(view.err)}</p>` : ''}<div class="acts"><button class="btn" data-act="publish" ${view.busy ? 'disabled' : ''}>${view.busy ? 'Les gens lisent ton texte…' : 'Publier'}</button></div>`);
  },
  settings() {
    return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="close" aria-label="Retour">${svg('back')}</button></div><h1 lang="en">Settings</h1><div style="height:24px"></div>
    <div class="field"><label for="key" lang="en">Gemini key</label><input id="key" type="password" autocomplete="off" value="${esc(S.set.key)}"><p class="small" lang="en">Lets characters hear you speak and react to what you write. Get a free key at aistudio.google.com. It stays on this phone. On the free plan, Google may use what you send to improve its products.</p>${view.msg ? `<p class="say" role="status">${esc(view.msg)}</p>` : ''}<div class="acts" style="margin-top:12px"><button class="btn" data-act="savekey" lang="en">Save key</button></div></div>
    <div class="list"><button class="row" role="switch" aria-checked="${S.set.notif}" data-act="notif"><div lang="en"><h3>Messages from characters</h3><p class="small">At most one a day, when you’ve been away</p></div><span class="sw"></span></button><button class="row" data-act="curtain"><div lang="en"><h3>Behind the curtain</h3><p class="small">What you’ve been learning, by TEF topic</p></div>${go}</button><button class="row" data-act="unlock"><div lang="en"><h3>Open every place now</h3><p class="small">Skip the story order while you test</p></div>${go}</button><button class="row" data-act="reset"><div lang="en"><h3>Start the story over</h3><p class="small">Erases progress, coins and objects</p></div>${go}</button></div><p class="small" lang="en">Voices: Microsoft neural voices, recorded with edge-tts. Typeface: Bricolage Grotesque, SIL Open Font License.</p>`);
  },
  reset() { return full(`<h1 lang="en">Start the story over?</h1><p class="sub" lang="en" style="margin-top:12px">This erases your ${S.done.length} finished nights, ${S.coins} coins and every object in the shop. Your Gemini key stays.</p><div class="acts"><button class="btn red" data-act="reset2" lang="en">Erase my story</button><button class="btn ghost" data-act="settings" lang="en">Keep my story</button></div>`, 'end'); },
  curtain() {
    const n = Object.values(S.w).filter(r => r.b >= 2).length, h = Object.values(S.heard), taps = Object.keys(S.tap);
    return full(`<div style="margin:-8px 0 12px -12px"><button class="ico" data-act="settings" aria-label="Retour">${svg('back')}</button></div><h1 lang="en">Behind the curtain</h1><p class="sub" lang="en" style="margin:12px 0 24px">${n} topic words holding, ${h.length} conversations overheard with ${h.length ? Math.round(100 * h.filter(x => x).length / h.length) : 0}% understood. This is practice, not a TEF score.</p><div class="list" style="padding:4px 16px" lang="en">${D.vocab.map((t, i) => { const m = words.filter(w => w.t === i), k = m.filter(w => S.w[w.id]).length; return `<div style="padding:12px 0;${i ? 'border-top:1px solid var(--line)' : ''}"><h3>${t.en}</h3><div style="display:flex;align-items:center;gap:12px;margin-top:6px"><span class="meter"><i style="transform:scaleX(${k / m.length})"></i></span><span class="small">${k} of ${m.length} met</span></div></div>`; }).join('')}</div>${taps.length ? `<h2 lang="en">Words you looked up</h2><div class="list" style="padding:4px 16px">${taps.slice(-30).reverse().map((w, i) => `<p style="padding:9px 0;${i ? 'border-top:1px solid var(--line)' : ''}">${esc(w)} : <span class="sub" lang="en">${esc(S.tap[w])}</span></p>`).join('')}</div>` : ''}`);
  }
};
const roundBar = () => `<div style="display:flex;align-items:center;gap:10px;margin:-10px 0 14px -12px"><button class="ico" data-act="close" aria-label="Arrêter">${svg('back')}</button><span class="meter"><i style="transform:scaleX(${view.i / view.q.length})"></i></span></div>`;
function drop(ok, n) { // a postcard turns up now and then, never too rarely
  if (S.cards.length >= D.cards.length || ok < n / 2) return null;
  if (Math.random() < .4 || S.dry >= 2) { S.dry = 0; const left = D.cards.map((_, i) => i).filter(i => !S.cards.includes(i)), i = left[Math.floor(Math.random() * left.length)]; S.cards.push(i); save(); return i; }
  S.dry++; save(); return null;
}
const found = () => { if (view.card === undefined) view.card = drop(view.ok, view.q.length); return view.card == null ? '' : `<div class="card" style="margin-top:24px"><img src="img/${D.cards[view.card].scene}.webp" alt=""><div><h3 style="margin-bottom:6px">Une carte d’Odette !</h3>${ln(D.cards[view.card])}</div></div>`; };

let mic = null;
const speak = (t, v) => { try { window.Native?.speak(t, /^(T|M|P|S|G|C|R)/.test(v) ? 'm' : 'f'); } catch {} };
async function turn(part) {
  const c = D.calls.find(x => x.id === view.id), v = view; v.busy = true; v.err = ''; render();
  try {
    const r = await gemini(S, [{ text: liveAsk(c, v.t, part.text) }, ...(part.audio ? [{ inline_data: { mime_type: 'audio/wav', data: part.audio } }] : [])], liveSystem(c)); save();
    if (view !== v) return; v.t.push({ me: 1, x: r.heard || part.text || '(inaudible)' }, { x: r.reply || 'Pardon ?' }); (r.covered || []).forEach(i => v.got.add(+i)); if (r.better) v.fix.push([r.heard, r.better, r.why]); v.busy = false; v.type = false;
    if (v.got.size >= c.want.length && !v.full) { v.full = 1; tip('Tu as tout ce qu’il te faut.'); ding(1); } render(); speak(r.reply, c.voice);
  } catch (e) { if (view !== v) return; v.busy = false; v.err = e.message; render(); }
}
const fixes = f => f.length ? `<h2 style="margin:26px 0 4px">Comme Inès le dirait</h2><div class="list" style="padding:4px 16px">${f.slice(0, 4).map(([a, b, y], i) => `<div style="padding:12px 0;${i ? 'border-top:1px solid var(--line)' : ''}"><p class="small">${esc(a)}</p><p style="font-weight:600">${esc(b)}</p><p class="small" lang="en">${esc(y)}</p></div>`).join('')}</div>` : '';

const ACT = {
  tab: d => { view = null; tab = d.t; wallSel = []; document.body.style.overflow = ''; render(); save(); scrollTo(0, 0); }, goto: d => ACT.tab(d), towall: () => ACT.tab({ t: 'wall' }), seg: d => { seg = d.s; render(); },
  close, settings: () => open('settings', { place: tab }), curtain: () => open('curtain'), night: () => open('night'),
  chat: d => open('chat', { id: d.id, read: {} }), read: d => { (view.read ||= {})[d.id] = 1; view.y = $('.full').scrollTop; const y = view.y; render(); $('.full').scrollTop = y; },
  say: d => { E(S.ep).p[d.c + d.k] = +d.i; save(); render(); },
  line: (d, el, ev) => { const nx = el.nextElementSibling; if (nx?.classList.contains('tools')) return nx.remove(); document.querySelectorAll('.tools').forEach(t => t.remove()); el.insertAdjacentHTML('afterend', tools(d.k)); mark(); el.nextElementSibling.scrollIntoView({ block: 'nearest' }); },
  gloss: (d, el) => { S.tap[el.textContent] = d.g; save(); tip(`${el.textContent} : ${d.g}`); const l = el.closest('.ln'); if (l && !l.nextElementSibling?.classList.contains('tools')) ACT.line(l.dataset, l); },
  play: d => { play(d.a); },
  pin: (d, el) => { const { o } = LN.get(d.k), p = E(S.ep).pins, i = p.indexOf(o.id); if (i >= 0) p.splice(i, 1); else if (p.length >= 5) return tip('Cinq notes au maximum. Décroche-en une.'); else { p.push(o.id); buzz(15); } save(); const box = el.closest('.tools'), l = box.previousElementSibling; l.classList.toggle('pinned', i < 0); box.outerHTML = tools(d.k); tip(i < 0 ? 'Épinglé au mur' : 'Décroché du mur'); if (!view) { const k = seg, y = scrollY; app.innerHTML = PAGES.phone() + nav(); scrollTo(0, y); } },
  note: d => { const i = wallSel.indexOf(d.id); i >= 0 ? wallSel.splice(i, 1) : (wallSel = [...wallSel, d.id].slice(-2)); render(); },
  link: () => {
    const a = wallSel.map(id => byId(id).o.clue), ok = a.includes('A') && a.includes('B');
    if (!ok) { E(S.ep).miss++; save(); ding(0); wallSel = []; render(); return tip(E(S.ep).miss === 2 ? 'Pas encore. Regarde l’indice, en haut.' : 'Ces deux phrases peuvent être vraies ensemble.'); }
    const N = $('#notes'), b = N.getBoundingClientRect(), p = [...N.querySelectorAll('.sel')].map(n => { const r = n.getBoundingClientRect(); return [r.left + r.width / 2 - b.left, r.top - b.top + 1]; });
    N.insertAdjacentHTML('beforeend', `<svg class="thread" aria-hidden="true"><path style="transform-origin:${p[0][0]}px ${p[0][1]}px" d="M${p[0]} Q${(p[0][0] + p[1][0]) / 2 + 46},${(p[0][1] + p[1][1]) / 2} ${p[1]}"/></svg>`); ding(1); later(() => { wallSel = []; open('solve', { e: S.ep }); }, 1200);
  },
  concl: d => { const o = view.o[d.i]; if (!o.ok) { (view.no ||= []).push(+d.i); ding(0); render(); return tip(o.en); } const e = view.e; if (!S.done.includes(e)) { S.done.push(e); S.ep = e + 1; earn(80); if (e === 1) try { window.Native?.askNotify(); } catch {} } seg = 'feed'; tab = 'phone'; open('end', { e }); },
  fix: () => { const n = STAGES[S.stage]; if (!n || S.coins < n[1]) return; S.coins -= n[1]; S.stage++; save(); ding(1); render(); scrollTo({ top: 0, behavior: 'smooth' }); tip(`${n[0]} : terminé`); },
  case: d => open('case', { id: d.id, i: 0, miss: 0 }), start: () => { view.step = 'ask'; render(); const c = D.cases.find(x => x.id === view.id); play(c.say[0].a); },
  step: d => { view.i = (view.i + +d.d + 4) % 4; view.msg = null; const y = $('.full').scrollTop; render(); $('.full').scrollTop = y; play(D.cases.find(x => x.id === view.id).say[view.i].a); },
  present: d => { const c = D.cases.find(x => x.id === view.id); stopAudio(); if (c.say[view.i].lie === d.id) { view.step = 'win'; if (!S.cases.includes(c.id)) { S.cases.push(c.id); earn(60); } else ding(1); return render(); } view.miss++; view.msg = wrongSay[(view.miss - 1) % 4]; if (view.miss >= 3) view.tip = c.say.find(x => x.lie).lie; ding(0); render(); $('.full').scrollTop = 0; },
  listen: () => { const f = D.listen.filter(x => !(x.id in S.heard)), r = D.listen.filter(x => S.heard[x.id] === 0), lv = { A2: 0, B1: 1, B2: 2 }; f.sort((a, b) => (lv[a.lv] ?? 3) - (lv[b.lv] ?? 3)); const q = [...shuffle(f.slice(0, 9)).slice(0, r.length ? 2 : 3), ...shuffle(r)]; open('listen', { q: (q.length >= 3 ? q : [...q, ...shuffle(D.listen)]).slice(0, 3), i: 0, ok: 0 }); },
  hear: () => { const v = view; if (v.playing) { v.playing = 0; stopAudio(); return render(); } const L = v.q[v.i].lines; v.playing = 1; render(); const step = k => { if (view !== v || !v.playing) return; if (k >= L.length) { v.playing = 0; v.done = 1; return render(); } play(L[k].a, () => setTimeout(() => step(k + 1), 260)); }; step(0); },
  ans: d => { const q = view.q[view.i], ok = +d.i === q.a; view.a = +d.i; view.playing = 0; stopAudio(); S.heard[q.id] = ok ? 1 : 0; if (ok) { view.ok++; earn(10); } else { ding(0); save(); } render(); },
  next: () => { stopAudio(); view.i++; view.a = null; view.done = 0; render(); },
  orders: () => open('orders', { q: pickWords(6).map(order), i: 0, ok: 0, sum: 0 }),
  serve: d => { const { w, o } = view.q[view.i], ok = o[d.i].w === w.w; view.a = +d.i; grade(w.id, ok); if (ok) { const n = 4 + (Math.random() < .2 ? 6 : 0); view.ok++; view.sum += n; earn(n, n > 4 ? 'Quel pourboire !' : ''); } else ding(0); render(); play(w.a); },
  seller: () => open('seller', { n: S.sellers.length }),
  lie: d => { const s = D.shop[view.n], li = s.say.findIndex(x => x.lie != null), i = +d.i; stopAudio(); const ok = i === li; view.hit = ok; view.step = 'deal'; view.o = shuffle(s.deal); view.line = ok ? (li < 0 ? 'Bonne intuition : cette personne dit la vérité.' : `Bien vu ! L’objet dit autre chose : « ${esc(bare(s.tags[s.say[li].lie]))} ».`) : li < 0 ? 'Non, cette personne disait la vérité.' : `Raté. Regarde l’objet : « ${esc(bare(s.tags[s.say[li].lie]))} ».`; ding(ok); render(); $('.full').scrollTop = 0; play(s.q.a); },
  deal: d => { const s = D.shop[view.n]; stopAudio(); view.good = view.o[d.i].ok; view.step = 'out'; if (!S.sellers.includes(s.obj)) { S.sellers.push(s.obj); earn(15 + (view.hit ? 20 : 0) + (view.good ? 20 : 0)); } render(); play(s.out.a); },
  card: d => open('card', { i: +d.i }),
  call: d => open('call', { id: d.id }), dial: () => { const c = D.calls.find(x => x.id === view.id); view.t = [{ x: c.open }]; view.got = new Set(); view.fix = []; render(); play(c.a); },
  rec: async () => { const v = view; stopAudio(); if (v.rec) { v.rec = 0; const r = mic.stop(); if (!r.heard) { v.err = 'Je n’ai rien entendu. Parle plus près du téléphone.'; return render(); } return turn({ audio: await b64(r.blob) }); } try { window.Native?.hush?.(); mic ||= new Mic(); await mic.open(); if (view !== v) return; mic.start(); v.rec = 1; v.err = ''; render(); } catch { mic = null; v.err = 'Le micro est bloqué. Autorise-le dans les réglages du téléphone, ou écris ta réponse.'; render(); } },
  typed: () => { view.type = true; render(); $('#ty').focus(); }, sendt: () => { const x = $('#ty').value.trim(); if (x) turn({ text: x }); },
  hang: () => { const v = view, c = D.calls.find(x => x.id === v.id); mic?.close(); mic = null; try { window.Native?.hush?.(); } catch {} if (!S.calls[c.id]) { S.calls[c.id] = 1; earn(20 + v.got.size * 15); } save(); v.res = `<p class="sub" style="font-size:19px;margin-top:12px">Tu as parlé de ${v.got.size} sujet${v.got.size > 1 ? 's' : ''} sur ${c.want.length}.</p>${fixes(v.fix)}`; render(); },
  write: d => open('write', { id: d.id }), rewrite: () => { view.res = null; render(); },
  publish: async () => { const v = view, w = D.writes.find(x => x.id === v.id), t = $('#wr').value.trim(), n = t.split(/\s+/).filter(Boolean).length; v.text = t; if (n < Math.min(40, w.min / 2)) { v.err = `C’est trop court pour publier. Écris au moins ${Math.min(40, w.min / 2)} mots.`; return render(); }
    const first = !S.writes[w.id]; S.writes[w.id] = { text: t }; save(); const pay = () => { if (first) earn(n >= w.min ? 70 : 40); };
    if (!S.set.key) { pay(); v.err = ''; v.res = '<p class="sub" style="margin-top:12px;font-size:19px">Ton texte est en ligne.</p><p lang="en" style="margin-top:12px">Add your Gemini key in Settings and readers will answer you.</p>'; return render(); }
    v.busy = 1; v.err = ''; render(); try { const r = await gemini(S, [{ text: writeAsk(w, t) }]); save(); if (view !== v) return; v.busy = 0; pay(); v.res = `${(r.comments || []).slice(0, 4).map(c => `<div class="bub" style="max-width:100%;margin-top:10px"><p class="n">${esc(c.who)}</p><p style="padding-bottom:6px">${esc(c.text)}</p></div>`).join('')}${fixes((r.fixes || []).map(f => [f.yours, f.better, f.why]))}${r.next ? `<p class="sub" lang="en">${esc(r.next)}</p>` : ''}`; render(); $('.full').scrollTop = 0; } catch (e) { if (view !== v) return; v.busy = 0; v.err = `${e.message} Your text is saved.`; render(); } },
  savekey: async () => { const k = $('#key').value.trim(), v = view; S.set.key = k; S.set.model = ''; save(); if (!k) { v.msg = 'Key removed.'; return render(); } v.msg = 'Checking your key…'; render(); try { await gemini(S, [{ text: 'Reply with JSON {"ok":true}' }]); save(); v.msg = 'Your key works. The people in « En direct » can hear you now.'; } catch (e) { v.msg = e.message; } if (view === v) render(); },
  notif: () => { S.set.notif = !S.set.notif; save(); if (S.set.notif) try { window.Native?.askNotify(); } catch {} render(); },
  unlock: () => { S.done = [...new Set([...S.done, 1, 2])]; S.ep = Math.max(S.ep, 3); S.coins += 500; save(); close(); tip('Tout est ouvert, avec 500 $ en poche.'); },
  reset: () => open('reset'), reset2: () => { const set = S.set; S = { ...blank(), set }; save(); view = null; seg = 'feed'; ACT.tab({ t: 'phone' }); }
};
const hit = ev => { const el = ev.target.closest('[data-act]'); if (!el || el.disabled) return; ACT[el.dataset.act]?.(el.dataset, el, ev); };
document.addEventListener('click', hit);
document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && view) close(); if ((ev.key === 'Enter' || ev.key === ' ') && ev.target.matches('.ln')) { ev.preventDefault(); hit(ev); } });
document.addEventListener('input', ev => { if (ev.target.dataset.in === 'wr') { view.text = ev.target.value; (S.draft ||= {})[view.id] = view.text; save(); const n = view.text.trim().split(/\s+/).filter(Boolean).length; $('#wc').textContent = `${n} mots sur ${D.writes.find(x => x.id === view.id).min}`; } });
window.onBack = () => { if (view) { close(); return true; } if (tab !== 'phone') { ACT.tab({ t: 'phone' }); return true; } return false; };
const PING = [['Inès', 'Tu dors ? Moi non plus. J’ai pensé à quelque chose.'], ['Mme Bouchard', 'Quelqu’un marche là-haut. Ce n’est pas moi, j’ai mal au genou.'], ['Théo', 'Il reste de la soupe. Je dis ça, je dis rien.'], ['Sofiane', 'Le wifi du 10 vient de se rallumer…'], ['Brocante', 'Un client attend devant la porte avec une boîte étrange.']];
document.addEventListener('visibilitychange', () => { if (!document.hidden) return; stopAudio(); if (mic) { mic.close(); mic = null; if (view) view.rec = 0; } try { const m = PING[Math.floor(Date.now() / DAY) % PING.length]; S.set.notif && S.done.length ? window.Native?.notify(m[0], m[1], 20 * 36e5) : window.Native?.cancelNotify(); } catch {} });
document.body.insertAdjacentHTML('beforeend', '<div id="splash" aria-hidden="true"><img src="img/neon.webp" alt=""></div>'); setTimeout(() => $('#splash')?.remove(), 2300);
window.__t = { S: () => S, V: () => view, D, save, render, ACT };
render();
