(()=>{"use strict";
const search = document.querySelector('#search');
if(search){
const cards = [...document.querySelectorAll('#historias .grid article')];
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

}
for(const btn of document.querySelectorAll('.share-button')){
 btn.addEventListener('click',async()=>{
 const status=document.querySelector('.share-status'),url=document.querySelector('link[rel=canonical]').href;
 try{if(navigator.share){await navigator.share({title:document.title,url});return;}if(navigator.clipboard){await navigator.clipboard.writeText(url);status.textContent='Enlace copiado.';return;}}
 catch(err){if(err.name==='AbortError')return;}
 const input=document.createElement('input');input.value=url;input.readOnly=true;status.replaceChildren(input);input.select();input.setSelectionRange(0,input.value.length);try{if(document.execCommand('copy'))status.textContent='Enlace copiado.';}catch{}
 });
}
const eur=n=>new Intl.NumberFormat('es-ES',{style:'currency',currency:'EUR'}).format(n);
const num=n=>new Intl.NumberFormat('es-ES',{maximumFractionDigits:2}).format(n);
for(const box of document.querySelectorAll('[data-calculator]')){
 const fields=[...box.querySelectorAll('input')],result=box.querySelector('output');
 function update(){if(fields.some(f=>!f.validity.valid||!Number.isFinite(f.valueAsNumber))){result.textContent='Introduce valores válidos en todos los campos.';return;}
 const [a,b,c,d]=fields.map(f=>f.valueAsNumber);
 if(box.dataset.calculator==='budget'){const n=a-b-c-d;result.textContent=(n<0?'Déficit: ':'Saldo disponible: ')+eur(Math.abs(n));}
 if(box.dataset.calculator==='power'){if(b>24||c>366||!Number.isInteger(c)){result.textContent='Indica hasta 24 horas al día y 366 días.';return;}const k=a*b*c/1000;result.textContent=num(k)+' kWh · Coste estimado: '+eur(k*d);}
 if(box.dataset.calculator==='offers'){const x=a+b,y=c+d;result.textContent='A: '+eur(x)+' · B: '+eur(y)+'. '+(Math.abs(x-y)<0.005?'Mismo coste.':(x<y?'A':'B')+' cuesta '+eur(Math.abs(x-y))+' menos.');}
 }
 fields.forEach(f=>f.addEventListener('input',update));update();
}
})();
