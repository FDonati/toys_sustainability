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
  const nav = document.querySelector('.side');
  const tog = nav.querySelector('.tog'), here = nav.querySelector('.here');
  const chLinks = [...nav.querySelectorAll('a.ch')];
  const chs = chLinks.map(a => document.getElementById(a.dataset.ch)).filter(Boolean);
  const absTop = el => el.getBoundingClientRect().top + window.scrollY;
  const isSide = () => matchMedia('(min-width:1000px)').matches;
  const off = () => isSide() ? 16 : nav.querySelector('.navbar').getBoundingClientRect().height + 10;
  let userNav = 0;
  for (const ev of ['wheel', 'touchmove', 'pointerdown']) nav.addEventListener(ev, () => { userNav = Date.now() + 4000; }, { passive: true });
  const vis = a => {
    if (!isSide() || Date.now() < userNav) return;
    const box = nav.getBoundingClientRect(), r = a.getBoundingClientRect();
    if (r.top < box.top + 80 || r.bottom > box.bottom - 40) nav.scrollTo({ top: nav.scrollTop + r.top - box.top - box.height / 3, behavior: 'smooth' });
  };
  let openCh = null;
  const expand = ch => { if (ch === openCh) return; openCh = ch; for (const li of nav.querySelectorAll('li.chap')) li.classList.toggle('open', li.dataset.ch === ch); };
  const setOpen = o => { nav.classList.toggle('open', o); tog.setAttribute('aria-expanded', o); };
  tog.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
  let lock = 0;
  const update = () => {
    if (Date.now() < lock) return;
    const y = window.scrollY + off() + 24;
    let ch = null;
    for (const el of chs) if (absTop(el) <= y) ch = el.id;
    for (const a of chLinks) a.classList.toggle('on', a.dataset.ch === ch);
    expand(ch || chLinks[0].dataset.ch);
    let best = null;
    const li = ch && nav.querySelector(`li.chap[data-ch="${ch}"]`);
    if (li) for (const a of li.querySelectorAll('ul a')) { const t = document.querySelector(a.getAttribute('href')); if (t && t.offsetParent && absTop(t) <= y) best = a; }
    for (const a of nav.querySelectorAll('ul a')) a.classList.toggle('on', a === best);
    const cur = best || chLinks.find(a => a.dataset.ch === ch);
    here.textContent = cur ? (best ? chLinks.find(a => a.dataset.ch === ch).textContent + ' · ' + best.textContent : cur.textContent) : '';
    if (cur) vis(cur);
  };
  const go = id => {
    const t = document.getElementById(id); if (!t) return;
    if (t.closest('[hidden]') || (t.matches('.catblock') && t.hidden)) { const all = document.querySelector('.filters [data-f=all]'); if (all) all.click(); }
    setOpen(false);
    const chA = nav.querySelector(`a.ch[href="#${id}"]`) || nav.querySelector(`a[href="#${id}"]`)?.closest('li.chap')?.querySelector('a.ch');
    for (const a of chLinks) a.classList.toggle('on', a === chA);
    if (chA) expand(chA.dataset.ch);
    const target = () => Math.max(0, absTop(t) - off());
    lock = Date.now() + 2500;
    window.scrollTo({ top: target(), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    const fix = n => { const y2 = target(); if (Math.abs(window.scrollY - y2) > 3) window.scrollTo({ top: y2, behavior: 'auto' }); if (n) setTimeout(() => fix(n - 1), 250); else { lock = 0; update(); } };
    setTimeout(() => fix(3), 900);
  };
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    a.addEventListener('click', e => { const id = a.getAttribute('href').slice(1); if (!id || !document.getElementById(id)) return; e.preventDefault(); go(id); });
  }
  let tick = false;
  window.addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(() => { tick = false; update(); }); } }, { passive: true });
  update();
}
