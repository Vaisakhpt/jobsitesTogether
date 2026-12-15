const cacheName="jobsitesTogether-v3-4bc197f28d28";
self.addEventListener("install",e=>e.waitUntil((async()=>{
  const c=await caches.open(cacheName);
  await c.addAll(["./assets/index-Bvd0CnBc.js","./assets/index-DSv5JD_0.css","./assets/inter-latin-wght-normal-B-_oQOMI.woff2","./","./download/","./mark.png","./icon192.png","./icon512.png","./app.webmanifest","./landscape.svg"]);
  await self.skipWaiting();
})()));
self.addEventListener("activate",e=>e.waitUntil((async()=>{
  for (const key of await caches.keys()) if(key.startsWith("jobsitesTogether-v") && key!==cacheName) await caches.delete(key);
  await self.clients.claim();
})()));
self.addEventListener("fetch",e=>{
  const req=e.request;
  if(req.method!=="GET"||!req.url.startsWith(self.registration.scope))return;
  const u=new URL(req.url);
  u.search="";
  e.respondWith((async()=>{
    const cache=await caches.open(cacheName).catch(()=>null);
    const stored=await cache?.match(u.href);
    if(stored && u.pathname.includes("/assets/"))return stored;
    try{
      const response=await fetch(req);
      if(response.ok && !response.redirected && !req.url.includes("?"))
        await cache?.put(u.href,response.clone()).catch(()=>{});
      return response;
    }catch{return stored||Response.error()}
  })());
});

