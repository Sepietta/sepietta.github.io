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

// Copy-email buttons. They copy the address and say so; they never open a mail program.
(function () {
  function fallbackCopy(text) {
    var area = document.createElement('textarea');
    area.value = text;
    area.setAttribute('readonly', '');
    area.style.position = 'fixed';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(area);
    return ok;
  }
  function flash(button, text) {
    var original = button.getAttribute('data-label') || button.textContent;
    button.setAttribute('data-label', original);
    button.textContent = text;
    window.setTimeout(function () { button.textContent = original; }, 2200);
  }
  Array.prototype.forEach.call(document.querySelectorAll('.copy-mail'), function (button) {
    button.addEventListener('click', function () {
      var address = button.getAttribute('data-copy');
      var done = button.getAttribute('data-done');
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(address).then(
          function () { flash(button, done); },
          function () { flash(button, fallbackCopy(address) ? done : address); }
        );
      } else {
        flash(button, fallbackCopy(address) ? done : address);
      }
    });
  });
})();
