'use strict';
const form = document.querySelector('form');
const result = form.querySelector('output');
const fmt = n => n.toLocaleString('en-US');
const show = (message, bad = false) => {
  result.classList.toggle('bad', bad);
  result.textContent = message;
};
function calculate() {
  const values = {};
  for (const field of form.querySelectorAll('input')) {
    const n = field.valueAsNumber;
    const invalid = !field.validity.valid || !Number.isFinite(n);
    field.setAttribute('aria-invalid', String(invalid));
    if (invalid) return show(field.dataset.error, true);
    values[field.name] = n;
  }
  switch (form.id) {
    case 'culling': {
      const kept = Math.round(values.frames * (10000 - Math.round(values.percent * 100)) / 10000);
      show(fmt(kept) + ' kept · ' + fmt(values.frames - kept) + ' left out');
      break;
    }
    case 'editing-cost': {
      const cents = values.frames * Math.round(values.price * 100)
        + values.edits * Math.round(values.rate * 100) + Math.round(values.extra * 100);
      show((cents / 100).toLocaleString('en-US', {style:'currency',currency:'USD'}) + ' estimated total');
      break;
    }
    case 'time-offset': {
      // datetime-local.valueAsNumber treats both clock readings as zone-free.
      const delta = (values.reference - values.second) / 1000;
      show(delta === 0 ? 'Both clocks agree.' : (delta > 0 ? 'Add ' : 'Subtract ') + fmt(Math.abs(delta)) +
        (Math.abs(delta) === 1 ? ' second ' : ' seconds ') + (delta > 0 ? 'to' : 'from') + ' camera B.');
    }
  }
}
form.addEventListener('input', calculate);
form.addEventListener('submit', event => event.preventDefault());
form.addEventListener('reset', () => setTimeout(calculate, 0));
calculate();
