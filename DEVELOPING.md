# Developing Ear Lab

Ear Lab as an installable app for phone and desktop. It's the same page as `ear_lab.html` (in the repo root), wrapped
as a Progressive Web App: it installs to the home screen or Start menu, opens in its own window, and
works offline after the first visit.

```
app/
  index.html             the app (ear_lab.html + head, iOS audio unlock, install/update UI)
  manifest.webmanifest   name, colours, icons, standalone display
  sw.js                  service worker: precaches everything, serves it offline
  fonts/                 Sora (latin subset, variable weight 400-700, woff2, self-hosted)
  icons/                 192, 512, maskable 512, apple-touch-icon 180, favicon 32
  og.png                 link-preview image, 1200x630 (not precached)
```

No build step. Every path is relative, so the folder works at a domain root or under a subpath
(for example `user.github.io/ear-lab/`).

## Run it locally

```powershell
cd app
py -m http.server 8765 --bind 127.0.0.1
```

Open http://127.0.0.1:8765/ in Chrome or Edge. Browsers treat `localhost` and `127.0.0.1` as secure,
so the service worker and the install button work there. To try it on your phone you need HTTPS,
which means deploying it.

## Live

**https://ear-lab.ear-lab.workers.dev/** on Cloudflare (Worker `ear-lab`, static assets only, free plan).
`wrangler.jsonc` in this folder tells Wrangler to serve the contents of `app/`; the docs and the
original `ear_lab.html` are not uploaded.

## Deploy an update (Cloudflare)

From the repo root, in PowerShell:

```powershell
npx.cmd wrangler@4 deploy
```

On Windows, use `npx.cmd`, not `npx`, if your PowerShell script policy blocks `npx.ps1`.
If Wrangler asks you to sign in, run
`npx.cmd wrangler@4 login` and click Allow in the browser.

Other hosts work too (any static HTTPS host, upload the contents of `app/`): Netlify Drop, or
GitHub Pages with `app/` at the repo root.

## Ship an update

`ear_lab.html` is the source (it's also the claude.ai artifact). Don't edit `app/index.html` by hand:
it's regenerated from `ear_lab.html`.

1. Edit `ear_lab.html`.
2. Run `py build_app.py` from `ear_lab\`. It copies the page into `app/index.html` and re-applies the
   app-only changes (page head, offline fonts, iOS audio unlock, install/update bar, service worker).
   If `ear_lab.html` changed shape around one of those spots, it stops and names the patch instead of
   writing a broken app.
3. If you **added, renamed or removed** a file in `app/`, update the `PRECACHE` list in `app/sw.js`.
4. Bump `VERSION` in `app/sw.js` (currently `ear-lab-v10`). This is what makes installed copies notice.
5. Deploy: `npx.cmd wrangler@4 deploy` from `ear_lab\`.

Open copies show an **Update ready · reload** button the next time the app comes to the foreground.
Even without a version bump, the service worker refreshes cached files in the background, so a
change to `index.html` shows up one launch later.

## Install it

- **Android (Chrome):** open https://ear-lab.ear-lab.workers.dev/, tap **Install app** in the header (or ⋮ → Install app).
- **iPhone / iPad (Safari):** Share → **Add to Home Screen**. The app shows this hint itself.
- **Windows / Mac (Chrome or Edge):** the **Install app** button in the header, or the install icon in the address bar.

## Things to know

- **Progress is stored per device** (localStorage). The installed app doesn't share progress with the
  claude.ai artifact or with your other devices; cross-device sync only exists inside the artifact,
  through its `db` capability. The app asks the browser for persistent storage so progress isn't evicted.
  On iOS, home-screen apps keep their own storage, separate from Safari.
- **iOS audio:** sound starts from your first tap (the app unlocks Web Audio on every tap). On iOS 17
  and later it plays even with the silent switch on. On older iOS, flip the silent switch off.
  After a phone call or switching apps, the next tap wakes audio again.
- **New day:** if the app stays open past midnight, it reloads when you bring it back (unless a block
  is running), so the plan, questions and streak follow the date.
- **Fonts:** Sora is under the SIL Open Font License 1.1, so self-hosting it is allowed. `ear_lab.html` (the
  artifact) loads it from Google Fonts; `build_app.py` swaps that for `fonts/fonts.css` and `fonts/sora-latin.woff2`.

## Checked

- Lighthouse 11 PWA audit (the last version with that category): installable-manifest, maskable-icon,
  splash-screen, themed-omnibox, viewport and content-width all pass.
- Headless Chrome: after one online visit, the app reloads offline with all fonts, starts a block,
  renders audio, plays, and saves progress.
- Update flow: bumping `VERSION` shows the update button; tapping it reloads onto the new cache.
- 390 px phone width: no sideways scroll, keyboard hints hidden on touch screens.

- Live URL (2026-11-23, `ear-lab-v3`): the same Lighthouse audit and offline test pass on
  https://ear-lab.ear-lab.workers.dev/, including a Harmonic mixing (Camelot) block offline at phone width.
- Live URL (2026-11-24, `ear-lab-v4`): no noise sources left (Keys bed, panned phrase, stab + pluck reverb);
  new chord types, voicings and timbres; 5 Camelot loop ideas. Levels 1-5 tested in headless Chrome, no errors, no clipping.

Not yet tried on a real iPhone or Android phone.

## Store builds later (optional)

- **Google Play / Microsoft Store / App Store wrapper:** pwabuilder.com takes the deployed URL and
  produces store packages (a Trusted Web Activity for Android, MSIX for Windows) with no code changes.
- **Capacitor** (iOS and Android native shells) or **Tauri** (small desktop binary): both can load this
  folder as-is. Worth it only for App Store presence, native notifications or background audio.
