const search = document.querySelector('#search');
const cards = [...document.querySelectorAll('.grid article')];
const buttons = [...document.querySelectorAll('[data-filter]')];
const normalize = text => text.toLocaleLowerCase('es').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
let category = 'Todas';

function render() {
  const words = normalize(search.value.trim()).split(/\s+/);
  let count = 0;
  for (const card of cards) {
    const matches = category === 'Todas' || category === card.dataset.category;
    const text = normalize(card.textContent);
    card.hidden = !matches || !words.every(word => text.includes(word));
    if (!card.hidden) count++;
  }
  for (const button of buttons) {
    button.setAttribute('aria-pressed', String(button.dataset.filter === category));
  }
  document.querySelector('#count').textContent = count
    ? count + (count === 1 ? ' artículo' : ' artículos')
    : 'Sin resultados. Prueba otra palabra o selecciona Todas.';
}

for (const button of buttons) {
  button.addEventListener('click', () => {
    category = button.dataset.filter;
    render();
  });
}
search.addEventListener('input', render);
document.querySelector('#controls').hidden = false;
render();
