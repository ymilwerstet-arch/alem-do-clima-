const btn=document.querySelector('.menu-btn');const nav=document.getElementById('nav');
document.documentElement.classList.remove('no-js');
if(btn&&nav){
 const set=o=>{nav.classList.toggle('is-open',o);btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Fechar menu':'Abrir menu')};
 btn.addEventListener('click',()=>set(!nav.classList.contains('is-open')));
 nav.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('is-open')){set(false);btn.focus()}});
 matchMedia('(min-width:1024px)').addEventListener('change',e=>{if(e.matches)set(false)});
}
