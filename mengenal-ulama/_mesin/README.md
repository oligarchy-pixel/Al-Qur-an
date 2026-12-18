# Mesin video *Mengenal Ulama Dunia*

Mesin animasi yang menghasilkan setiap episod (9:16, 2 minit) daripada satu fail data `eps/epNN.json`.

## Kandungan

| Fail | Fungsi |
|---|---|
| `src/kepala.html`, `src/kongsi.js`, `src/enjin.js`, `src/ekor.js` | Enjin animasi (glob, peta, kad biodata, bab, kitab, ajakan, penutup) |
| `src/sampul.js` | Sampul cerah HD 2160×3840 |
| `bina.py` | Menghimpun `engine.html` dan `sampul.html` daripada `src/` |
| `render.js` | Merender bingkai dengan Playwright (Chromium) |
| `mkcover.js` | Menghasilkan `cover-cerah-hd.png` |
| `mksfx.py` | Menghasilkan efek bunyi (angin, desir, ombak, dentum — tiada muzik) |
| `mknaskah.py` | Menjana `NASKAH.md` (naskah Melayu, biodata, rujukan, kapsyen, judul & kapsyen klasik) |
| `buat.sh` | Menjalankan semuanya untuk satu episod, lalu commit dan push |
| `eps/epNN.json` | Data episod (bermula Episod 24; data Episod 04–23 tidak tersimpan) |

## Cara guna

```bash
npm install                     # pustaka peta & fon (sekali sahaja)
pip install numpy scipy         # untuk efek bunyi
./buat.sh 24                    # render Episod 24 ke folder ../ep24-...
```

Keperluan: Node.js, Python 3, ffmpeg dan Playwright dengan Chromium.

## Format data

Setiap fail `eps/epNN.json` mengandungi: nama dan biodata, hook zikir, tempat (`places`), pergerakan kamera (`cams`), pin, laluan (`legs`, `sea: true` untuk pelayaran), lima bab (`chapters`), overlay (`counter`, `quote`, `books`, `scrolls`), garis masa, ajakan like, penutup, naskah (`narr`), catatan & rujukan, kapsyen, `klasik` (judul & kapsyen Melayu klasik) dan data sampul (`cover`).

Masa adegan tetap: hook 0–8 s · siri 8–12 s · biodata 12–21 s · bab 1 21–42 s · bab 2 42–56 s · like 56–60 s · bab 3 60–80 s · bab 4 80–94 s · bab 5 94–107 s · penutup 107–120 s.
