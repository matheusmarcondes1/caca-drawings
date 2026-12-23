const V = '__V__', CASCA = 'casca-' + V, IMG = 'imagens-1', LISTA = __LISTA__;
self.addEventListener('install', (e) => e.waitUntil(caches.open(CASCA).then((c) => c.addAll(LISTA)).then(() => self.skipWaiting())));
self.addEventListener('activate', (e) => e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((n) => n.startsWith('casca-') && n !== CASCA).map((n) => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request).then((r) => { if (r.ok) { const c = r.clone(); e.waitUntil(caches.open(CASCA).then((k) => k.put('/', c))); } return r; }).catch(() => caches.match('/')));
    return;
  }
  const imagem = /^\/(passos|obras|jardim)\//.test(u.pathname);
  e.respondWith(caches.match(e.request).then((m) => {
    const rede = () => fetch(e.request).then((r) => { if (r.ok && (imagem || u.pathname.startsWith('/assets/')) && !(r.headers.get('content-type') || '').includes('text/html')) { const c = r.clone(); e.waitUntil(caches.open(imagem ? IMG : CASCA).then((k) => k.put(e.request, c))); } return r; });
    if (m && imagem) { e.waitUntil(rede().catch(() => {})); return m; }
    return m || rede();
  }));
});
self.addEventListener('push', (e) => {
  let d = {}; try { d = e.data.json(); } catch {}
  e.waitUntil(self.registration.showNotification(d.titulo || 'Ateliê da Cacá', { body: d.texto || 'Uma flor espera por você.', icon: '/icones/icone-192.png', badge: '/icones/badge.png', image: d.imagem, tag: 'atelie', data: { url: d.url || '/' } }));
});
self.addEventListener('notificationclick', (e) => {
  e.notification.close(); const url = new URL(e.notification.data?.url || '/', location.origin).href;
  e.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true }).then(async (l) => { for (const c of l) { try { await c.focus(); await c.navigate(url); return; } catch {} } return clients.openWindow(url); }));
});
