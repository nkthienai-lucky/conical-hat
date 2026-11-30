(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // menu mobile
  const btn = $('.menu-btn'), menu = $('#menu');
  btn.addEventListener('click', () => btn.setAttribute('aria-expanded', menu.classList.toggle('open')));
  menu.addEventListener('click', e => { if (e.target.tagName === 'A') { menu.classList.remove('open'); btn.setAttribute('aria-expanded', false); } });

  // lọc sản phẩm
  const chips = $$('.chip'), cards = $$('.pcard');
  const filter = f => {
    chips.forEach(x => x.setAttribute('aria-pressed', x.dataset.f === f));
    cards.forEach(p => p.hidden = f !== 'all' && p.dataset.cat !== f);
  };
  chips.forEach(c => c.addEventListener('click', () => filter(c.dataset.f)));
  $$('[data-go]').forEach(b => b.addEventListener('click', () => {
    filter(b.dataset.go); $('#san-pham').scrollIntoView({behavior: 'smooth'});
  }));

  // sao chép nội dung hỏi mua trước khi mở Zalo (link web Zalo không điền sẵn tin nhắn)
  const toast = $('#toast'); let tt;
  const say = m => { toast.textContent = m; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 4000); };
  const copyMsg = name => {
    const msg = 'Mình muốn hỏi mua: ' + name;
    try { navigator.clipboard.writeText(msg).then(() => say('Đã sao chép "' + msg + '". Dán vào Zalo để gửi.'), () => {}); } catch (e) {}
  };
  $$('[data-product]').forEach(a => a.addEventListener('click', () => copyMsg(a.dataset.product)));

  // xem nhanh sản phẩm
  const qv = $('#qv');
  $$('[data-qv]').forEach(b => b.addEventListener('click', () => {
    const d = JSON.parse(b.dataset.qv);
    const img = $('#qv-img'); img.src = d.img; img.alt = d.name; img.width = d.w; img.height = d.h;
    $('#qv-name').textContent = d.name;
    $('#qv-price').innerHTML = '<small>Giá tham khảo</small> ' + d.price;
    $('#qv-desc').textContent = d.desc;
    const dl = $('#qv-specs'); dl.textContent = '';
    d.specs.forEach(([k, v]) => { const t = document.createElement('dt'), x = document.createElement('dd'); t.textContent = k; x.textContent = v; dl.append(t, x); });
    $('#qv-zalo').dataset.product = d.name;
    qv.showModal();
  }));
  $('#qv-zalo').addEventListener('click', e => copyMsg(e.currentTarget.dataset.product));
  $('.qv-x').addEventListener('click', () => qv.close());
  qv.addEventListener('click', e => { if (e.target === qv) qv.close(); });

  // tab các bước làm nón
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

  // hiện dần khi cuộn
  const items = $$('.section .wrap > *, .opts li, .order li, .trust ul, .cats ul');
  items.forEach(el => el.classList.add('rv'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('show'); io.unobserve(e.target); } }), {threshold: .08});
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('show'));

  $('#y').textContent = new Date().getFullYear();
})();
