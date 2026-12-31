import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
n0=s.count('@media (max-width:760px){\n.fab{')
assert n0==1,n0
s=s.replace('@media (max-width:760px){\n.fab{','@media all{\n.fab{')
s=s.replace("matchMedia('(max-width:760px)').matches","true")

# --- source patches: day groups, fixed list split, category tiles ---
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
rep('<ul class="list" id="movs"></ul>','<ul class="list" id="movs"></ul><div class="more" id="movMore">Desliza para ver más</div><details class="fxDet" id="fxDet"><summary><span>Fijos del mes</span><b class="num" id="fxTot"></b></summary><ul class="list" id="fxList"></ul></details>')
rep(" $('movs').innerHTML=list.map(x=>{",r""" const dayHdr=dt=>{const d=new Date(dt+'T12:00'),t=new Date();t.setHours(12,0,0,0);const df=Math.round((t-d)/864e5);const lb=df===0?'Hoy':df===1?'Ayer':d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'short'});const tot=list.filter(y=>y.date===dt&&y.kind==='gasto').reduce((a,y)=>a+y.amount,0);return `<li class="day"><span>${lb}</span>${tot?`<b class="num">−${eur(tot)}</b>`:''}</li>`};let _pd=null;
 $('movs').innerHTML=list.map(x=>{const _h=x.date!==_pd?(_pd=x.date,dayHdr(x.date)):'';""")
rep("return `<li><span class=\"ic\" style=\"background:color-mix(in srgb,${ic[1]} 14%,transparent)\">","return _h+`<li class=\"mv\"><span class=\"ic\" style=\"background:color-mix(in srgb,${ic[1]} 14%,transparent)\">")
rep("<div class=\"s\">${d} · ${esc(NW[x.who]||'?')}","<div class=\"s\">${esc(NW[x.who]||'?')}")
rep(".join('')+fixRows;",".join('');{const fl=$('fxList');if(fl){fl.innerHTML=fixRows;$('fxTot').textContent='−'+eur0(FX.reduce((a,f)=>a+amtOf(f),0)+[0,1].reduce((a,i)=>a+prevOf(i),0))}}")
rep('<div class="wpic m-${v.k}">${monkey(v.k,true)}</div>','<div class="wpic2" style="--c:${CHIPC[v.k]}"><span>${({fiesta:\'✓\',tranqui:\'✓\',preocupado:\'⏳\',rojo:\'✕\',dudoso:\'?\'})[v.k]||\'•\'}</span></div>')
rep("return[c.n,v,c.c,+budgets()[k]||0]})","return[c.n,v,c.c,+budgets()[k]||0,c.e]})")
rep("const rows=[['Fijos',s.fix,'var(--fix)',0]","const rows=[['Fijos',s.fix,'var(--fix)',0,'🏠']")
i=s.find("$('catBars').innerHTML=rows.map(");j=s.find("\n",i)
s=s[:i]+r"""{const vr=rows.filter(r=>r[1]>0&&r[0]!=='Fijos'),tv=vr.reduce((a,r)=>a+r[1],0)||1;$('catBars').innerHTML=vr.length?`<div class="cstack">${vr.map(r=>`<i style="flex-grow:${r[1]};background:${r[2]}"></i>`).join('')}</div><div class="ctiles">${vr.map((r,i)=>{const pc=Math.round(r[1]/tv*100);return `<div class="ct${i===0?' big':''}" style="--c:${r[2]};--p:${pc}"><span class="ring"><span>${r[4]||'•'}</span></span><span class="cn">${esc(r[0])}</span><b class="num">${eur0(r[1])}</b><small>${pc} % de lo gastado</small></div>`}).join('')}</div>`:'<p class="hint">Sin gastos este mes.</p>'}"""+s[j:]

rep("<label class=\"f\">Súper al mes (estimación inicial, €)<input id=\"supE\" type=\"number\" min=\"0\" step=\"10\"></label>","<label class=\"f\">Súper al mes (estimación inicial, €)<input id=\"supE\" type=\"number\" min=\"0\" step=\"10\"></label><label class=\"f\">Meta de ahorro al mes, entre los dos (€)<input id=\"metaA\" type=\"number\" min=\"0\" step=\"10\"></label>")
rep("superEst:Math.max(0,+$('supE').value||0),","superEst:Math.max(0,+$('supE').value||0),metaAhorro:Math.max(0,+$('metaA').value||0),")
rep("$('supE').value=superEst();","$('supE').value=superEst();$('metaA').value=cfg.metaAhorro??400;")
rep("  $('saveRow').innerHTML=(closed?","  window.__meta=[+(cfg.metaAhorro??400)||0,closed?c.ahorro:Math.max(0,s.avail)/2,closed,cur.toLocaleDateString('es-ES',{month:'long'})];window.renderMeta&&window.renderMeta();\n  $('saveRow').innerHTML=(closed?")

rep(" // welcome\n"," window.__hub={free:Math.max(0,s.avail),inc:s.inc,prev:[0,1].reduce((a,i)=>a+prevOf(i),0),saved:totalSaved(),nprev:previs.length,wishes:deseos.map(w=>affordOf(+w.price||0,w.name).k)};window.updHub&&window.updHub();\n // welcome\n")

rep("inicio:cfg.inicio||NOW(),","inicio:cfg.inicio||NOW(),reparto:cfg.reparto||{},")
rep(" window.__hub={"," window.__saveCfg=async p=>{const c={...cfg,...p};const ok=demo?true:await put('casa','config',c);if(demo){cfg=c;render()}return ok};window.__plan={key,now:NOW(),days:new Date(+key.slice(0,4),+key.slice(5,7),0).getDate(),cats:CATS.filter(c=>!c.old).map(c=>({id:c.id,n:c.n,e:c.e,c:c.c})),spent:(()=>{const o={};for(const x of s.m)if(x.kind==='gasto')o[x.cat]=(o[x.cat]||0)+x.amount;return o})(),hist:movs.filter(x=>x.kind==='gasto'&&x.date).map(x=>[x.date.slice(0,7),x.cat,+x.amount||0]),reparto:cfg.reparto||{},fix:s.fix,start:START(),prevs:previs.map(p=>({id:p.id,name:p.name,price:+p.price||0,fecha:p.fecha,who:N[p.who]||'',cuota:pCuota(p),got:pCuota(p)*Math.min(pMonths(p),Math.max(0,mDiff(p.desde,key)+1))})).sort((a,b)=>a.fecha.localeCompare(b.fecha))};\n window.__hub={")
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p7.py').read())
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p8.py').read())
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p9.py').read())
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p10.py').read())
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p11.py').read())
exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/p12.py').read())

