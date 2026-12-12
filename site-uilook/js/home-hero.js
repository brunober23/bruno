/* UiLook — hero da home: três modos (UX, UI e IA) que se revezam, um cursor guiado que demonstra cada serviço
   e micro interações que a pessoa também pode usar (resolver o atrito, trocar cor e raio, enviar a pergunta). */
(function () {
  'use strict';
  /* luz que segue o mouse nos cartões de benefício (igual aos sinais da página de UI) */
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    Array.prototype.slice.call(document.querySelectorAll('[data-glow]')).forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--gx', (e.clientX - r.left) + 'px');
        c.style.setProperty('--gy', (e.clientY - r.top) + 'px');
      });
    });
  }

  var hx = document.getElementById('hx');
  if (!hx) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s) { return hx.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(hx.querySelectorAll(s)); };
  var MODES = ['ux', 'ui', 'ia'], DUR = 7000;
  var stage = $('.hx-stage'), photo = $('.hx-photo'), imgs = $$('.hx-img'), cur = $('.hx-cur');
  var tabsBox = $('.hx-tabs'), tabs = $$('.hx-tab'), thumb = $('.hx-thumb');
  var mode = hx.getAttribute('data-mode') || 'ux';
  var token = 0, userIn = false, hover = false, focusIn = false, inView = true;
  hx.style.setProperty('--dur', DUR + 'ms');

  var sleep = function (ms, t) { return new Promise(function (res, rej) { setTimeout(function () { t === token ? res() : rej(0); }, ms); }); };
  var shown = function (el) { return el && el.getClientRects().length > 0; };

  /* ---------- seletor: pílula que desliza até o modo ativo ---------- */
  function placeThumb() {
    var b = tabs[MODES.indexOf(mode)];
    thumb.style.width = b.offsetWidth + 'px';
    thumb.style.translate = b.offsetLeft + 'px 0';
  }
  tabsBox.classList.add('no-tr'); placeThumb();
  requestAnimationFrame(function () { requestAnimationFrame(function () { tabsBox.classList.remove('no-tr'); }); });
  window.addEventListener('resize', placeThumb);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(placeThumb);

  /* ---------- UI: cor e raio compartilhados pelo botão e pela tela do app ---------- */
  var sws = $$('.sw'), slider = $('.cp-slider'), val = $('.cp-val'), cpBtn = $('.cp-btn');
  function setK(k) {
    k = Math.max(0, Math.min(1, k));
    var r = Math.round(2 + k * 22);
    hx.style.setProperty('--k', k.toFixed(3));
    hx.style.setProperty('--rad', r + 'px');
    val.textContent = r + 'px';
    return k;
  }
  var kNow = setK(0.27);
  function setAcc(sw) {
    sws.forEach(function (s) { s.classList.toggle('is-on', s === sw); });
    hx.style.setProperty('--acc', sw.getAttribute('data-c'));
    pulse(cpBtn);
  }
  function pulse(el) { el.classList.remove('is-pulse'); void el.offsetWidth; el.classList.add('is-pulse'); }

  /* ---------- IA: pergunta e resposta ---------- */
  var Q = 'Quais clientes posso reativar?';
  var A = 'Encontrei clientes sem compra há 30 dias. Sugiro enviar um cupom de retorno para eles.';
  var chMe = $('.ch-me'), chAi = $('.ch-ai'), chAns = $('.ch-ans'), chTxt = $('.ch-txt'), chSend = $('.ch-send');
  async function ask(t) {
    chMe.textContent = Q; chTxt.textContent = '';
    chMe.classList.add('is-on');
    chAns.textContent = ''; chAi.classList.remove('is-on');
    await sleep(reduce ? 0 : 380, t);
    chAi.classList.add('is-on', 'is-think');
    await sleep(reduce ? 0 : 950, t);
    chAi.classList.remove('is-think');
    var w = A.split(' ');
    for (var i = 1; i <= w.length; i++) { chAns.textContent = w.slice(0, i).join(' '); if (!reduce) await sleep(55 + Math.random() * 45, t); }
  }

  /* ---------- estado inicial de cada modo ---------- */
  function reset(m) {
    if (m === 'ux') hx.classList.remove('is-fixed');
    if (m === 'ui') { setAcc(sws[0]); kNow = setK(0.27); }
    if (m === 'ia') { chMe.classList.remove('is-on'); chAi.classList.remove('is-on', 'is-think'); chAns.textContent = ''; chTxt.textContent = ''; }
  }

  /* ---------- troca de modo: a nova foto se abre em círculo a partir da aba ---------- */
  function setMode(m) {
    if (m === mode) return;
    var prev = mode; mode = m;
    var tab = tabs[MODES.indexOf(m)], pr = photo.getBoundingClientRect(), tr = tab.getBoundingClientRect();
    if (pr.width) {
      photo.style.setProperty('--ox', ((tr.left + tr.width / 2 - pr.left) / pr.width * 100).toFixed(1) + '%');
      photo.style.setProperty('--oy', ((tr.top - pr.top) / pr.height * 100).toFixed(1) + '%');
    }
    imgs.forEach(function (im) { im.classList.remove('is-on', 'is-prev'); if (im.getAttribute('data-m') === prev) im.classList.add('is-prev'); });
    void photo.offsetWidth;
    imgs.forEach(function (im) { if (im.getAttribute('data-m') === m) im.classList.add('is-on'); });
    hx.setAttribute('data-prev', prev);
    hx.setAttribute('data-mode', m);
    tabs.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-m') === m)); });
    placeThumb();
    reset(m);
    play(m);
  }
  function next() { setMode(MODES[(MODES.indexOf(mode) + 1) % MODES.length]); }

  tabs.forEach(function (b, i) {
    b.addEventListener('click', function () { setMode(b.getAttribute('data-m')); });
    b.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      var nb = tabs[(i + d + tabs.length) % tabs.length];
      nb.focus(); setMode(nb.getAttribute('data-m'));
    });
  });

  /* ---------- autoplay: a barra de progresso da aba ativa é o relógio ---------- */
  if (!reduce) {
    hx.classList.add('is-auto');
    $$('.hx-prog i').forEach(function (bar) {
      bar.addEventListener('animationend', function () { if (bar.closest('.hx-tab').getAttribute('aria-pressed') === 'true') next(); });
    });
  }
  function syncPause() { hx.classList.toggle('is-paused', hover || focusIn || !inView || document.hidden); }
  hx.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hover = true; syncPause(); } });
  hx.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') { hover = false; syncPause(); } });
  hx.addEventListener('focusin', function () { focusIn = true; syncPause(); });
  hx.addEventListener('focusout', function (e) { if (!hx.contains(e.relatedTarget)) { focusIn = false; syncPause(); } });
  document.addEventListener('visibilitychange', syncPause);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { inView = es[0].isIntersecting; syncPause(); }, { threshold: 0.2 }).observe(hx);

  /* ---------- cursor guiado: anda em curva, clica e arrasta ---------- */
  var cx = null, cy = null, anim = null, hideT = null;
  function xy(el, ax, ay) {
    var s = stage.getBoundingClientRect(), r = el.getBoundingClientRect();
    return [r.left - s.left + r.width * (ax == null ? 0.5 : ax), r.top - s.top + r.height * (ay == null ? 0.5 : ay)];
  }
  function place(x, y) { cx = x; cy = y; cur.style.translate = x + 'px ' + y + 'px'; }
  function showCur() { clearTimeout(hideT); cur.classList.add('is-on'); }
  function hideCur(ms) { clearTimeout(hideT); hideT = setTimeout(function () { cur.classList.remove('is-on'); }, ms || 0); }
  function moveTo(p, t) {
    return new Promise(function (res, rej) {
      if (anim) {
        var cs = getComputedStyle(cur).translate.split(' ');
        cx = parseFloat(cs[0]) || 0; cy = parseFloat(cs[1]) || 0;
        anim.onfinish = null; anim.cancel(); anim = null;
      }
      if (cx === null) place(p[0] + 70, p[1] + 90);
      showCur();
      var x0 = cx, y0 = cy, dx = p[0] - x0, dy = p[1] - y0, dist = Math.sqrt(dx * dx + dy * dy) || 1;
      var bend = Math.min(56, dist * 0.2), mx = x0 + dx / 2 - dy / dist * bend, my = y0 + dy / 2 + dx / dist * bend, frames = [];
      for (var i = 0; i <= 18; i++) {
        var u = i / 18, a = (1 - u) * (1 - u), b = 2 * (1 - u) * u, c = u * u;
        frames.push({ translate: (a * x0 + b * mx + c * p[0]).toFixed(1) + 'px ' + (a * y0 + b * my + c * p[1]).toFixed(1) + 'px' });
      }
      anim = cur.animate(frames, { duration: Math.max(520, Math.min(1150, dist * 2.4)), easing: 'cubic-bezier(.55,0,.2,1)', fill: 'forwards' });
      anim.onfinish = function () { var a2 = anim; anim = null; place(p[0], p[1]); if (a2) a2.cancel(); t === token ? res() : rej(0); };
    });
  }
  async function click(t) {
    cur.classList.add('is-down');
    cur.classList.remove('is-click'); void cur.offsetWidth; cur.classList.add('is-click');
    await sleep(150, t);
    cur.classList.remove('is-down');
  }
  function drag(k0, k1, ms, t) {
    return new Promise(function (res, rej) {
      var t0 = performance.now();
      (function step(now) {
        if (t !== token) return rej(0);
        var p = Math.min(1, (now - t0) / ms), e = p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
        kNow = setK(k0 + (k1 - k0) * e);
        var q = xy($('.cp-knob')); place(q[0], q[1]);
        if (p < 1) requestAnimationFrame(step); else res();
      })(t0);
    });
  }

  /* ---------- roteiro de cada modo ---------- */
  var scripts = {
    ux: async function (t) {
      await sleep(1500, t);
      var n3 = $('.jr-n.n3 b');
      await moveTo(xy(n3, 0.55, 0.6), t); await sleep(220, t); await click(t);
      hx.classList.add('is-fixed');
      await sleep(1000, t);
      var cta = $('.wf-cta');
      if (shown(cta)) { await moveTo(xy(cta, 0.62, 0.6), t); await sleep(200, t); await click(t); pulse(cta); }
    },
    ui: async function (t) {
      await sleep(700, t);
      await moveTo(xy(sws[1]), t); await sleep(180, t); await click(t); setAcc(sws[1]);
      await sleep(650, t);
      await moveTo(xy($('.cp-knob')), t);
      cur.classList.add('is-down'); slider.classList.add('is-drag');
      try { await drag(kNow, 0.86, 1000, t); } finally { cur.classList.remove('is-down'); slider.classList.remove('is-drag'); }
      await sleep(500, t);
      await moveTo(xy(sws[2]), t); await sleep(180, t); await click(t); setAcc(sws[2]);
    },
    ia: async function (t) {
      await sleep(500, t);
      moveTo(xy($('.ch-in'), 0.32, 0.6), t).catch(function () {});
      for (var i = 1; i <= Q.length; i++) { chTxt.textContent = Q.slice(0, i); await sleep(34 + Math.random() * 34, t); }
      await moveTo(xy(chSend), t); await sleep(160, t); await click(t);
      chSend.classList.add('is-press'); setTimeout(function () { chSend.classList.remove('is-press'); }, 180);
      await ask(t);
    }
  };
  async function play(m, delay) {
    var t = ++token;
    if (reduce || userIn) return;
    try { await sleep(delay || 0, t); await scripts[m](t); hideCur(1400); } catch (e) { /* roteiro interrompido */ }
  }

  /* ---------- a pessoa assume: o cursor guiado sai e as peças respondem ao toque ---------- */
  stage.addEventListener('pointerenter', function (e) {
    if (e.pointerType !== 'mouse') return;
    userIn = true; token++; hideCur(0); hx.classList.add('is-hover');
    if (anim) { anim.onfinish = null; anim.cancel(); anim = null; }
    slider.classList.remove('is-drag'); cur.classList.remove('is-down');
  });
  stage.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') { userIn = false; hx.classList.remove('is-hover'); } });
  $('[data-hx="fix"]').addEventListener('click', function () { hx.classList.toggle('is-fixed'); });
  sws.forEach(function (s) { s.addEventListener('click', function () { setAcc(s); }); });
  chSend.addEventListener('click', function () {
    var t = ++token; hideCur(0);
    chSend.classList.add('is-press'); setTimeout(function () { chSend.classList.remove('is-press'); }, 180);
    ask(t).catch(function () {});
  });
  slider.addEventListener('pointerdown', function (e) {
    token++; hideCur(0);
    slider.setPointerCapture(e.pointerId); slider.classList.add('is-drag');
    var r = slider.getBoundingClientRect();
    var mv = function (ev) { kNow = setK((ev.clientX - r.left) / r.width); };
    var up = function () { slider.classList.remove('is-drag'); slider.removeEventListener('pointermove', mv); slider.removeEventListener('pointerup', up); slider.removeEventListener('pointercancel', up); };
    mv(e);
    slider.addEventListener('pointermove', mv); slider.addEventListener('pointerup', up); slider.addEventListener('pointercancel', up);
  });

  /* ---------- profundidade: camadas seguem o mouse com inércia; luz acompanha o ponteiro ---------- */
  if (fine && !reduce) {
    var hero = hx.closest('.hero') || hx, tx = 0, ty = 0, px = 0, py = 0, running = false;
    var loop = function () {
      px += (tx - px) * 0.075; py += (ty - py) * 0.075;
      hx.style.setProperty('--px', px.toFixed(4)); hx.style.setProperty('--py', py.toFixed(4));
      if (Math.abs(tx - px) + Math.abs(ty - py) > 0.002) requestAnimationFrame(loop); else running = false;
    };
    var kick = function () { if (!running) { running = true; requestAnimationFrame(loop); } };
    hero.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var r = stage.getBoundingClientRect();
      tx = Math.max(-1.2, Math.min(1.2, (e.clientX - r.left - r.width / 2) / (r.width / 2)));
      ty = Math.max(-1.2, Math.min(1.2, (e.clientY - r.top - r.height / 2) / (r.height / 2)));
      stage.style.setProperty('--mx', (e.clientX - r.left) + 'px'); stage.style.setProperty('--my', (e.clientY - r.top) + 'px');
      kick();
    });
    hero.addEventListener('pointerleave', function () { tx = 0; ty = 0; kick(); });

    // botões magnéticos no texto do hero
    Array.prototype.slice.call(hero.querySelectorAll('.btn')).forEach(function (b) {
      b.addEventListener('pointermove', function (e) {
        if (e.pointerType !== 'mouse') return;
        var r = b.getBoundingClientRect();
        b.style.translate = ((e.clientX - r.left - r.width / 2) * 0.22).toFixed(1) + 'px ' + ((e.clientY - r.top - r.height / 2) * 0.32).toFixed(1) + 'px';
      });
      b.addEventListener('pointerleave', function () { b.style.translate = ''; });
    });
  }

  /* primeiro roteiro começa depois da abertura da página */
  play(mode, 1100);
})();
