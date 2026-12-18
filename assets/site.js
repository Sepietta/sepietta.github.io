// The squid clip plays on its own. People who ask their system for reduced
// motion get the still frame, and a click on it starts or stops the clip.
(function () {
  var clip = document.querySelector('.porthole video');
  if (clip) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      clip.removeAttribute('autoplay');
      clip.pause();
    }
    clip.addEventListener('click', function () {
      if (clip.paused) { clip.play(); } else { clip.pause(); }
    });
  }
  var printButton = document.querySelector('[data-print]');
  if (printButton) {
    printButton.addEventListener('click', function () { window.print(); });
  }
})();
