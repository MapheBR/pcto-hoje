// Service Worker — cache local-first do app PCTO Hoje.
const CACHE = 'pcto-hoje-v23';
const ASSETS = [
  './', './index.html', './styles.css', './styles-extra.css',
  './js/app.js', './js/engine.js', './js/store.js', './js/icons.js',
  './data/plano.json', './data/trilha.json', './data/questoes.json', './data/redacao_temas.json', './data/avisos.json', './data/materiais.json', './data/resumos.json', './data/concurso.json', './data/apostila.json',
  './manifest.webmanifest', './icons/icon.svg', './icons/icon-192.png', './icons/icon-512.png',
];

self.addEventListener('install', event => {
  // 'reload' evita que o cache HTTP do navegador sirva dados antigos ao instalar uma nova versão.
  const requests = ASSETS.map(u => new Request(u, { cache: 'reload' }));
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(requests)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  event.respondWith(
    caches.match(req).then(cached => {
      if (cached) return cached;
      return fetch(req).then(resp => {
        if (resp && resp.ok) {
          const copy = resp.clone();
          caches.open(CACHE).then(cache => cache.put(req, copy));
        }
        return resp;
      }).catch(() => caches.match('./index.html'));
    })
  );
});
