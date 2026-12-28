const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('#nav');
menuButton.addEventListener('click', () => {
  const opened = nav.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(opened));
  menuButton.setAttribute('aria-label', opened ? 'Close navigation' : 'Open navigation');
});
nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { nav.classList.remove('open'); menuButton.setAttribute('aria-expanded', 'false'); menuButton.setAttribute('aria-label', 'Open navigation'); }));
const filters = document.querySelectorAll('[data-filter]');
filters.forEach(button => button.addEventListener('click', () => {
  filters.forEach(item => { item.classList.remove('selected'); item.setAttribute('aria-pressed', 'false'); });
  button.classList.add('selected'); button.setAttribute('aria-pressed', 'true');
  document.querySelectorAll('.project-card').forEach(card => { card.hidden = button.dataset.filter !== 'all' && !card.dataset.categories.split(' ').includes(button.dataset.filter); });
}));
document.querySelectorAll('[data-dialog]').forEach(button => button.addEventListener('click', () => document.getElementById(button.dataset.dialog).showModal()));
document.querySelectorAll('dialog').forEach(dialog => { dialog.querySelector('.close-dialog').addEventListener('click', () => dialog.close()); dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); }); });
// Show the selected section as a page while keeping direct links usable.
const sections = [...document.querySelectorAll('main > section[id]')];
const sectionLinks = [...document.querySelectorAll('nav a[href^="#"]')];
function showSection() {
  const requested = location.hash.slice(1);
  const id = sections.some(section => section.id === requested) ? requested : 'home';
  sections.forEach(section => {
    section.hidden = section.id !== id;
    section.classList.remove('section-enter');
  });
  const activeSection = sections.find(section => section.id === id);
  // Restart the animation even when navigating back to a previously opened section.
  void activeSection.offsetWidth;
  activeSection.classList.add('section-enter');
  sectionLinks.forEach(link => {
    const active = link.getAttribute('href') === '#' + id;
    link.classList.toggle('active', active);
    if (active) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', showSection);
showSection();
if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
 const roles = ['Aspiring Data Analyst','Python Developer','SQL Developer'];
 const target = document.querySelector('#typed'); let role = 0, length = roles[0].length, deleting = true;
 function type() { const word = roles[role]; length += deleting ? -1 : 1; target.textContent = word.slice(0, length); let delay = deleting ? 35 : 75; if (deleting && length === 0) { deleting = false; role = (role + 1) % roles.length; delay = 350; } else if (!deleting && length === roles[role].length) { deleting = true; delay = 2200; } setTimeout(type, delay); }
 setTimeout(type, 2500);
}
if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const revealObserver = new IntersectionObserver(entries => entries.forEach(entry => { if (entry.isIntersecting) { entry.target.classList.add('revealed'); revealObserver.unobserve(entry.target); } }), {threshold: 0.08});
  document.querySelectorAll('.section-heading, .skill-card, .project-card, .certificate, .timeline article').forEach(element => { element.classList.add('reveal'); revealObserver.observe(element); });
}

// Pointer glow is decorative and stays out of keyboard and touch interactions.
if (window.matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)').matches) {
  const glow = document.createElement('div');
  glow.className = 'pointer-glow';
  glow.setAttribute('aria-hidden', 'true');
  document.body.appendChild(glow);
  const ring = document.createElement('div');
  ring.className = 'pointer-ring';
  ring.setAttribute('aria-hidden', 'true');
  document.body.appendChild(ring);
  document.addEventListener('pointerover', event => {
    ring.classList.toggle('interactive', !!event.target.closest('a, button, input, textarea, select'));
  });
  let x = 0, y = 0, scheduled = false;
  window.addEventListener('pointermove', event => {
    x = event.clientX; y = event.clientY;
    if (!scheduled) {
      scheduled = true;
      requestAnimationFrame(() => {
        glow.style.left = x + 'px'; glow.style.top = y + 'px';
        ring.style.left = x + 'px'; ring.style.top = y + 'px';
        ring.classList.add('visible'); glow.classList.add('visible'); scheduled = false;
      });
    }
  }, { passive: true });
  document.addEventListener('pointerleave', () => { glow.classList.remove('visible'); ring.classList.remove('visible'); });
}
