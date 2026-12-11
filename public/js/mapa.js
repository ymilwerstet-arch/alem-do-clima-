/* Mapa educativo: seleção por clique, toque ou teclado; lista e mapa sincronizados. Sem JS, todos os painéis ficam visíveis. */
(function(){
  const painel=document.getElementById('painel');if(!painel)return;
  const paineis=[...painel.querySelectorAll('.rpainel')],vazio=document.getElementById('rvazio'),status=document.getElementById('mapa-status');
  const svgs=[...document.querySelectorAll('.mapa-svg [data-regiao]')],btns=[...document.querySelectorAll('.rbtn')];
  const ids=paineis.map(p=>p.dataset.regiao);
  const NOME={norte:'Norte',nordeste:'Nordeste','centro-oeste':'Centro-Oeste',sudeste:'Sudeste',sul:'Sul',sc:'Santa Catarina'};
  const rots={};document.querySelectorAll('.rot').forEach(t=>{rots[t.textContent.trim()]=t});
  const pai=id=>id==='sc'?'sul':id;
  function sel(id,opts){
    if(!ids.includes(id))id=null;
    paineis.forEach(p=>{p.hidden=p.dataset.regiao!==id});vazio.hidden=!!id;
    svgs.forEach(s=>{const on=s.dataset.regiao===id||(id==='sc'&&s.dataset.regiao==='sul');s.classList.toggle('is-sel',on);s.setAttribute('aria-pressed',s.dataset.regiao===id)});
    btns.forEach(b=>{if(b.dataset.regiao===id)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
    Object.entries(rots).forEach(([n,t])=>t.classList.toggle('is-sel',!!id&&NOME[pai(id)]===n));
    if(id&&status)status.textContent=(id==='sc'?'Santa Catarina':'Região '+NOME[id])+' selecionada. Impactos e cuidados exibidos ao lado ou abaixo do mapa.';
    if(id&&opts&&opts.rolar){const r=painel.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.8)painel.scrollIntoView({block:'start'})}
    if(opts&&opts.hash!==false){try{history.replaceState(null,'',id?'#'+id:location.pathname)}catch(e){}}
  }
  function foco(id,on){document.querySelectorAll('[data-regiao="'+id+'"]').forEach(e=>{if(e.matches('.reg,.sc,.rbtn'))e.classList.toggle('is-foco',on)})}
  [...svgs,...btns].forEach(e=>{const id=e.dataset.regiao;
    ['mouseenter','focus'].forEach(v=>e.addEventListener(v,()=>foco(id,true)));
    ['mouseleave','blur'].forEach(v=>e.addEventListener(v,()=>foco(id,false)))});
  document.querySelectorAll('a[data-regiao]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();sel(a.dataset.regiao,{rolar:true})}));
  svgs.forEach(s=>{s.addEventListener('click',()=>sel(s.dataset.regiao,{rolar:true}));
    s.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();sel(s.dataset.regiao,{rolar:true})}})});
  addEventListener('hashchange',()=>sel(location.hash.slice(1),{hash:false,rolar:true}));
  document.documentElement.classList.add('js');
  sel(location.hash.slice(1),{hash:false});
})();
