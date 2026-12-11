/* Quiz de Prevenção: sorteia 10 das 20 perguntas, embaralha as alternativas e dá feedback após confirmar.
   Dados vêm do JSON embutido na página (#quiz-dados). Sem API externa, sem cadastro, sem armazenamento: tudo fica em memória. */
(function(){
const raiz=document.getElementById('qz-app'),dadosEl=document.getElementById('quiz-dados');
if(!raiz||!dadosEl)return;
const DADOS=JSON.parse(dadosEl.textContent),LETRAS=['A','B','C','D'],SPRITE='../assets/icons/sprite.svg#';
const rnd=n=>{if(window.crypto&&crypto.getRandomValues){const b=new Uint32Array(1);crypto.getRandomValues(b);return b[0]%n}return Math.floor(Math.random()*n)};
const embaralhar=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
const h=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e};
const ic=(id,cls)=>{const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('class','icon'+(cls?' '+cls:''));s.setAttribute('aria-hidden','true');s.setAttribute('focusable','false');const u=document.createElementNS('http://www.w3.org/2000/svg','use');u.setAttribute('href',SPRITE+id);s.appendChild(u);return s};
const btnTxt=(cls,txt,icone,antes)=>{const b=h('button',cls);b.type='button';if(antes&&icone)b.appendChild(ic(icone));b.appendChild(document.createTextNode(txt));if(!antes&&icone)b.appendChild(ic(icone));return b};

let jogo=null;
function novoJogo(){
  const n=Math.min(DADOS.porPartida,DADOS.perguntas.length);
  const sorteadas=embaralhar(DADOS.perguntas).slice(0,n);
  jogo={i:0,itens:sorteadas.map(q=>({q,alts:embaralhar(q.alternativas.map((a,k)=>({t:a.t,i:a.i,certa:k===q.correta}))),sel:null,ok:null}))};
}
const total=()=>jogo.itens.length;
const acertos=()=>jogo.itens.filter(x=>x.ok).length;
const pagina=()=>{raiz.replaceChildren();raiz.classList.remove('qz-app--solo')};
function foco(el){if(!el)return;el.setAttribute('tabindex','-1');el.focus({preventScroll:true})}
function topo(){const t=raiz.getBoundingClientRect().top;if(t<0||t>innerHeight*.5)raiz.scrollIntoView({block:'start'})}
function figura(q){const f=h('figure','qz-fig');const im=document.createElement('img');im.src='../'+q.imagem;im.alt=q.alt;im.width=480;im.height=540;im.decoding='async';f.appendChild(im);return f}
function fonteLinha(q){
  const p=h('p','qz-fonte');
  if(!q.fontes.length){p.textContent='Orientação geral de autoproteção. A validação pela Defesa Civil ainda está pendente.';return p}
  p.appendChild(document.createTextNode(q.fontes.length>1?'Fontes:':'Fonte: '));if(q.fontes.length>1)p.appendChild(document.createElement('br'));
  q.fontes.forEach((id,k)=>{const f=DADOS.fontes[id]||{n:'',e:''};if(k)p.appendChild(document.createElement('br'));
    const a=h('a',null,id);a.href='fontes.html#'+id;p.appendChild(a);p.appendChild(document.createTextNode(' · '+f.n+(f.e==='verificar'?' · fonte a reconfirmar':'')))});
  return p;
}
function rodape(){return h('div','qz-foot')}

/* ---------- início ---------- */
function telaInicio(){
  pagina();
  const q0=DADOS.perguntas.find(q=>q.id==='q-rua')||DADOS.perguntas[0];
  raiz.appendChild(figura(q0));
  const c=h('section','qz-intro');c.setAttribute('aria-labelledby','qz-t');
  const t=h('h2',null,'Pronto para começar?');t.id='qz-t';c.appendChild(t);
  const ul=h('ul');
  [['i-cal',DADOS.porPartida+' perguntas sorteadas entre '+DADOS.perguntas.length+'. Sem tempo e sem ranking.'],
   ['i-info','Cada resposta traz uma explicação curta e a fonte.'],
   ['i-shield','Nada é salvo: sem cadastro, sem login, sem envio de dados.']].forEach(([i,x])=>{const li=h('li');li.appendChild(ic(i));li.appendChild(h('span',null,x));ul.appendChild(li)});
  c.appendChild(ul);
  const f=rodape(),b=btnTxt('qz-btn qz-btn--prim','Começar o quiz','i-arrow');b.addEventListener('click',()=>{novoJogo();telaPergunta()});f.appendChild(b);c.appendChild(f);
  raiz.appendChild(c);
}

/* ---------- pergunta ---------- */
function telaPergunta(){
  pagina();
  const it=jogo.itens[jogo.i],q=it.q,n=jogo.i+1,feito=it.ok!==null;
  raiz.appendChild(figura(q));
  const prox=jogo.itens[jogo.i+1];if(prox){const pre=new Image();pre.src='../'+prox.q.imagem}
  const main=h('div','qz-main'),form=document.createElement('form');form.noValidate=true;form.className='qz-form';
  // progresso
  const pr=h('div','qz-prog'),top=h('div','qz-prog__top'),lab=h('span',null,'Pergunta '+n+' de '+total());
  const rein=btnTxt('qz-link','Reiniciar');rein.addEventListener('click',()=>confirmarReinicio(form,rein));
  top.append(lab,rein);
  const bar=h('div','qz-prog__bar');bar.setAttribute('role','progressbar');bar.setAttribute('aria-label','Progresso do quiz');bar.setAttribute('aria-valuemin','0');bar.setAttribute('aria-valuemax',total());bar.setAttribute('aria-valuenow',n);bar.setAttribute('aria-valuetext','Pergunta '+n+' de '+total());
  const fill=h('i');fill.style.width=(n/total()*100)+'%';bar.appendChild(fill);pr.append(top,bar);
  // enunciado e alternativas
  const qt=h('h2','qz-q',q.pergunta);qt.id='qz-q';
  const fs=h('fieldset','qz-opts'+(feito?' is-done':''));fs.setAttribute('aria-labelledby','qz-q');
  const rows=it.alts.map((a,k)=>{
    const lb=h('label','qz-opt'),inp=document.createElement('input');inp.type='radio';inp.name='alt';inp.value=k;inp.checked=it.sel===k;if(feito)inp.disabled=true;
    lb.append(inp,h('span','qz-opt__chip',LETRAS[k]),ic(a.i,'qz-opt__ic'),h('span','qz-opt__t',a.t));
    const st=h('span','qz-opt__st');lb.appendChild(st);
    if(it.sel===k)lb.classList.add('is-sel');
    if(feito){if(a.certa){lb.classList.add('is-certa');st.append(ic('i-check'),document.createTextNode(it.sel===k?'Sua resposta, correta':'Resposta correta'))}
      else if(it.sel===k){lb.classList.add('is-errada');st.append(ic('i-close-sm'),document.createTextNode('Sua resposta'))}}
    inp.addEventListener('change',()=>{it.sel=k;rows.forEach((r,j)=>r.classList.toggle('is-sel',j===k));aviso.textContent=''});
    fs.appendChild(lb);return lb;
  });
  // feedback
  let fb=null;
  const mostrarFb=()=>{
    fb=h('div','qz-fb '+(it.ok?'qz-fb--ok':'qz-fb--no'));fb.id='qz-fb';fb.setAttribute('tabindex','-1');
    const t=h('h3');t.append(ic(it.ok?'i-check':'i-close-sm'),document.createTextNode(it.ok?'Resposta certa!':'Não foi dessa vez.'));fb.appendChild(t);
    if(!it.ok){const c=it.alts.findIndex(a=>a.certa);const p=h('p','qz-certa','A resposta certa é a '+LETRAS[c]+': '+it.alts[c].t);fb.appendChild(p)}
    fb.append(h('p',null,q.explicacao),fonteLinha(q));
  };
  // rodapé
  const rodapeEl=rodape(),aviso=h('p','qz-aviso');aviso.setAttribute('role','alert');
  let voltar=null;
  if(jogo.i>0){voltar=btnTxt('qz-link qz-link--back','Voltar','i-arrow',true);voltar.addEventListener('click',()=>{jogo.i--;telaPergunta();foco(document.getElementById('qz-q'));topo()});rodapeEl.appendChild(voltar)}
  else rodapeEl.appendChild(h('span'));
  const ultima=jogo.i===total()-1;
  const prim=btnTxt('qz-btn qz-btn--prim',feito?(ultima?'Ver resultado':'Próxima pergunta'):'Confirmar resposta','i-arrow');prim.type='submit';
  rodapeEl.append(aviso,prim);
  form.addEventListener('submit',e=>{
    e.preventDefault();
    if(!feito){
      if(it.sel===null){aviso.textContent='Escolha uma alternativa para continuar.';const p=fs.querySelector('input');if(p)p.focus();return}
      it.ok=it.alts[it.sel].certa;telaPergunta();foco(document.getElementById('qz-fb'));const bt=raiz.querySelector('.qz-btn--prim');if(bt)bt.scrollIntoView({block:'nearest'});return;
    }
    if(ultima){telaResultado()}else{jogo.i++;telaPergunta();foco(document.getElementById('qz-q'));topo()}
  });
  form.append(qt,fs);main.append(pr,form);
  if(feito){mostrarFb();form.appendChild(fb)}
  form.appendChild(rodapeEl);
  raiz.appendChild(main);
}
function confirmarReinicio(form,gatilho){
  const respondidas=jogo.itens.some(x=>x.ok!==null);
  if(!respondidas){novoJogo();telaPergunta();foco(document.getElementById('qz-q'));return}
  const foot=form.querySelector('.qz-foot');if(!foot||form.querySelector('.qz-reini'))return;
  const box=h('div','qz-fb qz-reini');box.setAttribute('role','alertdialog');box.setAttribute('aria-label','Reiniciar o quiz');
  box.appendChild(h('p',null,'Recomeçar o quiz? As respostas desta partida serão descartadas e 10 novas perguntas serão sorteadas.'));
  const f=rodape(),sim=btnTxt('qz-btn qz-btn--prim','Recomeçar'),nao=btnTxt('qz-btn qz-btn--sec','Continuar o quiz');
  sim.addEventListener('click',()=>{novoJogo();telaPergunta();foco(document.getElementById('qz-q'));topo()});
  nao.addEventListener('click',()=>{box.remove();gatilho.focus()});
  box.addEventListener('keydown',e=>{if(e.key==='Escape'){box.remove();gatilho.focus()}});
  f.append(sim,nao);box.appendChild(f);foot.before(box);sim.focus();
}

/* ---------- resultado ---------- */
function mensagem(a,t){const p=a/t;
  if(p===1)return 'Você acertou todas. Continue de olho nos avisos da Defesa Civil e mantenha a mochila preparada.';
  if(p>=.8)return 'Muito bem! Você conhece bem o essencial. Veja abaixo o que errou, para fixar.';
  if(p>=.5)return 'Bom começo. Algumas respostas valem uma revisão: abra cada pergunta abaixo.';
  return 'Este tema é novo para muita gente. Leia as explicações abaixo e tente de novo, sem pressa.'}
function telaResultado(){
  pagina();raiz.classList.add('qz-app--solo');
  const a=acertos(),t=total();
  const c=h('section','qz-res');c.setAttribute('aria-labelledby','qz-t');
  const hd=h('h2');hd.id='qz-t';hd.className='qz-res__nota';hd.setAttribute('tabindex','-1');
  const big=h('b',null,String(a)),sp=h('span',null,'de '+t+' respostas certas');hd.append(big,document.createTextNode(' '),sp);
  c.append(hd,h('p','qz-res__msg',mensagem(a,t)));
  // por tema
  const temas={};jogo.itens.forEach(x=>{const k=x.q.tema;(temas[k]=temas[k]||{a:0,t:0});temas[k].t++;if(x.ok)temas[k].a++});
  c.appendChild(h('h3',null,'Resumo por tema'));
  const ul=h('ul','qz-temas');Object.keys(temas).forEach(k=>{const li=h('li');li.append(h('span',null,k),h('b',null,temas[k].a+' de '+temas[k].t));ul.appendChild(li)});c.appendChild(ul);
  // revisão
  c.appendChild(h('h3',null,'Revise suas respostas'));
  const ol=h('ol','qz-rev');
  jogo.itens.forEach((x,k)=>{
    const li=h('li'),d=document.createElement('details'),s=document.createElement('summary');s.className=x.ok?'ok':'no';
    const tx=h('span');tx.append(h('span','qz-rev__s',(x.ok?'Acertou':'Errou')+' · pergunta '+(k+1)),h('span','qz-rev__q',x.q.pergunta));
    s.append(ic(x.ok?'i-check':'i-close-sm'),tx);d.appendChild(s);
    const b=h('div','qz-rev__d'),certa=x.alts.find(y=>y.certa);
    if(!x.ok)b.appendChild(h('p',null,'Sua resposta: '+x.alts[x.sel].t));
    b.append(h('p','qz-certa','Resposta certa: '+certa.t),h('p',null,x.q.explicacao),fonteLinha(x.q));
    d.appendChild(b);li.appendChild(d);ol.appendChild(li);
  });
  c.appendChild(ol);
  const f=rodape(),again=btnTxt('qz-btn qz-btn--prim','Jogar novamente','i-reset',true);again.addEventListener('click',()=>{novoJogo();telaPergunta();foco(document.getElementById('qz-q'));topo()});
  const ag=h('a','qz-btn qz-btn--sec','Ver Saiba como agir');ag.href='agir.html';f.append(again,ag);c.appendChild(f);
  raiz.appendChild(c);foco(hd);topo();
}
telaInicio();
})();
