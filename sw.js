const C='pasticcio-727f9e69a7',F=['./','manifest.webmanifest','icone/180.png','icone/192.png','icone/512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('pasticcio-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// prima la rete, così gli aggiornamenti arrivano; senza rete, la copia salvata
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith((e.request.mode==='navigate'?fetch(e.request.url,{cache:'no-cache'}):fetch(e.request)).catch(()=>caches.match(e.request.mode==='navigate'?'./':e.request)))});
