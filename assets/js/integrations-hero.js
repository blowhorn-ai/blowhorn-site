// Integrations hero: lazy, silent motion that respects reduced motion.
(function () {
  var hero = document.querySelector('[data-integrations-hero]');
  if (!hero) return;
  var video = hero.querySelector('[data-integrations-video]');
  var button = hero.querySelector('[data-integrations-motion]');
  var motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var visible = false;
  var paused = false;
  var loaded = false;

  function load() {
    if (loaded) return;
    loaded = true;
    [[video.dataset.webm, 'video/webm'], [video.dataset.mp4, 'video/mp4']].forEach(function (item) {
      var source = document.createElement('source');
      source.src = item[0];
      source.type = item[1];
      video.appendChild(source);
    });
    video.load();
  }

  function sync() {
    var reduced = motion.matches;
    hero.classList.toggle('is-paused', paused || reduced || !visible || document.hidden);
    button.hidden = reduced;
    button.textContent = paused ? 'Play animation' : 'Pause animation';
    button.setAttribute('aria-pressed', paused ? 'true' : 'false');
    if (!reduced && visible && !paused && !document.hidden) {
      load();
      video.muted = true;
      var p = video.play();
      if (p && p.catch) p.catch(function () {});
    } else {
      video.pause();
    }
    if (reduced) video.classList.remove('is-playing');
  }

  video.addEventListener('playing', function () {
    if (!motion.matches) video.classList.add('is-playing');
  });
  button.addEventListener('click', function () {
    paused = !paused;
    sync();
  });
  if (motion.addEventListener) motion.addEventListener('change', sync);
  else if (motion.addListener) motion.addListener(sync);
  document.addEventListener('visibilitychange', sync);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting;
      sync();
    }, { threshold: 0.1 }).observe(hero);
  } else {
    visible = true;
  }
  sync();
})();
