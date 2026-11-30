(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // mobile menu
  const btn = $('.menu-btn'), menu = $('#menu');
  btn.addEventListener('click', () => btn.setAttribute('aria-expanded', menu.classList.toggle('open')));
  menu.addEventListener('click', e => { if (e.target.tagName === 'A') { menu.classList.remove('open'); btn.setAttribute('aria-expanded', false); } });

  // product filter
  const chips = $$('.chip'), cards = $$('.pcard');
  chips.forEach(c => c.addEventListener('click', () => {
    chips.forEach(x => x.setAttribute('aria-pressed', x === c));
    cards.forEach(p => p.hidden = c.dataset.f !== 'all' && p.dataset.cat !== c.dataset.f);
  }));

  // copy product name before opening Zalo (Zalo web link can't prefill text)
  const toast = $('#toast'); let tt;
  $$('[data-product]').forEach(a => a.addEventListener('click', () => {
    const msg = 'Mình muốn hỏi mua: ' + a.dataset.product;
    try { navigator.clipboard.writeText(msg).then(() => {
      toast.textContent = 'Đã sao chép: "' + msg + '". Dán vào Zalo để gửi.';
      toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 4000);
    }, () => {}); } catch (e) {}
  }));

  // accessible tabs
  const tabs = $$('[role=tab]');
  const select = i => tabs.forEach((t, k) => {
    const on = k === i;
    t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    if (on) t.focus({preventScroll: true});
  });
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(i));
    t.addEventListener('keydown', e => {
      const k = {ArrowRight: 1, ArrowLeft: -1}[e.key];
      if (k) { e.preventDefault(); select((i + k + tabs.length) % tabs.length); }
      if (e.key === 'Home') select(0);
      if (e.key === 'End') select(tabs.length - 1);
    });
  });

  // scroll reveal
  const items = $$('.section .wrap > *, .why li, .order li, .trust li');
  items.forEach(el => el.classList.add('rv'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('show'); io.unobserve(e.target); } }), {threshold: .1});
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('show'));

  $('#y').textContent = new Date().getFullYear();
})();
