// Mobile menu
const menu = document.querySelector('.menu'), nav = document.getElementById('nav');
const setMenu = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

// Contact form: opens the visitor's email app (GitHub Pages has no server)
const form = document.getElementById('mailform');
if (form) form.addEventListener('submit', e => {
  e.preventDefault();
  const d = new FormData(form);
  const body = `${d.get('message')}\n\n${d.get('name')}`;
  location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(d.get('subject'))}&body=${encodeURIComponent(body)}`;
});

// Light and dark theme: follows the computer or phone setting until the visitor chooses
const root = document.documentElement, toggle = document.querySelector('.theme');
const system = matchMedia('(prefers-color-scheme: dark)');
const saved = () => { try { return localStorage.getItem('theme'); } catch { return null; } };
const apply = theme => {
  root.dataset.theme = theme;
  toggle.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`);
  toggle.title = toggle.getAttribute('aria-label');
  document.querySelector('meta[name="theme-color"]').content = theme === 'dark' ? '#131923' : '#f7f8fa';
};
toggle.hidden = false;
apply(root.dataset.theme);
toggle.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('theme', next); } catch {}
  apply(next);
});
system.addEventListener('change', () => { if (!saved()) apply(system.matches ? 'dark' : 'light'); });

// Enlarge a plot or diagram on the same page
const plots = document.querySelectorAll('.model a');
if (plots.length && window.HTMLDialogElement) {
  const box = document.createElement('dialog');
  box.className = 'zoom';
  box.innerHTML = '<form method="dialog"><button>Close</button></form><div class="pan"><img alt=""></div>';
  document.body.append(box);
  const big = box.querySelector('img');
  plots.forEach(link => link.addEventListener('click', e => {
    e.preventDefault();
    big.src = link.href;
    big.alt = link.querySelector('img').alt;
    box.showModal();
  }));
  box.addEventListener('click', e => { if (e.target === box) box.close(); });
}

// Load YouTube only after the visitor asks for it
document.querySelectorAll('.video[data-youtube]').forEach(function (box) {
  box.querySelector('button').addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + box.dataset.youtube + '?autoplay=1';
    f.title = box.dataset.title;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    box.replaceChildren(f);
  });
});
