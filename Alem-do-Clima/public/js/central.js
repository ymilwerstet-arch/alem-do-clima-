/* Central Emergencial: situações abrem em janela (dialog nativo; tela cheia no celular via CSS). Sem JS, os painéis ficam visíveis na página. */
(function(){
const wrap=document.querySelector('[data-cards]');if(!wrap||typeof HTMLDialogElement==='undefined')return;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.querySelector('.central').classList.add('js-cs');
const paineis=$$('[data-painel]');
const dlg=document.createElement('dialog');dlg.className='cs-dialog';
dlg.innerHTML='<div class="cs-dialog__top"><h3 tabindex="-1"></h3><button type="button" class="cs-x"><svg class="icon" aria-hidden="true" focusable="false"><use href="../assets/icons/sprite.svg#i-close-sm"/></svg><span>Fechar</span></button></div><div class="cs-dialog__body"></div><div class="cs-dialog__foot"><div class="cs__ligar"></div></div>';
document.body.appendChild(dlg);
const tit=$('h3',dlg),corpo=$('.cs-dialog__body',dlg),foot=$('.cs-dialog__foot',dlg),ligar=$('.cs__ligar',foot);
const cards=$$('.cs-card',wrap).map(a=>{const b=document.createElement('button');b.type='button';b.className=a.className;b.dataset.sit=a.dataset.sit;b.innerHTML=a.innerHTML;b.setAttribute('aria-haspopup','dialog');a.replaceWith(b);return b});
let atual=null;
const abrir=(id,hash=true)=>{
  const p=paineis.find(x=>x.dataset.painel===id);if(!p)return;atual=id;
  const c=p.cloneNode(true);c.removeAttribute('id');$$('[id]',c).forEach(e=>e.removeAttribute('id'));
  const h=$('h3',c);tit.innerHTML=h.innerHTML;dlg.setAttribute('aria-labelledby','cs-dlg-t');tit.id='cs-dlg-t';
  const serv=$('.cs__ligar',c);ligar.innerHTML=serv.innerHTML;serv.remove();
  const sv=$('.cs__serv',c);foot.firstElementChild.before($('h4',sv).cloneNode(true),$('p',sv).cloneNode(true));
  $$('.cs__serv',c).forEach(e=>e.remove());
  corpo.replaceChildren(c);corpo.scrollTop=0;foot.style.display='block';
  document.documentElement.classList.add('cs-lock');dlg.showModal();tit.focus();
  if(hash)history.replaceState(null,'','#'+id);
};
const limpar=()=>{foot.querySelectorAll(':scope>p,:scope>h4').forEach(e=>e.remove())};
dlg.addEventListener('close',()=>{
  document.documentElement.classList.remove('cs-lock');limpar();
  history.replaceState(null,'',location.pathname+location.search);
  const c=cards.find(x=>x.dataset.sit===atual);atual=null;if(c)c.focus();
});
$('.cs-x',dlg).addEventListener('click',()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
cards.forEach(c=>c.addEventListener('click',()=>{limpar();abrir(c.dataset.sit)}));
const doHash=()=>{const id=location.hash.slice(1);if(!dlg.open&&paineis.some(p=>p.dataset.painel===id)){limpar();abrir(id,false)}};
addEventListener('hashchange',doHash);doHash();
})();
