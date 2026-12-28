"""Rebuild app/index.html from ear_lab.html.

ear_lab.html is the source (it is also the claude.ai artifact). This script copies it and applies the
app-only changes: full document head (manifest, icons, iOS meta, self-hosted fonts), safe-area and
touch CSS, the link-preview (Open Graph) tags, the install button and the update/offline bar, the iOS audio unlock, the new-day reload and the service
worker registration. Each patch must match exactly once, so if ear_lab.html changes shape the script
stops and says which anchor it could not find instead of writing a half-patched app.

    py build_app.py            # then bump VERSION in app/sw.js and deploy
"""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "ear_lab.html"
OUT = HERE / "app" / "index.html"

HEAD_OLD = '''<title>Ear Lab</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400..700&display=swap">
<style>'''
HEAD_NEW = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ear Lab</title>
<meta name="description" content="A 25-minute daily ear-training session: scale degrees, intervals, chords, frequency bands, harmonic mixing and a rotating studio drill.">
<link rel="canonical" href="https://ear-lab.ear-lab.workers.dev/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ear Lab">
<meta property="og:url" content="https://ear-lab.ear-lab.workers.dev/">
<meta property="og:title" content="Ear Lab: daily ear training for DJs and producers">
<meta property="og:description" content="A 25-minute daily session: scale degrees, intervals, chords, frequency bands, harmonic mixing and a rotating studio drill.">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="pt_BR">
<meta property="og:image" content="https://ear-lab.ear-lab.workers.dev/og.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Ear Lab. Ear training for the booth and the studio. A Camelot wheel with the move from 8A to 9A marked.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0A0B">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Ear Lab">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<link rel="preload" href="fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="fonts/fonts.css">
<style>'''

CSS_OLD = "padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0 48px}"
CSS_NEW = '''padding-right:max(16px,env(safe-area-inset-right,0px));
  padding-top:env(safe-area-inset-top,0px);padding-bottom:calc(48px + env(safe-area-inset-bottom,0px));margin:0;
  -webkit-text-size-adjust:100%;text-size-adjust:100%}
