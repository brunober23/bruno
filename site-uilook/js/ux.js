/* UiLook — página UX design: interações e animações próprias (usa GSAP/ScrollTrigger já carregados). */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;
  var hasGsap = !!(window.gsap && window.ScrollTrigger);
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Hero: camadas acompanham o cursor (profundidade) ---------- */
  var art = $('#ux-art');
  if (art && hasGsap && !reduce && fine) {
    var layers = $$('[data-depth]', art).map(function (el) {
      var d = parseFloat(el.dataset.depth);
      return { d: d, x: gsap.quickTo(el, 'x', { duration: 0.8, ease: 'power3.out' }), y: gsap.quickTo(el, 'y', { duration: 0.8, ease: 'power3.out' }) };
    });
    var hero = art.closest('section');
    hero.addEventListener('pointermove', function (e) {
      var r = art.getBoundingClientRect();
      var nx = (e.clientX - (r.left + r.width / 2)) / r.width, ny = (e.clientY - (r.top + r.height / 2)) / r.height;
      layers.forEach(function (l) { l.x(nx * 22 * l.d); l.y(ny * 18 * l.d); });
    });
    hero.addEventListener('pointerleave', function () { layers.forEach(function (l) { l.x(0); l.y(0); }); });
  }
  if (art && hasGsap && !reduce) {
    gsap.from($$('.float-card, .float-chip', art), { y: 40, opacity: 0, scale: 0.92, duration: 1, ease: 'back.out(1.6)', stagger: 0.15, delay: 0.6 });
  }

  /* ---------- UX x UI: troca a tela entre wireframe e interface ---------- */
  var box = $('.uxui');
  if (box) {
    var stage = $('.uxui-stage', box), btns = $$('.ms-btn', box), auto = null, userTouched = false;
    var setView = function (v) {
      stage.setAttribute('data-view', v);
      box.setAttribute('data-active', v);
      btns.forEach(function (b) { b.setAttribute('aria-selected', String(b.dataset.view === v)); });
    };
    btns.forEach(function (b) {
      b.addEventListener('click', function () { userTouched = true; clearInterval(auto); setView(b.dataset.view); });
    });
    if (!reduce && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        if (es[0].isIntersecting && !userTouched) {
          clearInterval(auto);
          auto = setInterval(function () { setView(stage.getAttribute('data-view') === 'ux' ? 'ui' : 'ux'); }, 3200);
        } else { clearInterval(auto); }
      }, { threshold: 0.4 }).observe(box);
    }
  }

  /* ---------- Cartões de sinais: brilho segue o cursor ---------- */
  if (fine) {
    $$('[data-glow]').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--gx', (e.clientX - r.left) + 'px');
        c.style.setProperty('--gy', (e.clientY - r.top) + 'px');
      });
    });
  }

  /* ---------- Inclinação 3D nos cartões de formato ---------- */
  if (fine && !reduce) {
    $$('[data-tilt]').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        // usa as propriedades rotate/translate (e não transform) para não brigar com as animações de entrada do GSAP
        var rx = -y * 6, ry = x * 8, ang = Math.sqrt(rx * rx + ry * ry);
        c.style.rotate = ang < 0.01 ? '0deg' : (rx / ang).toFixed(3) + ' ' + (ry / ang).toFixed(3) + ' 0 ' + ang.toFixed(2) + 'deg';
        c.style.translate = '0 -4px';
      });
      c.addEventListener('pointerleave', function () { c.style.rotate = ''; c.style.translate = ''; });
    });
    // botões magnéticos
    $$('.btn, .btn-outline').forEach(function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.translate = (((e.clientX - r.left) / r.width - 0.5) * 10).toFixed(1) + 'px ' + (((e.clientY - r.top) / r.height - 0.5) * 8).toFixed(1) + 'px';
      });
      b.addEventListener('pointerleave', function () { b.style.translate = '0 0'; });
    });
  }

  /* ---------- Palcos de entrega: ativam ao entrar na tela ---------- */
  var stages = $$('.ux-stages .stage');
  if (reduce || !('IntersectionObserver' in window)) { stages.forEach(function (s) { s.classList.add('is-on'); }); }
  else {
    var sio = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-on'); sio.unobserve(en.target); } });
    }, { threshold: 0.35 });
    stages.forEach(function (s) { sio.observe(s); });
  }

  if (!hasGsap || reduce) {
    $$('.pstep').forEach(function (p) { p.classList.add('is-on'); });
    return;
  }

  /* ---------- Curva da jornada desenhada com a rolagem ---------- */
  var line = $('.emo-line');
  if (line) {
    var len = line.getTotalLength();
    gsap.set(line, { strokeDasharray: len, strokeDashoffset: len });
    var emoTl = gsap.timeline({ scrollTrigger: { trigger: line.closest('.stage'), start: 'top 80%', end: 'center 45%', scrub: 0.8 } });
    emoTl.to(line, { strokeDashoffset: 0, ease: 'none' })
      .from('.emo-pt', { scale: 0, ease: 'back.out(2)', stagger: 0.18, duration: 0.25 }, 0.05)
      .from('.emo-labels span', { y: 12, opacity: 0, stagger: 0.15, duration: 0.25 }, 0.1);
  }

  /* ---------- Processo: linha que enche e etapas que acendem ---------- */
  var list = $('.proc-list');
  if (list) {
    var steps = $$('.pstep', list), num = $('.pm-num'), bar = $('.pm-track i');
    ScrollTrigger.create({
      trigger: list, start: 'top 65%', end: 'bottom 65%', scrub: true,
      onUpdate: function (s) {
        list.style.setProperty('--fill', (s.progress * 100).toFixed(1) + '%');
        if (bar) bar.style.transform = 'scaleX(' + s.progress.toFixed(3) + ')';
      }
    });
    steps.forEach(function (st, i) {
      ScrollTrigger.create({
        trigger: st, start: 'top 65%',
        onEnter: function () { st.classList.add('is-on'); if (num) num.textContent = ('0' + (i + 1)).slice(-2); },
        onLeaveBack: function () { st.classList.remove('is-on'); if (num) num.textContent = ('0' + Math.max(1, i)).slice(-2); }
      });
      gsap.from(st.querySelector('div'), { x: 30, opacity: 0, duration: 0.8, ease: 'power3.out', scrollTrigger: { trigger: st, start: 'top 85%', once: true } });
    });
  }

  /* ---------- Resultados: cartões sobem em leque ---------- */
  gsap.from('.out', { y: 60, rotate: function (i) { return [-3, 2, -2, 3][i % 4]; }, opacity: 0, duration: 1, ease: 'power3.out', stagger: 0.1, scrollTrigger: { trigger: '.out-grid', start: 'top 85%', once: true } });

  /* ---------- Hero: foto com leve zoom ao rolar ---------- */
  var photo = $('.ux-photo img');
  if (photo) gsap.fromTo(photo, { scale: 1.08 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: '.ux-hero', start: 'top top', end: 'bottom top', scrub: true } });
})();
