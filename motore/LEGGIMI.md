# Motore video GlowTech

- `specs.js`: copioni (aggancio, scena classica, scena GlowTech, didascalie, CTA). Aggiungi un oggetto all'array per un nuovo video.
- Render (dalla cartella motore, con Chromium di Playwright):
  `mkdir -p out && node rend.mjs N` → `out/v_N.mp4` (N = posizione in specs.js, da 1)
  `python3 sfx.py N` → `out/sfx_N.wav`
  `ffmpeg -i out/v_N.mp4 -i out/sfx_N.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest ../video/<slug>.mp4`
- 20,5 s, 1080x1920, 30 fps. Con `mode: 'montage'` (video 15) il video è un montaggio veloce: aggancio con contatore dei soldi persi, funzioni a raffica con "+€" che salgono nel contatore, totale e CTA. Tipi scena classica: chat, agenda, sheet, cost, social, apps. Tipi GlowTech: chat, cards, growth, cost, orb, page, agenda, dash.
- `posts.json`: testi pubblicati (aggancio, corpo, hashtag, titoli YouTube/TikTok).
- I video in `../video/` sono pubblici: URL `https://raw.githubusercontent.com/supportglowtech1-pixel/glowtech-video-social/main/video/<file>.mp4` (da dare a Metricool).
