// Services menu
const dropdown = document.getElementById('dropdown');
const openMenu = (open) => {
  dropdown.classList.toggle('is-open', open);
  dropdown.querySelector('button').setAttribute('aria-expanded', open);
};
dropdown.querySelector('button').addEventListener('click', () => openMenu(!dropdown.classList.contains('is-open')));
document.addEventListener('click', (e) => { if (!dropdown.contains(e.target)) openMenu(false); });

// Mobile menu
const toggle = document.getElementById('toggle');
const nav = document.getElementById('nav');
const openNav = (open) => {
  nav.classList.toggle('is-open', open);
  toggle.setAttribute('aria-expanded', open);
};
toggle.addEventListener('click', () => openNav(!nav.classList.contains('is-open')));

document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  openMenu(false);
  openNav(false);
});

// Reviews
const slides = [...document.querySelectorAll('.slide')];
let current = 0;
document.querySelectorAll('[data-step]').forEach((button) => button.addEventListener('click', () => {
  slides[current].hidden = true;
  current = (current + Number(button.dataset.step) + slides.length) % slides.length;
  slides[current].hidden = false;
}));

// Gallery: the browser's own dialog handles focus and Escape
document.querySelectorAll('button.gallery__item').forEach((item) => item.addEventListener('click', () => {
  const dialog = document.createElement('dialog');
  dialog.className = 'lightbox';
  dialog.append(item.querySelector('img').cloneNode());
  dialog.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => dialog.remove());
  document.body.append(dialog);
  dialog.showModal();
}));
