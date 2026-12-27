// Ask before deleting
document.addEventListener('click', (e) => {
  const question = e.target.dataset?.confirm;
  if (question && !confirm(question)) e.preventDefault();
});

// Come back to the same section after saving
const editor = document.getElementById('editor');
if (editor) {
  let last;
  editor.addEventListener('click', (e) => { last = e.target.closest('.item, .panel') ?? last; });
  editor.addEventListener('submit', (e) => {
    const place = e.submitter?.closest('.panel') ?? last;
    if (place) editor.elements.open.value = '#' + place.id;
  });
  let target = document.getElementById(location.hash.slice(1));
  const opened = target;
  for (; target; target = target.parentElement?.closest('details')) target.open = true;
  opened?.scrollIntoView();
}

// Text boxes grow with the text and get small format buttons
const grow = (box) => { box.style.height = 'auto'; box.style.height = box.scrollHeight + 2 + 'px'; };
const boxes = document.querySelectorAll('textarea');
boxes.forEach((box) => { grow(box); box.addEventListener('input', () => grow(box)); });
document.addEventListener('toggle', (e) => e.target.querySelectorAll?.('textarea').forEach(grow), true);

const FORMATS = { Bold: ['**', '**'], List: ['\n- ', ''], Link: ['[', '](/services/)'] };
document.querySelectorAll('[data-editor]').forEach((box) => {
  const bar = document.createElement('div');
  bar.className = 'format';
  Object.entries(FORMATS).forEach(([name, [before, after]]) => {
    const button = Object.assign(document.createElement('button'), { type: 'button', textContent: name });
    button.addEventListener('click', () => {
      const { selectionStart: a, selectionEnd: b, value } = box;
      box.setRangeText(before + value.slice(a, b) + after, a, b, 'end');
      box.focus();
      grow(box);
      box.dispatchEvent(new Event('input', { bubbles: true }));
    });
    bar.append(button);
  });
  box.before(bar);
});

// Warn before leaving with unsaved changes
let changed = false;
document.querySelectorAll('main form').forEach((form) => {
  form.addEventListener('input', () => { changed = true; });
  form.addEventListener('submit', () => { changed = false; });
});
window.addEventListener('beforeunload', (e) => { if (changed) e.preventDefault(); });
