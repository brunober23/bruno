/* UiLook — página Product design com IA: demonstração do assistente e animações próprias. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasGsap = !!(window.gsap && window.ScrollTrigger);
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Demonstração: pergunta -> IA pensando -> resposta digitada ---------- */
  var demo = $('.aidemo');
  if (demo) {
    var btns = $$('.ad-p', demo), chat = $('.ad-chat', demo), live = $('#ad-live');
    var me = $('.ad-msg.me', chat), ai = $('.ad-msg.ai', chat), text = $('.ad-text', ai);
    var run = 0, current = 0, touched = false, autoTimer = null, visible = false;

    var restart = function (el) { el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop'); };
    var ask = function (i, fromUser) {
      var id = ++run, b = btns[i], answer = b.getAttribute('data-a');
      current = i;
      btns.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      me.textContent = b.textContent; restart(me);
      if (fromUser && live) live.textContent = 'Resposta da IA: ' + answer;
      if (reduce) { text.textContent = answer; text.classList.remove('typing'); schedule(); return; }
      text.classList.remove('typing');
      text.innerHTML = '<span class="ad-think"><i></i><i></i><i></i></span>';
      restart(ai);
      setTimeout(function () {
        if (id !== run) return;
        var words = answer.split(' '), n = 0;
        text.textContent = ''; text.classList.add('typing');
        (function step() {
          if (id !== run) return;
          n++;
          text.textContent = words.slice(0, n).join(' ');
          if (n < words.length) setTimeout(step, 45 + Math.random() * 55);
          else { text.classList.remove('typing'); schedule(); }
        })();
      }, 850);
    };
    var schedule = function () {
      clearTimeout(autoTimer);
      if (touched || !visible) return;
      autoTimer = setTimeout(function () { ask((current + 1) % btns.length, false); }, 3200);
    };
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () {
        touched = true; clearTimeout(autoTimer); demo.classList.add('is-touched');
        ask(i, true);
      });
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible && !touched) { clearTimeout(autoTimer); autoTimer = setTimeout(function () { ask((current + 1) % btns.length, false); }, 1800); }
        else clearTimeout(autoTimer);
      }, { threshold: 0.45 }).observe(demo);
    }
  }

  if (!hasGsap || reduce) return;

  /* ---------- Profundidade suave nos palcos ao rolar ---------- */
  var drift = function (sel, trigger, from, to) {
    var el = $(sel);
    if (!el) return;
    gsap.fromTo(el, { y: from }, { y: to, ease: 'none', scrollTrigger: { trigger: trigger, start: 'top bottom', end: 'bottom top', scrub: true } });
  };
  if (window.matchMedia('(min-width: 768px)').matches) {
    drift('.matrix', '.st-consult', 24, -24);
    drift('.pipe', '.st-saas', -16, 16);
    drift('.mrr', '.st-saas', 26, -26);
  }

  /* ---------- Demonstração entra com leve giro ---------- */
  var app = $('.ad-app');
  if (app) gsap.from(app, { rotate: 2.5, y: 40, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: app, start: 'top 85%', once: true } });
})();
