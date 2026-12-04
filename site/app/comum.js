/* Tema e progresso salvos no navegador (por pessoa/dispositivo). */
(function(){
  const root=document.documentElement;
  try{const t=localStorage.getItem('estudo-tema'); if(t==='light'||t==='dark') root.setAttribute('data-theme',t);}catch(e){}

  const SOL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  const LUA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  function atual(){return root.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');}

  window.Estudo={
    ligarTema(btn){
      const pinta=()=>{const d=atual()==='dark'; btn.innerHTML=d?SOL:LUA; btn.setAttribute('aria-label',d?'Usar tema claro':'Usar tema escuro');};
      btn.onclick=()=>{const n=atual()==='dark'?'light':'dark'; root.setAttribute('data-theme',n); try{localStorage.setItem('estudo-tema',n);}catch(e){} pinta();};
      try{matchMedia('(prefers-color-scheme: dark)').addEventListener('change',pinta);}catch(e){}
      pinta();
    },
    /* progresso: {ans:{id:indiceOriginal}, rev:{id:true}, self:{id:true|false}, flash:{chave:1|0}}
       self guarda o "acertei/errei" que você marca nas questões discursivas */
    lerProgresso(slug){
      try{const p=JSON.parse(localStorage.getItem('estudo:'+slug)||'null'); if(p&&p.ans) return {ans:p.ans,rev:p.rev||{},self:p.self||{},fc:p.fc||{},flash:p.flash||{}};}catch(e){}
      return {ans:{},rev:{},self:{},fc:{},flash:{}};
    },
    salvarProgresso(slug,p){try{localStorage.setItem('estudo:'+slug,JSON.stringify(p));}catch(e){}},
    esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));},
    diasAte(iso){
      if(!iso) return null;
      const d=new Date(iso+'T00:00:00'); if(isNaN(d)) return null;
      const h=new Date(); h.setHours(0,0,0,0);
      return Math.round((d-h)/864e5);
    }
  };
})();
