(() => {
  const one = selector => document.querySelector(selector);
  const menu = one('.menu'), nav = one('nav');
  const shots = [...document.querySelectorAll('.shot')];
  const screen = one('#screen'), display = one('.display');
  const viewer = one('#viewer'), modal = one('dialog');
  const large = one('.large img'), caption = one('#caption');
  const language = one('.language a');
  const alternate = language.href + (location.protocol === 'file:' ? 'index.html' : '');
  let index = 0;

  function setMenu(open) {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  }
  menu.addEventListener('click', e => {
    const opening = !nav.classList.contains('open');
    setMenu(opening);
    if (opening && e.detail === 0) nav.querySelector('a').focus();
  });
  document.addEventListener('click', e => {
    if (!menu.contains(e.target)) setMenu(false);
  });
  document.addEventListener('focusin', e => {
    if (!one('header').contains(e.target)) setMenu(false);
  });

  function select(n, updateHash = true) {
    index = (n + shots.length) % shots.length;
    const shot = shots[index];
    shots.forEach(s => s.removeAttribute('aria-current'));
    shot.setAttribute('aria-current', 'true');
    screen.src = large.src = display.href = shot.href;
    screen.alt = large.alt = shot.querySelector('img').alt;
    one('#status').textContent = caption.textContent = shot.dataset.caption;
    one('#status').classList.toggle('known', shot.dataset.caption.includes('WinMim'));
    display.title = shot.dataset.caption;
    if (updateHash && location.protocol !== 'file:') {
      history.replaceState(null, '', '#' + shot.id);
    }
    language.href = alternate + location.hash;
  }

  function show(n) {
    select(n);
    const rect = viewer.getBoundingClientRect();
    if (!modal.open && (rect.top < 0 || rect.bottom > innerHeight)) {
      viewer.scrollIntoView({block:'center'});
    }
  }

  function sync() {
    const n = shots.findIndex(s => '#' + s.id === location.hash);
    if (n >= 0) {
      select(n, false);
      viewer.scrollIntoView({block:'center'});
    } else {
      language.href = alternate + location.hash;
    }
  }
  window.addEventListener('hashchange', sync);
  window.addEventListener('load', sync);

  shots.forEach((s,n) => s.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    show(n);
  }));
  document.querySelectorAll('[data-choose]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    show(shots.findIndex(s => '#' + s.id === a.hash));
  }));
  document.querySelectorAll('[data-step]').forEach(el => {
    el.addEventListener('click', () => show(index + Number(el.dataset.step)));
  });

  // Keep vertical scrolling and pinch zoom native.
  for (const surface of [display, large]) {
    let start;
    surface.addEventListener('touchstart', e => {
      start = e.touches.length === 1 ? e.touches[0] : null;
    }, {passive:true});
    surface.addEventListener('touchend', e => {
      if (!start) return;
      const dx = e.changedTouches[0].clientX - start.clientX;
      const dy = e.changedTouches[0].clientY - start.clientY;
      start = null;
      if (Math.abs(dx) > Math.max(45, Math.abs(dy) * 2)) {
        show(index + (dx < 0 ? 1 : -1));
      }
    }, {passive:true});
  }

  if (typeof modal.showModal === 'function') {
    display.addEventListener('click', e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      modal.showModal();
    });
    one('.close').addEventListener('click', () => modal.close());
    modal.addEventListener('click', e => {
      const box = modal.getBoundingClientRect();
      if (e.target === modal && (e.clientX < box.left || e.clientX > box.right ||
          e.clientY < box.top || e.clientY > box.bottom)) modal.close();
    });
  }

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) {
      setMenu(false);
      menu.focus();
    }
    if (!modal.open && !e.target.closest('#viewer,#themes')) return;
    if (e.altKey || e.ctrlKey || e.metaKey || !['ArrowLeft','ArrowRight'].includes(e.key)) return;
    e.preventDefault();
    show(index + (e.key === 'ArrowLeft' ? -1 : 1));
    if (e.target.closest('.shot')) shots[index].focus({preventScroll:true});
  });
  select(0, false);
  document.documentElement.classList.add('ready');
})();
