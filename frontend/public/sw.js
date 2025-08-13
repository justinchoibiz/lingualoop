self.addEventListener(install, (event) => {
  self.skipWaiting();
});
self.addEventListener(activate, (event) => {
  event.waitUntil(clients.claim());
});
self.addEventListener(fetch, (event) => {
  // Simple passthrough; customize caching if needed
});
