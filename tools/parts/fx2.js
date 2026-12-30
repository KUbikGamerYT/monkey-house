const FXS=(()=>{const sh=document.createElement('div');sh.className='msheet fxSheet';sh.innerHTML='<div class="in"><div class="mh"><h2></h2><button class="mx" type="button" aria-label="Cerrar">×</button></div><div class="mb"></div></div>';document.body.appendChild(sh);
 const close=()=>sh.classList.remove('on');sh.addEventListener('click',e=>{if(e.target===sh||e.target.closest('.mx'))close()});return {sh,close,mb:sh.querySelector('.mb')}})();
const fxNames=()=>[$('n0').value||cfg.names[0],$('n1').value||cfg.names[1]];
const fxMes=h=>new Date(h+'-15').toLocaleDateString('es-ES',{month:'long',year:'numeric'});
function openFx(i){const f=i>=0?draftFixed[i]:{name:'',amount:'',de:'ambos'};const N=fxNames(),de=deOf(f),v=isVar(f),ends=!!f.hasta,mb=FXS.mb;
 FXS.sh.querySelector('h2').textContent=i>=0?f.name:'Nuevo gasto fijo';
 const sug=['Alquiler','Luz','Agua','Fibra','Móvil','Gimnasio','Seguro','Préstamo'].filter(n=>!draftFixed.some(x=>(x.name||'').toLowerCase()===n.toLowerCase()));
 mb.innerHTML=(i<0&&sug.length?`<div class="fxSug">${sug.map(n=>`<button type="button" data-sug="${n}">${FIXE(n)} ${n}</button>`).join('')}</div>`:'')+
 `<label class="f">Nombre<input id="fxeN" maxlength="30" value="${esc(f.name)}" placeholder="Alquiler"></label>
 <label class="f">Cuánto al mes<input id="fxeA" type="number" inputmode="decimal" min="0" step="0.01" value="${f.amount===''?'':esc(f.amount)}" placeholder="0 €"></label>
 <div class="fxQ"><span>¿De quién es?</span><div class="seg" id="fxeD">${[['ambos','De la casa'],['0',N[0]],['1',N[1]]].map(([k,l])=>`<button type="button" data-v="${k}" aria-pressed="${de===k}">${esc(l)}</button>`).join('')}</div></div>
 <div class="fxQ"><span>¿El importe cambia cada mes?</span><div class="seg" id="fxeT"><button type="button" data-v="fijo" aria-pressed="${!v}">Siempre igual</button><button type="button" data-v="var" aria-pressed="${v}">Varía (luz, agua)</button></div></div>
 <label class="fxSw"><input type="checkbox" id="fxeE" ${ends?'checked':''}><span>Se acaba en una fecha<small>Un préstamo o una cuota, por ejemplo. Si se paga siempre, déjalo apagado.</small></span></label>
 <label class="f" id="fxeHw" style="${ends?'':'display:none'}">Último mes que se paga<input id="fxeH" type="month" value="${esc(f.hasta||'')}"></label>
 <button class="go wide" type="button" id="fxeOk">${i>=0?'Guardar cambios':'Añadir'}</button>`+(i>=0?'<button class="fxDel2" type="button" id="fxeDel">Borrar este gasto</button>':'');
 const g=id=>mb.querySelector('#'+id);
 mb.querySelectorAll('.seg').forEach(s=>s.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;s.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}));
 mb.querySelectorAll('[data-sug]').forEach(b=>b.onclick=()=>{g('fxeN').value=b.dataset.sug;if(/luz|agua/i.test(b.dataset.sug))g('fxeT').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.v==='var')));if(/préstamo/i.test(b.dataset.sug)){g('fxeE').checked=true;g('fxeHw').style.display=''}mb.querySelectorAll('[data-sug]').forEach(x=>x.classList.toggle('on',x===b));g('fxeA').focus()});
 g('fxeE').onchange=()=>{g('fxeHw').style.display=g('fxeE').checked?'':'none'};
 g('fxeOk').onclick=()=>{const n=g('fxeN').value.trim(),a=g('fxeA').value;if(!n){g('fxeN').focus();toast('Ponle un nombre');return}if(a===''||!(+a>=0)){g('fxeA').focus();toast('Pon cuánto es al mes');return}
  const o={...f,id:f.id||uid(),name:n.slice(0,30),amount:+a,de:g('fxeD').querySelector('[aria-pressed=true]').dataset.v};
  if(g('fxeT').querySelector('[aria-pressed=true]').dataset.v==='var')o.tipo='var';else delete o.tipo;
  const h=g('fxeH').value;if(g('fxeE').checked&&h)o.hasta=h;else delete o.hasta;
  if(i>=0)draftFixed[i]=o;else draftFixed.push(o);renderFixed();FXS.close();$('saveSet').click()};
 const d=g('fxeDel');if(d)d.onclick=()=>{if(!d.classList.contains('arm')){d.classList.add('arm');d.textContent='¿Seguro? Toca otra vez para borrarlo';setTimeout(()=>{if(d.isConnected){d.classList.remove('arm');d.textContent='Borrar este gasto'}},3500);return}
  draftFixed.splice(i,1);renderFixed();FXS.close();$('saveSet').click()};
 requestAnimationFrame(()=>FXS.sh.classList.add('on'))}
document.addEventListener('click',e=>{const b=e.target.closest('[data-fxo]');if(b){e.preventDefault();openFx(+b.dataset.fxo)}});
function renderFixed2(){$('fxD').innerHTML=deOpts('ambos');const N=fxNames(),now=NOW();
 $('fixed').innerHTML=draftFixed.map((f,i)=>{const de=deOf(f),old=f.hasta&&f.hasta<now;const tags=[de==='ambos'?'De la casa':'De '+N[+de],isVar(f)?'varía cada mes':'',f.hasta?(old?'⚠️ terminó en ':'hasta ')+fxMes(f.hasta):''].filter(Boolean).join(' · ');
  return `<li class="fx2${old?' old':''}"><button type="button" class="fxOpen" data-fxo="${i}"><span class="fxIc">${FIXE(f.name)}</span><span class="fxTx"><b>${esc(f.name)}</b><small>${esc(tags)}</small></span><span class="fxAm num">${eur(+f.amount||0)}</span><span class="fxCh">›</span></button></li>`}).join('')+
  `<li class="fx2 add"><button type="button" class="fxOpen" data-fxo="-1"><span class="fxIc">+</span><span class="fxTx"><b>Añadir gasto fijo</b><small>Alquiler, luz, un préstamo…</small></span></button></li>`}
