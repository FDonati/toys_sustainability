{
  const bar = document.querySelector('.filters');
  const blocks = [...document.querySelectorAll('.catblock')];
  if (bar) {
    bar.addEventListener('click', e => {
      const b = e.target.closest('button');
      if (!b) return;
      const f = b.dataset.f;
      for (const x of bar.querySelectorAll('button')) x.classList.toggle('on', x === b);
      for (const k of blocks) k.hidden = !(f === 'all' || k.dataset.cat === f);
    });
  }
  // a matrix link to a hidden category resets the filter
  for (const a of document.querySelectorAll('.matrix a')) {
    a.addEventListener('click', () => {
      const all = bar && bar.querySelector('[data-f=all]');
      if (all) all.click();
    });
  }
}
{
  const NS = 'http://www.w3.org/2000/svg';
  const draw = hub => {
    const hg = hub.querySelector('.hg'), c = hub.querySelector('.hc');
    if (!hg || !c) return;
    let svg = hg.querySelector('svg.hl');
    if (!svg) { svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'hl'); svg.setAttribute('aria-hidden', 'true'); hg.prepend(svg); }
    svg.replaceChildren();
    if (getComputedStyle(hg).gridTemplateColumns.split(' ').length < 3) return;
    const H = hg.getBoundingClientRect(); if (!H.width) return;
    const C = c.getBoundingClientRect();
    const cx = C.left + C.width / 2 - H.left, cy = C.top + C.height / 2 - H.top, r = Math.max(C.width, C.height) / 2 + 10;
    for (const n of hg.querySelectorAll('.hn')) {
      const R = n.getBoundingClientRect(), h = n.querySelector('h6').getBoundingClientRect();
      const left = n.classList.contains('l');
      const ax = (left ? R.right + 12 : R.left - 12) - H.left, ay = h.top + h.height / 2 - H.top;
      const a = Math.atan2(ay - cy, ax - cx);
      const sx = cx + Math.cos(a) * r, sy = cy + Math.sin(a) * r;
      const pth = document.createElementNS(NS, 'path');
      pth.setAttribute('d', `M${sx.toFixed(1)} ${sy.toFixed(1)}L${ax.toFixed(1)} ${ay.toFixed(1)}`);
      svg.appendChild(pth);
    }
  };
  const hubs = [...document.querySelectorAll('.hub')];
  const drawAll = () => hubs.forEach(draw);
  const hubObserver = new ResizeObserver(entries => entries.forEach(e => draw(e.target)));
  hubs.forEach(h => hubObserver.observe(h));
  window.addEventListener('load', drawAll);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawAll);
  const bar2 = document.querySelector('.filters');
  if (bar2) bar2.addEventListener('click', () => requestAnimationFrame(drawAll));
}

{
  const nav = document.querySelector('.toc');
  const top = [...nav.querySelectorAll('.top a')];
  const subs = [...nav.querySelectorAll('.sub')];
  const chs = top.map(a => document.getElementById(a.dataset.ch)).filter(Boolean);
  const absTop = el => el.getBoundingClientRect().top + window.scrollY;
  const navH = () => nav.getBoundingClientRect().height;
  const showRow = el => { const row = el.parentElement; const l = el.offsetLeft - row.offsetLeft; if (l < row.scrollLeft || l + el.offsetWidth > row.scrollLeft + row.clientWidth) row.scrollLeft = l - 16; };
  let cur = '', lock = 0;
  const setChapter = ch => {
    if (ch === cur) return; cur = ch;
    for (const a of top) a.classList.toggle('on', a.dataset.ch === ch);
    for (const s of subs) s.hidden = s.dataset.ch !== ch;
    const a = top.find(x => x.dataset.ch === ch); if (a) showRow(a);
  };
  const update = () => {
    if (Date.now() < lock) return;
    const y = window.scrollY + navH() + 24;
    let ch = chs[0].id;
    for (const el of chs) if (absTop(el) <= y) ch = el.id;
    setChapter(ch);
    const sub = subs.find(s => !s.hidden); if (!sub) return;
    let best = null;
    for (const a of sub.querySelectorAll('a')) { const t = document.querySelector(a.getAttribute('href')); if (t && t.offsetParent && absTop(t) <= y) best = a; }
    for (const a of sub.querySelectorAll('a')) a.classList.toggle('on', a === best);
    if (best) showRow(best);
  };
  const go = (id, chOverride) => {
    const t = document.getElementById(id); if (!t) return;
    if (t.closest('[hidden]') || (t.matches('.catblock') && t.hidden)) { const all = document.querySelector('.filters [data-f=all]'); if (all) all.click(); }
    const ch = chOverride || (chs.filter(c => absTop(c) <= absTop(t) + 1).pop() || chs[0]).id;
    setChapter(ch);
    const y = absTop(t) - navH() - 8;
    lock = Date.now() + 2500;
    window.scrollTo({ top: Math.max(0, y), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    const fix = n => { const y2 = Math.max(0, absTop(t) - navH() - 8); if (Math.abs(window.scrollY - y2) > 3) window.scrollTo({ top: y2, behavior: 'auto' }); if (n) setTimeout(() => fix(n - 1), 250); else { lock = 0; update(); } };
    setTimeout(() => fix(3), 900);
  };
  nav.addEventListener('click', e => {
    const a = e.target.closest('a'); if (!a) return;
    e.preventDefault();
    go(a.getAttribute('href').slice(1), a.dataset.ch);
  });
  for (const a of document.querySelectorAll('main a[href^="#"], .disc a[href^="#"], .upd a[href^="#"], .matrix a[href^="#"]')) {
    a.addEventListener('click', e => { e.preventDefault(); go(a.getAttribute('href').slice(1)); });
  }
  let tick = false;
  window.addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(() => { tick = false; update(); }); } }, { passive: true });
  update();
}
