(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const PHONE = document.body.dataset.wa;

  /* header + mobile bar on scroll */
  const header = $('.header');
  const mbar = $('.mbar');
  const onScroll = () => {
    const y = scrollY;
    header.classList.toggle('is-scrolled', y > 40);
    if (mbar) mbar.classList.toggle('is-on', y > innerHeight * 0.6);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* snowflakes in the climate hero panel */
  const flakes = $('.flakes');
  if (flakes && !reduced) {
    for (let i = 0; i < 28; i++) {
      const s = document.createElement('span');
      const size = 2 + Math.random() * 4;
      s.style.cssText = `left:${Math.random() * 100}%;width:${size}px;height:${size}px;` +
        `animation-duration:${8 + Math.random() * 10}s;animation-delay:${-Math.random() * 18}s;` +
        `--dx:${(Math.random() * 80 - 40).toFixed(0)}px;opacity:${(0.3 + Math.random() * 0.6).toFixed(2)}`;
      flakes.appendChild(s);
    }
  }

  /* reveal on scroll */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach((el) => io.observe(el));

  /* pointer glow on cards */
  $$('.card').forEach((c) => c.addEventListener('pointermove', (e) => {
    const r = c.getBoundingClientRect();
    c.style.setProperty('--mx', `${e.clientX - r.left}px`);
    c.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  /* thermostat (cool / heat) */
  const thermo = $('.thermo');
  if (thermo) {
    const temp = $('.dial__temp b', thermo);
    const mode = $('.dial__mode', thermo);
    const arc = $('.dial .value', thermo);
    let cur = +temp.textContent, timer;
    const setMode = (heat) => {
      thermo.classList.toggle('is-heat', heat);
      $$('.toggle button', thermo).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.mode === (heat ? 'heat' : 'cool'))));
      mode.textContent = heat ? thermo.dataset.heat : thermo.dataset.cool;
      const target = heat ? 24 : 21;
      arc.style.strokeDasharray = `${heat ? 360 : 230} 628`;
      clearInterval(timer);
      timer = setInterval(() => {
        if (cur === target) return clearInterval(timer);
        cur += cur < target ? 1 : -1;
        temp.textContent = cur;
      }, reduced ? 0 : 160);
    };
    $$('.toggle button', thermo).forEach((b) => b.addEventListener('click', () => { setMode(b.dataset.mode === 'heat'); thermo.dataset.touched = '1'; }));
    // gentle auto demo until the user interacts
    if (!reduced) {
      let heat = false;
      const auto = setInterval(() => {
        if (thermo.dataset.touched) return clearInterval(auto);
        const r = thermo.getBoundingClientRect();
        if (r.top < innerHeight && r.bottom > 0) { heat = !heat; setMode(heat); }
      }, 4200);
    }
  }

  /* gallery: filters, "show more", lightbox */
  const gal = $('.masonry');
  if (gal) {
    const figs = $$('figure', gal);
    const moreBtn = $('.gallery__more button');
    const LIMIT = 12;
    let filter = 'all', expanded = false;
    const visible = () => figs.filter((f) => !f.classList.contains('is-hidden'));
    const apply = () => {
      let n = 0;
      figs.forEach((f) => {
        const match = filter === 'all' || f.dataset.cat === filter;
        const show = match && (expanded || n < LIMIT);
        if (match) n++;
        f.classList.toggle('is-hidden', !show);
      });
      if (moreBtn) moreBtn.parentElement.style.display = !expanded && n > LIMIT ? '' : 'none';
    };
    $$('.filters button').forEach((b) => b.addEventListener('click', () => {
      filter = b.dataset.filter;
      $$('.filters button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      apply();
    }));
    if (moreBtn) moreBtn.addEventListener('click', () => { expanded = true; apply(); });
    apply();

    const lb = $('.lightbox');
    const lbImg = $('img', lb);
    const lbCount = $('.lb-count', lb);
    let idx = 0, list = [];
    const show = (i) => {
      idx = (i + list.length) % list.length;
      const f = list[idx];
      lbImg.src = f.dataset.full;
      lbImg.alt = $('img', f).alt;
      lbCount.textContent = `${idx + 1} / ${list.length}`;
    };
    const open = (f) => {
      list = figs.filter((x) => filter === 'all' || x.dataset.cat === filter);
      show(list.indexOf(f));
      lb.classList.add('is-open');
      document.body.style.overflow = 'hidden';
      $('.lb-close', lb).focus();
    };
    const close = () => { lb.classList.remove('is-open'); document.body.style.overflow = ''; };
    figs.forEach((f) => {
      f.addEventListener('click', () => open(f));
      f.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(f); } });
    });
    $('.lb-close', lb).addEventListener('click', close);
    $('.lb-prev', lb).addEventListener('click', () => show(idx - 1));
    $('.lb-next', lb).addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
    addEventListener('keydown', (e) => {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
    let sx = null;
    lb.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', (e) => {
      if (sx === null) return;
      const dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
      sx = null;
    });
  }

  /* contact form -> WhatsApp */
  const form = $('#quote');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const d = new FormData(form);
      const svc = form.querySelector('input[name="svc"]:checked');
      const lines = [
        form.dataset.hello,
        d.get('name') ? `${form.dataset.lname}: ${d.get('name')}` : '',
        svc ? `${form.dataset.lsvc}: ${svc.dataset.label}` : '',
        d.get('where') ? `${form.dataset.lwhere}: ${d.get('where')}` : '',
        d.get('msg') ? `\n${d.get('msg')}` : '',
      ].filter(Boolean);
      window.open(`https://wa.me/${PHONE}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
    });
  }

  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
