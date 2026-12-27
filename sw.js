// Monkey House: guarda la app para abrirla sin conexión.
const C='mh-v3';
const CORE=['./','./index.html','./config.js','./manifest.webmanifest','./icon-192.png','./icon-180.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE).catch(()=>{})));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(u.origin===location.origin){ // red primero, copia guardada si no hay conexión
  const fresh=r.mode==='navigate'||/\.(html|js)$/.test(u.pathname)||u.pathname.endsWith('/');const nu=new URL(r.url);if(fresh)nu.searchParams.set('_v',Date.now());
  e.respondWith(fetch(fresh?new Request(nu.href,{cache:'no-store',credentials:'same-origin'}):r).then(res=>res.redirected?fetch(r):res).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||(r.mode==='navigate'?caches.match('./index.html'):Response.error()))));return}
 if(u.hostname==='www.gstatic.com'&&u.pathname.startsWith('/firebasejs/')){ // librerías de Firebase (versión fija)
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put(r,cp));return res})))}
});
