/* Abas (ARIA, teclado) e identificação de boletins vencidos. Sem JS, tudo continua visível. */
document.querySelectorAll('[data-tabs]').forEach(root=>{
  const tabs=[...root.querySelectorAll('[role=tab]')];
  const panels=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls')));
  const sel=(i,foco)=>{tabs.forEach((t,k)=>{const on=k===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;panels[k].hidden=!on});if(foco)tabs[i].focus()};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));
    t.addEventListener('keydown',e=>{const n=tabs.length;let j=null;
      if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%n;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i+n-1)%n;else if(e.key==='Home')j=0;else if(e.key==='End')j=n-1;
      if(j!==null){e.preventDefault();sel(j,true)}})});
  sel(0);
});
(function(){
  const hoje=new Date();const h=new Date(hoje.getFullYear(),hoje.getMonth(),hoje.getDate());
  document.querySelectorAll('[data-valido-ate]').forEach(el=>{
    const [a,m,d]=el.dataset.validoAte.split('-').map(Number);const fim=new Date(a,m-1,d);
    const venc=h>fim;
    const b=el.querySelector('.estado-validade');
    if(b){b.textContent=venc?'Vencido: há edição mais nova':'Dentro da validade';b.className='badge estado-validade '+(venc?'badge--venc':'badge--ok')}
    const av=el.querySelector('.vencido-aviso');if(av)av.hidden=!venc;
  });
})();