CSS=r'''
/* tabs noche */
:root{color-scheme:dark;--bg:#0e0d14;--card:rgba(255,255,255,.055);--ink:#f4f1ea;--mut:#a29fb0;--line:rgba(255,255,255,.09);--soft:rgba(255,255,255,.07);
--money:#ffc94d;--mint:#ffc94d;--free:#ffd34d;--sav:#8f7dff;--var:#ff7f66;--fix:#6e6a80;--cush:#3c3950;--res:#3c3950;--red:#ff6b5e;
--heroBg:transparent;--heroInk:#f4f1ea;--heroMut:#a29fb0;--photoBg:#1b1924;--deep:#0e0d14;--ease:cubic-bezier(.2,.8,.2,1)}
html{background:#0e0d14}
body{background:#0e0d14;color:var(--ink);padding-bottom:calc(110px + env(safe-area-inset-bottom,0px))!important;min-height:100vh}
.glow{position:fixed;inset:-20vh -20vw;z-index:-1;pointer-events:none;
 background:radial-gradient(40vmax 40vmax at 15% 10%,rgba(255,127,102,.30),transparent 60%),radial-gradient(45vmax 45vmax at 90% 35%,rgba(143,125,255,.28),transparent 60%),radial-gradient(40vmax 40vmax at 40% 95%,rgba(255,201,77,.14),transparent 60%);filter:saturate(1.1)}
@media(prefers-reduced-motion:no-preference){.glow{animation:drift 22s ease-in-out infinite alternate}}
@keyframes drift{to{transform:translate3d(4vw,-3vh,0) scale(1.08)}}
.band{padding-left:16px!important;padding-right:16px!important;padding-block:0!important}
.wrap{max-width:600px!important}
.main{grid-template-columns:minmax(0,1fr)!important}.col{gap:14px!important}
.card,.afford,details.card{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:26px!important;backdrop-filter:blur(24px) saturate(1.4);-webkit-backdrop-filter:blur(24px) saturate(1.4);box-shadow:0 10px 30px -18px rgba(0,0,0,.6)!important}
.apCard{background:#1a1822!important;border-radius:28px 28px 0 0!important;backdrop-filter:none}
h2{font-size:20px!important}
.hint,.sub{color:var(--mut)}
input,select{background:rgba(255,255,255,.06)!important;border:1px solid var(--line)!important;color:var(--ink)!important}
.go{background:var(--money)!important;color:#1b1500!important;font-weight:600!important}
.ghost,.buy,.chk{background:rgba(255,255,255,.08)!important;color:var(--ink)!important;border:1px solid var(--line)!important}
.seg{background:rgba(255,255,255,.07)!important}.seg button[aria-pressed=true]{background:rgba(255,255,255,.16)!important;color:var(--ink)!important}
.cats button{background:rgba(255,255,255,.07)!important;color:var(--ink)!important}
.cats button[aria-pressed=true]{background:var(--money)!important;color:#1b1500!important}
/* top bar */
.hero{background:transparent!important;padding-top:calc(env(safe-area-inset-top,0px) + 10px)!important;padding-bottom:0!important}
.top{justify-content:space-between!important;flex-wrap:nowrap!important;text-align:left!important}
.brand{justify-content:flex-start!important;align-items:center!important;gap:10px!important}
.brand::before{content:"";width:38px;height:38px;border-radius:50%;background:var(--ava) center/cover,#1b1924;box-shadow:0 0 0 2px rgba(255,201,77,.5)}
.brand{flex-wrap:nowrap!important}.top{margin-bottom:14px}@media(max-width:380px){.brand h1{display:none}}.brand h1{font-size:18px!important;white-space:nowrap}.brand small{display:none}
.month{background:rgba(255,255,255,.07)!important;border:1px solid var(--line)!important;margin:0!important}
.month b{min-width:0!important;padding:0 4px;white-space:nowrap;font-size:14px!important;text-transform:capitalize}
/* views */
.views{position:relative}
.view{display:none}
.view.on{display:block}
.view>*{margin-bottom:14px}
@media(prefers-reduced-motion:no-preference){
.view.on>*{animation:rise .55s var(--ease) both;animation-delay:calc(var(--i,0)*60ms)}
@keyframes rise{from{opacity:0;transform:translateY(18px) scale(.985)}}
}
.vh{display:flex;align-items:baseline;justify-content:space-between;margin:18px 4px 12px}
.vh h2{font-size:30px!important;letter-spacing:-.02em}
/* inicio */
.heroCard{position:relative;overflow:hidden;padding:20px!important}
.heroCard .heroGrid{grid-template-columns:88px minmax(0,1fr)!important;gap:16px!important;margin:0!important;text-align:left!important;align-items:center}
.heroCard .heroGrid>*{justify-self:stretch!important}
.heroCard .portrait{max-width:88px!important;border-radius:24px!important;box-shadow:0 0 0 2px rgba(255,255,255,.08)!important}
.heroCard .portrait .tag{display:none}
.heroCard .say{font-size:22px!important;text-align:left!important;line-height:1.2!important;margin:0!important}
.heroCard .sub{text-align:left!important;font-size:14px;margin:4px 0 0!important}
.bigK{font-size:13px;color:var(--mut);margin:18px 0 2px;letter-spacing:.02em}
.bigN{font-size:clamp(44px,13vw,60px);font-weight:700;letter-spacing:-.035em;line-height:1;font-variant-numeric:tabular-nums}
.saveRow{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px!important;margin:0 0 14px!important}
.sv{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:22px!important;padding:14px 16px!important;backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);display:flex;flex-direction:column;gap:2px;min-height:96px}
.sv span{font-size:13px;color:var(--mut)}.sv b{font-size:24px;font-weight:700;letter-spacing:-.02em}.sv small{font-size:12px;color:var(--mut);line-height:1.3}
.sv[hidden]{display:none!important}.sv:nth-child(1){grid-column:1/-1;background:linear-gradient(135deg,rgba(255,201,77,.22),rgba(255,127,102,.14))!important}
.sv:nth-child(1) b{font-size:34px;color:var(--money)}
.sv:nth-child(2) b{color:#b5a9ff}
.sv:last-child:nth-child(even){grid-column:1/-1}
.view[data-v=movs] .card:has(#movs) .head h2{display:none}
.pp{max-width:none!important;margin:0!important;gap:12px!important}
.pp>div{background:var(--card)!important;border:1px solid var(--line)!important;border-radius:22px!important;padding:14px 16px!important}
.pp b{color:var(--ink)!important;font-size:26px!important}
.monthCard .bar{height:12px!important;background:rgba(255,255,255,.08)!important;margin:12px 0 8px!important;border-radius:99px;overflow:hidden}
.bar>*{transition:width .8s var(--ease),flex-basis .8s var(--ease)}
.legend{color:var(--mut)!important}.figs b,.legend b{color:var(--ink)!important}
.figs{margin:12px 0 0!important}
.pieCard{padding:20px!important}
.pieRow{display:grid;grid-template-columns:132px minmax(0,1fr);gap:18px;align-items:center}
.pie{position:relative;width:132px;height:132px}
.pie svg{width:100%;height:100%;transform:rotate(-90deg);overflow:visible}
.pie circle{fill:none;stroke-width:13;stroke-linecap:round;transition:stroke-dasharray 1.1s var(--ease),stroke-dashoffset 1.1s var(--ease)}
.pie .trk{stroke:rgba(255,255,255,.07);stroke-linecap:butt}
.pie .ctr{position:absolute;inset:0;display:grid;place-content:center;text-align:center;line-height:1.05}
.pie .ctr b{font-size:26px;font-weight:700;letter-spacing:-.02em}.pie .ctr small{font-size:12px;color:var(--mut)}
.pieK{font-size:13px;color:var(--mut)}
.pieN{font-size:clamp(30px,9vw,40px);font-weight:700;letter-spacing:-.03em;line-height:1.05;color:var(--free);margin:2px 0 10px}
.pieF{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 12px}
.pieF span{font-size:12px;color:var(--mut);display:flex;flex-direction:column}.pieF b{font-size:16px;color:var(--ink);font-weight:650}
.pieCard .legend{margin-top:16px!important;gap:8px 14px!important}
.pieCard .figs,.pieCard #vine{display:none!important}
/* compact money list */
.saveRow{display:block!important;background:var(--card);border:1px solid var(--line);border-radius:26px;padding:6px 18px!important;backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px)}
.saveRow .sv{display:grid!important;grid-template-columns:minmax(0,1fr) auto;column-gap:12px;align-items:center;min-height:0!important;background:none!important;border:0!important;border-radius:0!important;padding:14px 0!important;backdrop-filter:none!important;border-top:1px solid var(--line)!important}
.saveRow .sv:not([hidden])~.sv{border-top:1px solid var(--line)!important}
.saveRow .sv:first-child,.saveRow .sv[hidden]+.sv{border-top:0!important}
.saveRow .sv span{grid-column:1;font-size:15px!important;color:var(--ink)!important}
.saveRow .sv small{grid-column:1;font-size:12px}
.saveRow .sv b{grid-column:2;grid-row:1/span 2;font-size:22px!important;text-align:right}
.saveRow .sv:last-child:nth-child(even){grid-column:auto}
.pp>div{padding:14px 16px!important}.pp small{font-size:12px;line-height:1.35}
.saveRow .sv[hidden]{display:none!important}
/* cuentas claras aire */
.aport{padding:18px!important;margin-bottom:20px!important;border-radius:20px!important;background:rgba(255,255,255,.05)!important}
.aport h3{margin-bottom:12px!important;line-height:1.3}
.aport .r{padding:10px 0!important;flex-wrap:wrap}
.aport .r+.r{border-top:1px solid var(--line)}
.per{gap:16px!important;margin-bottom:20px!important}
.per>div{padding:18px!important;border-radius:20px!important;background:rgba(255,255,255,.05)!important}
.per h3{margin-bottom:12px!important}
.per p{padding:5px 0;font-size:14.5px!important}
.per p.q{margin-top:10px!important;padding-top:12px!important}
.owe{margin:4px 0 10px!important;line-height:1.3}
#splitHint{line-height:1.55}
/* movimientos */
.list li.day{display:flex!important;justify-content:space-between;align-items:baseline;border:0!important;padding:18px 2px 6px!important;font-size:13px;font-weight:600;color:var(--mut);letter-spacing:.01em}.list li.day span::first-letter{text-transform:uppercase}
.list li.day b{font-weight:600;color:var(--mut)}
.list li.day+li{border-top:0!important}
.list li.mv[hidden],.list li.day[hidden]{display:none!important}
.more{text-align:center;color:var(--mut);font-size:13px;padding:14px 0 4px}.more[hidden]{display:none}
.list .s{overflow-wrap:normal!important;word-break:normal!important}
.fxAmt small{white-space:normal;max-width:11em;text-align:right}
.fxDet{margin:14px 0 4px;border-radius:18px;background:rgba(255,255,255,.04);padding:0 14px}
.fxDet summary{list-style:none;display:flex;justify-content:space-between;align-items:center;padding:14px 0;cursor:pointer;font-weight:600;font-size:15px}
.fxDet summary::-webkit-details-marker{display:none}
.fxDet summary span::before{content:"›";display:inline-block;margin-right:10px;color:var(--mut);transition:transform .3s var(--ease)}
.fxDet[open] summary span::before{transform:rotate(90deg)}
.fxDet summary b{color:var(--mut);font-weight:600}
.fxDet .list{padding-bottom:8px}
/* categorias */
@property --pp{syntax:'<number>';inherits:false;initial-value:0}
.cstack{display:flex;height:14px;border-radius:99px;overflow:hidden;gap:3px;margin:6px 0 18px}
.cstack i{display:block;min-width:4px;border-radius:99px;transform-origin:left}
@media(prefers-reduced-motion:no-preference){.view.on .cstack i{animation:grow .9s var(--ease) both}@keyframes grow{from{transform:scaleX(0)}}}
.bars{display:block!important}
.ctiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ct{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-rows:auto auto auto;column-gap:12px;align-items:center;padding:14px;border-radius:20px;background:color-mix(in srgb,var(--c) 12%,rgba(255,255,255,.03));border:1px solid color-mix(in srgb,var(--c) 22%,transparent)}
.ct .ring{grid-row:1/span 3;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;--pp:var(--p);background:conic-gradient(var(--c) calc(var(--pp)*1%),rgba(255,255,255,.08) 0);transition:--pp 1s var(--ease)}
@media(prefers-reduced-motion:no-preference){.view.on .ct .ring{animation:ring 1.1s var(--ease) both}@keyframes ring{from{--pp:0}}}
.ct .ring span{width:40px;height:40px;border-radius:50%;background:#16151d;display:grid;place-items:center;font-size:20px}
.ct .cn{font-size:13px;color:var(--mut);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ct b{font-size:19px;font-weight:700;letter-spacing:-.02em}
.ct small{font-size:11.5px;color:var(--mut);line-height:1.25}
.ct.big{grid-column:1/-1;padding:18px}.ct:not(.big):nth-child(even):last-child{grid-column:1/-1}
.ct.big .ring{width:72px;height:72px}.ct.big .ring span{width:56px;height:56px;font-size:28px}
.ct.big b{font-size:28px}.ct.big .cn{font-size:14px}
.wpic2{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 18%,transparent);border:1.5px solid color-mix(in srgb,var(--c) 55%,transparent);color:var(--c);font-weight:700;font-size:18px}
.metaCard{padding:20px!important}
.metaTop{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.metaTop .k{font-size:13px;color:var(--mut)}.metaTop .g{font-size:34px;font-weight:700;letter-spacing:-.03em;line-height:1.1}
.mchip{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:99px;font-size:13px;font-weight:650;white-space:nowrap}
.mchip.ok{background:rgba(255,211,77,.14);color:var(--free)}.mchip.no{background:rgba(255,127,102,.14);color:var(--var)}
.mbar{position:relative;height:12px;border-radius:99px;background:rgba(255,255,255,.08);margin:16px 0 8px;overflow:hidden}
.mbar i{position:absolute;inset:0 auto 0 0;border-radius:99px;background:linear-gradient(90deg,#8f7dff,#ffd34d);transition:width 1s var(--ease)}
.mbar.no i{background:linear-gradient(90deg,#ff7f66,#ffc94d)}
.mfoot{display:flex;justify-content:space-between;font-size:13px;color:var(--mut)}.mfoot b{color:var(--ink);font-weight:650}
/* plan hub */
.hub{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.ht{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;align-items:center;text-align:center;padding:18px 12px 20px;border-radius:28px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 16%,rgba(255,255,255,.04)),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.09);backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);transition:transform .15s;-webkit-tap-highlight-color:transparent}
.ht:active{transform:scale(.96)}
.ht h3{font-size:17px;font-weight:650;margin:0 0 14px}
.hr{--pp:0;width:116px;height:116px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--c) calc(var(--pp)*1%),color-mix(in srgb,var(--c) 28%,transparent) 0);transition:--pp 1.2s var(--ease)}
.hr span{width:90px;height:90px;border-radius:50%;background:#17161e;display:grid;place-items:center;color:var(--c)}
.hr svg{width:34px;height:34px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ht b{font-size:26px;font-weight:700;letter-spacing:-.02em;margin-top:16px;line-height:1.1}
.ht small{font-size:13px;color:var(--mut);margin-top:4px}
.ht.wide{grid-column:1/-1;flex-direction:row;text-align:left;gap:18px;padding:18px 20px}
.ht.wide .hr{width:96px;height:96px;flex:none}.ht.wide .hr span{width:74px;height:74px}.ht.wide .hr svg{width:28px;height:28px}
.ht.wide h3{margin:0}.ht.wide b{margin-top:2px}
.ht.wide>div{display:flex;flex-direction:column}
.pdet[hidden],.hubW[hidden]{display:none!important}
.pback{all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;color:var(--money);font-weight:600;font-size:16px;padding:0 2px 14px;margin-top:-4px}
@media(prefers-reduced-motion:no-preference){.pdet:not([hidden])>*{animation:slin .45s var(--ease) both}@keyframes slin{from{opacity:0;transform:translateX(30px)}}}
.pstore{display:none}.pdet .wish{border-top:0!important;margin-top:0!important;padding-top:0!important}
/* plan v2 */
.pseg{display:grid;grid-template-columns:repeat(4,1fr);position:relative;padding:5px;border-radius:99px;background:rgba(255,255,255,.06);border:1px solid var(--line);margin-bottom:16px}
.pseg button{all:unset;position:relative;z-index:1;text-align:center;padding:10px 0;font-size:14px;font-weight:650;color:var(--mut);cursor:pointer;transition:color .25s}
.pseg button.on{color:#1b1500}
.pseg .pind{position:absolute;top:5px;bottom:5px;left:5px;border-radius:99px;background:var(--money);transition:transform .4s var(--ease),width .4s var(--ease)}
.ppan[hidden]{display:none!important}
.ppan{display:grid;gap:16px}.ppan>*{margin:0!important}.ppan .bring{padding:10px 0 6px}
@media(prefers-reduced-motion:no-preference){.ppan:not([hidden])>*{animation:rise .5s var(--ease) both}.ppan>*:nth-child(2){animation-delay:.05s}.ppan>*:nth-child(3){animation-delay:.1s}.ppan>*:nth-child(4){animation-delay:.15s}}
.pbtns{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pbtn{all:unset;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;padding:15px 10px;border-radius:20px;background:linear-gradient(135deg,#ffd76e,#ffb43d);color:#1b1500;font-weight:700;font-size:15px;text-align:center;box-shadow:0 10px 24px -12px rgba(255,190,60,.7);transition:transform .15s}
.pbtn:active{transform:scale(.96)}
.pbtn.alt{background:rgba(255,255,255,.08);color:var(--ink);box-shadow:none;border:1px solid var(--line)}
.bring{display:grid;justify-items:center;padding:6px 0 0}
.bring .rg{--pp:0;width:230px;height:230px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--rc,#ff7f66) calc(var(--pp)*1%),color-mix(in srgb,var(--rc,#ff7f66) 22%,transparent) 0);transition:--pp 1.2s var(--ease)}
.bring .rg>div{width:196px;height:196px;border-radius:50%;background:#14131a;display:grid;place-content:center;text-align:center}
.bring b{font-size:34px;font-weight:700;letter-spacing:-.03em}.bring small{color:var(--mut);font-size:14px}
.chips{display:flex;justify-content:center;gap:10px;margin-top:14px}
.chips span{padding:8px 16px;border-radius:99px;background:rgba(255,255,255,.06);border:1px solid var(--line);font-size:14px;color:var(--mut)}.chips b{color:var(--ink);font-size:15px}
.pnote{all:unset;box-sizing:border-box;width:100%;cursor:pointer;display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:22px;background:var(--card);border:1px solid var(--line)}
.pnote .ico{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:#5b9dff;font-size:20px;flex:none}
.pnote div{flex:1;min-width:0}.pnote b{display:block;font-size:16px}.pnote small{color:var(--mut);font-size:13px}.pnote em{font-style:normal;color:#8fb8ff;font-weight:650;font-size:14px;white-space:nowrap}
.ctg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.cg{position:relative;overflow:hidden;padding:14px 16px 16px;border-radius:22px;background:color-mix(in srgb,var(--c) 10%,rgba(255,255,255,.03));border:1px solid color-mix(in srgb,var(--c) 22%,transparent)}
.cg::after{content:"";position:absolute;left:0;right:0;bottom:0;height:calc(var(--f,0)*1%);background:color-mix(in srgb,var(--c) 18%,transparent);transition:height 1s var(--ease);z-index:0}
.cg>*{position:relative;z-index:1}
.cg .h{display:flex;align-items:center;gap:8px;font-weight:650;font-size:15px}
.cg b{display:block;font-size:26px;font-weight:700;letter-spacing:-.02em;margin-top:8px}
.cg small{font-size:13px;color:var(--mut)}.cg.over small{color:#ffd2ca;font-weight:600}
.tl{display:grid;grid-template-columns:64px minmax(0,1fr);gap:12px;align-items:stretch}
.tl .bd{border-radius:20px;background:rgba(91,157,255,.16);display:grid;place-content:center;text-align:center;line-height:1.15}
.tl .bd b{font-size:17px;text-transform:capitalize}.tl .bd small{font-size:12px;color:var(--mut)}
.tl.now .bd{background:#7d6cff}.tl.now .bd small{color:rgba(255,255,255,.8)}
.tl .cd{padding:14px 16px;border-radius:22px;background:var(--card);border:1px solid var(--line);min-width:0}
.tl .r1{display:flex;justify-content:space-between;gap:10px;align-items:baseline}.tl .r1 span{font-weight:650;font-size:16px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.tl .r1 b{font-size:18px;white-space:nowrap}
.tl .pb2{height:8px;border-radius:99px;background:rgba(255,255,255,.08);margin:10px 0 8px;overflow:hidden}.tl .pb2 i{display:block;height:100%;border-radius:99px;background:#7d6cff;transition:width 1s var(--ease)}
.tl .r2{display:flex;justify-content:space-between;align-items:flex-start;gap:8px;font-size:13px;color:var(--mut)}.tl .r2 span{flex:1;min-width:0;line-height:1.4}
.tl .r2 button{all:unset;cursor:pointer;color:var(--mut);padding:0 4px}
.sring{display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center;padding:20px!important}
.sring .rg{--pp:0;width:132px;height:132px;border-radius:50%;display:grid;place-items:center;background:conic-gradient(#ffb35c calc(var(--pp)*1%),rgba(255,179,92,.2) 0);transition:--pp 1.2s var(--ease)}
.sring .rg>div{width:108px;height:108px;border-radius:50%;background:#14131a;display:grid;place-content:center;text-align:center;line-height:1.1}
.sring .rg b{font-size:22px}.sring .rg small{font-size:11px;color:var(--mut)}
.sring .k{font-size:13px;color:var(--mut)}.sring .t{font-size:34px;font-weight:700;letter-spacing:-.03em;line-height:1.1;margin:2px 0 10px}
.msheet{position:fixed;inset:0;z-index:70;display:grid;align-items:end;background:rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .25s}
.msheet.on{opacity:1;pointer-events:auto}
.msheet>.in{max-height:92vh;overflow:auto;background:#1a1822;border-radius:28px 28px 0 0;padding:18px 18px calc(24px + env(safe-area-inset-bottom,0px));transform:translateY(100%);transition:transform .35s var(--ease);overscroll-behavior:contain}
.msheet.on>.in{transform:none}
.msheet .mh{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.msheet .mh h2{font-size:22px!important}
.msheet .mx{all:unset;cursor:pointer;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.08);font-size:20px;color:var(--mut)}
.msheet .card{background:transparent!important;border:0!important;padding:0!important;box-shadow:none!important;backdrop-filter:none!important}
.msheet .card>h2:first-child{display:none}
.rp .row2{display:flex;justify-content:space-between;padding:12px 2px;border-top:1px solid var(--line);font-size:15px}.rp .row2 b{font-weight:650}
.rp .tot{margin:14px 0 12px;padding:16px;border-radius:20px;background:rgba(255,255,255,.06)}.rp .tot small{color:var(--mut);font-size:13px}.rp .tot b{display:block;font-size:32px;font-weight:700;letter-spacing:-.03em}
.rp .ci{display:flex;align-items:center;gap:12px;padding:10px 14px;border-radius:18px;border:1px solid var(--line);margin-top:10px}
.rp .ci span{flex:1;min-width:0}.rp .ci span b{display:block;font-weight:600}.rp .ci span small{color:var(--mut);font-size:12px}
.rp .ci input{width:6.5em;text-align:right;font-size:17px;padding:8px 10px}
.rp .go{width:100%;margin-top:16px;padding:15px}
/* agua */
.wbox{position:relative;overflow:hidden;isolation:isolate}
.wbox>.wv{position:absolute;left:-100%;width:300%;aspect-ratio:1;top:calc(100% - var(--lv,0)*1% + 8px);border-radius:43%;background:color-mix(in srgb,var(--wc,#5b9dff) 30%,transparent);z-index:-1;transition:top 1s var(--ease);animation:wspin 9s linear infinite;pointer-events:none}
.wbox>.wv.b{border-radius:40%;background:color-mix(in srgb,var(--wc,#5b9dff) 18%,transparent);animation-duration:13s;animation-direction:reverse;top:calc(100% - var(--lv,0)*1% + 4px)}
@keyframes wspin{to{transform:rotate(360deg)}}
@media(prefers-reduced-motion:reduce){.wbox>.wv{animation:none;border-radius:0}}
.cg::after{display:none!important}
.rp .ci{position:relative;overflow:hidden;isolation:isolate;min-height:64px}
.rp .ci input{background:rgba(20,19,26,.55)!important}
.rp .tot{position:relative;overflow:hidden;isolation:isolate}
.segRow{display:flex;align-items:center;gap:10px;margin-bottom:0}.segRow[hidden],.hub[hidden]{display:none!important}
.segRow .pseg{flex:1;margin:0}
.pbk{all:unset;cursor:pointer;flex:none;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.07);border:1px solid var(--line);font-size:26px;line-height:1;color:var(--ink);padding-bottom:3px;box-sizing:border-box}
.pbk:active{transform:scale(.92)}
.view[data-v=plan]{display:none}.view[data-v=plan].on{display:grid;gap:16px}.view[data-v=plan].on>*{margin:0}
.pseg button{font-size:13px}.segRow .pseg{grid-template-columns:.85fr 1.35fr 1fr 1fr}
/* fluidez */
html{-webkit-tap-highlight-color:transparent}
button,a,label,summary,input,select{touch-action:manipulation}
.card,.afford,details.card,.sv,.saveRow,.ht{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
.card,.afford,details.card,.saveRow{background:rgba(26,25,34,.88)!important}
.glow{will-change:transform;transform:translateZ(0)}
.wbox>.wv{will-change:transform;animation-play-state:paused}
.view.on .wbox>.wv,.msheet.on .wbox>.wv{animation-play-state:running}
.ppan[hidden] .wv{animation:none}
@media(prefers-reduced-motion:no-preference){
.view.on>*{animation:none}
.view.on.in-r>*,.view.on.in-l>*,.view.on.in-u>*{animation:vin .42s var(--ease) both;animation-delay:calc(var(--i,0)*35ms)}
.view.on.in-r{--dx:28px}.view.on.in-l{--dx:-28px}.view.on.in-u{--dx:0px}
@keyframes vin{from{opacity:0;transform:translate3d(var(--dx),10px,0)}}
.ppan:not([hidden])>*{animation:none}
.ppan.in-r>*,.ppan.in-l>*,.ppan.in-u>*{animation:vin .4s var(--ease) both}
.ppan.in-r{--dx:28px}.ppan.in-l{--dx:-28px}.ppan.in-u{--dx:0px}
.ppan>*:nth-child(2){animation-delay:.04s}.ppan>*:nth-child(3){animation-delay:.08s}.ppan>*:nth-child(4){animation-delay:.12s}
.hub:not([hidden])>*{animation:vin .45s var(--ease) both}.hub>*:nth-child(2){animation-delay:.04s}.hub>*:nth-child(3){animation-delay:.08s}.hub>*:nth-child(4){animation-delay:.12s}.hub>*:nth-child(5){animation-delay:.16s}
.hub{--dx:-20px}
}
.go,.ghost,.buy,.chk,.del,.seg button,.cats button,.month button,.pseg button{transition:transform .15s var(--ease),background-color .2s,color .2s}
.go:active,.ghost:active,.buy:active,.chk:active,.cats button:active,.month button:active,.pseg button:active{transform:scale(.95)}
.list li.mv{transition:background-color .2s}.list li.mv:active{background:rgba(255,255,255,.04)}
/* tab bar */
.tabbar{position:fixed;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:42;width:min(560px,calc(100% - 24px));display:grid;grid-template-columns:repeat(5,1fr);align-items:center;padding:8px;border-radius:30px;background:rgba(28,26,38,.72);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(26px) saturate(1.6);-webkit-backdrop-filter:blur(26px) saturate(1.6);box-shadow:0 18px 40px -12px rgba(0,0,0,.7);transition:transform .35s var(--ease),opacity .25s}
body.apOpen .tabbar{transform:translate(-50%,140%);opacity:0}
.tabbar .ind{position:absolute;top:8px;left:8px;height:calc(100% - 16px);border-radius:22px;background:rgba(255,255,255,.1);transition:transform .45s var(--ease),width .45s var(--ease)}
.tabbar button{position:relative;z-index:1;border:0;background:none;color:var(--mut);display:grid;justify-items:center;gap:3px;padding:7px 0;font:600 11px/1 -apple-system,system-ui,sans-serif;transition:color .25s,transform .15s;-webkit-tap-highlight-color:transparent}
.tabbar button svg{width:24px;height:24px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:transform .35s var(--ease)}
.tabbar button.on{color:var(--money)}.tabbar button.on svg{transform:translateY(-1px) scale(1.08)}
.tabbar button:active{transform:scale(.92)}
.tabbar .plus{justify-self:center;width:60px;height:60px;border-radius:50%;background:linear-gradient(145deg,#ffd76e,#ffb43d);color:#1b1500;margin:-26px 0 0;box-shadow:0 10px 24px -6px rgba(255,190,60,.7),0 0 0 6px #0e0d14;place-items:center;padding:0}
.tabbar .plus svg{width:28px;height:28px;stroke-width:2.4}
.tabbar .plus:active{transform:scale(.9) rotate(90deg)}
.fab{display:none!important}
.toast{bottom:calc(100px + env(safe-area-inset-bottom,0px))!important;background:#f4f1ea!important;color:#0e0d14!important}
#settings>summary{display:none}
.list li{border-color:var(--line)!important}
.press{transition:transform .15s}.press:active{transform:scale(.97)}
'''
import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'');from light import light_css
CSS=CSS+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css7.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css8.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css9.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css10.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css11.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css12.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css13.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css13b.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css14.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css15.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css16.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css17.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css18.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css19.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css20.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css21.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css22.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css23.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css24.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css25.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css26.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css27.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/css28.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/lightbase.txt').read()+light_css(CSS)
s=s.replace('</style>',CSS+'</style>'+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/themehead.txt').read(),1)
JS=r'''<script>
(()=>{const $=id=>document.getElementById(id);
const g=document.createElement('div');g.className='glow';document.body.prepend(g);
const src=$('monoSrc');if(src&&src.src)document.documentElement.style.setProperty('--ava','url('+src.src+')');
const hero=document.querySelector('.hero.band'),wrap=hero.querySelector('.wrap');
const views=document.createElement('div');views.className='views';wrap.appendChild(views);
const V={};const mk=(k,t)=>{const v=document.createElement('section');v.className='view';v.dataset.v=k;if(t)v.innerHTML='<div class="vh"><h2>'+t+'</h2></div>';views.appendChild(v);return V[k]=v};
mk('inicio');mk('movs','Movimientos');mk('plan','Plan');mk('casa','Casa');
const card=(cls,kids)=>{const c=document.createElement('div');c.className='card '+cls;kids.forEach(k=>k&&c.appendChild(k));return c};
const cardOf=id=>$(id).closest('.card');
// Inicio
const hg=hero.querySelector('.heroGrid');const det=hero.querySelector('.hdet');
const say=$('moodTitle');
V.inicio.append($('note'),$('welcome'));
const hc=card('heroCard',[hg]);V.inicio.appendChild(hc);
V.inicio.appendChild($('saveRow'));
V.inicio.appendChild($('pp'));
const pc=document.createElement('div');pc.className='card pieCard';
pc.innerHTML='<h2 style="margin-bottom:14px">Este mes</h2><div class="pieRow"><div class="pie"><svg viewBox="0 0 100 100"><circle class="trk" cx="50" cy="50" r="42"/><g class="segs"></g></svg><div class="ctr"><b class="num" id="piePct">0 %</b><small>gastado</small></div></div><div><div class="pieK">Ha salido</div><div class="pieN num" id="pieFree"></div><div class="pieF"><span>Entra<b class="num" id="pieIn"></b></span><span>Libre<b class="num" id="pieOut"></b></span></div></div></div>';
pc.append($('vine'),$('legend'),hero.querySelector('.figs'));
V.inicio.insertBefore(pc,$('saveRow'));
const mc2=document.createElement('div');mc2.className='card metaCard';mc2.id='metaBox';V.inicio.insertBefore(mc2,$('saveRow'));
window.renderMeta=()=>{const fmt0=n=>{const r=Math.round(n);return (r<0?'-':'')+String(Math.abs(r)).replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' €'};const m=window.__meta;if(!m)return;const [g,a,closed,mn]=m;if(!g){mc2.hidden=true;return}mc2.hidden=false;const ok=a>=g-0.5,pct=Math.max(0,Math.min(100,a/g*100));
 const chip=closed?(ok?'Cumplida ✓':'No llegasteis'):(ok?'Vais cumpliendo ✓':'Os faltan '+fmt0(g-a));
 mc2.innerHTML=`<div class="metaTop"><div><div class="k">Meta de ahorro de ${mn}</div><div class="g num">${fmt0(g)}</div></div><span class="mchip ${ok?'ok':'no'}">${chip}</span></div><div class="mbar ${ok?'':'no'}"><i style="width:${pct}%"></i></div><div class="mfoot"><span>${closed?'Ahorrasteis':'Ahorro previsto'} <b class="num">${fmt0(a)}</b></span><span>${Math.round(a/g*100)} %</span></div>`};
window.renderMeta();
const C=2*Math.PI*42;
const parseE=t=>{const m=/(-?)([\d.]+)(?:,(\d+))?/.exec(t||'');return m?(m[1]?-1:1)*(+m[2].replace(/\./g,'')+(m[3]?+('0.'+m[3]):0)):0};
const fmt0=n=>{const r=Math.round(n);return (r<0?'-':'')+String(Math.abs(r)).replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' €'};
let pieZero=false;
const drawPie=()=>{const items=[...$('vine').children].map(i=>({w:parseFloat(i.style.width)||0,c:i.classList.contains('over')?'var(--red)':i.style.background,n:i.title}));
 const g=pc.querySelector('.segs');const gap=items.filter(x=>x.w>0.5).length>1?1.6:0;
 while(g.children.length<items.length){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',50);c.setAttribute('cy',50);c.setAttribute('r',42);c.style.strokeDasharray='0 '+C;g.appendChild(c)}
 while(g.children.length>items.length)g.lastChild.remove();
 let acc=0;items.forEach((x,i)=>{const c=g.children[i];const len=Math.max(0,x.w/100*C-gap);c.style.stroke=x.c;const da=pieZero?'0 '+C:len+' '+C;const off=pieZero?0:-acc;c.style.strokeDasharray=da;c.style.strokeDashoffset=off;c.style.strokeLinecap=len<2?'butt':'round';acc+=x.w/100*C});
 const s1=$('saveRow').querySelector('.sv');if(s1)s1.hidden=/^Total que os sobra/.test(s1.textContent.trim());
 const free=items.filter(x=>x.n==='Libre').reduce((a,x)=>a+x.w,0);
 const pct=Math.max(0,Math.min(100,Math.round(100-free)));setNum($('piePct'),pct+' %');
 setNum($('pieFree'),fmt0(parseE($('fFix').textContent)+parseE($('fVar').textContent)));setNum($('pieIn'),$('fIn').textContent);
 setNum($('pieOut'),$('fFree').textContent)};
const setNum=(el,t)=>{if(el.__final!==t){el.textContent=t}};
new MutationObserver(()=>drawPie()).observe($('vine'),{childList:true,subtree:true,attributes:true});
new MutationObserver(()=>drawPie()).observe(hero.querySelector('.figs')||$('fIn'),{childList:true,subtree:true,characterData:true});
const replayPie=()=>{pieZero=true;drawPie();requestAnimationFrame(()=>requestAnimationFrame(()=>{pieZero=false;drawPie()}))};

det.remove();
V.inicio.appendChild(cardOf('aport'));
// Movimientos
V.movs.appendChild(cardOf('movs'));V.movs.appendChild(cardOf('catBars'));
// Plan
V.plan.appendChild(document.querySelector('.afford'));V.plan.appendChild(cardOf('prevs'));V.plan.appendChild(cardOf('sbars'));
// Plan v2
{const pv=V.plan;const aff=document.querySelector('.afford');const wish=aff.querySelector('.wish');const wc=document.createElement('div');wc.className='card';wc.appendChild(wish);
 const prevC=cardOf('prevs'),sbC=cardOf('sbars');const store=document.createElement('div');store.className='pstore';[aff,prevC].forEach(c=>store.appendChild(c));document.body.appendChild(store);
 pv.querySelectorAll(':scope>*:not(.vh)').forEach(e=>e.remove());
 const f0=n=>{const r=Math.round(n);return (r<0?'-':'')+String(Math.abs(r)).replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' €'};
 const f2=n=>{const v=Math.round(n*100)/100;let [a,b]=Math.abs(v).toFixed(2).split('.');a=a.replace(/\B(?=(\d{3})+(?!\d))/g,'.');return (v<0?'-':'')+a+(b!=='00'?','+b:'')+' €'};
 const esc=t=>String(t??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const P=['mes','prev','ahorro','deseos'],PL=['Mes','Previsiones','Ahorro','Deseos'];
 const seg=document.createElement('div');seg.className='pseg';seg.innerHTML='<span class="pind"></span>'+P.map((k,i)=>`<button type="button" data-p="${k}">${PL[i]}</button>`).join('');
 const pan={};P.forEach(k=>{const d=document.createElement('div');d.className='ppan';d.dataset.p=k;d.hidden=true;pan[k]=d});
 pv.append(seg,...Object.values(pan));
 // mes
 pan.mes.innerHTML='<div class="pbtns"><button class="pbtn alt" type="button" data-o="aff">¿Nos lo podemos permitir?</button><button class="pbtn" type="button" data-o="rep">Repartir el mes</button></div><div class="bring"><div class="rg"><div><b class="num" id="pmLeft"></b><small id="pmOf"></small></div></div><div class="chips" id="pmChips"></div></div><button class="pnote" type="button" id="pmPrev"></button><div class="ctg" id="pmCats"></div>';
 // prev
 const tlW=document.createElement('div');tlW.id='pvTl';const nf=document.createElement('div');nf.className='card';nf.innerHTML='<h2 style="margin-bottom:10px">Nueva previsión</h2>';nf.append($('pForm'),$('pHint'));pan.prev.append(tlW,nf);
 // ahorro
 const sr=document.createElement('div');sr.className='card sring';sr.innerHTML='<div class="rg"><div><b class="num" id="paGoal"></b><small id="paGoalL"></small></div></div><div><div class="k">Tenéis ahorrado</div><div class="t num" id="paTot"></div><span class="mchip" id="paChip"></span></div>';pan.ahorro.append(sr,sbC);
 pan.deseos.append(wc);
 const ind=seg.querySelector('.pind');let curP='mes';
 const ringSet=(el,p)=>el.style.setProperty('--pp',Math.max(0,Math.min(100,p||0)));
 const replay=root=>root.querySelectorAll('.rg').forEach(r=>{const v=r.style.getPropertyValue('--pp');r.style.transition='none';r.style.setProperty('--pp',0);r.offsetWidth;r.style.transition='';requestAnimationFrame(()=>requestAnimationFrame(()=>r.style.setProperty('--pp',v)))});
 const showP=(k,anim=true)=>{const pd=P.indexOf(k)>P.indexOf(curP)?'in-r':P.indexOf(k)<P.indexOf(curP)?'in-l':'in-u';curP=k;P.forEach(x=>{pan[x].hidden=x!==k;pan[x].classList.remove('in-r','in-l','in-u')});if(anim){void pan[k].offsetWidth;pan[k].classList.add(pd)}seg.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.p===k));const b=seg.querySelector(`[data-p="${k}"]`);ind.style.width=b.offsetWidth+'px';ind.style.transform=`translateX(${b.offsetLeft-5}px)`;if(anim){replay(pan[k]);countUp(pan[k],true)}};
 seg.addEventListener('click',e=>{const b=e.target.closest('[data-p]');if(b)showP(b.dataset.p)});
 // hub (portada de Plan)
 const HI={mes:'<path d="M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h8.8a1 1 0 0 0 1-.8L20 8H6.2"/><circle cx="9" cy="20" r="1.2"/><circle cx="17" cy="20" r="1.2"/>',prev:'<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',ahorro:'<path d="M5 11a7 6 0 0 1 12.5-3.5H20v4l-2 1.2V16h-3v2h-3v-2H9v2H6v-3.3A6 6 0 0 1 5 11z"/><circle cx="15.5" cy="10.5" r=".6"/>',deseos:'<rect x="3.5" y="9" width="17" height="11" rx="1.5"/><path d="M3.5 13h17M12 9v11M12 9S10.5 4 8 4.6 7.4 9 12 9zm0 0s1.5-5 4-4.4.6 4.4-4 4.4z"/>',meta:'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>'};
 const HT=[['mes','Mes','#ff7f66'],['prev','Previsiones','#5b9dff'],['ahorro','Ahorro','#ffb35c'],['deseos','Deseos','#8f7dff'],['meta','Meta de ahorro','#ffc94d']];
 const hub=document.createElement('div');hub.className='hub';
 hub.innerHTML=HT.map(([k,n,c])=>`<button class="ht${k==='meta'?' wide':''}" type="button" data-h="${k}" style="--c:${c}">${k==='meta'?'':`<h3>${n}</h3>`}<span class="hr rg"><span><svg viewBox="0 0 24 24">${HI[k]}</svg></span></span>${k==='meta'?`<div><h3>${n}</h3><b class="num" data-v></b><small data-l></small></div>`:`<b class="num" data-v></b><small data-l></small>`}</button>`).join('');
 const segRow=document.createElement('div');segRow.className='segRow';const bk=document.createElement('button');bk.type='button';bk.className='pbk';bk.setAttribute('aria-label','Volver');bk.textContent='‹';
 seg.replaceWith(segRow);segRow.append(bk,seg);pv.insertBefore(hub,segRow);
 let inHub=true;
 const goHub=()=>{inHub=true;hub.hidden=false;segRow.hidden=true;P.forEach(x=>pan[x].hidden=true);replay(hub);countUp(hub,true)};
 const goPan=k=>{inHub=false;hub.hidden=true;segRow.hidden=false;scrollTo({top:0,behavior:'instant'});showP(k)};
 hub.addEventListener('click',e=>{const b=e.target.closest('[data-h]');if(b)goPan(b.dataset.h==='meta'?'ahorro':b.dataset.h)});
 bk.onclick=goHub;
 const hset=(k,v,l,p)=>{const b=hub.querySelector(`[data-h="${k}"]`);const V=b.querySelector('[data-v]');if(V.textContent!==v)V.textContent=v;b.querySelector('[data-l]').textContent=l;ringSet(b.querySelector('.hr'),p)};

 addEventListener('resize',()=>showP(curP,false));
 // sheet
 const sh=document.createElement('div');sh.className='msheet';sh.innerHTML='<div class="in"><div class="mh"><h2></h2><button class="mx" type="button" aria-label="Cerrar">×</button></div><div class="mb"></div></div>';document.body.appendChild(sh);
 const shClose=()=>{sh.classList.remove('on');setTimeout(()=>{const c=sh.querySelector('.mb>.card');if(c)store.appendChild(c);sh.querySelector('.mb').innerHTML=''},300)};
 sh.addEventListener('click',e=>{if(e.target===sh||e.target.closest('.mx'))shClose()});
 const shOpen=(title,node)=>{sh.querySelector('h2').textContent=title;const mb=sh.querySelector('.mb');mb.innerHTML='';mb.appendChild(node);sh.classList.add('on')};window.__sh=[shOpen,shClose];
 const avg3=()=>{const d=window.__plan;const ks=[1,2,3].map(i=>{const [y,m]=d.now.split('-').map(Number);const dt=new Date(y,m-1-i,1);return dt.getFullYear()+'-'+String(dt.getMonth()+1).padStart(2,'0')}).filter(k=>k>=addMonthKey(d.start,-3));const o={};d.cats.forEach(c=>{const v=d.hist.filter(h=>h[1]===c.id&&ks.includes(h[0])).reduce((a,h)=>a+h[2],0);o[c.id]=ks.length?v/ks.length:0});return [o,ks.length]};
 const addMonthKey=(k,n)=>{const [y,m]=k.split('-').map(Number);const d=new Date(y,m-1+n,1);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')};
 const openRep=()=>{const d=window.__plan,h=window.__hub,m=window.__meta||[0];const [av,nk]=avg3();const base=h.inc-d.fix-h.prev-(m[0]||0);
  const w=document.createElement('div');w.className='rp';
  w.innerHTML=`<div class="row2"><span>Entra</span><b class="num" style="color:var(--free)">${f0(h.inc)}</b></div><div class="row2"><span>Gastos fijos</span><b class="num" style="color:var(--var)">−${f0(d.fix)}</b></div>${h.prev?`<div class="row2"><span>Previsiones</span><b class="num" style="color:#8fb8ff">−${f0(h.prev)}</b></div>`:''}<div class="row2"><span>Meta de ahorro</span><b class="num" style="color:#b5a9ff">−${f0(m[0]||0)}</b></div><div class="tot wbox" id="rpTot" style="--wc:#ffd34d"><i class="wv"></i><i class="wv b"></i><small>Para repartir</small><b class="num">${f0(base)}</b><small id="rpSt"></small></div><button class="ghost" type="button" id="rpAvg" style="width:100%;padding:13px">Usar la media de ${nk||3} meses</button>`+d.cats.map(c=>`<label class="ci wbox" style="--wc:${c.c}"><i class="wv"></i><i class="wv b"></i><span><b>${c.e} ${esc(c.n)}</b><small>Media ${f0(av[c.id]||0)}</small></span><input type="number" inputmode="decimal" min="0" step="5" data-rc="${c.id}" value="${d.reparto[c.id]??''}" placeholder="0"></label>`).join('')+`<button class="go" type="button" id="rpSave">Guardar</button>`;
  const upd=()=>{const t=[...w.querySelectorAll('[data-rc]')].reduce((a,i)=>a+(+i.value||0),0),r=base-t;const ins=[...w.querySelectorAll('[data-rc]')],mx=Math.max(1,...ins.map(i=>+i.value||0));ins.forEach(i=>i.closest('.ci').style.setProperty('--lv',(+i.value||0)/mx*85));const tb=w.querySelector('#rpTot');tb.style.setProperty('--lv',base>0?Math.max(0,Math.min(100,r/base*100)):0);tb.style.setProperty('--wc',r<-0.5?'#ff6b5e':'#ffd34d');w.querySelector('#rpSt').textContent=Math.abs(r)<1?'Todo repartido':r>0?`Quedan ${f0(r)} sin repartir`:`Os pasáis ${f0(-r)}`};
  w.addEventListener('input',upd);w.querySelector('#rpAvg').onclick=()=>{w.querySelectorAll('[data-rc]').forEach(i=>{const v=Math.round((av[i.dataset.rc]||0)/5)*5;i.value=v||''});upd()};
  w.querySelector('#rpSave').onclick=async()=>{const rp={};w.querySelectorAll('[data-rc]').forEach(i=>{const v=+i.value||0;if(v>0)rp[i.dataset.rc]=v});const ok=await window.__saveCfg({reparto:rp});if(ok!==false)shClose()};
  upd();shOpen('Repartir el mes',w)};
 pan.mes.querySelector('.pbtns').addEventListener('click',e=>{const b=e.target.closest('[data-o]');if(!b)return;if(b.dataset.o==='aff')shOpen('¿Nos lo podemos permitir?',aff);else openRep()});
 pan.mes.querySelector('#pmPrev').onclick=()=>showP('prev');
 tlW.addEventListener('click',e=>{const b=e.target.closest('[data-dp]');if(b){const o=document.querySelector(`#prevs [data-delp="${CSS.escape(b.dataset.dp)}"]`);if(o)o.click()}});
 const mon=k=>new Date(k+'-15').toLocaleDateString('es-ES',{month:'short'}).replace('.','');
 window.updPlan=()=>{const d=window.__plan,h=window.__hub;if(!d||!h)return;const m=window.__meta||[0,0];
  const rt=Object.values(d.reparto).reduce((a,v)=>a+(+v||0),0),sp=Object.values(d.spent).reduce((a,v)=>a+v,0);
  let left,of,pct;if(rt>0){left=rt-sp;of=`os quedan de ${f0(rt)}`;pct=left/rt*100}else{left=h.free;of='libres este mes';pct=h.free+sp?h.free/(h.free+sp)*100:0}
  const L=$('pmLeft');if(L.textContent!==f2(left))L.textContent=f2(left);$('pmOf').textContent=of;const rg=pan.mes.querySelector('.rg');rg.style.setProperty('--rc',left<0?'#ff6b5e':'#ff7f66');ringSet(rg,pct);
  const isNow=d.key===d.now,dl=isNow?d.days-new Date().getDate()+1:0;$('pmChips').innerHTML=isNow?`<span><b>${dl}</b> ${dl===1?'día':'días'}</span><span><b class="num">${f0(Math.max(0,left)/Math.max(1,dl))}</b> al día</span>`:'';
  const pb=$('pmPrev');pb.hidden=!h.prev;pb.innerHTML=`<span class="ico">📅</span><div><b>Previsiones</b><small>${d.prevs.length} en marcha</small></div><em class="num">${f0(h.prev)} este mes</em>`;
  const cats=d.cats.filter(c=>(d.spent[c.id]||0)>0||(+d.reparto[c.id]||0)>0).sort((a,b)=>(d.spent[b.id]||0)-(d.spent[a.id]||0));
  $('pmCats').innerHTML=cats.map(c=>{const s=d.spent[c.id]||0,b=+d.reparto[c.id]||0,over=b&&s>b;return `<div class="cg wbox${over?' over':''}" style="--c:${c.c};--wc:${over?'#ff6b5e':c.c};--lv:${b?Math.min(100,s/b*100):0}"><i class="wv"></i><i class="wv b"></i><div class="h"><span>${c.e}</span>${esc(c.n)}</div><b class="num">${f2(s)}</b><small>${b?(over?f2(s-b)+' de más':'quedan '+f2(b-s)):'sin repartir'}</small></div>`}).join('')||'<p class="hint">Aún no hay gastos este mes.</p>';
  tlW.innerHTML=d.prevs.length?d.prevs.map((p,i)=>{const now=p.fecha<=d.now||i===0&&p.fecha<=addMonthKey(d.now,1);const pc=p.price?Math.min(100,p.got/p.price*100):0;return `<div class="tl${p.fecha<=d.now?' now':''}" style="margin-bottom:12px"><div class="bd"><b>${mon(p.fecha)}</b><small>${p.fecha<=d.now?'ahora':p.fecha.slice(0,4)}</small></div><div class="cd"><div class="r1"><span>${esc(p.name)}</span><b class="num">${f0(p.price)}</b></div><div class="pb2"><i style="width:${pc}%"></i></div><div class="r2"><span class="num">${f0(p.got)} apartados · ${f2(p.cuota)}/mes<br>${esc(p.who)}</span><button type="button" data-dp="${esc(p.id)}" aria-label="Quitar">×</button></div></div></div>`}).join(''):'<div class="card"><p class="hint">Sin previsiones todavía. Añadid una abajo: la app reparte el coste entre los meses que faltan.</p></div>';
  {const nw=(h.wishes||[]).length,okw=(h.wishes||[]).filter(k=>k==='fiesta'||k==='tranqui').length;
   hset('mes',f2(left),rt>0?'os quedan':'libres este mes',pct);
   hset('prev',f0(h.prev),h.prev?'este mes':'sin previsiones',d.prevs.length?d.prevs.reduce((a,p)=>a+(p.price?Math.min(1,p.got/p.price):0),0)/d.prevs.length*100:0);
   hset('ahorro',f0(h.saved),'ahorrado',m[0]?m[1]/m[0]*100:0);
   hset('deseos',String(nw),nw?(okw===1?'1 ya se puede':okw+' ya se pueden'):'aún no hay',nw?okw/nw*100:0);
   hset('meta',m[0]?f0(m[0]):'—',m[0]?(m[1]>=m[0]-.5?'al mes · vais cumpliendo ✓':'al mes · faltan '+f0(m[0]-m[1])):'poned una meta en Casa',m[0]?m[1]/m[0]*100:0)}
  $('paGoal').textContent=m[0]?f0(m[0]):'—';$('paGoalL').textContent=m[0]?'meta de '+(m[3]||'este mes'):'sin meta';ringSet(sr.querySelector('.rg'),m[0]?m[1]/m[0]*100:0);
  const T=$('paTot');if(T.textContent!==f0(h.saved))T.textContent=f0(h.saved);const ok=m[1]>=m[0]-.5;const ch=$('paChip');ch.className='mchip '+(ok?'ok':'no');ch.textContent=m[0]?(ok?'Vais cumpliendo ✓':'Os faltan '+f0(m[0]-m[1])):'Poned una meta en Casa'};
 const oldHub=window.updHub;window.updHub=()=>{oldHub&&oldHub();window.updPlan()};
 window.__planClose=()=>{};window.__planReplay=()=>goHub();
 window.updPlan();P.forEach(x=>pan[x].hidden=true);segRow.hidden=true;}

// Casa
const st=$('settings');st.open=true;V.casa.appendChild(st);
const ft=$('foot');if(ft)V.casa.appendChild(ft);
// buscador
{const vm=V.movs,hd=vm.querySelector('.vh');const sb=document.createElement('div');sb.className='srch';
 sb.innerHTML='<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" id="sq" placeholder="Buscar en todos los meses" autocomplete="off" enterkeyhint="search"><button type="button" class="sx" hidden aria-label="Borrar búsqueda">✕</button>';
 const res=document.createElement('section');res.className='card sres';res.hidden=true;
 hd.after(sb);sb.after(res);
 const q=sb.querySelector('input'),sx=sb.querySelector('.sx');
 const norm=t=>(t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
 const run=()=>{const v=norm(q.value.trim());sx.hidden=!v;vm.classList.toggle('searching',!!v);res.hidden=!v;if(!v)return;const M=window.__mh;if(!M)return;
  const num=/^\d+([.,]\d*)?$/.test(v)?v.replace(',','.'):null;const N=(M.cfg.names||[]).map(n=>n||'?').concat('Conjunta');
  const lab=x=>x.kind==='gasto'?(M.CAT[x.cat]||M.CAT.otros):null;
  const hits=M.movs.filter(x=>{const c=lab(x);const txt=norm([x.note,c&&c.n,x.kind==='ingreso'?'ingreso':'',N[x.who]].join(' '));if(num)return String(x.amount).startsWith(num)||String(x.amount.toFixed(2)).startsWith(num)||txt.includes(v);return txt.includes(v)}).sort((a,b)=>(b.date||'').localeCompare(a.date||''));
  const tot=hits.filter(x=>x.kind==='gasto').reduce((a,x)=>a+x.amount,0);
  let pm=null;const rows=hits.slice(0,60).map(x=>{const c=lab(x);const mm=(x.date||'').slice(0,7);let h='';if(mm!==pm){pm=mm;const d=new Date(mm+'-15');h=`<li class="day"><span>${d.toLocaleDateString('es-ES',{month:'long',year:'numeric'})}</span></li>`}
   const ic=c?[c.e,c.c]:x.kind==='ingreso'?['💰','var(--money)']:['🤝','var(--mut)'];const t=x.note||(c?c.n:x.kind==='ingreso'?'Ingreso extra':'Movimiento');
   const d=new Date(x.date+'T12:00').toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short'});
   return h+`<li class="mv${x.hasT?' hasT':''}" data-id="${M.esc(x.id)}"><span class="ic" style="background:color-mix(in srgb,${ic[1]} 14%,transparent)">${ic[0]}</span><div><div class="t">${M.esc(t)}</div><div class="s">${d} · ${M.esc(N[x.who]||'?')}</div></div><span class="amt num ${x.kind==='ingreso'?'in':''}">${x.kind==='ingreso'?'+':'−'}${M.eur(x.amount)}</span><span></span></li>`}).join('');
  res.innerHTML=`<div class="sm"><span class="hint">${hits.length?hits.length+(hits.length===1?' resultado':' resultados'):'Nada encontrado'}</span>${tot?`<b class="num">−${M.eur(tot)}</b>`:''}</div><ul class="list">${rows}</ul>`};
 q.addEventListener('input',run);sx.addEventListener('click',()=>{q.value='';run();q.focus()});window.__srch=run;}
// resumen de fin de mes
{const sc=document.createElement('section');sc.className='card sumCard';sc.hidden=true;const hc=V.inicio.querySelector('.heroCard');(hc||V.inicio.firstChild).after(sc);
 const MN=k=>new Date(k+'-15').toLocaleDateString('es-ES',{month:'long'});const cap=t=>t[0].toUpperCase()+t.slice(1);
 window.__renderSum=()=>{const M=window.__mh;if(!M)return;const now=M.NOW(),vk=M.key;let k=null,dis=false;
  if(vk<now)k=vk;else if(vk===now&&new Date().getDate()<=10){k=M.addM(now,-1);dis=true}
  const has=k&&M.movs.some(x=>(x.date||'').slice(0,7)===k);
  if(!has||(dis&&localStorage.getItem('mhSum')===k)){sc.hidden=true;return}
  const s=M.month(k),trial=k<M.START(),c=M.closeM(k),sav=trial?Math.max(0,s.free)/2:c.ahorro,meta=+(M.cfg.metaAhorro??400)||0;
  const pk=M.addM(k,-1),pSp=M.movs.filter(x=>x.kind==='gasto'&&(x.date||'').slice(0,7)===pk).reduce((a,x)=>a+x.amount,0);
  const bc={};for(const x of s.m)if(x.kind==='gasto')bc[x.cat]=(bc[x.cat]||0)+x.amount;const top=Object.entries(bc).sort((a,b)=>b[1]-a[1])[0];const tc=top?(M.CAT[top[0]]||M.CAT.otros):null;
  const n=s.m.filter(x=>x.kind==='gasto').length;
  const dPc=pSp>0?Math.round((s.spent-pSp)/pSp*100):null;
  sc.innerHTML=(dis?'<button type="button" class="sx" aria-label="Cerrar">✕</button>':'')+`<div class="k">Resumen del mes</div><h3>${cap(MN(k))} en números</h3><div class="sumG">
   <div class="w"><div style="display:flex;flex-direction:column;gap:3px"><span>${trial?'Habríais ahorrado (mes de prueba)':'Ahorrasteis'}</span><b class="num">${M.eur0(sav)}</b></div>${meta?`<small class="${sav>=meta?'ok':'ko'}" style="font-size:14px;font-weight:600;text-align:right">${sav>=meta?'Meta cumplida ✓':'Faltaron '+M.eur0(meta-sav)+'<br>para la meta'}</small>`:''}</div>
   <div><span>Día a día</span><b class="num">${M.eur0(s.spent)}</b><small>${dPc==null?n+' gastos apuntados':(dPc>0?'↑ ':'↓ ')+Math.abs(dPc)+' % que en '+MN(pk)}</small></div>
   <div><span>Donde más</span><b>${tc?tc.e+' '+M.esc(tc.n):'—'}</b><small>${top?M.eur0(top[1]):''}</small></div></div>`;
  sc.hidden=false;const x=sc.querySelector('.sx');if(x)x.onclick=()=>{localStorage.setItem('mhSum',k);sc.hidden=true}};
 window.__renderSum();}
// utilidades
const mhK=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const mhAdd=(ds,n)=>{const d=new Date(ds+'T12:00');d.setDate(d.getDate()+n);return mhK(d)};
const mhDays=(a,b)=>Math.round((new Date(b+'T12:00')-new Date(a+'T12:00'))/864e5);
const mhSure=(b,txt,fn)=>{if(b.classList.contains('sure')){fn();return}b.classList.add('sure');const o=b.textContent;b.textContent=txt;setTimeout(()=>{b.classList.remove('sure');b.textContent=o},3000)};
// exportar a excel
{const c=document.createElement('section');c.className='card expCard';
 c.innerHTML='<h2>Exportar a Excel</h2><p class="hint" style="margin:4px 0 0">Descarga los movimientos en un archivo que abren Excel y Numbers.</p><div class="thm" role="group" aria-label="Qué exportar"><button type="button" data-ex="mes">Este mes</button><button type="button" data-ex="ano">Este año</button><button type="button" data-ex="todo">Todo</button></div>';
 V.casa.insertBefore(c,V.casa.querySelector('#settings'));
 c.addEventListener('click',async e=>{const b=e.target.closest('[data-ex]');if(!b)return;const m=window.__mh;if(!m)return;const k=m.key,y=k.slice(0,4),w=b.dataset.ex;
  const f=w==='mes'?x=>(x.date||'').startsWith(k):w==='ano'?x=>(x.date||'').startsWith(y):()=>true;
  const N=[...(m.cfg.names||[]).map(n=>n||'?'),'Conjunta'],K={gasto:'Gasto',ingreso:'Ingreso',ahorro:'Ahorro',saldar:'Saldar'};
  const q=v=>{v=String(v??'');return /[;"\r\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
  const rows=m.movs.filter(f).sort((a,b)=>(a.date||'').localeCompare(b.date||'')).map(x=>[(x.date||'').split('-').reverse().join('/'),K[x.kind]||x.kind,x.kind==='gasto'?(m.CAT[x.cat]||m.CAT.otros).n:'',x.note||'',((x.kind==='ingreso'?1:-1)*x.amount).toFixed(2).replace('.',','),N[x.who]||'',x.kind==='gasto'?(x.for==='ambos'?'Los dos':N[+x.for]||''):''].map((v,i)=>i===4?v:q(v)).join(';'));
  if(!rows.length){m.toast('No hay movimientos en ese periodo');return}
  const csv='\ufeff'+['Fecha;Tipo;Categoría;Concepto;Importe (€);Pagó;Para',...rows].join('\r\n');
  const name='monkey-house-'+(w==='mes'?k:w==='ano'?y:'todo')+'.csv',file=new File([csv],name,{type:'text/csv'});
  try{if(navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],title:name});return}}catch(err){if(err&&err.name==='AbortError')return}
  const a=document.createElement('a');a.href=URL.createObjectURL(file);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)});}
// resumen del año
{const ap=document.querySelector('.ppan[data-p=ahorro]');const bt=document.createElement('button');bt.type='button';bt.className='pbtn';bt.textContent='Ver el resumen del año';if(ap)ap.appendChild(bt);
 const open=()=>{const m=window.__mh;if(!m)return;const y=m.key.slice(0,4),now=m.NOW(),st=m.START(),meta=+(m.cfg.metaAhorro??400)||0;
  const L='EFMAMJJASOND';const ks=[...Array(12)].map((_,i)=>y+'-'+String(i+1).padStart(2,'0'));
  const D=ks.map(k=>{const has=m.movs.some(x=>(x.date||'').startsWith(k));if(k>now||(k<st&&!has))return{k,v:null};const s=m.month(k),closed=k<now,trial=k<st;
   return{k,v:closed?(trial?Math.max(0,s.free)/2:m.closeM(k).ahorro):Math.max(0,s.avail)/2,pj:!closed,tr:trial,sp:s.spent}});
  const real=D.filter(d=>d.v!=null&&!d.pj&&!d.tr),tot=real.reduce((a,d)=>a+d.v,0),pj=D.find(d=>d.pj&&d.v!=null);
  const mx=Math.max(1,...D.map(d=>d.v||0)),best=real.slice().sort((a,b)=>b.v-a.v)[0];
  const sp=D.reduce((a,d)=>a+(d.sp||0),0),nm=D.filter(d=>d.sp!=null).length;
  const bc={};for(const x of m.movs)if(x.kind==='gasto'&&(x.date||'').startsWith(y))bc[x.cat]=(bc[x.cat]||0)+x.amount;
  const top=Object.entries(bc).sort((a,b)=>b[1]-a[1]).slice(0,4),tm=top.length?top[0][1]:1;
  const MN=k=>new Date(k+'-15').toLocaleDateString('es-ES',{month:'long'});
  const w=document.createElement('div');w.className='yr';
  w.innerHTML=`<div class="yt"><div class="w"><span>Ahorrado en ${y}</span><b class="num">${m.eur0(tot)}</b><small>${real.length?real.length+(real.length===1?' mes cerrado':' meses cerrados'):'Aún no hay meses cerrados'}${pj?' · este mes van '+m.eur0(pj.v)+' previstos':''}</small></div>
   <div><span>Meta cumplida</span><b class="num">${real.filter(d=>d.v>=meta).length} de ${real.length}</b><small>meses</small></div>
   <div><span>Mejor mes</span><b>${best?MN(best.k):'—'}</b><small>${best?m.eur0(best.v):''}</small></div>
   <div><span>Día a día</span><b class="num">${m.eur0(sp)}</b><small>${nm?'unos '+m.eur0(sp/nm)+' al mes':''}</small></div>
   <div><span>Media de ahorro</span><b class="num">${real.length?m.eur0(tot/real.length):'—'}</b><small>al mes</small></div></div>
   <div class="ybars">${D.map((d,i)=>`<div><i class="${d.v==null?'no':d.pj?'pj':d.tr?'tr':''}" style="height:${d.v==null?3:Math.max(3,d.v/mx*100)}%;animation-delay:${i*40}ms" title="${d.v==null?'':m.eur0(d.v)}"></i><small>${L[i]}</small></div>`).join('')}</div>
   <div class="yleg"><span><i style="background:var(--money)"></i>Ahorrado</span>${pj?'<span><i style="background:repeating-linear-gradient(45deg,var(--money) 0 3px,transparent 3px 6px)"></i>Este mes (previsto)</span>':''}${D.some(d=>d.tr)?'<span><i style="background:var(--fix)"></i>Mes de prueba</span>':''}</div>
   <h3>En qué se os fue más</h3>${top.length?top.map(([c,v])=>{const k=m.CAT[c]||m.CAT.otros;return `<div class="ycat"><span class="e">${k.e}</span><span class="n">${m.esc(k.n)}</span><b class="num">${m.eur0(v)}</b><span class="br"><i style="width:${v/tm*100}%;background:${k.c}"></i></span></div>`}).join(''):'<p class="hint">Sin gastos este año.</p>'}`;
  window.__sh[0]('Resumen de '+y,w)};
 bt.onclick=open;}
// retos de ahorro
{const rc=document.createElement('section');rc.className='card retCard';const mb=V.inicio.querySelector('#metaBox');const anchor=mb?mb.closest('.card')||mb:V.inicio.lastChild;anchor.after(rc);
 let retos=[],sub=false;
 const demoR=()=>{const t=mhK(new Date());return[{id:'r1',name:'Una semana sin comer fuera',cat:'comer',days:7,start:mhAdd(t,-3),t:3},{id:'r2',name:'Diez días sin ocio',cat:'ocio',days:10,start:mhAdd(t,-25),t:2},{id:'r3',name:'Una semana sin compras para casa',cat:'casa',days:7,start:mhAdd(t,-12),t:1}]};
 const st=(r,m)=>{const end=mhAdd(r.start,r.days),t=mhK(new Date());const f=m.movs.filter(x=>x.kind==='gasto'&&x.cat===r.cat&&x.date>=r.start&&x.date<end).sort((a,b)=>a.date.localeCompare(b.date))[0];
  if(f)return{s:'ko',f};if(t>=end)return{s:'ok'};const el=Math.max(0,mhDays(r.start,t))+1;return{s:'on',el:Math.min(el,r.days),left:r.days-el+1}};
 const draw=()=>{const m=window.__mh;if(!m)return;
  if(m.demo)retos=demoR();else if(m.db&&!sub){sub=true;m.db.collection('retos').onSnapshot(s=>{retos=s.docs.map(d=>({...d.data(),id:d.id}));draw()},()=>{})}else if(!m.db&&!m.demo)retos=[];
  const R=retos.map(r=>({r,x:st(r,m)})).sort((a,b)=>(a.x.s==='on'?0:1)-(b.x.s==='on'?0:1)||(b.r.t||0)-(a.r.t||0));
  const on=R.filter(o=>o.x.s==='on'),done=R.filter(o=>o.x.s!=='on').slice(0,3);
  const fd=d=>new Date(d+'T12:00').toLocaleDateString('es-ES',{day:'numeric',month:'short'});
  rc.innerHTML=`<div class="head2"><h2>Retos</h2><button type="button" class="add">+ Nuevo reto</button></div>`+([...on,...done].map(({r,x})=>{const c=m.CAT[r.cat]||m.CAT.otros;const p=x.s==='on'?Math.round(x.el/r.days*100):100;
   const sub2=x.s==='on'?`Día ${x.el} de ${r.days} · ${x.left===1?'último día':'quedan '+x.left+' días'}`:x.s==='ok'?'🏆 ¡Conseguido! El mono está orgulloso':`Se rompió el ${fd(x.f.date)}${x.f.note?' ('+m.esc(x.f.note)+')':''}`;
   return `<div class="rt ${x.s}" data-r="${m.esc(r.id)}" style="--c:${x.s==='ko'?'var(--fix)':x.s==='ok'?'var(--free)':c.c};--p:${p}"><span class="rr"><span>${x.s==='ok'?'🏆':c.e}</span></span><div><div class="n">${m.esc(r.name)}</div><small>${sub2}</small></div><button type="button" class="rx" data-rx="${m.esc(r.id)}" aria-label="Quitar reto">✕</button></div>`}).join('')||'<p class="hint" style="margin:0">Proponeos un reto, por ejemplo una semana sin comer fuera. Si no apuntáis ningún gasto de esa categoría, lo conseguís.</p>');
  for(const {r,x} of R)if(x.s==='ok'&&!localStorage.getItem('mhCel-'+r.id)){localStorage.setItem('mhCel-'+r.id,'1');if(!m.demo){m.toast('🎉 ¡Reto conseguido: '+r.name+'!');window.__confetti&&window.__confetti();const el=rc.querySelector(`[data-r="${CSS.escape(r.id)}"]`);if(el)el.classList.add('cel')}}};
 const PRE=[['comer',7,'Una semana sin comer fuera'],['ocio',7,'Una semana sin ocio de pago'],['casa',14,'Dos semanas sin compras para casa'],['otros',30,'Un mes sin caprichos (Otros)']];
 const newR=()=>{const m=window.__mh;const w=document.createElement('div');w.className='rnew';const cats=Object.values(m.CAT).filter(c=>!c.old);
  w.innerHTML=`<div class="pre">${PRE.map(([c,d,n],i)=>`<button type="button" data-pi="${i}"><span>${(m.CAT[c]||m.CAT.otros).e}</span><div>${n}<small>Empieza hoy · ${d} días</small></div></button>`).join('')}</div><h3>O uno a vuestra medida</h3><div class="cr"><label class="f">Sin gastar en<select id="rCat">${cats.map(c=>`<option value="${c.id}">${c.e} ${m.esc(c.n)}</option>`).join('')}</select></label><label class="f">Durante<select id="rDays"><option value="3">3 días</option><option value="7" selected>1 semana</option><option value="14">2 semanas</option><option value="30">1 mes</option></select></label></div><button type="button" class="go" id="rGo">Empezar reto</button>`;
  const save=async(cat,days,name)=>{const ok=await m.put('retos',m.uid(),{name,cat,days,start:mhK(new Date()),t:Date.now()});if(ok){window.__sh[1]();m.toast('Reto en marcha. ¡A por ello!')}};
  w.addEventListener('click',e=>{const b=e.target.closest('[data-pi]');if(b){const [c,d,n]=PRE[+b.dataset.pi];save(c,d,n)}});
  w.querySelector('#rGo').onclick=()=>{const c=w.querySelector('#rCat').value,d=+w.querySelector('#rDays').value;const cn=(m.CAT[c]||m.CAT.otros).n.toLowerCase();const dl={3:'Tres días',7:'Una semana',14:'Dos semanas',30:'Un mes'}[d];save(c,d,`${dl} sin ${cn}`)};
  window.__sh[0]('Nuevo reto',w)};
 rc.addEventListener('click',e=>{if(e.target.closest('.add')){newR();return}const x=e.target.closest('[data-rx]');if(x){const m=window.__mh;mhSure(x,'¿Quitar?',()=>m.del('retos',x.dataset.rx))}});
 const prev=window.__renderSum;window.__renderSum=()=>{prev&&prev();draw()};draw();}
// detalle del movimiento y foto del ticket
{const shrink=file=>new Promise((res,rej)=>{const img=new Image();const u=URL.createObjectURL(file);img.onload=()=>{let w=img.naturalWidth,h=img.naturalHeight;const s=Math.min(1,1100/Math.max(w,h));w=Math.round(w*s);h=Math.round(h*s);const c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(img,0,0,w,h);URL.revokeObjectURL(u);let q=.72,d=c.toDataURL('image/jpeg',q);while(d.length>800000&&q>.3){q-=.12;d=c.toDataURL('image/jpeg',q)}res(d)};img.onerror=()=>{URL.revokeObjectURL(u);rej()};img.src=u});
 const local={};
 const open=id=>{const m=window.__mh;if(!m)return;const x=m.movs.find(y=>y.id===id);if(!x)return;const N=[...(m.cfg.names||[]).map(n=>n||'?'),'Cuenta conjunta'];
  const c=x.kind==='gasto'?(m.CAT[x.cat]||m.CAT.otros):null,ic=c?[c.e,c.c]:x.kind==='ingreso'?['💰','var(--money)']:['🤝','var(--mut)'];
  const t=x.note||(c?c.n:x.kind==='ingreso'?'Ingreso extra':'Movimiento');
  const d=new Date(x.date+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
  const w=document.createElement('div');w.className='mvd';
  w.innerHTML=`<div class="mvh"><span class="ic" style="background:color-mix(in srgb,${ic[1]} 16%,transparent)">${ic[0]}</span><div><b class="t">${m.esc(t)}</b><small>${d}<br>${m.esc(N[x.who]||'?')}${x.kind==='gasto'?' · '+(x.for==='ambos'?'para los dos':'solo '+m.esc(N[+x.for]||'')):''}${c&&x.note?' · '+m.esc(c.n):''}</small></div><span class="amt num">${x.kind==='ingreso'?'+':'−'}${m.eur(x.amount)}</span></div>
   <div class="tk" id="tkB">Sin foto del ticket</div><div class="acts"><label class="pbtn alt" id="tkL">📷 <span>Añadir foto del ticket</span><input type="file" accept="image/*" hidden id="tkF"></label><button type="button" class="rm" id="tkR" hidden>Quitar la foto</button></div>`;
  const box=w.querySelector('#tkB'),lb=w.querySelector('#tkL span'),rm=w.querySelector('#tkR');
  const show=src=>{if(src){box.innerHTML=`<img alt="Foto del ticket" src="${src}">`;box.classList.add('has');lb.textContent='Cambiar la foto';rm.hidden=false}else{box.textContent='Sin foto del ticket';box.classList.remove('has');lb.textContent='Añadir foto del ticket';rm.hidden=true}};
  if(local[id])show(local[id]);else if(x.hasT&&m.db){box.textContent='Cargando foto…';m.db.collection('tickets').doc(id).get().then(s=>show(s.exists?s.data().img:null)).catch(()=>{box.textContent='No se pudo cargar la foto'})}
  const {id:_i,...rest}=x;
  w.querySelector('#tkF').onchange=async e=>{const f=e.target.files[0];if(!f)return;box.textContent='Preparando foto…';let src;try{src=await shrink(f)}catch(err){box.textContent='No se pudo leer la foto';return}
   if(m.demo){local[id]=src;show(src);m.toast('Modo ejemplo: la foto no se guarda');return}
   const ok=await m.put('tickets',id,{img:src,t:Date.now()});if(ok){if(!x.hasT)await m.put('movs',id,{...rest,hasT:true});show(src);m.toast('Foto guardada')}else show(null)};
  rm.onclick=()=>mhSure(rm,'¿Seguro? Toca otra vez',async()=>{if(m.demo){delete local[id];show(null);return}await m.del('tickets',id);await m.put('movs',id,{...rest,hasT:false});show(null)});
  window.__sh[0]('Movimiento',w)};
 document.addEventListener('click',e=>{const li=e.target.closest('.list li.mv[data-id]');if(!li||e.target.closest('button,a,input,label'))return;open(li.dataset.id)});}
// sin conexión
{const oc=document.createElement('div');oc.className='offc';oc.textContent='Sin conexión · se sube al volver';document.body.appendChild(oc);
 const up=()=>{oc.hidden=navigator.onLine};up();addEventListener('online',up);addEventListener('offline',up);
 if('serviceWorker' in navigator&&location.protocol==='https:'){const hadC=!!navigator.serviceWorker.controller,t0=Date.now();let rl=0;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(hadC&&!rl&&Date.now()-t0<15000){rl=1;location.reload()}});navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>{r.update();document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update()})}).catch(()=>{})}}
// gastos con amigos
{const hub=document.querySelector('.hub');const at=document.createElement('button');at.type='button';at.className='ht wide amigosT';at.style.setProperty('--c','#ff7f66');
 at.innerHTML='<span class="hr rg"><span><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><circle cx="17" cy="9.5" r="2.5"/><path d="M3.5 19c.6-3.2 2.9-5 5.5-5s4.9 1.8 5.5 5M14.5 14.6c.8-.4 1.6-.6 2.5-.6 2.1 0 3.8 1.4 4.3 4"/></svg></span></span><div><h3>Con amigos</h3><b class="num" id="amV">Cenas y viajes</b><small id="amL">para saber quién debe a quién</small></div>';
 if(hub)hub.appendChild(at);
 let G=[],sub=false,cur=null,demoInit=false;const E2=v=>window.__mh.eur(v);
 const bal=g=>{const b=g.people.map(()=>0);for(const x of g.gastos||[]){const p=(x.para&&x.para.length?x.para:g.people.map((_,i)=>i));b[x.who]+=x.amount;for(const i of p)b[i]-=x.amount/p.length}return b};
 const settle=g=>{const b=bal(g).map((v,i)=>[i,Math.round(v*100)/100]);const cr=b.filter(x=>x[1]>.005).sort((a,c)=>c[1]-a[1]),db=b.filter(x=>x[1]<-.005).sort((a,c)=>a[1]-c[1]);const out=[];let i=0,j=0;
  while(i<db.length&&j<cr.length){const v=Math.min(-db[i][1],cr[j][1]);out.push([db[i][0],cr[j][0],v]);db[i][1]+=v;cr[j][1]-=v;if(db[i][1]>-.005)i++;if(cr[j][1]<.005)j++}return out};
 const tot=g=>(g.gastos||[]).reduce((a,x)=>a+x.amount,0);
 const save=async g=>{const m=window.__mh;const {id,...d}=g;if(m.demo){const k=G.findIndex(x=>x.id===id);if(k>=0)G[k]=g;else G.unshift(g);redraw();return true}return await m.put('grupos',id,{...d,t:d.t||Date.now()})};
 const hh=g=>{const b=bal(g);return(b[0]||0)+(b[1]||0)};
 const tile=()=>{const n=G.length;const v=document.getElementById('amV'),l=document.getElementById('amL');if(!v)return;if(!n){v.textContent='Cenas y viajes';l.textContent='para saber quién debe a quién';return}const h=G.reduce((a,g)=>a+hh(g),0);v.textContent=n+(n===1?' plan':' planes');l.textContent=Math.abs(h)<.01?'Estáis en paz con todos':h>0?'Os deben '+E2(h):'Debéis '+E2(-h)};
 const listView=()=>{const m=window.__mh;const w=document.createElement('div');w.className='am';
  w.innerHTML=`<div class="gl">${G.map(g=>{const h=hh(g);return `<button type="button" class="gi" data-g="${m.esc(g.id)}"><span class="e">${m.esc(g.emoji||'🍻')}</span><div><b>${m.esc(g.name)}</b><small>${g.people.length} personas · ${E2(tot(g))}</small></div><span class="st ${Math.abs(h)<.01?'':h>0?'ok':'ko'}">${Math.abs(h)<.01?'En paz ✓':h>0?'Os deben<br>'+E2(h):'Debéis<br>'+E2(-h)}</span></button>`}).join('')||'<p class="hint" style="margin:0">Para una cena, un viaje o un regalo a medias con otra gente. Apuntáis quién paga qué y la app os dice quién debe a quién. No cuenta en las cuentas de casa.</p>'}</div>
   <div class="frm"><label class="f">Nuevo plan<input id="gN" maxlength="40" placeholder="Viaje a Lisboa, cena de Navidad…"></label><label class="f">¿Quién más va? (separado por comas)<input id="gP" maxlength="120" placeholder="Ana, Luis"></label><button type="button" class="go" id="gGo">Crear plan</button></div>`;
  w.addEventListener('click',e=>{const b=e.target.closest('[data-g]');if(b){cur=b.dataset.g;window.__sh[0](G.find(g=>g.id===cur).name,detail())}});
  w.querySelector('#gGo').onclick=async()=>{const n=w.querySelector('#gN').value.trim();if(!n){w.querySelector('#gN').focus();return}const N=(m.cfg.names||[]).map(x=>x||'?');const extra=w.querySelector('#gP').value.split(',').map(x=>x.trim()).filter(Boolean).slice(0,12);
   const em=/viaje|vacacion|escapada/i.test(n)?'✈️':/cena|comida|restaur/i.test(n)?'🍽️':/regalo|cumple/i.test(n)?'🎁':/piso|casa/i.test(n)?'🏠':'🍻';
   const g={id:m.uid(),name:n.slice(0,40),emoji:em,people:[...N,...extra],gastos:[],t:Date.now()};if(await save(g)){cur=g.id;window.__sh[0](g.name,detail(g))}};
  return w};
 const detail=gg=>{const m=window.__mh;const g=gg||G.find(x=>x.id===cur);const w=document.createElement('div');w.className='am';w.dataset.gd=g.id;
  w.innerHTML=`<button type="button" class="bk">‹ Todos los planes</button><div id="gS"></div><div class="frm"><b>Añadir gasto</b><div class="r2"><label class="f">Importe (€)<input id="xA" type="number" inputmode="decimal" min="0" step="0.01"></label><label class="f">Pagó<select id="xW">${g.people.map((p,i)=>`<option value="${i}">${m.esc(p)}</option>`).join('')}</select></label></div><label class="f">Concepto<input id="xN" maxlength="40" placeholder="Cena, gasolina…"></label><span class="hint" style="margin:0">Para quién</span><div class="chs" id="xP">${g.people.map((p,i)=>`<button type="button" class="on" data-i="${i}">${m.esc(p)}</button>`).join('')}</div><button type="button" class="go" id="xGo">Añadir</button></div><button type="button" class="rm" id="gDel">Borrar este plan</button>`;
  const sum=()=>{const g2=G.find(x=>x.id===g.id)||g;const st=settle(g2),b=bal(g2);
   w.querySelector('#gS').innerHTML=`<div class="tot"><span>Total gastado</span><b class="num">${E2(tot(g2))}</b></div><h3>Para quedar en paz</h3><div class="pz">${st.length?st.map(([a,c,v])=>`<div><span>${m.esc(g2.people[a])} → ${m.esc(g2.people[c])}</span><b class="num">${E2(v)}</b></div>`).join(''):'<p class="hint ok" style="margin:0">Estáis en paz ✓</p>'}</div><h3>Cómo va cada uno</h3><div class="bal">${g2.people.map((p,i)=>`<span>${m.esc(p)} <b class="${b[i]>.005?'ok':b[i]<-.005?'ko':''}">${b[i]>.005?'+':''}${E2(b[i])}</b></span>`).join('')}</div><h3>Gastos</h3><div>${(g2.gastos||[]).slice().reverse().map(x=>`<div class="gx"><div>${m.esc(x.note||'Gasto')}<small>pagó ${m.esc(g2.people[x.who])} · para ${x.para&&x.para.length<g2.people.length?x.para.map(i=>m.esc(g2.people[i])).join(', '):'todos'}</small></div><b class="num">${E2(x.amount)}</b><button type="button" data-x="${m.esc(x.id)}" aria-label="Borrar">✕</button></div>`).join('')||'<p class="hint" style="margin:0">Aún no hay gastos.</p>'}</div>`};
  w.render=sum;sum();
  w.addEventListener('click',async e=>{if(e.target.closest('.bk')){window.__sh[0]('Con amigos',listView());return}
   const c=e.target.closest('#xP [data-i]');if(c){c.classList.toggle('on');return}
   const x=e.target.closest('[data-x]');if(x){mhSure(x,'¿Borrar?',async()=>{const g2=structuredClone(G.find(y=>y.id===g.id)||g);g2.gastos=g2.gastos.filter(y=>y.id!==x.dataset.x);await save(g2);sum()});return}});
  w.querySelector('#xGo').onclick=async()=>{const a=Math.round(parseFloat(w.querySelector('#xA').value)*100)/100;if(!(a>0)){w.querySelector('#xA').focus();return}const para=[...w.querySelectorAll('#xP .on')].map(b=>+b.dataset.i);if(!para.length)return;
   const g2=structuredClone(G.find(y=>y.id===g.id)||g);g2.gastos=[...(g2.gastos||[]),{id:m.uid(),who:+w.querySelector('#xW').value,amount:a,note:w.querySelector('#xN').value.trim().slice(0,40),para,date:mhK(new Date())}];
   if(!G.find(y=>y.id===g.id))G.unshift(g2);else G[G.findIndex(y=>y.id===g.id)]=g2;
   await save(g2);w.querySelector('#xA').value='';w.querySelector('#xN').value='';sum()};
  w.querySelector('#gDel').onclick=e=>mhSure(e.currentTarget,'¿Seguro? Toca otra vez',async()=>{if(m.demo){G=G.filter(y=>y.id!==g.id)}else await m.del('grupos',g.id);window.__sh[0]('Con amigos',listView())});
  return w};
 const redraw=()=>{tile();const d=document.querySelector('.msheet.on [data-gd]');if(d&&d.render)d.render()};
 const load=()=>{const m=window.__mh;if(!m)return;if(m.demo){if(!demoInit){demoInit=true;const N=(m.cfg.names||[]).map(x=>x||'?');G=[{id:'g1',name:'Viaje a Lisboa',emoji:'✈️',people:[...N,'Ana','Luis'],gastos:[{id:'a',who:0,amount:320,note:'Apartamento',para:[0,1,2,3]},{id:'b',who:2,amount:96,note:'Cena en Alfama',para:[0,1,2,3]},{id:'c',who:3,amount:42,note:'Tranvía y museo',para:[0,1,2,3]},{id:'d',who:1,amount:18,note:'Pasteles de nata',para:[1,2]}],t:2},{id:'g2',name:'Cena de Navidad',emoji:'🍽️',people:[...N,'Marta'],gastos:[{id:'e',who:4,amount:90,note:'Restaurante',para:[0,1,2]}],t:1}];tile()}return}
  if(m.db&&!sub){sub=true;m.db.collection('grupos').onSnapshot(s=>{G=s.docs.map(d=>({...d.data(),id:d.id})).sort((a,b)=>(b.t||0)-(a.t||0));redraw()},()=>{})}};
 at.addEventListener('click',e=>{e.stopPropagation();load();window.__sh[0]('Con amigos',listView())});
 const prev=window.__renderSum;window.__renderSum=()=>{prev&&prev();load()};load();}
// confeti
window.__confetti=()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;const c=document.createElement('div');c.className='cfx';const cols=['#ffc94d','#ff7f66','#8f7dff','#ffd34d','#5b9dff','#ff6fa8'];
 for(let i=0;i<70;i++){const p=document.createElement('i');p.style.left=Math.random()*100+'%';p.style.background=cols[i%cols.length];p.style.setProperty('--x',(Math.random()*160-80)+'px');p.style.setProperty('--r',(Math.random()*900-450)+'deg');p.style.setProperty('--d',(1.6+Math.random()*1.4)+'s');p.style.animationDelay=Math.random()*.35+'s';if(i%3===0){p.style.width='8px';p.style.height='8px';p.style.borderRadius='50%'}c.appendChild(p)}
 document.body.appendChild(c);setTimeout(()=>c.remove(),3600)};
// inicio con el dinero primero + saludo
{const hc=V.inicio.querySelector('.heroCard');const tx=hc&&hc.querySelector('#moodTitle');
 if(tx){const hm=document.createElement('div');hm.innerHTML='<p class="hmK">Os quedan libres</p><div class="hmN num" id="hmN"></div><p class="hmS" id="hmS"></p>';tx.before(...hm.children);
  const mc=document.createElement('div');mc.className='moodChip';mc.id='moodChip';hc.querySelector('.heroGrid').appendChild(mc)}
 const h1=document.querySelector('.brand h1');
 const greet=()=>{const h=new Date().getHours();const g=h>=6&&h<13?'Buenos días':h<21&&h>=13?'Buenas tardes':'Buenas noches';if(h1)h1.innerHTML=g+'<small class="gr">Monkey House<button type="button" class="gHelp" aria-label="Ver los gestos">?</button></small>'};
 const upd=()=>{greet();const m=window.__mh,hb=window.__hub;if(!m||!hb)return;const s=m.month(m.key);const now=m.NOW(),k=m.key;const ml=new Date(k+'-15').toLocaleDateString('es-ES',{month:'long'});
  const n=document.getElementById('hmN');if(n){const v=m.eur0(s.avail);if(n.textContent!==v)n.textContent=v;n.classList.toggle('neg',s.avail<0)}
  const d=new Date(),left=new Date(d.getFullYear(),d.getMonth()+1,0).getDate()-d.getDate()+1;
  const hs=document.getElementById('hmS');if(hs)hs.textContent=k===now&&s.avail>0?`en ${ml} · ${left===1?'último día':'quedan '+left+' días'}`:k<now?`así cerró ${ml}`:`en ${ml}`;
  const mc=document.getElementById('moodChip'),mn=document.getElementById('moodName');if(mc&&mn)mc.textContent=mn.textContent;
  // meta cumplida: confeti una vez por mes, al ver el resumen
  const sc=document.querySelector('.sumCard:not([hidden]) .ok');const sk=sc&&document.querySelector('.sumCard h3')?.textContent;if(sk&&!localStorage.getItem('mhCelM-'+sk)&&!m.demo){localStorage.setItem('mhCelM-'+sk,'1');setTimeout(window.__confetti,500)}};
 const prev=window.__renderSum;window.__renderSum=()=>{prev&&prev();upd()};upd();
 const plus=document.querySelector('.tabbar .plus'),fm=document.getElementById('form');if(fm&&plus)fm.addEventListener('submit',()=>setTimeout(()=>{if(!document.body.classList.contains('apOpen')){plus.classList.remove('pop');void plus.offsetWidth;plus.classList.add('pop');setTimeout(()=>plus.classList.remove('pop'),750)}},450));}
// el mono como personaje
{const NAME='Coco';
 // lo que lleva puesto: según el ahorro del mes, la época y los cumpleaños (fechas en Ajustes, nunca en el código)
 const LOOK=()=>{const m=window.__mh,o={tier:0,season:'',bday:''};if(!m)return o;const d=new Date(),md=String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  if(md>='12-01'||md<='01-06')o.season='navidad';else if(md>='06-21'&&md<='09-22')o.season='verano';
  const cu=m.cfg.cumples||[],N=m.cfg.names||[];o.bday=[0,1].filter(i=>cu[i]&&cu[i]===md).map(i=>N[i]||'').join(' y ');
  try{const s=m.month(m.key),meta=+(m.cfg.metaAhorro??400)||0;if(m.key===m.NOW()&&s.inc>0&&meta>0){const r=Math.max(0,s.avail)/2/meta;o.tier=r>=1.5?3:r>=1?2:r>=.5?1:0}}catch(e){}
  if(window.__cocoForce)Object.assign(o,window.__cocoForce);return o};
 window.__cocoLook=LOOK;window.__cocoLookKey=()=>JSON.stringify(LOOK());
 const svg=k=>{const lk=LOOK();const O='#2a1608',B='#9a5a32',F='#f6cf9a',P='#f08a9a';const st=`stroke="${O}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"`;
  const eyes='<g class="look">'+(k==='fiesta'?`<path class="eyesF" d="M42 62 Q47 55 52 62 M68 62 Q73 55 78 62" ${st} fill="none"/>`:`<g class="eyes"><ellipse cx="47" cy="62" rx="6.2" ry="7.4" fill="${O}"/><ellipse cx="73" cy="62" rx="6.2" ry="7.4" fill="${O}"/><circle cx="49.4" cy="59" r="2.4" fill="#fff"/><circle cx="75.4" cy="59" r="2.4" fill="#fff"/><circle cx="45.2" cy="65" r="1.1" fill="#fff" opacity=".85"/><circle cx="71.2" cy="65" r="1.1" fill="#fff" opacity=".85"/></g>`)+'</g>'+`<path class="zEyes" d="M41 62 Q47 67 53 62 M67 62 Q73 67 79 62" ${st} fill="none"/><path class="hapE" d="M41 64 Q47 55 53 64 M67 64 Q73 55 79 64" ${st} fill="none"/><g class="dzE" fill="none" ${st} stroke-width="2.3"><path d="M47 62 m-1.3 0 a1.3 1.3 0 1 1 2.6 0 a3.2 3.2 0 1 1 -6.4 0 a5.2 5.2 0 1 1 10.4 0"/><path d="M73 62 m-1.3 0 a1.3 1.3 0 1 1 2.6 0 a3.2 3.2 0 1 1 -6.4 0 a5.2 5.2 0 1 1 10.4 0"/></g>`+(lk.tier>=1||lk.season==='verano'?`<g class="glasses"><path d="M36 59 L22 56 M84 59 L98 56" ${st} fill="none" stroke-width="2.6"/><rect x="35" y="54" width="23" height="15" rx="6.5" fill="#231735" ${st} stroke-width="2.8"/><rect x="62" y="54" width="23" height="15" rx="6.5" fill="#231735" ${st} stroke-width="2.8"/><path d="M58 59 Q60 57 62 59" ${st} fill="none" stroke-width="2.6"/><path d="M39.5 58.5 L45 58.5 M66.5 58.5 L72 58.5" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".7"/></g>`:'');
  const brows={preocupado:`<path d="M40 52 Q45 48 51 48 M80 52 Q75 48 69 48" ${st} fill="none"/>`,alerta:`<path d="M41 47 L51 49 M79 47 L69 49" ${st} fill="none"/>`,rojo:`<path d="M40 53 L51 48 M80 53 L69 48" ${st} fill="none"/>`,dudoso:`<path d="M41 50 Q46 47 51 49 M69 48 Q74 45 79 48" ${st} fill="none"/>`}[k]||`<path d="M42 51 Q47 48 52 51 M68 51 Q73 48 78 51" ${st} fill="none"/>`;
  const mouth={fiesta:`<path d="M52 77 Q60 88 68 77 Z" fill="${O}" ${st}/><path d="M56 82 Q60 85 64 82" fill="${P}"/>`,tranqui:`<path d="M53 78 Q60 84 67 78" ${st} fill="none"/>`,preocupado:`<path d="M54 82 Q60 77 66 82" ${st} fill="none"/>`,alerta:`<ellipse cx="60" cy="81" rx="4" ry="5" fill="${O}"/>`,rojo:`<path d="M53 84 Q60 74 67 84 Z" fill="${O}" ${st}/>`,dudoso:`<path d="M54 80 Q58 78 62 80 T68 79" ${st} fill="none"/>`}[k]||'';
  const party=`<g class="hat"><path d="M48 18 L60 -6 L72 18 Z" fill="#ffc94d" ${st}/><circle cx="60" cy="-7" r="4.5" fill="#ff7f66" stroke="${O}" stroke-width="2.4"/><path d="M53 9 L67 9" stroke="#ff7f66" stroke-width="3"/></g>`;
  const hat=lk.tier>=2?`<g class="crown"><path d="M41 21 L42 1 L51 11 L60 -4 L69 11 L78 1 L79 21 Q60 15 41 21 Z" fill="#ffd23f" ${st}/><circle cx="60" cy="13" r="3.6" fill="#ff5a7a" stroke="${O}" stroke-width="2"/><circle cx="48.5" cy="16" r="2.4" fill="#6fc3ff" stroke="${O}" stroke-width="1.8"/><circle cx="71.5" cy="16" r="2.4" fill="#6fc3ff" stroke="${O}" stroke-width="1.8"/></g>`:lk.bday?party:lk.season==='navidad'?`<g class="santa"><path d="M40 20 Q50 -12 80 -8 Q96 -4 100 14 L88 20 Q86 6 74 4 Q66 6 80 20 Z" fill="#e2384f" ${st}/><circle cx="100" cy="16" r="6" fill="#fff" ${st} stroke-width="2.4"/><rect x="35" y="14" width="52" height="11" rx="5.5" fill="#fff" ${st} stroke-width="2.6"/></g>`:k==='fiesta'?party:'';
  const extra=hat+(k==='rojo'||k==='alerta'?`<path class="sweat" d="M92 30 q4 8 0 12 q-4-4 0-12Z" fill="#7cc6ff" stroke="${O}" stroke-width="2"/>`:k==='dudoso'?`<text x="${hat?8:88}" y="${hat?34:26}" font-size="18" font-weight="800" fill="#ffc94d" stroke="${O}" stroke-width="1.2" class="qm">?</text>`:'');
  const arm=(c,d,hx)=>`<g class="${c}"><path d="${d}" fill="none" stroke="${O}" stroke-width="11" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${B}" stroke-width="5.5" stroke-linecap="round"/><circle cx="${hx}" cy="123" r="5.5" fill="${F}" ${st} stroke-width="2.6"/></g>`;
  return `<svg viewBox="-4 -14 128 172" class="coco m-${k}" aria-hidden="true"><g class="rig">
<g class="tail"><path d="M78 128 C100 134 110 120 104 108 C99 98 86 102 90 111 C93 117 100 113 98 109" fill="none" stroke="${O}" stroke-width="10" stroke-linecap="round"/><path d="M78 128 C100 134 110 120 104 108 C99 98 86 102 90 111 C93 117 100 113 98 109" fill="none" stroke="${B}" stroke-width="4.5" stroke-linecap="round"/></g>
<g class="legL"><path d="M45 122 L45 145 Q45 150 50 150 L56 150 Q59 150 59 145 L59 122 Z" fill="${B}" ${st}/><path d="M46 144 Q52 147 58 144" ${st} fill="none" stroke-width="2.4"/></g>
<g class="legR"><path d="M61 122 L61 145 Q61 150 64 150 L70 150 Q75 150 75 145 L75 122 Z" fill="${B}" ${st}/><path d="M62 144 Q68 147 74 144" ${st} fill="none" stroke-width="2.4"/></g>
<g class="torso"><path d="M40 100 Q36 86 60 86 Q84 86 80 100 L82 130 Q60 138 38 130 Z" fill="${B}" ${st}/><path d="M50 104 Q60 98 70 104 Q73 116 60 122 Q47 116 50 104Z" fill="${F}" ${st} stroke-width="2.6"/></g>
<g class="scarf"><path d="M44 92 Q60 101 76 92 L80 97 Q60 108 40 97 Z" fill="#ffc94d" ${st} stroke-width="2.6"/><path class="knot" d="M70 98 L76 110 L68 108 Z" fill="#ffc94d" ${st} stroke-width="2.4"/></g>${lk.tier>=3&&!lk.bday?`<g class="medal"><path d="M55 99 L60 108 L65 99" fill="none" stroke="#6fc3ff" stroke-width="3"/><circle cx="60" cy="113" r="7.5" fill="#ffd23f" ${st} stroke-width="2.4"/><path d="M60 108.6 L61.4 111.6 L64.6 111.9 L62.2 114 L62.9 117.2 L60 115.6 L57.1 117.2 L57.8 114 L55.4 111.9 L58.6 111.6 Z" fill="#fff3b0"/></g>`:''}${lk.bday?`<g class="cake"><rect x="47" y="107" width="26" height="15" rx="3.5" fill="#ffb3c7" ${st} stroke-width="2.4"/><path d="M48 112 Q53 116 57 112 Q61 116 65 112 Q69 116 72 112" fill="none" stroke="#fff" stroke-width="2.4"/><rect x="58.6" y="99" width="2.8" height="8" fill="#7cc6ff" stroke="${O}" stroke-width="1.4"/><path class="flame" d="M60 92 Q63.5 95.5 60 98.5 Q56.5 95.5 60 92Z" fill="#ffb340" stroke="${O}" stroke-width="1.2"/></g>`:''}
<g class="head"><circle cx="16" cy="62" r="13" fill="${B}" ${st}/><circle cx="17" cy="62" r="7" fill="${P}"/><circle cx="104" cy="62" r="13" fill="${B}" ${st}/><circle cx="103" cy="62" r="7" fill="${P}"/>
<ellipse cx="60" cy="56" rx="44" ry="40" fill="${B}" ${st}/>
<path d="M60 40 C52 30 30 32 29 54 C28 64 30 70 34 76 C40 88 52 92 60 92 C68 92 80 88 86 76 C90 70 92 64 91 54 C90 32 68 30 60 40 Z" fill="${F}" ${st}/>
<path class="tuft" d="M56 16 Q58 4 64 10 Q66 2 72 8" ${st} fill="none"/>
${brows}${eyes}<ellipse cx="60" cy="71" rx="5.5" ry="3.8" fill="${P}" ${st} stroke-width="2.4"/><g class="mouth">${mouth}</g><ellipse class="ym" cx="60" cy="82" rx="5" ry="6.5" fill="${O}"/>
<ellipse cx="38" cy="74" rx="6" ry="3.6" fill="#ff8fa3" opacity=".55"/><ellipse cx="82" cy="74" rx="6" ry="3.6" fill="#ff8fa3" opacity=".55"/>${extra}</g>
${arm('armL','M42 98 Q28 108 30 122',30)}${arm('armR','M78 98 Q92 108 90 122',90)}
</g><g class="zzz" fill="#eef2ff" stroke="${O}" stroke-width="1.6" paint-order="stroke" font-weight="900" font-family="ui-rounded,system-ui,sans-serif"><text x="16" y="50" font-size="18">z</text><text x="5" y="34" font-size="23">z</text><text x="-5" y="14" font-size="28">Z</text></g></svg>`};

 const mood=()=>{const m=document.getElementById('monkey');const c=(m&&m.className.match(/m-(\w+)/)||[])[1];return c||'dudoso'};
 window.__cocoSvg=svg;
 // datos
 const D=()=>{const m=window.__mh;if(!m)return null;const k=m.key,now=m.NOW(),s=m.month(k),d=new Date(),left=new Date(d.getFullYear(),d.getMonth()+1,0).getDate()-d.getDate()+1;
  const hist=[];for(let x=m.START();x<now;x=m.addM(x,1))hist.push(m.closeM(x).ahorro);const tot=hist.reduce((a,b)=>a+b,0);const avgS=hist.length?tot/hist.length:Math.max(0,s.avail)/2;
  const pk=m.addM(k,-1),bc={},pc={};for(const x of m.movs)if(x.kind==='gasto'){const mm=(x.date||'').slice(0,7);if(mm===k)bc[x.cat]=(bc[x.cat]||0)+x.amount;else if(mm===pk)pc[x.cat]=(pc[x.cat]||0)+x.amount}
  return{m,s,left,isNow:k===now,meta:+(m.cfg.metaAhorro??400)||0,prev:Math.max(0,s.avail)/2,tot,avgS,hist,bc,pc,ml:new Date(k+'-15').toLocaleDateString('es-ES',{month:'long'}),E:m.eur0}};
 const catN=c=>{const m=window.__mh;const k=m.CAT[c]||m.CAT.otros;return k.e+' '+k.n.toLowerCase()};
 // consejo de la semana: sale de vuestros números y cambia cada lunes
 const weekly=()=>{const d=D();if(!d)return '';const {m,E,s,left,isNow,bc,pc}=d;const now=new Date(),wk=Math.floor((now-new Date(2026,0,5))/6048e5);
  const k=m.key,g=m.movs.filter(x=>x.kind==='gasto'&&(x.date||'').slice(0,7)===k),O=[];
  const cf=g.filter(x=>x.cat==='comer');if(cf.length>=2){const avg=cf.reduce((a,x)=>a+x.amount,0)/cf.length;O.push(`Lleváis ${cf.length} veces comiendo fuera este mes, a unos ${E(avg)} cada una. Si cambiáis una a la semana por una cena en casa, os quedan unos ${E(avg*4*.6)} más al mes.`)}
  const sm=g.filter(x=>x.amount<6);if(sm.length>=4)O.push(`Este mes hay ${sm.length} gastos pequeñitos (menos de 6 €) que suman ${E(sm.reduce((a,x)=>a+x.amount,0))}. Uno a uno no se notan, juntos sí 😉`);
  const su=g.filter(x=>x.cat==='super');if(su.length>=3){const avg=su.reduce((a,x)=>a+x.amount,0)/su.length;O.push(`Vuestra compra media en el súper es de ${E(avg)}. Ir con lista y sin hambre suele recortarla: con un 10 % menos serían ${E(su.reduce((a,x)=>a+x.amount,0)*.1)} al mes para la hucha.`)}
  const w7=new Date(now-7*864e5).toISOString().slice(0,10),l7=m.movs.filter(x=>x.kind==='gasto'&&(x.date||'')>=w7);if(l7.length){const t=l7.reduce((a,x)=>a+x.amount,0);O.push(`En los últimos 7 días habéis gastado ${E(t)} en ${l7.length} ${l7.length===1?'cosa':'cosas'}. ${isNow&&s.inc>0&&s.avail>0?'Al ritmo bueno para este mes serían unos '+E(s.avail/left*7)+' por semana.':''}`.trim())}
  const dn=Object.entries(pc).map(([c,v])=>[c,v,bc[c]||0]).filter(x=>x[1]>20&&x[2]<x[1]*.8).sort((a,b)=>(b[1]-b[2])-(a[1]-a[2]))[0];if(dn&&now.getDate()>20)O.push(`¡Bien! En ${catN(dn[0])} vais ${E(dn[1]-dn[2])} por debajo del mes pasado. Así se hace 🍌`);
  if(!O.length)O.push(g.length?'Apuntad los gastos el mismo día que los hacéis: así mis consejos de cada lunes salen con vuestros números de verdad.':'Esta semana os propongo algo fácil: apuntad cada gasto en cuanto lo hagáis (podéis escribírmelo, tipo "12 € de café"). Con eso os doy consejos con vuestros números.');
  return '💡 Consejo de la semana: '+O[wk%O.length]};
 window.__cocoWeekly=weekly;
 const tips=()=>{const d=D();if(!d)return[];const {s,E,meta,prev,left,isNow,bc,pc}=d;const out=[];
  {const h=new Date().getHours(),g=h>=6&&h<13?'¡Buenos días':h>=13&&h<21?'¡Buenas tardes':'¡Buenas noches',nm=(d.m.cfg.names||[]).filter(Boolean);out.push(`${g}${nm.length===2?', '+nm[0]+' y '+nm[1]:''}! Aquí estoy para echaros una mano con las cuentas 🐒`)}
  {const lk=LOOK();if(lk.bday)out.unshift(`🎂 ¡Feliz cumpleaños, ${lk.bday}! Hoy Coco invita… a plátanos 🍌🎉`)}
  if(s.inc<=0)return[...out,'Soy '+NAME+', vuestro mono de las cuentas. Cuando pongáis los sueldos en Casa › Ajustes, empiezo a echaros una mano de verdad 🍌',weekly()];
  out.push(weekly());
  {const lk=LOOK();if(isNow&&meta){const tg=[[1,.5,'me pongo las gafas de sol 😎'],[2,1,'me pongo la corona 👑'],[3,1.5,'me gano la medalla de oro 🥇']].find(x=>lk.tier<x[0]);if(tg){const need=meta*tg[1]-prev;if(need>0&&need<meta)out.push(`Si este mes llegáis a ahorrar ${E(meta*tg[1])}, ${tg[2]}. Os faltan ${E(need)}.`)}else out.push('Llevo corona y medalla: ¡este mes sois unos cracks del ahorro! 👑🥇')}}
  if(isNow&&s.avail>0)out.push(`Si gastáis menos de ${E(s.avail/left)} al día hasta fin de mes, vais genial.`);
  if(meta){if(prev>=meta)out.push(`Vais cumpliendo la meta: ahora mismo ahorraríais ${E(prev)}, ${E(prev-meta)} más de lo que os propusisteis.`);else out.push(`Para llegar a la meta de ${E(meta)} os faltan ${E(meta-prev)}. ${isNow&&left>0?'Recortando unos '+E((meta-prev)*2/left)+' al día lo conseguís.':''}`)}
  const up=Object.entries(bc).map(([c,v])=>[c,v,pc[c]||0]).filter(x=>x[2]>0&&x[1]>x[2]*1.2).sort((a,b)=>(b[1]-b[2])-(a[1]-a[2]))[0];
  if(up)out.push(`${catN(up[0])[0].toUpperCase()+catN(up[0]).slice(1)} va un poquito por encima del mes pasado (${E(up[1]-up[2])} más). Sin agobios: con un par de planes caseros lo equilibráis 🍝`);
  const top=Object.entries(bc).sort((a,b)=>b[1]-a[1])[0];if(top&&!up)out.push(`Donde más se os va este mes es ${catN(top[0])}, con ${E(top[1])}.`);
  if(d.tot>0)out.push(`Desde que empezamos lleváis ${E(d.tot)} ahorrados. ¡Así me gusta!`);
  return out};
 // respuestas
 const parseNum=t=>{const r=[];t.replace(/(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?\s*(k|mil)?/gi,(a,n,dc,k)=>{let v=+(n.replace(/\./g,'')+(dc?'.'+dc:''));if(k)v*=1000;r.push(v)});return r};
 const MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
 const monthsIn=t=>{let x=t.match(/(\d+)\s*mes/);if(x)return +x[1];x=t.match(/(\d+)\s*año/);if(x)return +x[1]*12;if(/un año|1 año/.test(t))return 12;if(/medio año/.test(t))return 6;for(let i=0;i<12;i++)if(t.includes(MN[i])){const n=new Date();let d=i-n.getMonth();if(d<=0)d+=12;return d}return null};

 // gastos escritos: "20 € en el súper, pagó Ana" -> hoja Apuntar rellenada (se confirma allí)
 const NRM=x=>(x||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
 const KW={super:'super supermercado mercadona lidl carrefour dia aldi alcampo eroski consum hipercor compra fruteria carniceria panaderia pan',comer:'restaurante cena cenar comida comer almuerzo desayuno bar cafe cafes cerveza cervezas copas pizza burger hamburguesa kebab sushi glovo uber eats just eat telepizza mcdonalds tapas',ocio:'cine concierto bolos entradas entrada teatro museo netflix spotify juego juegos videojuego fiesta discoteca escape viaje hotel',casa:'ikea leroy limpieza muebles mueble bricomart sabanas toallas ferreteria plantas lampara',transporte:'gasolina gasoil diesel metro bus autobus taxi cabify uber tren renfe ave parking peaje bici patinete billete abono',otros:''};
 const parseGasto=q=>{const t=NRM(q);if(/permit|ahorr|llegamos|cuando|cuanto|meta|necesit|plan |\?/.test(t))return null;
  const am=/(\d{1,3}(?:\.\d{3})+|\d+)(?:[.,](\d{1,2}))?\s*(€|eur(?:os?)?|e\b|pavos|lereles)?/.exec(t);if(!am)return null;
  const amt=+(am[1].replace(/\./g,'')+(am[2]?'.'+am[2]:''));if(!(amt>0)||amt>100000)return null;
  const m=window.__mh,nm=((m&&m.cfg.names)||[]).map(NRM);const ws=t.split(/[^a-z0-9ñ]+/).filter(Boolean);
  let cat=null;for(const[c,k]of Object.entries(KW)){if(k&&k.split(' ').some(w=>ws.includes(w))){cat=c;break}}
  const verb=/apunt|gast|pag|compr|anad|anot|cost/.test(t)||!!am[3];
  let payer=null;nm.forEach((n,i)=>{if(n&&ws.includes(n))payer=i});if(/conjunta|cuenta comun|los dos|a medias|entre los dos/.test(t))payer=2;
  if(!verb&&!cat&&payer==null)return null;
  const d=new Date();if(/\banteayer\b/.test(t))d.setDate(d.getDate()-2);else if(/\bayer\b/.test(t))d.setDate(d.getDate()-1);
  const date=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  const STOP=new Set('apunta apuntame apuntalo apunto anota anade pon gasto gastos gastado gaste gastamos he hemos ha han me nos un una unos unas el la los las lo de del en al a con por para y que hoy ayer anteayer euro euros eur e pavos pago pague pagado pagamos pagaste compra compre comprado compramos cuesta costado coste yo tu conjunta cuenta comun dos medias entre total son fueron'.split(' '));
  let desc=q.replace(am[0].trim(),' ').split(/[\s,;.:!¡]+/).filter(w=>{const n=NRM(w);return n&&!STOP.has(n)&&!nm.includes(n)&&!/^\d/.test(n)&&n!=='€'}).join(' ').trim();
  if(cat==='super'&&/^(el )?(super|supermercado)$/i.test(NRM(desc)))desc='Súper';
  if(!desc)desc=m&&m.CAT[cat||'otros']?m.CAT[cat||'otros'].n:'Gasto';
  desc=desc[0].toUpperCase()+desc.slice(1,60);
  return{amt,cat:cat||'otros',payer,date,desc,ayer:/\banteayer\b/.test(t)?'Anteayer':/\bayer\b/.test(t)?'Ayer':''}};
 const answer=q=>{const d=D();if(!d)return 'Dame un segundo, que estoy cargando vuestros números.';const {s,E,meta,prev,left,isNow,avgS,tot}=d;const t=q.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');const nums=parseNum(t.replace(/\d+\s*(mes|año)/g,''));
  if(/hola|buenas|que tal/.test(t)&&t.length<20)return `¡Hola! Soy ${NAME}, el mono de la casa. Pregúntame cómo vais, cuánto podéis gastar al día, si os podéis permitir algo o cómo ahorrar para un plan.`;
  if(/ahorrar|plan|juntar|conseguir|necesito/.test(t)&&nums.length){const goal=nums[0],mo=monthsIn(t);
   if(mo){const pm=goal/mo,ok=pm<=Math.max(0,prev-meta);const ok2=pm<=prev;return `Para juntar ${E(goal)} en ${mo} ${mo===1?'mes':'meses'} necesitáis apartar ${E(pm)} al mes.\n\n${ok?`Os da de sobra: este mes ahorraríais ${E(prev)} y aun cumpliendo la meta os sobran ${E(prev-meta)}.`:ok2?`Llegáis, pero a costa de la meta de ${E(meta)}: solo os quedarían ${E(prev-pm)} para ella.`:`Ahora mismo no llega: este mes ahorraríais ${E(prev)}. Necesitaríais ${Math.ceil(goal/Math.max(1,prev-meta>0?prev-meta:prev))} meses, o recortar ${E((pm-prev)*2/30)} al día.`}\n\nTruco: créalo como previsión en Plan › Previsiones y lo voy descontando solo cada mes.`}
   const base=Math.max(1,prev-meta>50?prev-meta:avgS);const n=Math.ceil(goal/base);return `Si apartáis lo que os sobra por encima de la meta (unos ${E(base)} al mes), juntaríais ${E(goal)} en unos ${n} ${n===1?'mes':'meses'}. Dime en cuánto tiempo lo queréis y lo ajusto.`}
  if(/permitir|comprar|cuesta|capricho|podemos gastar/.test(t)&&nums.length){const p=nums[0];const after=s.avail-p;return after>=0?(after/2>=meta?`Sí, sin problema. Después os quedarían ${E(after)} libres y seguiríais cumpliendo la meta (ahorraríais ${E(after/2)}).`:`Poder, podéis: os quedarían ${E(after)} libres. Pero ahorraríais ${E(after/2)} y no llegaríais a la meta de ${E(meta)}. Yo esperaría al mes que viene.`):`Este mes no llega: faltarían ${E(-after)} y habría que tocar el colchón. ¿Lo apuntamos en Deseos? Os aviso en cuanto se pueda 🙌`}
  if(/dia|diario/.test(t))return isNow&&s.avail>0?`Os quedan ${left} días de ${d.ml} y ${E(s.avail)} libres: unos ${E(s.avail/left)} al día. Si queréis cumplir la meta, mejor no pasar de ${E(Math.max(0,s.avail-Math.max(0,meta*2-s.avail))/left)}.`:'Este mes ya no queda margen para gastos del día a día. Toca plan de sofá.';
  if(/cuanto.*ahorrad|llevamos|total/.test(t))return tot>0?`Lleváis ${E(tot)} ahorrados en total, unos ${E(avgS)} al mes de media.`:`Todavía no hay meses cerrados. Este mes, si seguís así, ahorraríais ${E(prev)}.`;
  if(/cuando|llegar a/.test(t)&&nums.length){const g=nums[0],need=g-tot;if(need<=0)return `¡Ya lo tenéis! Lleváis ${E(tot)} ahorrados.`;const n=Math.ceil(need/Math.max(1,avgS));const dt=new Date();dt.setMonth(dt.getMonth()+n);return `A vuestro ritmo (${E(avgS)} al mes) llegaríais a ${E(g)} en unos ${n} meses, hacia ${dt.toLocaleDateString('es-ES',{month:'long',year:'numeric'})}.`}
  if(/gastamos|mas se va|donde|categor/.test(t)){const e=Object.entries(d.bc).sort((a,b)=>b[1]-a[1]).slice(0,3);return e.length?'Este mes se os va sobre todo en:\n'+e.map(([c,v])=>`• ${catN(c)}: ${E(v)}${d.pc[c]?' ('+(v>d.pc[c]?'↑ ':'↓ ')+E(Math.abs(v-d.pc[c]))+' vs el mes pasado)':''}`).join('\n'):'Este mes aún no habéis apuntado gastos.'}
  if(/meta/.test(t))return meta?(prev>=meta?`Vais cumpliendo: ahorraríais ${E(prev)} y la meta es ${E(meta)}.`:`Os faltan ${E(meta-prev)} para la meta de ${E(meta)}.`):'No tenéis meta puesta. Podéis ponerla en Casa › Ajustes.';
  if(/semana|consejo de/.test(t))return weekly();
  if(/corona|gafas|medalla|gorro|ropa|accesori|que llevas|vestid/.test(t)){const lk=LOOK();return `Me visto según cómo vais: con la mitad de la meta del mes me pongo gafas de sol 😎, con la meta entera la corona 👑 y si la superáis en un 50 % me gano la medalla de oro 🥇.${lk.season==='navidad'?'\n\nY en Navidad, gorro de Papá Noel 🎅':lk.season==='verano'?'\n\nEn verano, gafas de sol sí o sí 😎':''}${lk.bday?'\n\nHoy llevo gorro de fiesta y tarta: ¡es un cumple! 🎂':'\n\nEn vuestros cumples me pongo gorro de fiesta y saco tarta (poned las fechas en Casa › Ajustes).'}`}
  if(/consejo|ayuda|truco|mejorar|como vamos|que tal vamos|resumen/.test(t)){const tp=tips();return tp.join('\n\n')||'Todo en orden por aquí.'}
  return `Esa no me la sé todavía 🙈. Puedo ayudaros con:\n• "¿Cómo vamos?"\n• "¿Cuánto podemos gastar al día?"\n• "¿Nos podemos permitir 150 €?"\n• "Quiero ahorrar 1.200 € en 6 meses"\n• "¿Cuándo llegamos a 5.000 €?"\n• "¿En qué gastamos más?"\n• "Apunta 12 € de café, pagó la conjunta"`};
 // hero: el mono sin marco + burbuja que habla
 const hc=V.inicio.querySelector('.heroCard'),pt=hc&&hc.querySelector('.portrait');
 const av=document.createElement('button');av.type='button';av.className='cocoAv';av.setAttribute('aria-label','Hablar con '+NAME);if(pt)pt.after(av);
 const say=hc&&hc.querySelector('#moodTitle');let ti=0,lastK='';
 const refresh=()=>{const k=mood(),kk=k+window.__cocoLookKey();if(kk!==lastK){av.innerHTML=svg(k)+'<span class="cocoN">'+NAME+'</span>';lastK=kk;const z=av.querySelector('svg');if(z&&window.__cocoZ)z.classList.add('zz')}const tp=tips();if(say&&window.__cocoZ){say.textContent='Zzz… 💤 Me he quedado frito. Tocadme para despertarme.'}else if(say&&tp.length){say.textContent=tp[ti%tp.length];say.dataset.coco='1'}};
 if(say){const hg=hc.querySelector('.heroGrid');hg.appendChild(say);say.classList.add('cocoSay');say.addEventListener('click',()=>{ti++;say.classList.remove('flip');void say.offsetWidth;say.classList.add('flip');refresh()})}
 // chat
 const openChat=()=>{const w=document.createElement('div');w.className='cchat';const k=mood();
  w.innerHTML=`<div class="cch">${svg(k)}<div><b>${NAME}</b><small>El mono de la casa · usa solo vuestros datos</small></div></div><div class="cmsgs" id="cM"></div><div class="csug" id="cS"></div><form class="cin" id="cF"><input id="cQ" placeholder="Pregúntale a ${NAME}…" autocomplete="off" enterkeyhint="send"><button type="submit" aria-label="Enviar">↑</button></form>`;
  const M=w.querySelector('#cM');const add=(t,me)=>{const b=document.createElement('div');b.className='cb '+(me?'me':'co');b.textContent=t;M.appendChild(b);b.scrollIntoView({block:'end',behavior:'smooth'});return b};
  const gastoMsg=(ty,g)=>{const m=window.__mh,N=(m.cfg.names||[]),E=m.eur||m.eur0,c=m.CAT[g.cat]||m.CAT.otros;const who=g.payer==null?null:g.payer===2?'la cuenta conjunta':(N[g.payer]||'');
   ty.textContent=`¡Marchando! ¿Lo apunto así?\n\n${c.e} ${E(g.amt)} · ${c.n.toLowerCase()}\n“${g.desc}”${who?'\nPaga '+who:''}${g.ayer?'\n'+g.ayer:''}\n\nTe lo dejo preparado: revísalo y dale a Apuntar. Si no, no se guarda nada.`;
   const r=document.createElement('div');r.className='cact';r.innerHTML='<button type="button" class="ok">Revisar y apuntar</button><button type="button" class="no">No, era otra cosa</button>';ty.appendChild(r);
   r.querySelector('.ok').onclick=()=>{window.__sh[1]&&window.__sh[1]();setTimeout(()=>window.__prefill&&window.__prefill(g),280)};
   r.querySelector('.no').onclick=()=>{r.remove();add('Vale, olvidado 🙈. Para apuntar algo, dímelo así: "12 € de café, pagó '+(N[0]||'Persona 1')+'".',false)}};
  const ask=q=>{if(!q.trim())return;add(q,true);const ty=add('',false);ty.classList.add('typ');ty.innerHTML='<i></i><i></i><i></i>';setTimeout(()=>{ty.classList.remove('typ');const g=parseGasto(q);if(g&&window.__prefill)gastoMsg(ty,g);else ty.textContent=answer(q);ty.scrollIntoView({block:'end',behavior:'smooth'})},650)};
  const SUG=['¿Cómo vamos?','Apunta 25 € del súper','Consejo de la semana','¿Cuánto podemos gastar al día?','¿Nos podemos permitir 150 €?','Quiero ahorrar 1.200 € en 6 meses','¿En qué gastamos más?','¿Cuándo llegamos a 10.000 €?'];
  w.querySelector('#cS').innerHTML=SUG.map(s=>`<button type="button">${s}</button>`).join('');
  w.querySelector('#cS').addEventListener('click',e=>{const b=e.target.closest('button');if(b)ask(b.textContent)});
  w.querySelector('#cF').onsubmit=e=>{e.preventDefault();const i=w.querySelector('#cQ');ask(i.value);i.value=''};
  add(`¡Hola! Soy ${NAME}. ${tips()[0]||''}\n\n¿Qué queréis saber?`,false);
  window.__sh[0]('Habla con '+NAME,w)};
 av.addEventListener('click',()=>{const one=()=>{if(window.__cocoHeroHop)window.__cocoHeroHop();else av.classList.add('jump');setTimeout(()=>{av.classList.remove('jump');openChat()},650)};if(window.__cocoTap)window.__cocoTap(window.__cocoMini.hG,one);else one()});
 setInterval(()=>{if(document.hidden||!V.inicio.classList.contains('on'))return;av.classList.add('wave');setTimeout(()=>av.classList.remove('wave'),1600)},14000);
 const prev=window.__renderSum;window.__renderSum=()=>{prev&&prev();refresh()};refresh();
 window.__cocoChat=openChat;}
// Coco nos acompaña (personaje animado)
{const mini=document.createElement('button');mini.type='button';mini.className='cocoMini';mini.setAttribute('aria-label','Hablar con Coco');document.body.appendChild(mini);
 mini.innerHTML='<span class="cmPop"><span class="cmIn"><span class="cmFace"></span></span></span>';
 const face=mini.querySelector('.cmFace'),RM=matchMedia('(prefers-reduced-motion: reduce)');
 const W=58,H=76;let lk='',X=null,Y=0,state='off',seen=true,busy=null,timers=[];
 const mood=()=>{const m=document.getElementById('monkey');return (m&&m.className.match(/m-(\w+)/)||[])[1]||'dudoso'};
 const sv=()=>face.querySelector('svg');
 const paint=()=>{const k=mood(),kk=k+(window.__cocoLookKey?window.__cocoLookKey():'');if(kk!==lk){const cls=sv()?[...sv().classList].filter(c=>!/^m-|coco/.test(c)):[];face.innerHTML=window.__cocoSvg(k);cls.forEach(c=>sv().classList.add(c));lk=kk}};
 const pose=(p,on=true)=>{const s=sv();if(s)s.classList.toggle(p,on)};
 const poses=['walk','crouch','air','land','look','wave2','scratch'];const clearP=()=>poses.forEach(p=>pose(p,false));
 const later=(f,ms)=>{const t=setTimeout(f,ms);timers.push(t);return t};const stopAll=()=>{timers.forEach(clearTimeout);timers=[];if(busy){busy.cancel();busy=null}};
 const bar=()=>document.querySelector('.tabbar');
 const surf=()=>window.__tbSurf&&X!=null?window.__tbSurf(X+W/2):{h:0,s:0};const baseY=()=>{const b=bar().getBoundingClientRect();return b.top-H+6-surf().h};
 const tabX=()=>{const v=(document.querySelector('.view.on')||{}).dataset?.v;const t=document.querySelector(`.tabbar [data-t="${v}"]`);const r=(t||bar()).getBoundingClientRect();return Math.round(r.left+r.width/2-W/2)};
 const place=(x,y,s=1)=>{X=x;Y=y;mini.style.transform=`translate(${x}px,${y}px) scale(${s})`};
 const faceDir=d=>face.classList.toggle('left',d<0);
 const show=on=>{mini.style.transition='none';mini.classList.toggle('on',on);void mini.offsetWidth;mini.style.transition='';if(on)go()};
 // ===== motor de animación estilo dibujos animados =====
 // Cada pieza es un muelle con peso. Las poses siguen los principios clásicos: anticipación, aplastar y estirar,
 // follow-through y overlap (cola, brazos y cabeza llegan tarde), pausa en lo alto (moving hold) y caída más rápida.
 const SP=(hz,z,x0=0)=>{const w=2*Math.PI*hz/1000;return{x:x0,v:0,k:w*w,c:2*z*w}};
 const mkCh=()=>({tilt:SP(3,.55),head:SP(2.4,.38),tail:SP(1.4,.2),aL:SP(5,.5),aR:SP(5,.5),lL:SP(14,.85),lR:SP(14,.85),sx:SP(4.5,.3,1),sy:SP(4.5,.3,1),by:SP(7,.55),bx:SP(9,.5)});
 const stepCh=(c,T,dt)=>{let rem=dt;while(rem>0){const h=Math.min(8,rem);rem-=h;for(const n in c){const q=c[n],tg=T[n];q.v+=(q.k*(tg-q.x)-q.c*q.v)*h;q.x+=q.v*h}}};
 const partsOf=(cache,s)=>{if(!s)return null;if(cache.s!==s){cache.s=s;s.classList.add('eng');['rig','legL','legR','armL','armR','head','tail','look'].forEach(k=>cache[k]=s.querySelector('.'+k))}return cache};
 const applyCh=(P,c)=>{if(!P||!P.rig)return;const f=n=>c[n].x.toFixed(2);
  P.rig.style.transform=`translate(${f('bx')}px,${f('by')}px) rotate(${f('tilt')}deg) scale(${Math.min(1.16,Math.max(.86,c.sx.x)).toFixed(3)},${Math.min(1.18,Math.max(.74,c.sy.x)).toFixed(3)})`;
  P.head.style.transform=`rotate(${f('head')}deg)`;P.tail.style.transform=`rotate(${f('tail')}deg)`;
  P.armL.style.transform=`rotate(${f('aL')}deg)`;P.armR.style.transform=`rotate(${f('aR')}deg)`;
  P.legL.style.transform=`rotate(${f('lL')}deg)`;P.legR.style.transform=`rotate(${f('lR')}deg)`};
 // golpe al aterrizar: se aplasta de golpe y todo lo suelto sigue por inercia
 const pop=(c,k=1)=>{c.sy.x=1-.26*k;c.sx.x=1+.2*k;c.sy.v=.001;c.sx.v=0;c.by.x=5*k;c.head.v-=.2*k;c.aL.v-=.5*k;c.aR.v+=.5*k;c.tail.v+=.7*k};
 const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)};
 // reposo, ánimo y gestos (lo comparten el Coco pequeño y el de la tarjeta)
 const baseT=(t,m,G)=>{if(G.sleep&&!G.g){const b=Math.sin(t/1400);return{tilt:-1.5,head:11+1.2*Math.sin(t/2800),tail:18+3*b,aL:-7,aR:7,lL:0,lR:0,sx:1-.012*b,sy:1+.035*b,by:3-1*b,bx:0}}
  const br=Math.sin(t/509)+.45*Math.sin(t/1433+2);const T={tilt:.6*Math.sin(t/3100),head:2.5*Math.sin(t/955)+1.2*Math.sin(t/2377+1),tail:6+8*Math.sin(t/430)+4*Math.sin(t/1210+.5),aL:-4*br*.7,aR:4*br*.7,lL:0,lR:0,sx:1-.004*br,sy:1+.011*br,by:0,bx:0};
  if(m==='fiesta'){T.by=-2.2*Math.abs(Math.sin(t/420));T.tilt=2.5*Math.sin(t/840);T.lL=5*Math.sin(t/840);T.lR=-T.lL;T.head=-T.tilt*.6}
  else if(m==='preocupado'){const p=(t%6500)/6500,inh=ss(0,.12,p)-ss(.12,.3,p),exh=ss(.12,.3,p)-ss(.6,.9,p);// suspira
   T.sy=1+.035*inh-.05*exh;T.sx=2-T.sy;T.by=1.5-1.5*inh+3*exh;T.head=-6+5*inh-5*exh;T.aL=-6*exh;T.aR=6*exh}
  else if(m==='alerta'||m==='rojo'){const p=(t%5200)/5200,ant=ss(.36,.4,p)-ss(.4,.43,p),a=ss(.4,.44,p)-ss(.86,.92,p);// se lleva las manos a la cara
   T.by=-2*ant+1.5*a;T.sy=1+.04*ant-.04*a;T.aL=-10*ant+128*a;T.aR=-T.aL;T.head=-3*a;if(a>.9&&p>.5&&p<.82)T.bx=1.3*Math.sin(t/15)}
  else if(m==='dudoso'){const p=(t%8000)/8000,a=ss(.56,.62,p)-ss(.84,.9,p);// se toca la barbilla
   T.aR=T.aR*(1-a)-112*a;T.head=T.head*(1-a)+8*a;T.tilt=-1.5*a}
  if(G.g){const gt=t-G.gt;
   if(G.g==='look'){if(gt>1900)G.g=null;else{const h=gt<120?3:gt<950?-13:gt<1600?9:0;T.head=h;T.tilt=h*.15;if(gt<120)T.by+=1}}
   else if(G.g==='wave2'){if(gt>1900)G.g=null;else{const up=ss(120,300,gt)-ss(1500,1800,gt);if(gt<140){T.by+=2;T.aR=10}else T.aR=(-126+16*Math.sin(gt/75))*up;T.head=5*up;T.tilt=-3*up}}
   else if(G.g==='scratch'){if(gt>1900)G.g=null;else{const up=ss(100,260,gt)-ss(1500,1800,gt);T.aR=(-142+8*Math.sin(gt/34))*up;T.head=7*up;T.tilt=1.5*up}}
   else if(G.g==='clap'){if(gt>1500)G.g=null;else{const c=Math.sin(gt/48),on=ss(0,120,gt)-ss(1200,1500,gt);T.aL=(-30-14*c)*on;T.aR=(30+14*c)*on;T.head=-4*c*on;T.by=-2*Math.abs(c)*on}}
   else if(G.g==='nod'){if(gt>900)G.g=null;else{const b=Math.abs(Math.sin(gt/115))*(1-gt/900);T.by+=3*b;T.sy=1-.04*b;T.sx=1+.025*b;T.head=-3*b;T.aL=-6;T.aR=6}}
   else if(G.g==='shock'){if(gt>1700)G.g=null;else if(gt<90){T.sy=.88;T.sx=1.08;T.by=4;T.head=-2}else{const up=1-ss(380,900,gt),w=ss(250,420,gt)*(1-ss(900,1650,gt));T.by=-9*up;T.sy=1+.1*up;T.sx=1-.07*up;T.aL=118*up+14;T.aR=-T.aL;T.tail=-34*up;T.lL=-10*up;T.lR=10*up;T.head=-7*up;T.tilt=-4*up+6*w*Math.sin(gt/48);T.bx=1.6*w*Math.sin(gt/31)}}
   else if(G.g==='joy'){if(gt>1250)G.g=null;else{const q=gt/600,ph=q%1,inAir=q<2&&ph>.18&&ph<.9,u=(ph-.18)/.72;if(q>=2){T.sy=1;}else if(!inAir){T.sy=.84;T.sx=1.1;T.by=4;T.aL=20;T.aR=-20}else{T.by=-20*(1-(2*u-1)**2);T.sy=1.08;T.sx=.94;T.aL=140;T.aR=-140;T.lL=-18;T.lR=18;T.tail=-30+20*u;T.head=4*Math.sin(gt/70)}}}
   else if(G.g==='giggle'){if(gt>1300)G.g=null;else{const e=1-ss(1000,1300,gt);T.sy=1-.07*e;T.sx=1+.05*e;T.by=3*e;T.bx=1.8*e*Math.sin(gt/24);T.aL=-24*e;T.aR=24*e;T.head=5*e*Math.sin(gt/70);T.tail=20*e+10*Math.sin(gt/40)*e;T.lL=6*e*Math.sin(gt/50);T.lR=-T.lL}}
   else if(G.g==='dizzy'){if(gt>2600)G.g=null;else{const e=1-ss(2100,2600,gt);T.head=11*e*Math.sin(gt/130);T.tilt=6*e*Math.sin(gt/130+1.2);T.bx=3*e*Math.sin(gt/260);T.by=1.5*e;T.aL=(25+15*Math.sin(gt/170))*e;T.aR=(-25+15*Math.sin(gt/170+2))*e;T.lL=8*e*Math.sin(gt/260);T.lR=-T.lL;T.sy=1-.03*e}}
   else if(G.g==='yawn'){if(gt>2300)G.g=null;else{const up=ss(150,650,gt)-ss(1500,2150,gt);T.aL=142*up;T.aR=-142*up;T.sy=1+.07*up;T.sx=1-.045*up;T.head=-8*up+(gt>1450&&gt<1900?4*Math.sin(gt/60):0);T.by=-2*up;T.tail=-10*up;T.tilt=0}}
   else if(G.g==='hop'){if(gt>900)G.g=null;else if(gt<130){T.sy=.82;T.sx=1.12;T.by=5;T.aL=-8;T.aR=8;T.tail=18;T.head=-3}
    else if(gt<470){const u=(gt-130)/340;T.by=-18*(1-(2*u-1)**2);T.sy=1.08;T.sx=.94;T.aL=u<.6?105:85;T.aR=-T.aL;T.lL=-14;T.lR=14;T.tail=-26;T.head=u<.5?3:-6}
    else if(!G.landed){G.landed=1;T._pop=1}}}
  return T};
 const gesture=(G,g)=>{G.g=g;G.gt=performance.now();G.landed=0};
 // dormirse y despertarse
 const ch=mkCh(),PT={};const parts=()=>partsOf(PT,sv());
 const kick=(n,v)=>{ch[n].v+=v};
 let drag=null,dragEnd=0;const eng={mode:'idle',ph:0,v:0,dir:1,tx:0,onDone:null,g:null,gt:0,j:null,lt:0};let raf2=0,lt=0;
 const VMAX=.11,ACC=.00028,STRIDE=26;
 const go=()=>{if(!raf2&&!RM.matches)raf2=requestAnimationFrame(frame)};
 const endMove=()=>{busy=null;state='idle'};
 function frame(){const now=performance.now();raf2=0;if(!mini.classList.contains('on')||document.hidden){lt=0;return}
  const dt=lt?Math.max(1,Math.min(40,now-lt)):16;lt=now;const t=now,e=eng,m=mood();
  const T=baseT(t,m,eng);if(T._pop)pop(ch,.6);
  // andar: se prepara (se echa atrás) antes de arrancar, frena poco a poco y la cabeza y la cola siguen al parar
  if(e.mode==='walk'){if(e.st&&now-e.st<110){T.tilt=-4;T.sy=.93;T.sx=1.05;T.by=2;T.aL=12;T.aR=-12;T.head=2}
   else{const dist=Math.abs(e.tx-X);const want=Math.min(VMAX,Math.sqrt(2*ACC*dist));const acc=Math.max(-ACC,Math.min(ACC,(want-e.v)/dt));e.v=Math.max(0,e.v+acc*dt);const st=Math.min(dist,e.v*dt);
    X+=st*e.dir;place(X,baseY());e.ph+=st/STRIDE*Math.PI;const a=Math.min(1,e.v/VMAX*1.4),s=Math.sin(e.ph);
    T.lL=27*s*a;T.lR=-T.lL;T.aL=-22*s*a;T.aR=-T.aL;
    T.by=-5*(1-Math.abs(s))*a;T.sy=1+.03*Math.cos(2*e.ph)*a;T.sx=2-T.sy;
    T.tilt=5*a+acc*9000;T.head=-T.tilt*.45+3*Math.sin(2*e.ph+.6)*a;T.tail=-6-10*a+7*Math.sin(e.ph-.8);
    if(dist<.4){X=e.tx;place(X,baseY());e.mode='idle';e.v=0;kick('head',.18);kick('tail',.6);kick('tilt',.1);endMove();const d=e.onDone;e.onDone=null;d&&d()}}}
  // derrape: si cambia de sentido a mitad de camino frena con el cuerpo echado atrás, los brazos por delante y la cola llegando tarde; luego se gira (parpadea) y arranca
  else if(e.mode==='skid'){const k=e.sk;e.v=Math.max(0,e.v-ACC*1.6*dt);X+=e.v*dt*e.dir;place(X,baseY());const a=Math.min(1,e.v/VMAX);
   T.tilt=-13*a-2;T.sy=.94;T.sx=1.05;T.by=2;T.aL=55*a+12;T.aR=-T.aL;T.lL=-26*a;T.lR=-10*a;T.head=7*a;T.tail=30*a;
   if(e.v<=.004){const ndx=k.tx-X;e.v=0;blink();faceDir(ndx||e.dir);pop(ch,.35);kick('tail',-.9);kick('head',-.2);
    if(Math.abs(ndx)<1){e.mode='idle';endMove();k.done&&k.done()}else Object.assign(e,{mode:'walk',tx:k.tx,dir:Math.sign(ndx),onDone:k.done,st:now})}}
  // cogido con el dedo: cuelga del cogote, el cuerpo se balancea al revés del movimiento y las piernas patalean
  else if(e.mode==='drag'){const d=drag;if(d){const s=Math.max(1,d.s+(1-d.s)*Math.min(1,(now-d.t0)/280));const tx=d.px-W*s/2,ty=d.py-10*s;const nx=X+(tx-X)*Math.min(1,dt*.022),ny=Y+(ty-Y)*Math.min(1,dt*.022);
    const vx=(nx-X)/dt;d.vx=d.vx*.7+vx*.3;d.vy=(ny-Y)/dt;place(nx,ny,s);d.cs=s;const sw=Math.max(-1,Math.min(1,d.vx*1.6));
    T.sy=1.1;T.sx=.93;T.by=0;T.aL=62+10*Math.sin(t/140);T.aR=-62+10*Math.sin(t/140+1);T.lL=16*Math.sin(t/105)-30*sw;T.lR=-16*Math.sin(t/105)-30*sw;T.tilt=-22*sw;T.head=9*sw;T.tail=24-30*sw+6*Math.sin(t/160)}}
  // saltar: anticipación, despegue estirado, subida, pausa arriba, caída más rápida y aterrizaje aplastado
  else if(e.mode==='jump'){const j=e.j,tt=now-j.t0;
   if(tt<j.ant){T.sy=.8;T.sx=1.12;T.by=6;T.aL=-10;T.aR=10;T.tilt=3;T.head=-4;T.tail=22;T.lL=-6;T.lR=6}
   else{if(!j.up){j.up=1;ch.sy.x=1.12;ch.sx.x=.9;ch.sy.v=.004;kick('aL',1.1);kick('aR',-1.1);kick('tail',-1);kick('by',-.3)}
    const p=Math.min(1,(tt-j.ant)/j.d);if(j.tgt){const g=j.tgt();j.x1=g.x;j.y1=g.y;j.s1=g.s}
    const pr=.42,pd=.16;let sh=0,ph='fall',u=p;
    if(j.h>0){if(p<pr){u=p/pr;sh=1-(1-u)*(1-u);ph='up'}else if(p<pr+pd){sh=1;ph='hang'}else{u=(p-pr-pd)/(1-pr-pd);sh=1-u*u}}
    place(j.x0+(j.x1-j.x0)*p,j.y0+(j.y1-j.y0)*(j.h>0?p:p*p)-j.h*sh,j.s0+(j.s1-j.s0)*p);
    if(ph==='up'){T.sy=1+.16*(1-u);T.sx=1-.11*(1-u);T.aL=105;T.aR=-105;T.lL=-16;T.lR=16;T.tail=-30;T.head=3;T.tilt=-2}
    else if(ph==='hang'){T.aL=82+7*Math.sin(tt/40);T.aR=-T.aL;T.lL=-8;T.lR=8;T.tail=-10;T.head=-9}
    else{T.sy=1+.09*u;T.sx=1-.06*u;T.aL=112;T.aR=-112;T.lL=-2;T.lR=2;T.tail=-26;T.head=4;T.tilt=2}
    if(p>=1){place(j.x1,j.y1,j.s1);e.mode='land';e.lt=now;pop(ch,j.tgt&&j.s1>1.2?.6:1)}}}
  // la hoja le arrastra hacia arriba y, al frenar en seco, sale despedido.
  // Basado en: aplastar al recibir el empujón, las partes sueltas se quedan atrás (drag),
  // estirar al frenar y las extremidades siguen (follow-through), pausa en lo alto (moving hold) y caída más rápida.
  else if(e.mode==='ride'){const r=e.r,st=apEl.getBoundingClientRect().top,feet=Y+H-9;
   if(r.last!=null){const vs=(st-r.last)/dt;if(r.on){r.vmax=Math.min(r.vmax,vs);if(vs<-.05)r.moved=1}r.vs=vs}r.last=st;
   if(!r.on){if(st-feet<70){T.head=-7;T.sy=.97;T.aL=-6;T.aR=6;T.tail=10}
    if(st<=feet+1){r.on=1;r.t0=now;const s=sv();s&&s.classList.add('wide');ch.sy.x=.72;ch.sx.x=1.22;ch.sy.v=0;ch.sx.v=0;ch.by.x=4;kick('head',-.25);kick('tail',.5)}}
   if(r.on){place(X,st-H+9);T.sy=.86;T.sx=1.1;T.by=2;T.lL=10;T.lR=-10;T.aL=-14;T.aR=14;T.tail=36;T.head=-4;T.tilt=0;
    if(r.moved&&r.vs>-.05){const v=Math.max(.75,Math.min(1.2,-r.vmax*.6)),g=v*v/(2*96),gf=g*1.7,hang=140;
     const tu=v/g,tf=Math.sqrt(2*96/gf),px=perchT().x;e.f={ph:'up',vx:(px-X)/(tu+hang*.5+tf),vy:-v,g,gf,hang,th:0};faceDir(px-X||1);e.mode='fly';
     ch.sy.x=1.12;ch.sx.x=.9;ch.sy.v+=.008;ch.sx.v-=.005;ch.aL.x=30;ch.aR.x=-30;kick('aL',1.4);kick('aR',-1.4);kick('tail',-1.2);kick('head',.25)}}}
  else if(e.mode==='fly'){const f=e.f,gy=perchT().y;let x=X+f.vx*dt,y=Y;
   if(f.ph==='up'){f.vy+=f.g*dt;y=Y+f.vy*dt;const sp=Math.min(1,-f.vy/1.1);T.sy=1+.2*sp;T.sx=1-.14*sp;T.aL=108;T.aR=-108;T.tail=-38;T.lL=0;T.lR=0;T.head=3;T.by=0;
    if(f.vy>=0){f.ph='hang';f.th=now;f.vy=0;f.y0=Y}}
   else if(f.ph==='hang'){const q=(now-f.th)/f.hang;y=f.y0-1.5*Math.sin(q*Math.PI);x=X+f.vx*dt*.5;T.sy=1;T.sx=1;T.aL=82+8*Math.sin((now-f.th)/40);T.aR=-T.aL;T.tail=-12;T.lL=-6;T.lR=6;T.head=q<.45?-11:7;
    if(q>=1){f.ph='fall';f.vy=0}}
   else{f.vy+=f.gf*dt;y=Y+f.vy*dt;const sp=Math.min(1,f.vy/1.2);T.sy=1+.1*sp;T.sx=1-.07*sp;T.aL=115;T.aR=-115;T.tail=-30;T.lL=-5;T.lR=5;T.head=4;
    if(y>=gy){y=gy;place(perchT().x,y);e.mode='land';e.lt=now;e.j={tgt:null,done:()=>{state='perch'}};
     pop(ch);ch.aL.x=60;ch.aR.x=-60;
     later(()=>{const s=sv();s&&s.classList.remove('wide')},380);return void(raf2=requestAnimationFrame(frame))}}
   place(x,y)}
  else if(e.mode==='land'){if(now-e.lt>(e.j.tgt?300:210)){e.mode='idle';endMove();const d=e.j.done;e.j=null;d&&d()}}
  if(state==='perch'){const g=perchT();place(g.x,g.y)}
  // la curva de cristal de la barra le levanta: sube con ella, se inclina con la cuesta y se aplasta un poco si le empuja de golpe
  {const sf=surf();if(state==='idle'&&e.mode==='idle'){const ny=baseY(),vy=(ny-Y)/dt;place(X,ny);if(vy<-.12){ch.sy.v-=.0012;ch.sx.v+=.0008;kick('aL',.15);kick('aR',-.15)}if(vy>.2){kick('tail',-.2)}}
   if((state==='idle'||state==='walk')&&sf.h>.5){const sl=Math.max(-1.2,Math.min(1.2,sf.s))*(face.classList.contains('left')?-1:1);T.tilt+=-sl*14;T.aL+=sf.h*1.2;T.aR-=sf.h*1.2;T.tail-=sf.h*.8}}
  // muelles
  stepCh(ch,T,dt);applyCh(parts(),ch);lookAt(parts(),EL,sv(),face.classList.contains('left'),e.mode==='drag');
  raf2=requestAnimationFrame(frame)}
 document.addEventListener('visibilitychange',go);
 const walkTo=(x,done)=>{if(X==null){place(x,baseY());done&&done();return}const dx=x-X;if(eng.mode==='skid'){const d=Math.sign(dx);if(Math.abs(dx)<3||d!==eng.dir){eng.sk.tx=x;eng.sk.done=done;return}eng.mode='walk';Object.assign(eng,{tx:x,dir:d,onDone:done});return}
  if(Math.abs(dx)<3){if(eng.mode==='walk'){if(Math.abs(dx)<.4){X=x;place(X,baseY());eng.mode='idle';eng.v=0;endMove()}else Object.assign(eng,{tx:x,dir:Math.sign(dx),onDone:done});if(eng.mode==='walk')return}done&&done();return}
  if(RM.matches){place(x,baseY());done&&done();return}
  const d=Math.sign(dx);const fresh=eng.mode!=='walk';if(!fresh&&d!==eng.dir){if(eng.v>.035){eng.mode='skid';eng.sk={tx:x,done};state='walk';busy={cancel(){if(eng.mode==='skid'||eng.mode==='walk'){eng.mode='idle';eng.v=0}}};go();return}eng.v=0}if(fresh){eng.v=0;eng.st=performance.now()}faceDir(dx);clearP();state='walk';Object.assign(eng,{mode:'walk',tx:x,dir:d,onDone:done});
  busy={cancel(){if(eng.mode==='walk'||eng.mode==='skid'){eng.mode='idle';eng.v=0}}};go()};
 const jump=(x0,y0,s0,x1,y1,s1,done,hgt=70,tgt,dur)=>{if(RM.matches){if(typeof tgt==='function'){const g=tgt();x1=g.x;y1=g.y;s1=g.s}place(x1,y1,s1);done&&done();return}
  faceDir(x1-x0||1);clearP();place(x0,y0,s0);state='jump';eng.v=0;
  eng.mode='jump';eng.j={x0,y0,s0,x1,y1,s1,h:hgt,tgt:typeof tgt==='function'?tgt:null,t0:performance.now(),ant:hgt<=0?0:hgt<35?100:160,d:dur||Math.min(820,400+Math.hypot(x1-x0,y1-y0)*0.55+hgt*1.6),done};
  busy={cancel(){if(eng.mode==='jump'||eng.mode==='land')eng.mode='idle'}};go()};
 // salto suave al cambiar de sección desde Inicio (más lento y con curva más amplia). SOFT=false vuelve al salto de antes
 const SOFT=true,SOFT_H=95,SOFT_D=980;let heroPos=null;
 const softDown=done=>{stopAll();paint();const h=heroPos;show(true);jump(h.x,h.y,h.s,tabX(),baseY(),1,()=>{state='idle';done&&done()},SOFT_H,()=>({x:tabX(),y:baseY(),s:1}),SOFT_D)};
 const softUp=done=>{stopAll();av.style.visibility='hidden';const hb=heroBox();jump(X??tabX(),Y||baseY(),1,hb.x,hb.y,hb.s,done,SOFT_H,heroBox,SOFT_D)};
 const av=document.querySelector('.cocoAv'),avSvg=()=>av&&av.querySelector('svg');
 const heroBox=()=>{const r=avSvg().getBoundingClientRect();const s=r.height/H;return{x:r.left+r.width/2-W*s/2,y:r.bottom-H*s,s}};
 const onInicio=()=>(document.querySelector('.view.on')||{}).dataset?.v==='inicio';
 const sheetOpen=()=>document.body.classList.contains('apOpen')||!!document.querySelector('.msheet.on');
 // bajar del sitio de arriba a la barra
 const goDown=()=>{stopAll();paint();const h=heroBox();av.style.visibility='hidden';show(true);
  const x1=Math.min(Math.max(12,h.x),innerWidth-W-12);jump(h.x,h.y,h.s,x1,baseY(),1,()=>{state='idle';sync()},40)};
 // volver arriba
 const goUp=()=>{stopAll();av.style.visibility='hidden';const h=heroBox();jump(X??tabX(),baseY(),1,h.x,h.y,h.s,()=>{av.style.visibility='';show(false);state='off';sync()},60,heroBox)};
 // aparecer descolgándose desde arriba
 const dropIn=()=>{stopAll();paint();const x=tabX();show(true);jump(x,-H-40,1,x,baseY(),1,null,0)};
 // la hoja de Apuntar: Coco sale volando y se sube encima; al cerrarla vuelve a la barra o a su sitio
 const apEl=document.getElementById('apCard'),apIs=()=>document.body.classList.contains('apOpen');let perch=0;
 const perchT=()=>{const r=apEl.getBoundingClientRect();return{x:42,y:Math.max(8,r.top)-H+9,s:1}};
 const heroInView=()=>{if(!onInicio()||!av||!avSvg())return false;const r=avSvg().getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.height>0};
 const perchUp=()=>{perch=1;stopAll();mini.classList.add('top');let x0,y0,s0;
  if(state==='off'&&heroInView()){const h=heroBox();x0=h.x;y0=h.y;s0=h.s;av.style.visibility='hidden';show(true);const g=perchT();jump(x0,y0,s0,g.x,g.y,1,()=>{state='perch'},30,perchT);return}
  if(state==='off'){show(true);place(tabX(),baseY())}else place(X,baseY());
  if(RM.matches){const g=perchT();place(g.x,g.y);state='perch';return}
  clearP();state='jump';eng.v=0;eng.mode='ride';eng.r={on:0,moved:0,vmax:0,last:null,vs:0};busy={cancel(){if(['ride','fly','land','jump'].includes(eng.mode))eng.mode='idle'}};go()};
 const perchDown=()=>{perch=0;stopAll();const fin=()=>{mini.classList.remove('top')};
  if(heroInView()){jump(X,Y,1,0,0,1,()=>{av.style.visibility='';show(false);fin();state='off';sync()},60,heroBox)}
  else{const tx=tabX();jump(X,Y,1,tx,baseY(),1,()=>{fin();state='idle';sync()},50,()=>({x:tabX(),y:baseY(),s:1}))}};
 const sync=()=>{if(peekOn)return;if(perch){mini.classList.remove('hid');perchDown();return}
  if(sheetOpen()){mini.classList.add('hid');return}mini.classList.remove('hid');if(av&&onInicio()&&state!=='off')av.style.visibility='hidden';
  const want=peekOn;
  if(want&&state==='off'){if(onInicio()&&av&&avSvg())goDown();else dropIn();return}
  if(!want&&state!=='off'){if(onInicio()&&av)goUp();else{stopAll();show(false);state='off'}return}
  if(want&&(state==='idle'||state==='walk'))walkTo(tabX())};
 let tabT=0;if(av)new IntersectionObserver(es=>{seen=es[0].intersectionRatio>=.55;if(state!=='jump'&&performance.now()-tabT>250)sync()},{threshold:[0,.3,.55,.8,1]}).observe(av);
 let lv=(document.querySelector('.view.on')||{}).dataset?.v;
 new MutationObserver(()=>{const v=(document.querySelector('.view.on')||{}).dataset?.v;if(v!==lv){const from=lv;lv=v;tabT=performance.now();if(window.__cocoZ)window.__cocoMini.setZ(false);const heroWasThere=SOFT&&from==='inicio'&&state==='off'&&heroPos&&heroPos.y>-40;if(av&&v!=='inicio')av.style.visibility='';if(state==='jump'){stopAll();place(tabX(),baseY());clearP();state='idle';if(!onInicio())av.style.visibility=''}
   if(onInicio()&&state!=='off'){seen=false;if(av)av.style.visibility='hidden';setTimeout(()=>{const r=av.getBoundingClientRect();seen=r.top>=0&&r.bottom<=innerHeight;if(SOFT&&seen&&!apIs()&&!sheetOpen()&&(state==='idle'||state==='walk'))softUp(()=>{av.style.visibility='';show(false);state='off';sync()});else sync()},80)}
   else sync()}}).observe(document.querySelector('.views'),{subtree:true,attributes:true,attributeFilter:['class']});
 new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['class']});
 document.querySelectorAll('.msheet').forEach(s=>new MutationObserver(sync).observe(s,{attributes:true,attributeFilter:['class']}));
 addEventListener('resize',()=>{if(state==='idle')place(tabX(),baseY())});
 // inclinarse con el scroll (inercia)
 let ly=scrollY,vel=0,lean=0,raf=0;const tick=()=>{lean+=(Math.max(-10,Math.min(10,vel*.45))-lean)*.16;vel*=.85;mini.style.setProperty('--lean',lean.toFixed(2)+'deg');if(Math.abs(vel)>.2||Math.abs(lean)>.15)raf=requestAnimationFrame(tick);else{raf=0;mini.style.setProperty('--lean','0deg')}};
 addEventListener('scroll',()=>{const y=scrollY;vel=vel*.6+(y-ly)*.4;ly=y;if(!raf&&!RM.matches&&state==='idle')raf=requestAnimationFrame(tick)},{passive:true});
 // gestos de vez en cuando
 // mirada: los ojos siguen el dedo un par de segundos después de tocar la pantalla
 let lp=null,lpt=-1e9;const EL={x:0,y:0},EH={x:0,y:0};
 addEventListener('pointerdown',e=>{lp=[e.clientX,e.clientY];lpt=performance.now();go();hgo()},{passive:true,capture:true});
 addEventListener('pointermove',e=>{if(e.pointerType==='mouse'||e.buttons||drag){lp=[e.clientX,e.clientY];lpt=performance.now()}},{passive:true,capture:true});
 const lookAt=(P,E,svgEl,flip,down)=>{if(!P||!P.look||!svgEl)return;const on=performance.now()-lpt<2200;let tx=0,ty=0;
  if(down){tx=0;ty=2.6}else if(on&&lp){const r=svgEl.getBoundingClientRect();if(r.width){const cx=r.left+r.width/2,cy=r.top+r.height*.4,dx=lp[0]-cx,dy=lp[1]-cy,dd=Math.hypot(dx,dy)||1,k=Math.min(1,dd/60);tx=dx/dd*3.2*k*(flip?-1:1);ty=dy/dd*2.4*k}}
  E.x+=(tx-E.x)*.2;E.y+=(ty-E.y)*.2;if(Math.abs(E.x)<.02&&Math.abs(E.y)<.02&&!on){if(P.look.style.transform){P.look.style.transform=''}return}P.look.style.transform=`translate(${E.x.toFixed(2)}px,${E.y.toFixed(2)}px)`};
 // parpadeo a ritmo irregular (a veces doble), en vez de un bucle fijo
 const blink=()=>{[sv(),avSvg()].forEach(x=>{if(!x)return;x.classList.add('bl');setTimeout(()=>x.classList.remove('bl'),110)})};
 const bLoop=()=>{const dbl=Math.random()<.22;blink();if(dbl)setTimeout(blink,230);setTimeout(bLoop,2200+Math.random()*4200)};setTimeout(bLoop,1800);
 const cls=(c,ms)=>{[sv(),avSvg()].forEach(x=>{if(!x)return;x.classList.add(c);setTimeout(()=>x.classList.remove(c),ms)})};
 // el Coco grande de la tarjeta usa el mismo motor
 const hch=mkCh(),HP={},hG={g:null,gt:0};let hraf=0,hlt=0;
 const hframe=()=>{hraf=0;const s=avSvg();if(!s||!onInicio()||document.hidden||av.style.visibility==='hidden'){hlt=0;return}
  const now=performance.now(),dt=hlt?Math.max(1,Math.min(40,now-hlt)):16;hlt=now;const T=baseT(now,mood(),hG);if(T._pop)pop(hch,.7);stepCh(hch,T,dt);applyCh(partsOf(HP,s),hch);lookAt(partsOf(HP,s),EH,s,false,false);{const r=s.getBoundingClientRect();if(r.height>0&&r.bottom>0)heroPos=heroBox()}hraf=requestAnimationFrame(hframe)};
 const hgo=()=>{if(!hraf&&!RM.matches&&av)hraf=requestAnimationFrame(hframe)};
 setInterval(hgo,800);document.addEventListener('visibilitychange',hgo);
 window.__cocoHeroHop=()=>{gesture(hG,'hop');hgo()};
 // gestos de vez en cuando, sin que cansen: cada 12-18 s y no siempre el mismo
 let lastG='';const pickG=()=>{const m=mood();const opts=m==='fiesta'?['look','wave2','hop','scratch']:['look','wave2','scratch','look'];let g;do g=opts[Math.floor(Math.random()*opts.length)];while(g===lastG&&opts.length>1);lastG=g;return g};
 const gLoop=()=>{setTimeout(gLoop,12000+Math.random()*6000);if(document.hidden||RM.matches||zz)return;
  if((state==='idle'||state==='perch')&&mini.classList.contains('on'))gesture(eng,pickG());else if(state==='off'&&onInicio())gesture(hG,pickG())};setTimeout(gLoop,9000);
  // tocarle: 1-2 toques = hablar; 3 seguidos = cosquillas; 6 = se marea
 let taps=0,tapT=0,tapTm=0;const say2=(t,ms)=>{const y=document.querySelector('.cocoSay');if(!y||!onInicio())return;y.textContent=t;setTimeout(()=>window.__renderSum&&window.__renderSum(),ms)};
 const tap=(G,single)=>{if(performance.now()-dragEnd<450)return;if(window.__cocoWake())return;const now=performance.now();taps=now-tapT<650?taps+1:1;tapT=now;clearTimeout(tapTm);
  if(taps>=6){taps=0;gesture(G,'dizzy');cls('dizzy',2400);say2('Uy… todo me da vueltas 😵‍💫',2600);go();hgo();return}
  if(taps>=3){gesture(G,'giggle');cls('happy',1250);if(taps===3)say2('¡Jijiji, que me hacéis cosquillas! 🙈',2200);go();hgo();return}
  tapTm=setTimeout(()=>{if(taps<3)single()},330)};
 window.__cocoTap=tap;
 mini.addEventListener('click',()=>tap(eng,()=>{if(state!=='idle')return;stopAll();jump(X,baseY(),1,X,baseY(),1,()=>window.__cocoChat&&window.__cocoChat(),34)}));
 // cogerle con el dedo (Coco pequeño o el de la tarjeta)
 const dStart=(e,hero)=>{if(e.button>0||drag)return;drag={x0:e.clientX,y0:e.clientY,px:e.clientX,py:e.clientY,id:e.pointerId,on:0,hero,el:e.currentTarget,vx:0,vy:0,s:1,t0:0}};
 mini.addEventListener('pointerdown',e=>dStart(e,false));if(av)av.addEventListener('pointerdown',e=>dStart(e,true));
 addEventListener('pointermove',e=>{const d=drag;if(!d||e.pointerId!==d.id)return;d.px=e.clientX;d.py=e.clientY;
  if(!d.on){if(Math.hypot(d.px-d.x0,d.py-d.y0)<9)return;
   if(d.hero){if(state!=='off'||!onInicio()){drag=null;return}stopAll();const h=heroBox();av.style.visibility='hidden';paint();show(true);place(h.x,h.y,h.s);d.s=h.s}
   else{if(state!=='idle'){drag=null;return}stopAll();d.s=1}
   if(zz)setZ(false);d.on=1;d.t0=performance.now();state='drag';eng.mode='drag';clearP();const s=sv();s&&s.classList.add('wide');ch.sy.x=1.2;ch.sx.x=.86;kick('aL',1.2);kick('aR',-1.2);kick('tail',-.8);
   try{d.el.setPointerCapture(d.id)}catch(_){}go()}
  if(e.cancelable)e.preventDefault()},{passive:false});
 const dEnd=e=>{const d=drag;if(!d||e.pointerId!==d.id)return;drag=null;if(!d.on)return;dragEnd=performance.now();const s=sv();s&&setTimeout(()=>s.classList.remove('wide'),250);
  eng.mode='idle';const vx=Math.max(-.8,Math.min(.8,d.vx)),x1=Math.min(innerWidth-W-8,Math.max(8,X+vx*260));jump(X,Y,d.cs||1,x1,baseY(),1,()=>{state='idle';sync()},Y<baseY()-30?0:24)};
 addEventListener('pointerup',dEnd);addEventListener('pointercancel',dEnd);
 // reaccionar a lo que apuntáis (cuando ya ha aterrizado)
 const settled=(fn,n=0)=>{if((state==='idle'||state==='off')&&eng.mode==='idle'||n>40)fn();else setTimeout(()=>settled(fn,n+1),100)};
 let peekOn=false,peekBusy=false,peekTm=0;
 const peek=g=>{if(peekOn||sheetOpen())return;peekOn=peekBusy=true;stopAll();paint();const x=Math.round(innerWidth-W-22);show(true);if(onInicio()&&av)av.style.visibility='';
  jump(x,innerHeight+24,1,x,baseY(),1,()=>{state='idle';peekBusy=false;if(g==='joy')cls('happy',1200);if(g==='shock')cls('wide',900);gesture(eng,g==='clap'?'clap':g);go();
   clearTimeout(peekTm);const bye=()=>{if(state!=='idle'){peekTm=setTimeout(bye,800);return}peekBusy=true;stopAll();jump(X,Y,1,X,innerHeight+40,1,()=>{show(false);state='off';peekOn=peekBusy=false;sync()},26)};peekTm=setTimeout(bye,2800)},34)};
 window.__cocoPeek=peek;
 {const _cf=window.__confetti;if(_cf)window.__confetti=()=>{_cf();window.__cocoCheer({kind:'meta'})}}
 window.__cocoCheer=x=>{const g=!x?'clap':x.kind!=='gasto'?'joy':x.amount>=100?'shock':x.amount<15?'nod':'clap';settled(()=>{if(!heroInView()){if(zz)setZ(false);peek(g);return}const mi=false,G=hG;if(zz)setZ(false);if(g==='shock')cls('wide',900);if(g==='joy')cls('happy',1200);if(g==='clap'&&!mi){gesture(hG,'hop');setTimeout(()=>gesture(hG,'clap'),900)}else gesture(G,g);go();hgo()})};
 setTimeout(()=>{if(!RM.matches){gesture(hG,'wave2');hgo()}},900);
 // se duerme si nadie le toca un rato (antes si es de noche); se despierta cuando le tocáis (bostezo y estirón)
 let zz=false,lastAct=performance.now();const night=()=>{const h=new Date().getHours();return h>=23||h<7};
 const svgs=()=>[sv(),avSvg()].filter(Boolean);
 const ysay=document.querySelector('.cocoSay');
 const setZ=v=>{zz=v;window.__cocoZ=v;eng.sleep=hG.sleep=v;svgs().forEach(x=>x.classList.toggle('zz',v));if(v&&ysay){ysay.textContent='Zzz… 💤 Me he quedado frito. Tocadme para despertarme.'}else if(!v)window.__renderSum&&window.__renderSum();go();hgo()};
 ['pointerdown','keydown','wheel','touchstart'].forEach(ev=>addEventListener(ev,()=>{lastAct=performance.now()},{passive:true,capture:true}));
 addEventListener('scroll',()=>{lastAct=performance.now()},{passive:true});
 setInterval(()=>{if(zz||document.hidden||RM.matches||document.querySelector('.msheet.on')||document.body.classList.contains('apOpen'))return;if((state==='idle'||state==='off'||state==='perch')&&performance.now()-lastAct>(night()?20000:120000))setZ(true)},2500);
 const wake=()=>{setZ(false);lastAct=performance.now();svgs().forEach(x=>{x.classList.add('yawn');setTimeout(()=>x.classList.remove('yawn'),2000)});gesture(eng,'yawn');gesture(hG,'yawn');go();hgo()};
 window.__cocoWake=()=>{if(zz){wake();return true}return false};window.__cocoSleep=()=>setZ(true);
 setInterval(()=>{if(zz&&state!=='idle'&&state!=='off'&&state!=='perch')setZ(false)},300);
 window.__cocoScrub=x=>{if(state==='idle'||state==='walk'){if(zz)setZ(false);walkTo(Math.round(Math.min(innerWidth-W-6,Math.max(6,x-W/2))))}};window.__cocoScrubEnd=()=>sync();
 window.__cocoMini={dbg:()=>({perch,seen,X,Y,busy:!!busy,ap:apIs(),sh:sheetOpen(),hid:mini.className,zz,tabX:tabX()}),eng,ch,hch,hG,setZ,wake,walkTo,jump,goDown,goUp,dropIn,pose,place,state:()=>state,X:()=>X};
 const prev=window.__renderSum;window.__renderSum=()=>{prev&&prev();paint()};paint();setTimeout(sync,300);}
// selector de tema
{const c=document.createElement('section');c.className='card thmCard';c.innerHTML='<h2>Aspecto</h2><p class="hint" style="margin:4px 0 0">Oscuro, claro estilo Apple o lo que tenga puesto el iPhone.</p><div class="thm" role="group" aria-label="Aspecto"><button type="button" data-th="oscuro">Oscuro</button><button type="button" data-th="claro">Claro</button><button type="button" data-th="auto">Auto</button></div><div class="bgT"><b>Fondo</b><div class="bgs"><button type="button" data-bg="aurora"><i></i>Aurora</button><button type="button" data-bg="atardecer"><i></i>Atardecer</button><button type="button" data-bg="noche"><i></i>Noche</button></div></div><label class="glT"><span><b>Animaciones con rebote</b><small>Botones, tarjetas y ventanas con un rebote suave (prueba)</small></span><input type="checkbox" id="dzC"><i></i></label><label class="glT"><span><b>Barra de abajo</b><small>Quítala para cambiar de sección deslizando a los lados o por los puntos de abajo (prueba)</small></span><input type="checkbox" id="nbC"><i></i></label><label class="glT"><span><b>Cristal líquido</b><small>Tarjetas y barra de cristal, estilo iOS 26</small></span><input type="checkbox" id="glC"><i></i></label>';
 V.casa.insertBefore(c,V.casa.querySelector('#settings'));
 {const nc=c.querySelector('#nbC');nc.checked=!document.documentElement.classList.contains('nobar');nc.onchange=()=>{localStorage.setItem('mhNoBar',nc.checked?'0':'1');document.documentElement.classList.toggle('nobar',!nc.checked);setTimeout(()=>{dispatchEvent(new Event('resize'))},60)}}
 {const dc=c.querySelector('#dzC');dc.checked=document.documentElement.classList.contains('dz');dc.onchange=()=>{localStorage.setItem('mhDz',dc.checked?'1':'0');document.documentElement.classList.toggle('dz',dc.checked)}}
 {const gc=c.querySelector('#glC');gc.checked=document.documentElement.classList.contains('lg');gc.onchange=()=>{localStorage.setItem('mhGlass',gc.checked?'1':'0');const h=document.documentElement;h.classList.add('thx');window.__applyTheme();setTimeout(()=>h.classList.remove('thx'),450)}}
 {const mb=()=>{const b=localStorage.getItem('mhBg')||'aurora';c.querySelectorAll('[data-bg]').forEach(x=>x.classList.toggle('on',x.dataset.bg===b))};mb();c.querySelector('.bgs').addEventListener('click',e=>{const x=e.target.closest('[data-bg]');if(!x)return;localStorage.setItem('mhBg',x.dataset.bg);window.__applyTheme();mb()})}
 const mark=()=>{const t=localStorage.getItem('mhTheme')||'oscuro';c.querySelectorAll('[data-th]').forEach(b=>b.classList.toggle('on',b.dataset.th===t))};mark();
 c.addEventListener('click',e=>{const b=e.target.closest('[data-th]');if(!b)return;localStorage.setItem('mhTheme',b.dataset.th);const h=document.documentElement;h.classList.add('thx');window.__applyTheme();mark();setTimeout(()=>h.classList.remove('thx'),450)});}

// apuntar sheet stays outside views
document.body.appendChild($('apCard'));
document.querySelectorAll('section.band').forEach(b=>{if(b!==hero&&!b.querySelector('.card'))b.remove()});
document.querySelectorAll('.view').forEach(v=>[...v.children].forEach((c,i)=>c.style.setProperty('--i',i)));
// lazy movements
let shown=10;const movsEl=$('movs'),more=$('movMore');
const applyLazy=()=>{const items=[...movsEl.querySelectorAll('li.mv')];items.forEach((li,i)=>li.hidden=i>=shown);movsEl.querySelectorAll('li.day').forEach(h=>{let n=h.nextElementSibling;h.hidden=!(n&&n.classList.contains('mv')&&!n.hidden)});more.hidden=items.length<=shown};
new MutationObserver(applyLazy).observe(movsEl,{childList:true});
new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)&&!more.hidden){shown+=10;applyLazy()}},{rootMargin:'200px'}).observe(more);
['prev','next'].forEach(id=>$(id).addEventListener('click',()=>{shown=10}));
applyLazy();
// tab bar
const ic={inicio:'<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',movs:'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r=".8"/><circle cx="3.5" cy="12" r=".8"/><circle cx="3.5" cy="18" r=".8"/>',plan:'<path d="M12 3v18M17 7.5c0-1.9-2.2-3-5-3s-5 1.1-5 3 2.2 2.8 5 3.4 5 1.5 5 3.6-2.2 3.2-5 3.2-5-1.2-5-3.2"/>',casa:'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 14.1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 10 3.2V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0 1.2 2.9H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'};
const tb=document.createElement('nav');tb.className='tabbar';tb.setAttribute('aria-label','Secciones');
const btn=(k,l)=>'<button type="button" data-t="'+k+'" data-l="'+l+'"><svg viewBox="0 0 24 24">'+ic[k]+'</svg>'+l+'</button>';
tb.innerHTML='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="tbGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd76e"/><stop offset="1" stop-color="#ff7f66"/></linearGradient></defs></svg><span class="ind"></span>'+btn('inicio','Inicio')+btn('movs','Movimientos')+'<button type="button" class="plus" aria-label="Apuntar"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button>'+btn('plan','Plan')+btn('casa','Casa');
document.body.appendChild(tb);
const ind=tb.querySelector('.ind');
const moveInd=b=>{ind.style.width=b.offsetWidth+'px';ind.style.transform='translateX('+(b.offsetLeft-8)+'px)'};
const ease=t=>1-Math.pow(1-t,3);
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const NUMRE=/^(-?)([\d.]+)(,\d+)?(\s?(?:€|%))$/;
const valOf=t=>{const m=NUMRE.exec((t||'').trim());return m?{neg:!!m[1],v:+m[2].replace(/\./g,'')+(m[3]?+('0.'+m[3].slice(1)):0),dec:m[3]?m[3].length-1:0,suf:m[4]}:null};
const fmtV=(v,dec,suf)=>{let [a,b]=Math.abs(v).toFixed(dec).split('.');a=a.replace(/\B(?=(\d{3})+(?!\d))/g,'.');return (v<0?'-':'')+a+(b&&+b?','+b:'')+suf};
const last=new Map();const keyOf=el=>el.id||((el.closest('.sv,.pp>div')||{}).firstElementChild||{}).textContent||'';
const anim=(el,from)=>{const fin=el.textContent;const t=valOf(fin);if(!t||RM)return;const to=(t.neg?-1:1)*t.v;if(from===to)return;el.__final=fin;const t0=performance.now(),d=1100;const id=(el.__id||0)+1;el.__id=id;
 const f=now=>{if(el.__id!==id)return;const k=Math.min(1,(now-t0)/d);const v=from+(to-from)*ease(k);const txt=k<1?fmtV(Math.round(v),0,t.suf):fin;el.__w=txt;el.textContent=txt;if(k<1)requestAnimationFrame(f);else{el.__final=null}};requestAnimationFrame(f)};
const countUp=(root,fromZero)=>{root.querySelectorAll('.num').forEach(el=>{if(el.__final)return;const t=valOf(el.textContent);if(!t)return;const k=keyOf(el);const prev=last.has(k)?last.get(k):0;last.set(k,(t.neg?-1:1)*t.v);anim(el,fromZero?0:prev)})};
let watchOn=true;new MutationObserver(ms=>{if(!watchOn)return;const els=new Set();ms.forEach(m=>{const n=m.target.nodeType===3?m.target.parentElement:m.target;if(!n||!n.querySelectorAll)return;if(n.classList&&n.classList.contains('num'))els.add(n);n.querySelectorAll('.num').forEach(e=>els.add(e))});
 els.forEach(el=>{if(el.textContent===el.__w)return;if(el.__final&&el.textContent===el.__final)return;el.__final=null;const t=valOf(el.textContent);if(!t)return;const k=keyOf(el);const prev=last.has(k)?last.get(k):0;last.set(k,(t.neg?-1:1)*t.v);if(curV==='inicio')anim(el,prev)})}).observe(document.querySelector('.view[data-v=inicio]'),{childList:true,subtree:true,characterData:true});
let curV='';
const ORD=['inicio','movs','plan','casa'];const show=(k,anim=true)=>{const dir=curV?(ORD.indexOf(k)>ORD.indexOf(curV)?'in-r':'in-l'):'in-u';if(k===curV){if(k==='plan'&&window.__planClose){window.__planClose();window.__planReplay()}return}curV=k;Object.values(V).forEach(v=>{v.classList.toggle('on',v===V[k]);v.classList.remove('in-r','in-l','in-u')});if(anim){void V[k].offsetWidth;V[k].classList.add(dir)}tb.querySelectorAll('[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===k));moveInd(tb.querySelector('[data-t="'+k+'"]'));scrollTo({top:0,behavior:'instant'});if(k==='plan'&&window.__planClose){window.__planClose();window.__planReplay()}if(anim){countUp(V[k],true);if(k==='inicio')replayPie()}try{sessionStorage.setItem('mhTab',k)}catch(e){}};
tb.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(Date.now()-(tb.__noClick||0)<450)return;if(b.classList.contains('plus')){$('fab').click();return}show(b.dataset.t)});
addEventListener('resize',()=>moveInd(tb.querySelector('.on')||tb.querySelector('[data-t]')));
const goSet=$('goSet');if(goSet)goSet.addEventListener('click',e=>{e.stopImmediatePropagation();show('casa')},true);
// gestos: la página sigue al dedo a los lados; deslizar por la barra salta a cualquier sección
{const order=['inicio','movs','plan','casa'];const vs=document.querySelector('.views');let g=null;
 const blocked=()=>document.body.classList.contains('apOpen')||!!document.querySelector('.msheet.on');
 const hScroll=el=>{for(let n=el;n&&n!==vs;n=n.parentElement){if(n.scrollWidth>n.clientWidth+2){const o=getComputedStyle(n).overflowX;if(o==='auto'||o==='scroll')return true}}return false};
 const GAP=18,EZ='transform .3s cubic-bezier(.22,.8,.24,1)';
 const clearNb=()=>{if(g&&g.nb){const n=g.nb;n.classList.remove('peek');n.style.cssText='';g.nb=null}};
 const setDrag=(d,k)=>{const cur=V[curV],w=innerWidth;cur.style.transition='none';cur.style.transform=`translateX(${d}px)`;
  if(k&&(!g.nb||g.nb!==V[k])){clearNb();const n=V[k],r=vs.getBoundingClientRect();n.classList.add('peek');n.style.top=(r.top+scrollY)+'px';n.style.left=r.left+'px';n.style.width=r.width+'px';g.nb=n;g.top=r.top+scrollY}
  if(!k)clearNb();if(g.nb){g.nb.style.transition='none';g.nb.style.top=g.top+'px';g.nb.style.transform=`translateX(${d+(d<0?w+GAP:-w-GAP)}px)`}};
 vs.addEventListener('touchstart',e=>{g=null;if(blocked()||e.touches.length>1)return;const t=e.touches[0];if(t.clientX<24||t.clientX>innerWidth-24)return;
  if(e.target.closest('input,select,textarea,.cstack,.cocoAv,.cocoMini,[data-noswipe]')||hScroll(e.target))return;
  g={x:t.clientX,y:t.clientY,ax:0,dx:0,j:-1,i:order.indexOf(curV),lt:performance.now(),lx:t.clientX,v:0,nb:null}},{passive:true});
 vs.addEventListener('touchmove',e=>{if(!g)return;const t=e.touches[0],dx=t.clientX-g.x,dy=t.clientY-g.y;
  if(!g.ax){if(Math.hypot(dx,dy)<10)return;if(Math.abs(dx)>Math.abs(dy)*1.3)g.ax=1;else{g=null;return}}
  if(e.cancelable)e.preventDefault();const now=performance.now();g.v=g.v*.5+.5*(t.clientX-g.lx)/Math.max(1,now-g.lt);g.lx=t.clientX;g.lt=now;
  const j=g.i+(dx<0?1:-1),has=j>=0&&j<order.length;const d=has?dx:dx*.25;g.dx=d;g.j=has?j:-1;setDrag(d,has?order[j]:null)},{passive:false});
 const finish=cancel=>{const q=g;if(!q||!q.ax){g=null;return}const cur=V[curV],nb=q.nb,w=innerWidth,k=q.j>=0?order[q.j]:null;
  const go=!cancel&&k&&(Math.abs(q.dx)>w*.28||(Math.abs(q.v)>.4&&Math.sign(q.v)===Math.sign(q.dx)&&Math.abs(q.dx)>30));
  cur.style.transition=EZ;if(nb)nb.style.transition=EZ;
  if(go){cur.style.transform=`translateX(${q.dx<0?-w-GAP:w+GAP}px)`;nb.style.transform='translateX(0)';
   setTimeout(()=>{nb.classList.remove('peek');nb.style.cssText='';cur.style.cssText='';show(k,false);g=null},300)}
  else{cur.style.transform='translateX(0)';if(nb)nb.style.transform=`translateX(${q.dx<0?w+GAP:-w-GAP}px)`;setTimeout(()=>{cur.style.cssText='';if(nb){nb.classList.remove('peek');nb.style.cssText=''}g=null},300)}
  q.ax=2};
 vs.addEventListener('touchend',()=>finish(false));vs.addEventListener('touchcancel',()=>finish(true));
 // la barra como el Dock del Mac: al mantener el dedo los iconos cercanos crecen, cada uno da un toque de vibración y al soltar vas donde está el dedo
 let sb=null;const btns=()=>[...tb.querySelectorAll('[data-t]')];
 const hap=(()=>{const l=document.createElement('label');l.style.cssText='position:fixed;left:-99px;top:-99px;opacity:0;pointer-events:none';l.innerHTML='<input type="checkbox" switch>';document.body.appendChild(l);return()=>{try{if(navigator.vibrate)navigator.vibrate(8);else l.click()}catch(_){}}})();
 const mag=x=>{window.__tbShape&&window.__tbShape(x);btns().forEach(b=>{const r=b.getBoundingClientRect(),c=r.left+r.width/2-(parseFloat(b.dataset.dx)||0),d=Math.abs(x-c),k=Math.max(0,1-d/95),e=k*k*(3-2*k);b.style.transform=`translateY(${(-16*e).toFixed(1)}px) scale(${(1+.5*e).toFixed(3)})`;b.style.setProperty('--lift',(16*e/(1+.5*e)).toFixed(1)+'px');b.style.zIndex=e>.05?String(2+Math.round(e*10)):''})};
 const unmag=()=>{window.__tbShapeOff&&window.__tbShapeOff();btns().forEach(b=>{b.style.transform='';b.style.zIndex='';b.style.removeProperty('--lift')})};
 // forma de la barra dibujada en SVG: al mantener el dedo sale una curva suave (como líquido) que sube con el icono
 const shp=document.createElementNS('http://www.w3.org/2000/svg','svg');shp.setAttribute('class','tbShape');shp.setAttribute('aria-hidden','true');shp.innerHTML='<defs><linearGradient id="tbAuG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b3c8f" stop-opacity=".78"/><stop offset=".55" stop-color="#8a3f73" stop-opacity=".72"/><stop offset="1" stop-color="#c2504f" stop-opacity=".7"/></linearGradient><linearGradient id="tbAuL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9e1ff" stop-opacity=".9"/><stop offset="1" stop-color="#ffe3dc" stop-opacity=".9"/></linearGradient></defs><path/>';tb.prepend(shp);const gl=document.createElement('div');gl.className='tbGlass';tb.prepend(gl);
 const OFF=44;let amp=0,ampT=0,fx=0,fxT=0,shRaf=0;
 const draw=()=>{const w=tb.offsetWidth,h=tb.offsetHeight;if(!w)return;const R=Math.min(h/2,30),top=OFF,bot=OFF+h,A=26*amp,sg=38;shp.setAttribute('viewBox',`0 0 ${w} ${bot}`);shp.style.height=bot+'px';
  let d=`M${R},${bot} A${R} ${R} 0 0 1 0,${bot-R} L0,${top+R} A${R} ${R} 0 0 1 ${R},${top}`;
  for(let x=R;x<=w-R;x+=3){const tp=Math.min(1,(x-R)/40,(w-R-x)/40),y=top-A*Math.max(0,tp)*Math.exp(-((x-fx)**2)/(2*sg*sg));d+=` L${x.toFixed(1)},${y.toFixed(2)}`}
  d+=` L${w-R},${top} A${R} ${R} 0 0 1 ${w},${top+R} L${w},${bot-R} A${R} ${R} 0 0 1 ${w-R},${bot} Z`;shp.querySelector('path').setAttribute('d',d);gl.style.height=bot+'px';gl.style.clipPath=`path('${d}')`;gl.style.webkitClipPath=`path('${d}')`};
 const shTick=()=>{shRaf=0;amp+=(ampT-amp)*.22;fx+=(fxT-fx)*.3;draw();if(Math.abs(ampT-amp)>.003||Math.abs(fxT-fx)>.3)shRaf=requestAnimationFrame(shTick)};
 const shGo=()=>{if(!shRaf)shRaf=requestAnimationFrame(shTick)};
 const shAt=x=>{const r=tb.getBoundingClientRect();fxT=x-r.left;if(!amp)fx=fxT;ampT=1;shGo()};const shOff=()=>{ampT=0;shGo()};
 addEventListener('resize',draw);setTimeout(draw,50);setTimeout(draw,600);window.__tbShape=shAt;window.__tbShapeOff=shOff;window.__tbSurf=x=>{const w=tb.offsetWidth,h=tb.offsetHeight;if(!w||amp<.01)return{h:0,s:0};const r=tb.getBoundingClientRect(),R=Math.min(h/2,30),A=26*amp,sg=38;const f=lx=>{const tp=Math.min(1,(lx-R)/40,(w-R-lx)/40);return A*Math.max(0,tp)*Math.exp(-((lx-fx)**2)/(2*sg*sg))};const lx=x-r.left;return{h:f(lx),s:(f(lx+2)-f(lx-2))/4}};

 tb.addEventListener('pointerdown',e=>{const b=e.target.closest('[data-t]');if(!b||blocked())return;sb={x:e.clientX,id:e.pointerId,on:0,k:b.dataset.t,t:setTimeout(()=>{if(sb&&!sb.on){sb.on=1;tb.classList.add('scrub');mag(sb.x);hov(sb.x,true)}},180)}});
 const hov=(x,force)=>{let best=null,bd=1e9;btns().forEach(b=>{const r=b.getBoundingClientRect(),d=Math.abs(x-(r.left+r.width/2));if(d<bd){bd=d;best=b}});
  if(best&&(best.dataset.t!==sb.k||force||!sb.hv)){if(sb.hv||force)hap();sb.k=best.dataset.t;sb.hv=1;btns().forEach(b=>b.classList.toggle('hov',b===best))}};
 tb.addEventListener('pointermove',e=>{if(!sb||e.pointerId!==sb.id)return;if(!sb.on){if(Math.abs(e.clientX-sb.x)<8)return;clearTimeout(sb.t);sb.on=1;tb.classList.add('scrub');try{tb.setPointerCapture(sb.id)}catch(_){}}
  mag(e.clientX);hov(e.clientX);window.__cocoScrub&&window.__cocoScrub(e.clientX)});
 const sEnd=e=>{if(!sb||e.pointerId!==sb.id)return;clearTimeout(sb.t);const k=sb.k,on=sb.on;sb=null;tb.classList.remove('scrub');unmag();btns().forEach(x=>x.classList.remove('hov'));
  if(on){tb.__noClick=Date.now();if(k!==curV)show(k);else{moveInd(tb.querySelector('[data-t].on'));window.__cocoScrubEnd&&window.__cocoScrubEnd()}}};
 tb.addEventListener('pointerup',sEnd);tb.addEventListener('pointercancel',sEnd);}
// chuleta de gestos: botón pequeño "?" junto al saludo
{const hb=document.querySelector('.brand');if(hb){
 const C=k=>window.__cocoSvg?window.__cocoSvg(k):'🐒';
 const R=[['sw','Desliza a los lados','Cambias de sección: Inicio, Movimientos, Plan y Casa, en ese orden. Si sueltas a medias, vuelve.'],
  ['bar','Mantén el dedo en la barra','Los iconos crecen como en el Dock del Mac. Desliza, Coco te sigue y, al soltar, vas a la sección donde está el dedo.'],
  ['plus','Botón +','Apuntar un gasto o un ingreso. Siempre a la vista.'],
  ['tap','Toca a Coco','Te habla y puedes preguntarle o escribirle un gasto, tipo “12 € de café, pagó la conjunta”.'],
  ['tap3','Tres toques seguidos','Cosquillas 🙈. Con seis, se marea.'],
  ['drag','Mantén y arrastra a Coco','Lo coges en brazos; al soltarlo cae a la barra.'],
  ['zz','Si está dormido','Tócale para despertarlo.']];
 document.addEventListener('click',e=>{if(!e.target.closest('.gHelp'))return;e.stopPropagation();const w=document.createElement('div');w.className='gList';w.innerHTML=R.map(([k,t,d])=>`<div class="gRow"><div class="gAn g-${k}">${k==='sw'?'<i class="pg a"></i><i class="pg b"></i><b class="fd"></b>':k==='bar'?'<i class="br"></i><b class="fd"></b>':k==='plus'?'<i class="pl">+</i><b class="fd"></b>':`<span class="gc">${C(k==='zz'?'tranqui':'tranqui')}</span><b class="fd"></b>`}</div><div><b>${t}</b><small>${d}</small></div></div>`).join('')+'<p class="hint" style="margin:14px 2px 0">Puedes quitar la barra de abajo en Casa › Aspecto y moverte solo con gestos.</p>';
  const z=w.querySelector('.g-zz svg');if(z)z.classList.add('zz');window.__sh[0]('Gestos',w)})}}
let first='inicio';try{first=sessionStorage.getItem('mhTab')||'inicio'}catch(e){}
show(first);drawPie();
document.querySelectorAll('.sv,.pp>div').forEach(e=>e.classList.add('press'));
})();
</script>'''
i=s.rfind('</body>')
if i<0: s=s+JS
else: s=s[:i]+JS+s[i:]
_j21='<script>'+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js21.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js22.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js23.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js24.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js25.txt').read()+open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/parts/js26.txt').read()+'</script>';_i=s.rfind('</body>');s=s+_j21 if _i<0 else s[:_i]+_j21+s[_i:]
import datetime as _dt
_v=(_dt.datetime.utcnow()+_dt.timedelta(hours=1)).strftime('%d/%m %H:%M')
s=s.replace("<h2>Aspecto</h2>","<h2>Aspecto <small style=\\\"font-weight:500;font-size:12px;opacity:.55;margin-left:6px\\\">versión "+_v+"</small></h2>",1)
s=s.replace("</head>","<meta name=\"mh-version\" content=\""+_v+"\"></head>",1)
open(dst,'w').write(s)
print('ok',len(s))
