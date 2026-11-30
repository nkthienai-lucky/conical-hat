(() => {
  // mobile menu
  const btn = document.querySelector('.menu-btn'), menu = document.getElementById('menu');
  btn.addEventListener('click', () => {
    const o = menu.classList.toggle('open'); btn.setAttribute('aria-expanded', o);
  });
  menu.addEventListener('click', e => { if (e.target.tagName === 'A') { menu.classList.remove('open'); btn.setAttribute('aria-expanded', false); } });

  // accessible tabs
  const tabs = [...document.querySelectorAll('[role=tab]')];
  const select = i => tabs.forEach((t, k) => {
    const on = k === i;
    t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    if (on) t.focus({preventScroll:true});
  });
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(i));
    t.addEventListener('keydown', e => {
      const k = {ArrowRight:1, ArrowLeft:-1}[e.key];
      if (k) { e.preventDefault(); select((i + k + tabs.length) % tabs.length); }
      if (e.key === 'Home') select(0);
      if (e.key === 'End') select(tabs.length - 1);
    });
  });

  // scroll reveal
  const items = document.querySelectorAll('.section .wrap > *, .stats div, .card, .closing > *');
  items.forEach(el => el.classList.add('rv'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('show'); io.unobserve(e.target); } }), {threshold:.12});
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('show'));

  document.getElementById('y').textContent = new Date().getFullYear();
})();
