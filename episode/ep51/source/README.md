# Ep51 · sumber render

Kode khusus episode ini. Mesin dan alat bersama (engine.js, helpers.js, codes.js, source_tab.js, render.js, overlap.js, sfx_split.py, shtext.js, fonts/, user_photo.jpg, package.json) diambil dari `episode/ep37/source/`; `TOTAL` di engine.js disetel ke durasi MP3 (603.533061).

Alat tambahan yang dibuat ulang di sini: `dbg.js` (cek error halaman), `sheet.py` (lembar kontak pratinjau).

Urutan: `python3 conv51.py` → `bash build.sh` → `node dbg.js` → `node render.js preview t1,t2 pv` → `node overlap.js a b 0.5` → `bash full_ep51_v1.sh` → `node render_covers_ep51.js cov` → `node genboard.js`.
