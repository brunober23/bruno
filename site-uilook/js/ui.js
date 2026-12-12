/* UiLook — página UI design: comparador antes/depois e animações próprias. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasGsap = !!(window.gsap && window.ScrollTrigger);
  var $ = function (s, c) { return (c || document).querySelector(s); };

  /* ---------- Antes x depois: arrastar, teclado e varredura automática ---------- */
  var frame = $('.cmp-frame');
  if (frame) {
    var box = frame.closest('.compare'), range = $('.cmp-range', frame);
    var raf = null, touched = false, dragging = false, startX = 0, startY = 0;
    var set = function (p) {
      p = Math.max(0, Math.min(100, p));
      frame.style.setProperty('--pos', p.toFixed(2) + '%');
      range.value = Math.round(p);
    };
    var fromX = function (x) { var r = frame.getBoundingClientRect(); return (x - r.left) / r.width * 100; };
    var stopAuto = function () {
      if (raf) cancelAnimationFrame(raf);
      raf = null; touched = true; box.classList.add('is-touched');
    };
    frame.addEventListener('pointerdown', function (e) {
      startX = e.clientX; startY = e.clientY;
      if (e.pointerType === 'mouse') { stopAuto(); dragging = true; set(fromX(e.clientX)); }
      else dragging = 'maybe';
      try { frame.setPointerCapture(e.pointerId); } catch (err) {}
    });
    frame.addEventListener('pointermove', function (e) {
      if (dragging === 'maybe') {
        var dx = Math.abs(e.clientX - startX), dy = Math.abs(e.clientY - startY);
        if (dx > 6 && dx > dy) { stopAuto(); dragging = true; }
        else if (dy > 8) { dragging = false; }
      }
      if (dragging === true) set(fromX(e.clientX));
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (ev) {
      frame.addEventListener(ev, function (e) {
        if (dragging === 'maybe' && ev === 'pointerup') { stopAuto(); set(fromX(e.clientX)); }
        dragging = false;
      });
    });
    range.addEventListener('input', function () { stopAuto(); set(+range.value); });
    if (!reduce && 'IntersectionObserver' in window) {
      var t0 = null;
      var loop = function (t) {
        if (t0 === null) t0 = t;
        set(50 + 30 * Math.sin((t - t0) / 1100));
        raf = requestAnimationFrame(loop);
      };
      new IntersectionObserver(function (es) {
        if (touched) return;
        if (es[0].isIntersecting) { if (!raf) { t0 = null; raf = requestAnimationFrame(loop); } }
        else if (raf) { cancelAnimationFrame(raf); raf = null; }
      }, { threshold: 0.4 }).observe(frame);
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
    drift('.final', '.st-visual', 28, -28);
    drift('.mood', '.st-visual', -14, 14);
    drift('.proto', '.st-proto', 34, -34);
    drift('.morph-wrap', '.st-resp', 18, -18);
  }

  /* ---------- Comparador entra girando levemente ---------- */
  if (frame) {
    gsap.from(frame, { rotate: -2.5, y: 40, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: frame, start: 'top 85%', once: true } });
  }
})();