html{background:var(--bg)}
button{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
@media (hover:none) and (pointer:coarse){.keys,.ch kbd{display:none}}
/* install button: in the header row; text from 600 px, a round icon button below that */
.btn.instbtn{margin-right:6px}
.instbtn svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media (max-width:599px){
  .btn.instbtn{width:44px;padding:0;border-radius:50%;margin-right:0;background:none;color:var(--ink)}
  .instbtn span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
  header .topr{gap:4px} header .topr .linkbtn{font-size:14.5px;padding:0 6px} header .langseg button{padding:0 8px}
}
@media (max-width:349px){.instbtn:not([hidden])+#aboutBtn{display:none}}
.appbar{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin:0 0 12px}
.appbar[hidden]{display:none}
.offline{font-size:11.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--accent-text)}'''

BODY_OLD = "</style>\n"
BODY_NEW = "</style>\n</head>\n<body>\n"

INST_OLD = '    <div class="topr">\n'
INST_NEW = INST_OLD + '''      <button class="btn instbtn" id="installBtn" hidden><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v9M6.5 8.5 10 12l3.5-3.5M4 16.5h12"/></svg><span>Install app</span></button>
'''

BAR_OLD = "  </header>\n"
BAR_NEW = '''  </header>
  <div class="appbar" id="appbar" hidden>
    <span class="note" id="iosHint" hidden>To install: tap Share, then <b>Add to Home Screen</b>.</span>
    <button class="btn" id="updateBtn" hidden>Update ready · reload</button>
    <span class="offline" id="offlineTag" hidden>Offline</span>
  </div>
'''

AUDIO_OLD = '''function ensureCtx(){
  if(!ctx){
    ctx = new (window.AudioContext||window.webkitAudioContext)();
    master = ctx.createGain(); master.gain.value = 0.8; master.connect(ctx.destination);
    assetsP = buildAssets();
  }
  if(ctx.state==="suspended") ctx.resume();
  return assetsP;
}'''
AUDIO_NEW = '''function ensureCtx(){
  if(!ctx){
    /* iOS 17+: "playback" lets Web Audio sound even with the ring/silent switch on */
    try{ if(navigator.audioSession) navigator.audioSession.type="playback"; }catch(e){}
    ctx = new (window.AudioContext||window.webkitAudioContext)();
    master = ctx.createGain(); master.gain.value = 0.8; master.connect(ctx.destination);
    assetsP = buildAssets();
  }
  /* iOS reports "interrupted" after a call or backgrounding, not just "suspended" */
  if(ctx.state!=="running") ctx.resume();
  return assetsP;
}
/* iOS Safari only lets audio start inside a user gesture: on every tap, create or wake the context
   and push one silent sample through it, so the first sound button always plays. */
function unlockAudio(){
  try{
    if(ctx && ctx.state==="running") return;
    ensureCtx();
    const b=ctx.createBuffer(1,1,22050), s=ctx.createBufferSource(); s.buffer=b; s.connect(ctx.destination); s.start(0);
  }catch(e){}
}
["pointerdown","touchend","keydown"].forEach(ev=>document.addEventListener(ev,unlockAudio,{capture:true,passive:true}));'''

STORE_OLD = 'L("Saved in this browser.","Salvo neste navegador.")'
STORE_NEW = 'L("Saved on this device.","Salvo neste aparelho.")'

SCROLL_OLD = "Gerando o groove, o teclado e os processadores de hoje.</p>`);\n"
SCROLL_NEW = SCROLL_OLD + '  if(stage.getBoundingClientRect().top<0) stage.scrollIntoView({block:"start"});\n'

TAIL_OLD = "initStore();\n})();\n</script>"
TAIL_NEW = '''initStore();

/* An installed app can stay open past midnight: when it comes back to the foreground on a new day
   (and no block is running), reload so the plan, seed and streak follow the calendar. */
document.addEventListener("visibilitychange",()=>{
  if(document.visibilityState==="visible" && keyOf(new Date())!==DATE && S.view!=="drill") location.reload();
});
})();
</script>
<script>
/* ---------- app shell: service worker, install, update, offline ---------- */
(function(){
"use strict";
const bar=document.getElementById("appbar"), inst=document.getElementById("installBtn"),
      ios=document.getElementById("iosHint"), upd=document.getElementById("updateBtn"), off=document.getElementById("offlineTag");
const show=(el,on)=>{ el.hidden=!on; bar.hidden=[ios,upd,off].every(x=>x.hidden); };
/* language: the page script has already set <html lang> from the saved choice or the browser language */
if(/^pt/i.test(document.documentElement.lang||"")){
  inst.querySelector("span").textContent="Instalar o app";
  ios.innerHTML="Para instalar: toque em Compartilhar e depois em <b>Adicionar à Tela de Início</b>.";
  upd.textContent="Atualização pronta · recarregar";
  off.textContent="Sem conexão";
}
const standalone=matchMedia("(display-mode: standalone)").matches || navigator.standalone===true;

/* keep progress from being evicted under storage pressure */
if(navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(()=>{});

/* Chrome / Edge / Android: offer our own install button */
let deferred=null;
addEventListener("beforeinstallprompt",e=>{ e.preventDefault(); deferred=e; show(inst,true); });
inst.onclick=async()=>{ if(!deferred) return; deferred.prompt(); await deferred.userChoice.catch(()=>{}); deferred=null; show(inst,false); };
addEventListener("appinstalled",()=>{ deferred=null; show(inst,false); });

/* iOS Safari has no install prompt: show the Share → Add to Home Screen hint instead */
const isIOS=/iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform==="MacIntel" && navigator.maxTouchPoints>1);
if(isIOS && !standalone && !(window.claude)) show(ios,true);

/* offline badge */
const net=()=>show(off,!navigator.onLine); addEventListener("online",net); addEventListener("offline",net); net();

/* service worker (only when served over http(s), never inside the claude.ai artifact frame) */
if("serviceWorker" in navigator && /^https?:$/.test(location.protocol) && !window.claude){
  addEventListener("load",()=>{
    navigator.serviceWorker.register("sw.js").then(reg=>{
      const offer=w=>{ show(upd,true); upd.onclick=()=>w.postMessage("skipWaiting"); };
      if(reg.waiting && navigator.serviceWorker.controller) offer(reg.waiting);
      reg.addEventListener("updatefound",()=>{ const w=reg.installing; if(!w) return;
        w.addEventListener("statechange",()=>{ if(w.state==="installed" && navigator.serviceWorker.controller) offer(w); }); });
      /* check for a new version whenever the app returns to the foreground */
      document.addEventListener("visibilitychange",()=>{ if(document.visibilityState==="visible") reg.update().catch(()=>{}); });
    }).catch(()=>{});
    /* reload only when a new version replaces an old one; on a first visit the worker just takes over a page that is already current */
    let controlled=!!navigator.serviceWorker.controller, reloaded=false;
    navigator.serviceWorker.addEventListener("controllerchange",()=>{ if(!controlled){ controlled=true; return; } if(reloaded) return; reloaded=true; location.reload(); });
  });
}
})();
</script>
</body>
</html>'''

PATCHES = [
    ("document head", HEAD_OLD, HEAD_NEW),
    ("body safe-area CSS", CSS_OLD, CSS_NEW),
    ("</head><body>", BODY_OLD, BODY_NEW),
    ("install button in the header", INST_OLD, INST_NEW),
    ("update/offline bar", BAR_OLD, BAR_NEW),
    ("iOS audio unlock", AUDIO_OLD, AUDIO_NEW),
    ("storage label", STORE_OLD, STORE_NEW),
    ("scroll drill into view", SCROLL_OLD, SCROLL_NEW),
    ("new-day reload + service worker", TAIL_OLD, TAIL_NEW),
]

def main():
    html = SRC.read_text(encoding="utf-8").replace("\r\n", "\n")
    for name, old, new in PATCHES:
        n = html.count(old)
        if n != 1 and not (name == "</head><body>" and n >= 1):
            sys.exit(f"build_app: anchor for '{name}' found {n} times in ear_lab.html; update build_app.py")
        html = html.replace(old, new, 1)
    if "fonts.googleapis.com" in html or "fonts.gstatic.com" in html:
        sys.exit("build_app: page still loads Google Fonts from the network")
    OUT.write_text(html, encoding="utf-8", newline="\n")
    print(f"wrote {OUT} ({len(html.encode('utf-8')):,} bytes). Now bump VERSION in app/sw.js and deploy.")

if __name__ == "__main__":
    main()
