// 움직임: 페이지 전환, 나타나기, 숫자 세기, 마우스 표시, 미리보기, 분류 필터, 목차 표시, 시계
(function () {
  var root = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var body = document.body;

  // 페이지 들어올 때 서서히
  if (!reduce) {
    body.classList.add('entering');
    requestAnimationFrame(function () { requestAnimationFrame(function () { body.classList.remove('entering'); }); });
  }
  window.addEventListener('pageshow', function (e) { if (e.persisted) body.classList.remove('leaving', 'entering'); });

  // 첫 화면 제목 한 줄씩
  var hero = document.querySelector('.hero');
  if (hero) setTimeout(function () { hero.classList.add('ready'); }, 60);

  // 내부 링크로 넘어갈 때 서서히 사라지기
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a || reduce) return;
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#' || a.target === '_blank' || /^(https?:|mailto:)/.test(href) || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    body.classList.add('leaving');
    setTimeout(function () { location.href = a.href; }, 300);
  });

  // 스크롤하면 나타나기 + 숫자 세기
  function countUp(el) {
    var target = el.getAttribute('data-count');
    var n = parseInt(target, 10);
    if (isNaN(n) || reduce) return;
    var pad = target.length, start = null, dur = 900;
    function step(t) {
      if (!start) start = t;
      var k = Math.min(1, (t - start) / dur);
      var v = Math.round(n * (1 - Math.pow(1 - k, 3)));
      el.textContent = String(v).padStart(pad, '0');
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var items = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        en.target.querySelectorAll('[data-count]').forEach(countUp);
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el, i) { el.style.transitionDelay = (i % 2) * 80 + 'ms'; io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // 마우스를 따라오는 "자세히 보기"
  var fine = window.matchMedia && window.matchMedia('(hover: hover)').matches;
  if (fine && !reduce) {
    var cur = document.createElement('div');
    cur.className = 'cursor';
    cur.textContent = '자세히 보기 →';
    body.appendChild(cur);
    var peek = document.createElement('div');
    peek.className = 'peek';
    peek.innerHTML = '<img alt="">';
    body.appendChild(peek);
    var x = 0, y = 0;
    document.addEventListener('mousemove', function (e) {
      x = e.clientX; y = e.clientY;
      cur.style.left = x + 'px'; cur.style.top = y + 'px';
      peek.style.left = x + 'px'; peek.style.top = y + 'px';
    });
    document.querySelectorAll('.card').forEach(function (c) {
      c.addEventListener('mouseenter', function () { cur.classList.add('on'); });
      c.addEventListener('mouseleave', function () { cur.classList.remove('on'); });
    });
    document.querySelectorAll('[data-peek]').forEach(function (r) {
      r.addEventListener('mouseenter', function () { peek.querySelector('img').src = r.getAttribute('data-peek'); peek.classList.add('on'); });
      r.addEventListener('mouseleave', function () { peek.classList.remove('on'); });
    });
  }

  // 분류 필터 (전체 / 백엔드 / 인프라 / 하드웨어)
  var btns = document.querySelectorAll('[data-filter]');
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-filter');
      btns.forEach(function (x) { x.classList.toggle('on', x === b); });
      document.querySelectorAll('.card').forEach(function (c) {
        var show = f === 'all' || (' ' + c.getAttribute('data-kinds') + ' ').indexOf(' ' + f + ' ') >= 0;
        c.classList.toggle('hide', !show);
        if (show) c.classList.add('in');
      });
      var w = document.getElementById('work');
      if (w) w.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  // 상세 페이지 목차: 지금 보는 사례 표시
  var tocLinks = document.querySelectorAll('.toc a');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          tocLinks.forEach(function (a) { a.classList.remove('on'); });
          map[en.target.id].classList.add('on');
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    document.querySelectorAll('.case[id]').forEach(function (s) { io2.observe(s); });
  }

  // 오른쪽 칸 이미지 돌리기
  var reel = document.querySelector('[data-reel]');
  if (reel && !reduce) {
    var slides = reel.querySelectorAll('.slide');
    var nameEl = document.querySelector('[data-reel-name]');
    var countEl = document.querySelector('[data-reel-count]');
    var idx = 0, paused = false;
    reel.addEventListener('mouseenter', function () { paused = true; });
    reel.addEventListener('mouseleave', function () { paused = false; });
    setInterval(function () {
      if (paused || document.hidden || slides.length < 2) return;
      slides[idx].classList.remove('on');
      idx = (idx + 1) % slides.length;
      slides[idx].classList.add('on');
      if (nameEl) nameEl.textContent = slides[idx].getAttribute('data-name');
      if (countEl) countEl.textContent = String(idx + 1).padStart(2, '0') + ' / ' + String(slides.length).padStart(2, '0');
    }, 3800);
  }

  // 서울 시각
  var clock = document.getElementById('clock');
  function tick() {
    try { clock.textContent = '서울 ' + new Date().toLocaleTimeString('ko-KR', { timeZone: 'Asia/Seoul', hour: '2-digit', minute: '2-digit' }); } catch (e) {}
  }
  if (clock) { tick(); setInterval(tick, 30000); }
})();
