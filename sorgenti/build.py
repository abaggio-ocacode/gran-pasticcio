"""Genera index.html (sito) e android/assets/index.html (APK) da app.html. Serve Pillow."""
import base64, hashlib, io, json, pathlib
from PIL import Image
Q = pathlib.Path(__file__).parent
b64 = lambda b: base64.b64encode(b).decode()
im = {}
for f in sorted((Q/'img').glob('*.png')):
    b = io.BytesIO(); Image.open(f).convert('RGBA').save(b, 'WEBP', quality=90)
    im[f.stem] = 'data:image/webp;base64,' + b64(b.getvalue())
css = ''.join("@font-face{font-family:'%s';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}" % (n, w, b64((Q/'font'/p).read_bytes()))
    for n, w, p in [('Bagel Fat One', '400', 'bagel-fat-one-latin-400-normal.woff2'), ('Figtree Variable', '300 900', 'figtree-latin-wght-normal.woff2')])
s = (Q/'app.html').read_text().replace('/*FONTS*/', css).replace('/*IMMAGINI*/', json.dumps(im)).replace('/*LIB*/', ';'.join((Q/'lib'/f).read_text() for f in ('paho-mqtt-min.js', 'qrcode.js')))
web = '''<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icone/192.png"><link rel="apple-touch-icon" href="icone/180.png">
<meta name="theme-color" content="#1B3A9C"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Pasticcio"><meta name="robots" content="noindex">'''
sito = s.replace('<!--WEB-->', web)
(Q.parent/'index.html').write_text(sito)
sw = '''const C='pasticcio-%s',F=['./','manifest.webmanifest','icone/180.png','icone/192.png','icone/512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('pasticcio-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// prima la rete, così gli aggiornamenti arrivano; senza rete, la copia salvata
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith((e.request.mode==='navigate'?fetch(e.request.url,{cache:'no-cache'}):fetch(e.request)).catch(()=>caches.match(e.request.mode==='navigate'?'./':e.request)))});
''' % hashlib.sha256(sito.encode()).hexdigest()[:10]
(Q.parent/'sw.js').write_text(sw)
(Q/'android/assets').mkdir(exist_ok=True); (Q/'android/assets/index.html').write_text(s)
