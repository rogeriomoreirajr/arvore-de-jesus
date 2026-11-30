const CACHE = "arvore-v1";
const ASSETS = [
  "./", "./index.html", "./data.js", "./versiculos.js", "./manifest.webmanifest",
  "icons/192.png", "icons/512.png",
  "img/dia-01.webp",
  "img/dia-02.webp",
  "img/dia-03.webp",
  "img/dia-04.webp",
  "img/dia-05.webp",
  "img/dia-06.webp",
  "img/dia-07.webp",
  "img/dia-08.webp",
  "img/dia-09.webp",
  "img/dia-10.webp",
  "img/dia-11.webp",
  "img/dia-12.webp",
  "img/dia-13.webp",
  "img/dia-14.webp",
  "img/dia-15.webp",
  "img/dia-16.webp",
  "img/dia-17.webp",
  "img/dia-18.webp",
  "img/dia-19.webp",
  "img/dia-20.webp",
  "img/dia-21.webp",
  "img/dia-22.webp",
  "img/dia-23.webp",
  "img/dia-24.webp",
  "img/dia-25.webp"
];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Cache primeiro; fontes e demais recursos são guardados ao serem buscados.
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(res => {
    if (res.ok || res.type === "opaque") {
      const copy = res.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy));
    }
    return res;
  }).catch(() => caches.match("./index.html"))));
});
