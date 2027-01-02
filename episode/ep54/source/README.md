# Ep54 · sumber render

Kode khusus episode ini. Mesin dan alat bersama (engine.js, helpers.js, codes.js, source_tab.js, render.js, overlap.js, sfx_split.py, shtext.js, fonts/, user_photo.jpg, package.json) diambil dari `episode/ep37/source/`; `TOTAL` di engine.js disetel ke durasi MP3 (595.121633).

Alat tambahan yang dibuat ulang di sini: `dbg.js` (cek error halaman), `sheet.py` (lembar kontak pratinjau).

Urutan: `python3 conv52.py` → `bash build.sh` → `node dbg.js` → `node render.js preview t1,t2 pv` → `node overlap.js a b 0.5` → `bash full_ep54_v1.sh` → `node render_covers_ep54.js cov` → `node genboard.js`.

Ep54: `render.js` di sini sudah ditingkatkan (env `SS=2` = supersampling 3840×2160 → lanczos 1920×1080, CRF 14 preset medium tune animation); `full_ep54_v1.sh` memakainya dan encode final CRF 16.

Ep54: `engine.js` disertakan karena `getSFX` kini membuang cue sesudah TOTAL−0,3 dtk.
