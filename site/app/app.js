/* App de página única: lista de cadernos + visualizador.
   Rotas: #  (início) · #<slug>/<modo>/<chave>/<seção>
   A navegação é feita aqui dentro (cliques em links "#..."), sem depender da barra de endereço,
   para funcionar também dentro de um Artifact do claude.ai. */
(function(){
const esc=Estudo.esc, LET="ABCDEFGH";
const $main=document.getElementById('main'), $tabs=document.getElementById('tabs'),
      $modes=document.getElementById('modes'), $crumb=document.getElementById('crumb');
Estudo.ligarTema(document.getElementById('tema'));

const abertos={};  // slug -> estado do caderno carregado
let rotaAtual='';

/* ---------- navegação ---------- */
function ir(h, empilhar){
  if(h===rotaAtual) return;
  try{ empilhar===false ? history.replaceState(null,'',h||'#') : history.pushState(null,'',h||'#'); }catch(e){}
  mostrar(h);
}
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href^="#"]'); if(!a||a.dataset.s||a.dataset.q) return;
  e.preventDefault(); ir(a.getAttribute('href'));
});
addEventListener('popstate',()=>mostrar(location.hash));

function mostrar(h){
  rotaAtual=h||'';
  const [slug,...resto]=decodeURIComponent((h||'').replace(/^#/,'')).split('/');
  registrarVisita(slug,resto);
  if(!slug){ inicio(); scrollTo({top:0}); return; }
  carregar(slug, est=>{ const sec=est.desenhar(resto); if(!sec) scrollTo({top:0}); });
}

/* Vercel Analytics: o script só conta mudanças de caminho, e aqui a navegação é por hash.
   Então cada tela é informada à mão. A primeira fica de fora, porque o script já a conta
   sozinho ao carregar a página. A seção do resumo é ignorada, para não contar duas vezes. */
let ultimoPath=null;
function registrarVisita(slug,resto){
  const path='/'+[slug,...resto.slice(0,2)].filter(Boolean).join('/');
  if(path===ultimoPath) return;
  const primeira=ultimoPath===null;
  ultimoPath=path;
  if(!primeira && window.va) try{ window.va('pageview',{path}); }catch(e){}
}

function carregar(slug, pronto){
  if(abertos[slug]) return pronto(abertos[slug]);
  if(!/^[a-z0-9][a-z0-9-]*$/.test(slug)) return falha('Caderno não encontrado.');
  $main.innerHTML='<p class="carregando">Carregando…</p>';
  const base='cadernos/'+slug+'/', s=document.createElement('script');
  delete window.CADERNO;
  s.src=base+'dados.js?t='+Date.now(); // sem cache: caderno atualizado aparece na hora
  s.onload=()=>{ if(!window.CADERNO) return falha('O arquivo dados.js não definiu window.CADERNO.');
    abertos[slug]=caderno(slug, base, window.CADERNO); delete window.CADERNO; pronto(abertos[slug]); };
  s.onerror=()=>falha(`Não encontrei <code>${esc(base)}dados.js</code>.`);
  document.head.appendChild(s);
}
function falha(msg){ $main.innerHTML=`<p class="erro-load">${msg} <a href="#">Voltar ao início</a></p>`; }

/* ---------- início ---------- */
function inicio(){
  document.title='Cadernos de estudo';
  $crumb.textContent=''; $modes.hidden=true; $tabs.innerHTML='';
  const L=(window.CADERNOS||[]).slice();
  L.sort((a,b)=>{const da=Estudo.diasAte(a.dataProva), db=Estudo.diasAte(b.dataProva);
    const ka=da===null||da<0?1e9:da, kb=db===null||db<0?1e9:db; return ka-kb||a.titulo.localeCompare(b.titulo);});
  const ativos=L.filter(c=>!c.arquivado), arq=L.filter(c=>c.arquivado);
  const linha=c=>{
    const p=Estudo.lerProgresso(c.slug), feitas=Object.keys(p.ans).length+Object.keys(p.self).length;
    const pct=c.nQuestoes?Math.round(100*feitas/c.nQuestoes):0, dias=Estudo.diasAte(c.dataProva);
    let prazo='';
    if(dias!==null) prazo=dias>1?`<span class="prazo">Prova em ${dias} dias</span>`:dias===1?'<span class="prazo">Prova amanhã</span>':dias===0?'<span class="prazo">Prova hoje</span>':'<span class="prazo passou">Prova já aconteceu</span>';
    const meta=[c.disciplina,c.periodo,`${c.nQuestoes-(c.nIneditas||0)} questões`,`${c.nProvas} provas`,c.nIneditas?`${c.nIneditas} inéditas`:''].filter(Boolean).join(' · ');
    return `<li><a class="cad" href="#${esc(c.slug)}">
      <div><div class="t">${esc(c.titulo)}</div><div class="m">${esc(meta)}</div>
        <div class="tp">${c.topicos.map(esc).join(' · ')}</div>${prazo}</div>
      <div class="prog"><span class="num"><b>${pct}%</b> feito</span><div class="bar"><i style="width:${pct}%"></i></div></div></a></li>`;
  };
  $main.innerHTML=`<section class="hub"><h1>O que estudar hoje</h1>
    <p class="lead">${L.length?`${ativos.length} caderno${ativos.length===1?'':'s'} em andamento. Seu progresso fica salvo neste navegador.`:'Nenhum caderno ainda.'}</p>
    <ul class="lista">${ativos.map(linha).join('')||'<li class="vazio">Nenhum caderno ativo.</li>'}</ul>
    ${arq.length?`<details><summary>Arquivados (${arq.length})</summary><ul class="lista">${arq.map(linha).join('')}</ul></details>`:''}</section>`;
}

/* ---------- caderno ---------- */
function caderno(slug, BASE, C){
  const Q=C.questoes, byId=Object.fromEntries(Q.map(q=>[q.id,q]));
  const TOP=Object.keys(C.topicos), PRO=Object.keys(C.provas);
  const ATLAS=C.atlas||[], temAtlas=ATLAS.length>0;
  const BARALHO=C.baralho||[], temCartoes=BARALHO.length>0;
  const prog=Estudo.lerProgresso(slug);
  prog.fc=prog.fc||{}; prog.self=prog.self||{};  // progresso salvo antes destes campos existirem
  const salvar=()=>Estudo.salvarProgresso(slug,prog);
  const caminho=src=>/^(data:|https?:|\/)/.test(src)?src:BASE+src;
  const nomeT=k=>C.topicos[k]?C.topicos[k].nome:k;
  const R='#'+slug;  // prefixo das rotas deste caderno

  // questão → seção do resumo que a explica (vem de conteudo[t].comoCai[].secao)
  const secaoDe={};
  TOP.forEach(t=>{const c=C.conteudo[t]; (c&&c.comoCai||[]).forEach(i=>{ if(i.secao) (i.ids||[]).forEach(id=>{ if(!secaoDe[id]) secaoDe[id]=i.secao; }); });});

  let modo='topico', chave=TOP[0];
  const perms={};      // embaralhamento das alternativas, fixo durante a visita
  const riscados={};   // alternativas que você descartou à mão, só durante a visita
  let errosSnap=null;  // lista de erros congelada ao entrar no modo
  function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
  function perm(q){return perms[q.id]||(perms[q.id]=shuffle(q.opts.map((_,i)=>i)));}
  const errou=id=>{const q=byId[id]; if(!q) return false;
    return q.type==='mc' ? (id in prog.ans)&&prog.ans[id]!==q.ans : prog.self[id]===false;};
  const listaErros=()=>Q.filter(q=>errou(q.id)).map(q=>q.id);

  function idsDo(m,k){
    if(m==='topico') return Q.filter(q=>q.topic===k).sort((a,b)=>PRO.indexOf(a.prova)-PRO.indexOf(b.prova)||a.ord-b.ord).map(q=>q.id);
    if(m==='prova') return Q.filter(q=>q.prova===k).sort((a,b)=>a.ord-b.ord).map(q=>q.id);
    if(m==='erros') return errosSnap||(errosSnap=listaErros());
    return [];
  }

  /* ---------- cabeçalho / abas ---------- */
  function cabecalho(){
    document.title=C.titulo;
    $crumb.textContent=' / '+C.titulo;
    $modes.hidden=false;
    $modes.querySelectorAll('a').forEach(a=>{
      const m=a.dataset.m;
      if(m==='imagens'){ a.hidden=!temAtlas; if(!temAtlas) return; }
      if(m==='cartoes'){ a.hidden=!temCartoes; if(!temCartoes) return; }
      a.setAttribute('href', R+'/'+m+(m==='erros'?'':'/'+(m==='prova'?PRO[0]:(modo==='prova'||modo==='erros'?TOP[0]:chave))));
      a.classList.toggle('on',m===modo);
    });
    $tabs.innerHTML='';
    if(modo==='erros') return;
    const keys=modo==='prova'?PRO:TOP;
    keys.forEach(k=>{
      const a=document.createElement('a'); a.setAttribute('role','tab');
      const nome=modo==='prova'?C.provas[k].nome:nomeT(k);
      const n=modo==='resumo'?''
        :modo==='imagens'?ATLAS.filter(e=>e.topic===k).length
        :modo==='cartoes'?BARALHO.filter(c=>c.topic===k).length
        :Q.filter(q=>modo==='prova'?q.prova===k:q.topic===k).length;
      if(n===0&&(modo==='imagens'||modo==='cartoes')) return;  // tópico sem figura não vira aba
      a.innerHTML=esc(nome)+(n!==''?`<span class="c num">${n}</span>`:'');
      a.href=R+'/'+modo+'/'+k;
      if(k===chave){a.className='on'; a.setAttribute('aria-selected','true');}
      $tabs.appendChild(a);
    });
    const on=$tabs.querySelector('.on'); if(on) on.scrollIntoView({block:'nearest',inline:'nearest'});
  }
  function contarErros(){const n=listaErros().length; document.getElementById('nErros').textContent=n||'';}

  /* discursivas contam pelo "acertei/errei" que você marca; objetivas, pela alternativa */
  const feita=id=>byId[id].type==='mc'?(id in prog.ans):(id in prog.self);
  const acertou=id=>byId[id].type==='mc'?prog.ans[id]===byId[id].ans:prog.self[id]===true;
  function placar(ids){
    const r=ids.filter(feita);
    return {total:ids.length,feitas:r.length,certas:r.filter(acertou).length};
  }
  function atualizaPlacar(ids){
    const p=placar(ids), pct=p.feitas?Math.round(100*p.certas/p.feitas):0;
    const bar=document.getElementById('bar'); if(!bar) return;
    bar.style.width=(p.total?100*p.feitas/p.total:0)+'%';
    document.getElementById('cnt').innerHTML=`<b>${p.feitas}</b>/${p.total} feitas · <b>${p.certas}</b> certas${p.feitas?` (${pct}%)`:''}`;
    const done=document.getElementById('donebox');
    if(p.total&&p.feitas===p.total){done.hidden=false;done.innerHTML=`<b class="num">${pct}%</b>${p.certas} de ${p.total} certas.${p.certas<p.total?` <a href="${R}/erros">Revisar os erros</a>`:''}`;}
    else done.hidden=true;
    contarErros();
  }

  /* ---------- questão ---------- */
  function cartao(q,idx,ids){
    const el=document.createElement('article'); el.className='q'; el.id='q-'+q.id;
    const num=modo==='prova'&&!q.inedita?`Questão ${q.pos}`:`Questão ${idx+1}`;
    const origem=q.inedita?'<span class="tag ined">Inédita</span>'
      :`<span class="tag">${esc(C.provas[q.prova]?C.provas[q.prova].nome:q.prova)} · Q${esc(q.pos)}</span>`;
    const tag=modo==='prova'?`<span class="tag">${esc(nomeT(q.topic))}</span>`
      :origem+(modo==='erros'?` <span class="tag">${esc(nomeT(q.topic))}</span>`:'');
    const kind=q.type==='card'?'<span class="tag k">pergunta aberta</span>':'';
    let h=`<div class="qh"><span class="qn">${num}</span>${tag}${kind}</div><div class="enun">${q.enun}</div>`;
    if(q.imp) h+=`<div class="imp">Pergunta implícita (não consta no PDF): ${esc(q.imp)}</div>`;
    if(q.img) for(const f of (Array.isArray(q.img)?q.img:[q.img])){
      const src=typeof f==='string'?f:f.src, leg=typeof f==='string'?'':f.leg;
      h+=`<figure class="qimg"><img src="${esc(caminho(src))}" alt="${esc(leg||'Figura da questão '+q.pos)}" loading="lazy">`
        +(leg?`<figcaption>${esc(leg)}</figcaption>`:'')+`</figure>`;
    }
    el.innerHTML=h;
    const sec=secaoDe[q.id];
    const link=`<a class="golink" href="${R}/resumo/${q.topic}${sec?'/s'+sec:''}">Revisar ${sec?'a seção no resumo':'o resumo de '+esc(nomeT(q.topic))} →</a>`;
    const extras=(q.warn?`<div class="box warn"><div class="h">Atenção</div>${q.warn}</div>`:'')+(q.note?`<div class="box note"><div class="h">Nota</div>${q.note}</div>`:'')+
      (q.inedita?`<div class="box note"><div class="h">Questão inédita</div>Ângulo nunca cobrado nas provas: ${esc(q.angulo||'')}. Base: ${esc(q.base||'resumos da tutoria')}.</div>`:'');

    if(q.type==='mc'){
      const ul=document.createElement('ul'); ul.className='opts';
      const p=perm(q), escolha=prog.ans[q.id];
      const riscos=riscados[q.id]||(riscados[q.id]=new Set());
      p.forEach((orig,pi)=>{
        const li=document.createElement('li'), b=document.createElement('button'); b.className='opt';
        b.innerHTML=`<span class="l">${LET[pi]}</span><span>${q.opts[orig]}</span>`+(escolha!==undefined&&!q.inedita?`<span class="o" title="Letra na prova original">PDF ${LET[orig]}</span>`:'');
        // depois de responder, o risco some da alternativa certa, para ela não ficar apagada
        if(riscos.has(orig)&&!(escolha!==undefined&&orig===q.ans)) li.classList.add('riscada');
        if(escolha!==undefined){
          b.disabled=true;
          b.classList.add(orig===q.ans?'ok':orig===escolha?'bad':'dim');
          li.appendChild(b);
        } else {
          b.onclick=()=>{prog.ans[q.id]=orig; salvar(); el.replaceWith(cartao(q,idx,ids)); atualizaPlacar(ids);};
          const x=document.createElement('button'); x.className='risca'; x.type='button'; x.textContent='×';
          x.title='Riscar esta alternativa';
          x.setAttribute('aria-label',`Riscar a alternativa ${LET[pi]}`);
          x.setAttribute('aria-pressed',String(riscos.has(orig)));
          x.onclick=()=>{
            riscos.has(orig)?riscos.delete(orig):riscos.add(orig);
            li.classList.toggle('riscada',riscos.has(orig));
            x.setAttribute('aria-pressed',String(riscos.has(orig)));
          };
          li.appendChild(b); li.appendChild(x);
        }
        ul.appendChild(li);
      });
      el.appendChild(ul);
      if(escolha!==undefined){
        const certo=escolha===q.ans, letra=LET[p.indexOf(q.ans)];
        const fb=document.createElement('div');
        fb.innerHTML=`<div class="verdict ${certo?'ok':'bad'}" role="status">${certo?'Certo.':'Errado. A correta é a '+letra+'.'}</div>`+
          `<div class="box com"><div class="h">Gabarito comentado</div>${q.com||''}`+
          (q.official&&!q.inedita?`<div class="fine">Gabarito oficial: letra ${esc(q.official)} do PDF. Letras citadas no comentário seguem o PDF (etiqueta “PDF” em cada alternativa).</div>`:'')+
          `</div>`+extras+link;
        el.appendChild(fb);
      }
    } else if(prog.rev[q.id]){
      if(q.answer){const a=document.createElement('div');
        a.innerHTML=`<div class="box ans"><div class="h">Resposta esperada</div>${q.answer}</div>`; el.appendChild(a);}

      const marca=prog.self[q.id], auto=document.createElement('div'); auto.className='auto';
      const remarcar=v=>{if(v===undefined) delete prog.self[q.id]; else prog.self[q.id]=v;
        salvar(); el.replaceWith(cartao(q,idx,ids)); atualizaPlacar(ids);};
      if(marca===undefined){
        auto.innerHTML='<span class="p">Comparando com a resposta esperada, como você foi?</span>';
        [['Acertei',true,'ok'],['Errei',false,'bad']].forEach(([t,v,c])=>{
          const b=document.createElement('button'); b.className='btn self '+c; b.textContent=t;
          b.onclick=()=>remarcar(v); auto.appendChild(b);
        });
      } else {
        auto.innerHTML=`<span class="verdict ${marca?'ok':'bad'}" role="status">Você marcou: ${marca?'acertei':'errei'}.</span>`;
        const b=document.createElement('button'); b.className='btn mini'; b.textContent='Trocar';
        b.onclick=()=>remarcar(undefined); auto.appendChild(b);
      }
      el.appendChild(auto);

      const fb=document.createElement('div');
      fb.innerHTML=(q.com?`<div class="box com"><div class="h">Comentário</div>${q.com}</div>`:'')+extras+link;
      el.appendChild(fb);
    } else {
      const b=document.createElement('button'); b.className='reveal'; b.textContent='Responda de cabeça e toque para ver';
      b.onclick=()=>{prog.rev[q.id]=true; salvar(); el.replaceWith(cartao(q,idx,ids));}; el.appendChild(b);
    }
    return el;
  }

  function telaQuestoes(alvo){
    const ids=idsDo(modo,chave);
    let titulo, desc, refazer;
    if(modo==='prova'&&C.provas[chave].inedita){titulo='Questões inéditas'; desc=C.provas[chave].descricao+' As alternativas são embaralhadas.'; refazer='Refazer inéditas';}
    else if(modo==='prova'){titulo=C.provas[chave].descricao||C.provas[chave].nome; desc='Ordem original da prova. As alternativas são embaralhadas.'; refazer='Refazer prova';}
    else if(modo==='erros'){titulo='Questões que você errou'; desc='Todas as provas e problemas. Refaça até zerar a lista.'; refazer='Tentar de novo';}
    else {titulo=nomeT(chave); desc=C.topicos[chave].descricao||''; refazer='Refazer problema';}
    $main.innerHTML=`<div class="col"><section class="panel-head"><div class="t">${esc(titulo)}</div><div class="d">${esc(desc)}</div>
      <div class="stats"><div class="bar"><i id="bar"></i></div><span class="n num" id="cnt"></span>
      <button class="btn" id="refazer">${refazer}</button>
      ${modo==='topico'?`<a class="btn" href="${R}/resumo/${chave}">Ler resumo</a>`:''}</div></section>
      <div id="lista"></div><div class="done" id="donebox" hidden></div></div>`;
    const $ref=document.getElementById('refazer');
    if(!ids.length){
      document.getElementById('lista').innerHTML=`<p class="vazio">${modo==='erros'?'Nenhum erro registrado. Resolva questões em “Por problema” ou “Simulado” e os erros aparecem aqui.':'Sem questões aqui.'}</p>`;
      $ref.hidden=true;
    }
    // confirmação em dois toques (o viewer de Artifacts não mostra confirm())
    let armado=null;
    $ref.onclick=()=>{
      if(modo!=='erros' && !armado){
        $ref.textContent='Toque de novo para apagar as respostas'; $ref.classList.add('perigo');
        armado=setTimeout(()=>{armado=null; $ref.textContent=refazer; $ref.classList.remove('perigo');},4000);
        return;
      }
      clearTimeout(armado);
      ids.forEach(id=>{delete prog.ans[id]; delete prog.self[id]; if(modo!=='erros') delete prog.rev[id]; delete perms[id]; delete riscados[id];});
      salvar(); desenhar([modo,chave]); scrollTo({top:0,behavior:'smooth'});
    };
    const lista=document.getElementById('lista');
    ids.forEach((id,i)=>lista.appendChild(cartao(byId[id],i,ids)));
    atualizaPlacar(ids);
    if(alvo&&byId[alvo]){
      const el=document.getElementById('q-'+alvo);
      if(el){ el.classList.add('alvo'); requestAnimationFrame(()=>el.scrollIntoView({block:'start'})); }
    }
  }

  /* ---------- resumo ---------- */
  function telaResumo(sec){
    const k=chave, c=C.conteudo[k]||{html:'<p>Sem resumo para este tópico.</p>'};
    const titulo=c.titulo||c.title||nomeT(k);
    const fixHtml=h=>(h||'').replace(/(<img[^>]*\ssrc=")(?!data:|https?:|\/)([^"]+)"/g,(_,a,src)=>a+BASE+src+'"');
    const nQ=Q.filter(q=>q.topic===k).length, nReais=Q.filter(q=>q.topic===k&&!q.inedita).length, RK=R+'/resumo/'+k;

    let doc=`<h2>${esc(titulo)}</h2><p class="fonte">${c.fonte?esc(c.fonte)+' · ':''}cobre as ${nReais} questões de ${esc(nomeT(k))}${nQ>nReais?` (+ ${nQ-nReais} inéditas)`:''}</p>`;
    if(c.essencial&&c.essencial.length) doc+=`<section class="essencial"><div class="h">Se só der tempo de ler isto</div><ol>${c.essencial.map(x=>`<li>${x}</li>`).join('')}</ol></section>`;
    doc+=`<div id="corpo">${fixHtml(c.html)}</div>`;
    const extras=[];
    if(c.comoCai&&c.comoCai.length){
      const itens=c.comoCai.slice().sort((a,b)=>(b.ids||[]).length-(a.ids||[]).length);
      doc+=`<section class="blk" id="x-cai"><h3>Como cai na prova</h3><ul class="cai">${itens.map(i=>{
        const n=(i.ids||[]).length;
        return `<li><div class="f num">${n}<small>${n===1?'questão':'questões'}</small></div><div><div class="tt">${i.tema}${i.secao?` <a href="${RK}/s${i.secao}" data-s="s${i.secao}">ver seção</a>`:''}</div>${i.dica?`<div class="dc">${i.dica}</div>`:''}
          <div class="ids">${(i.ids||[]).filter(id=>byId[id]).map(id=>`<a href="${R}/topico/${byId[id].topic}" data-q="${esc(id)}">${esc(id)}</a>`).join('')}</div></div></li>`;}).join('')}</ul></section>`;
      extras.push(['x-cai','Como cai na prova']);
    }
    if(c.pegadinhas&&c.pegadinhas.length){
      doc+=`<section class="blk" id="x-peg"><h3>Pegadinhas das provas</h3><ul class="peg">${c.pegadinhas.map(p=>`<li>${p}</li>`).join('')}</ul></section>`;
      extras.push(['x-peg','Pegadinhas']);
    }
    if(c.flash&&c.flash.length){
      doc+=`<section class="blk" id="x-flash"><h3>Teste rápido</h3><p class="dc">Responda de cabeça antes de abrir. Marque o que ainda não sabe.</p><div class="flash">${c.flash.map((f,i)=>{
        const key=k+':'+i, v=prog.flash[key];
        return `<details class="fc${v===1?' ok':v===0?' nao':''}" data-k="${esc(key)}"><summary>${f.p}</summary><div class="r">${f.r}<div class="sabe"><button data-v="1"${v===1?' class="on"':''}>Sabia</button><button data-v="0"${v===0?' class="on"':''}>Não sabia</button></div></div></details>`;}).join('')}</div></section>`;
      extras.push(['x-flash','Teste rápido']);
    }
    doc+=`<p class="paraq"><a class="btn pri" href="${R}/topico/${k}">Fazer as ${nQ} questões de ${esc(nomeT(k))} →</a></p>`;

    $main.innerHTML=`<div class="resumo"><nav class="toc" aria-label="Seções"></nav><article class="doc">${doc}</article></div>`;
    const corpo=document.getElementById('corpo');
    const secs=[...corpo.querySelectorAll('h3')].map((h,i)=>{h.id='s'+(i+1); return [h.id,h.textContent.replace(/^\s*\d+[.)]\s*/,'')];});
    const li=([id,t])=>`<li><a href="${RK}/${id}" data-s="${id}">${esc(t)}</a></li>`;
    const tocL=secs.map(li).join(''), tocX=extras.map(li).join('');
    document.querySelector('.toc').innerHTML=`<div class="h">Neste resumo</div><ol>${tocL}</ol>${tocX?`<ol class="sep">${tocX}</ol>`:''}`;
    document.querySelector('.doc .fonte').insertAdjacentHTML('afterend',`<details class="toc-m"><summary>Seções (${secs.length+extras.length})</summary><ol>${tocL}${tocX}</ol></details>`);

    // seções: rolar sem criar nova entrada no histórico
    $main.querySelectorAll('a[data-s]').forEach(a=>a.onclick=e=>{e.preventDefault(); ir(a.getAttribute('href'),false); const d=a.closest('details'); if(d) d.open=false;});
    $main.querySelectorAll('a[data-q]').forEach(a=>a.onclick=e=>{e.preventDefault(); const q=byId[a.dataset.q]; ir(R+'/topico/'+q.topic);
      requestAnimationFrame(()=>{const el=document.getElementById('q-'+q.id); if(el) el.scrollIntoView({block:'start'});});});
    $main.querySelectorAll('.fc button').forEach(b=>b.onclick=()=>{const d=b.closest('.fc'); prog.flash[d.dataset.k]=+b.dataset.v; salvar();
      d.classList.toggle('ok',b.dataset.v==='1'); d.classList.toggle('nao',b.dataset.v==='0'); d.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));});

    // destaca a seção visível no sumário
    const links=[...document.querySelectorAll('.toc a')];
    const alvos=[...secs,...extras].map(([id])=>document.getElementById(id)).filter(Boolean);
    if('IntersectionObserver' in window && alvos.length){
      const io=new IntersectionObserver(es=>{es.forEach(e=>{ if(e.isIntersecting) links.forEach(l=>l.classList.toggle('on',l.dataset.s===e.target.id)); });},{rootMargin:'0px 0px -75% 0px'});
      alvos.forEach(a=>io.observe(a));
    }
    if(sec) requestAnimationFrame(()=>{const el=document.getElementById(sec); if(el) el.scrollIntoView({block:'start'});});
    return sec;
  }

  /* ---------- atlas de imagens ---------- */
  function telaImagens(){
    const figs=ATLAS.filter(e=>e.topic===chave);
    $main.innerHTML=`<div class="col"><section class="panel-head">
      <div class="t">${esc(nomeT(chave))} — imagens das provas</div>
      <div class="d">${figs.length} figura${figs.length>1?'s':''}, com o que o gabarito diz que é cada seta ou número.
      Figuras repetidas entre as turmas aparecem uma vez só.</div></section>
      <div class="atlas" id="atlas"></div></div>`;
    const cx=document.getElementById('atlas');
    figs.forEach((e,i)=>{
      const fig=document.createElement('figure'); fig.className='fig';
      const provas=[...new Set(e.ids.map(id=>id.split('-')[0]))].join(' · ');
      fig.innerHTML=`<img src="${esc(caminho(e.img))}" alt="${esc(e.titulo)}" loading="${i<2?'eager':'lazy'}">
        <figcaption>
          <h3>${esc(e.titulo)}</h3>
          <ol class="legenda">${e.itens.map(it=>`<li><b class="mk">${esc(it.n)}</b><span>${it.t}</span></li>`).join('')}</ol>
          ${e.nota?`<p class="obs">${e.nota}</p>`:''}
          <p class="fonte">Cai em ${esc(provas)} · ${e.ids.map(id=>{
            const q=byId[id];
            return q?`<a href="${R}/prova/${esc(q.prova)}/${esc(id)}">${esc(id.replace('-',' Q'))}</a>`:'';
          }).filter(Boolean).join(' · ')}</p>
        </figcaption>`;
      cx.appendChild(fig);
    });
    scrollTo({top:0});
  }

  /* ---------- flashcards ---------- */
  let fcDeck=[], fcPos=0, fcAberto=false, fcMisturado=false;

  function telaCartoes(){
    fcDeck=BARALHO.filter(c=>c.topic===chave);
    if(fcMisturado) fcDeck=shuffle(fcDeck);
    const prox=fcDeck.findIndex(c=>!(c.id in prog.fc));
    fcPos=prox<0?0:prox; fcAberto=false;
    $main.innerHTML=`<div class="col"><section class="panel-head">
      <div class="t">${esc(nomeT(chave))} — cartões</div>
      <div class="d">Olhe a figura, responda de cabeça e só então vire o cartão.</div>
      <div class="stats"><div class="bar"><i id="bar"></i></div><span class="n num" id="cnt"></span>
      <button class="btn" id="misturar">${fcMisturado?'Ordem original':'Embaralhar'}</button>
      <button class="btn" id="zerar">Recomeçar</button></div></section>
      <div id="cartao"></div></div>`;
    document.getElementById('misturar').onclick=()=>{fcMisturado=!fcMisturado; telaCartoes();};
    let armado=null; const $z=document.getElementById('zerar');
    $z.onclick=()=>{
      if(!armado){ $z.textContent='Toque de novo para apagar'; $z.classList.add('perigo');
        armado=setTimeout(()=>{armado=null; $z.textContent='Recomeçar'; $z.classList.remove('perigo');},4000); return; }
      clearTimeout(armado);
      fcDeck.forEach(c=>delete prog.fc[c.id]); salvar(); telaCartoes();
    };
    pintaCartao();
  }

  function pintaCartao(){
    const el=document.getElementById('cartao'); if(!el) return;
    const feitos=fcDeck.filter(c=>c.id in prog.fc), certos=feitos.filter(c=>prog.fc[c.id]);
    const bar=document.getElementById('bar');
    if(bar) bar.style.width=(fcDeck.length?100*feitos.length/fcDeck.length:0)+'%';
    document.getElementById('cnt').innerHTML=`<b>${feitos.length}</b>/${fcDeck.length} vistos · <b>${certos.length}</b> acertos`;
    if(!fcDeck.length){ el.innerHTML='<p class="vazio">Sem cartões aqui.</p>'; return; }

    const c=fcDeck[fcPos], marca=prog.fc[c.id];
    el.innerHTML=`<article class="cartao">
      <div class="cab"><span class="qn">${fcPos+1}/${fcDeck.length}</span><span class="tag">${esc(c.fig)}</span>
        ${marca===undefined?'':`<span class="tag ${marca?'ok':'bad'}">${marca?'acertou':'errou'}</span>`}</div>
      <img src="${esc(caminho(c.img))}" alt="${esc(c.fig)}">
      <p class="pergunta">${c.p}</p>
      <div id="verso"></div>
      <div class="nav"><button class="btn" id="ant" ${fcPos===0?'disabled':''}>← Anterior</button>
        <button class="btn" id="prox" ${fcPos===fcDeck.length-1?'disabled':''}>Próximo →</button></div>
    </article>`;
    const verso=document.getElementById('verso');
    if(fcAberto||marca!==undefined){
      verso.innerHTML=`<div class="resposta">${c.r}</div>`;
      const row=document.createElement('div'); row.className='auto';
      if(marca===undefined){
        row.innerHTML='<span class="p">Você acertou?</span>';
        [['Acertei',true,'ok'],['Errei',false,'bad']].forEach(([t,v,k])=>{
          const b=document.createElement('button'); b.className='btn self '+k; b.textContent=t;
          b.onclick=()=>{prog.fc[c.id]=v; salvar(); avanca();}; row.appendChild(b);
        });
      } else {
        const b=document.createElement('button'); b.className='btn mini'; b.textContent='Trocar';
        b.onclick=()=>{delete prog.fc[c.id]; salvar(); fcAberto=true; pintaCartao();}; row.appendChild(b);
      }
      verso.appendChild(row);
    } else {
      const b=document.createElement('button'); b.className='reveal'; b.textContent='Ver resposta';
      b.onclick=()=>{fcAberto=true; pintaCartao();}; verso.appendChild(b);
    }
    const ant=document.getElementById('ant'), prox=document.getElementById('prox');
    ant.onclick=()=>{fcPos--; fcAberto=false; pintaCartao(); scrollTo({top:0});};
    prox.onclick=()=>{fcPos++; fcAberto=false; pintaCartao(); scrollTo({top:0});};
  }

  function avanca(){
    if(fcPos<fcDeck.length-1){ fcPos++; fcAberto=false; pintaCartao(); scrollTo({top:0}); }
    else pintaCartao();
  }

  function desenhar([m,k,sec]){
    const antes=modo;
    modo=['topico','prova','resumo','erros'].includes(m)||(m==='imagens'&&temAtlas)||(m==='cartoes'&&temCartoes)?m:'topico';
    let keys=modo==='prova'?PRO:TOP;
    if(modo==='imagens') keys=keys.filter(x=>ATLAS.some(e=>e.topic===x));
    if(modo==='cartoes') keys=keys.filter(x=>BARALHO.some(c=>c.topic===x));
    chave=keys.includes(k)?k:keys[0];
    if(modo==='erros'&&antes!=='erros') errosSnap=null;
    cabecalho(); contarErros();
    if(modo==='resumo') return telaResumo(sec);
    if(modo==='imagens') return telaImagens();
    if(modo==='cartoes') return telaCartoes();
    telaQuestoes(sec);
    return sec&&byId[sec]?sec:null;
  }
  return {desenhar};
}

mostrar(location.hash);
})();
