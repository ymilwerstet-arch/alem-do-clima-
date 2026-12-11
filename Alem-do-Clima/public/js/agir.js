/* Saiba como agir: mochila (dica + marcação só em memória) e painéis por situação. Sem JS, tudo continua visível e navegável por âncoras. */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* ---- Mochila ---- */
const bag=$('.bag');
if(bag){
  const marcados=new Set();
  const painel=$('[data-bag-panel]',bag),dicas=$$('[data-dica]',bag),hint=$('.bag__hint',bag),btn=$('[data-marcar]',bag);
  const prog=$('[data-prog]',bag),barra=$('progress',bag),txt=$('[data-prog-txt]',bag),det=$('#lista-completa');
  const checks=$$('.checks input',bag),pills=$$('.bag-item',bag),total=checks.length;
  let atual=null;
  painel.hidden=false;prog.hidden=false;
  const render=()=>{
    pills.forEach(p=>p.classList.toggle('is-on',marcados.has(p.dataset.item)));
    checks.forEach(c=>{c.checked=marcados.has(c.dataset.item)});
    barra.value=marcados.size;
    txt.textContent=`${marcados.size} de ${total} itens separados`;
    if(atual){const on=marcados.has(atual);btn.setAttribute('aria-pressed',on);btn.textContent=on?'Desmarcar item':'Marcar como separado'}
  };
  const mostrar=id=>{
    atual=id;hint.hidden=true;btn.hidden=false;
    dicas.forEach(d=>{d.hidden=d.dataset.dica!==id});
    pills.forEach(p=>{if(p.dataset.item===id)p.setAttribute('aria-current','true');else p.removeAttribute('aria-current')});
    render();
  };
  pills.forEach(p=>p.addEventListener('click',e=>{e.preventDefault();mostrar(p.dataset.item)}));
  btn.addEventListener('click',()=>{if(!atual)return;marcados.has(atual)?marcados.delete(atual):marcados.add(atual);render()});
  checks.forEach(c=>c.addEventListener('change',()=>{c.checked?marcados.add(c.dataset.item):marcados.delete(c.dataset.item);render()}));
  $('[data-limpar]',bag).addEventListener('click',()=>{marcados.clear();render()});
  const abrirLista=()=>{det.open=true;det.scrollIntoView({behavior:reduz?'auto':'smooth',block:'start'})};
  $('[data-abrir-lista]',bag).addEventListener('click',e=>{e.preventDefault();abrirLista();$('summary',det).focus({preventScroll:true})});
  /* link direto para um item da lista (#lista-agua) abre a lista */
  det.open=false; /* sem JS a lista fica aberta */
  const hashLista=()=>{if(/^#lista-/.test(location.hash)&&$(location.hash)&&det.contains($(location.hash))){det.open=true}};
  addEventListener('hashchange',hashLista);hashLista();
  render();
}
/* ---- Situações ---- */
const wrap=$('[data-cards]');
if(wrap){
  const sec=wrap.closest('.sits');sec.classList.add('js-sit');
  const paineis=$$('[data-painel]');
  const cards=$$('.sit-card',wrap).map(a=>{
    const b=document.createElement('button');b.type='button';b.className=a.className;b.dataset.sit=a.dataset.sit;b.innerHTML=a.innerHTML;
    b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls',a.dataset.sit);a.replaceWith(b);return b});
  let aberto=null;
  const abrir=(id,foco=true,hash=true)=>{
    const p=paineis.find(x=>x.dataset.painel===id);if(!p)return;
    aberto=id;paineis.forEach(x=>{x.hidden=x!==p});
    cards.forEach(c=>c.setAttribute('aria-expanded',c.dataset.sit===id));
    if(hash)history.replaceState(null,'','#'+id);
    if(foco){p.scrollIntoView({behavior:reduz?'auto':'smooth',block:'start'});p.focus({preventScroll:true})}
  };
  const fechar=()=>{
    const c=cards.find(x=>x.dataset.sit===aberto);aberto=null;
    paineis.forEach(x=>{x.hidden=true});cards.forEach(x=>x.setAttribute('aria-expanded','false'));
    history.replaceState(null,'',location.pathname+location.search);
    if(c){c.focus()}
  };
  paineis.forEach(p=>{p.hidden=true;$('[data-fechar]',p).addEventListener('click',fechar)});
  cards.forEach(c=>c.addEventListener('click',()=>c.dataset.sit===aberto?fechar():abrir(c.dataset.sit)));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&aberto)fechar()});
  const doHash=()=>{const id=location.hash.slice(1);if(paineis.some(p=>p.dataset.painel===id))abrir(id,true,false)};
  addEventListener('hashchange',doHash);doHash();
}
})();
