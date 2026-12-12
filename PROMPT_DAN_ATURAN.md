# Prompt & Aturan Tetap — Seri Mengenal Al-Qur'an (@alurziyadahku)

Semua keluaran berbahasa Indonesia. Skill utama: `skills/video-kajian-dokumen-investigasi/SKILL.md` (berisi detail teknis lengkap). Ringkasan aturan yang WAJIB diterapkan di setiap episode:

## 1. Format & tampilan
- Video 16:9 Full HD 1920×1080, 30 fps, crf 27, tune grain.
- **Tidak ada abu-abu** sama sekali: tanpa noise, scanline, sweep, glitch RGB. Teks & garis putih atau kuning `#e9f23a`.
- Gaya: dokumen investigasi, latar hitam / navy malam, aksen kuning, krem untuk kertas ayat.

## 2. Kode visual
- **20–30 kode visual per video**, satu codeTag tampil pada satu waktu (di `#hud`, kiri atas, latar `#0b1022`).
- **DILARANG:** `/scene-illustration`, `/cartoon-diagram`, `/chalkboard`, `/world-map`, `/coin-dial`.
- Contoh kode yang dipakai: /kinetic-type, /scripture, /exploded-view, /ladder, /bar-chart, /badge, /night-sky, /dossier, /clock, /layers, /callout, /search, /soundwave, /split-screen, /wind, /night-timeline, /checklist, /quote, /versus, /poetry, /balance, /flowchart, /decision-matrix, /iceberg, /timeline, /contrast, /teaser, /mosaic, /mindmap, /blueprint, /chart, /isometric, /vintage-map.
- **Sinkron kata per kata:** setiap visual muncul TEPAT saat kata diucapkan (pakai timestamp transkrip). Ganti/tambah elemen tiap 2–4 detik agar penonton tidak bosan dan bisa membayangkan alur cerita. Pilih kode yang benar-benar menggambarkan kalimat (ayam berkokok → /soundwave, angin → /wind, seruan malam → /night-timeline, jam → /clock).
- Daftar berurutan ditampilkan kiri → kanan dengan nomor.

## 3. ⛔ Tidak boleh ada teks yang tertimpa (PERINGATAN TERAKHIR pengguna, Ep9)
- Panggung (stage) di-skala 0.9 dan digeser 52px ke bawah; jarak antar teks minimal 25px.
- Sebelum render final WAJIB jalankan `overlap.js` di seluruh durasi (langkah 0.5 dtk). Hasil harus **0 baris** DAN preview frame harus dicek (overlap.js berhenti dengan PAGE ERROR bila halaman gagal). Jangan ada layar kosong > 2 dtk.
- Baris teks baru di posisi yang sama → akhiri baris lama tepat saat baris baru muncul. Label grafik jangan di pita y 100–260 (wilayah judul).
- Jika pengguna bilang "perbaiki bagian itu saja", ubah HANYA bagian itu.

## 4. Tab pencarian sumber
- Gaya tab browser lama (Gading & Emas): kotak cari, 5 rak kitab, 4 hasil (judul + jilid/halaman + tag + kutipan Arab + **baris ringkasan Indonesia**), panel **RINCIAN SUMBER 7 poin penting** + kutipan.
- **Jangan tampilkan nama "Maktabah Syamilah"** di layar. Merek tab: "◆ pustaka kitab". Syamilah hanya dipakai di belakang layar untuk mengambil poin-poin pentingnya.
- Kamera tur (camTour) menzoom semua bagian data berurutan.

## 5. Isi & sumber
- Ikuti ucapan penyampai apa adanya; **jangan dikoreksi di layar**. Hasil cek sumber dilaporkan ke pengguna di chat (mis. Abdul Malik bin Marwan = khalifah ke-10, biarkan sesuai ucapan).
- Tampilkan derajat hadis bila ada (shahih / dha'if / maudhu') beserta kitab, jilid, halaman.
- Tulis "ma dibaca pendek/panjang" dengan huruf م ditampilkan.

## 6. Audio
- Suara: loudnorm I=-16, TP=-1.5. **TANPA musik latar/dengungan** (dihapus atas permintaan pengguna) — hanya suara + SFX (fxonly × 2.2, alimiter).
- **Volume SFX: `fx = fx[:n] * 5.8`** di `sfx.py` (riwayat: 2.1 → 2.7 → 3.8 → 4.8 → 5.8; pengguna beberapa kali minta dinaikkan).
- Jika pengguna mengirim MP3 pengganti dengan durasi sama, cukup ganti audio (visual tetap).

## 7. Foto pengguna
- Pembuka: foto polaroid berlabel **PENYAMPAI**.
- Penutup: polaroid + avatar bulat kecil + @alurziyadahku + tombol SUBSCRIBE (diklik → SUBSCRIBED ✓), avatar diberi jarak.

## 8. Cover (setiap episode)
1. **Cover dosier lama** (`cover_ep.html?ep=N&v=yt|reel`): YouTube 1920×1080 + Reel 1080×1920, menceritakan isi video (judul, hook, 4 kartu poin, stamp, blueprint, foto, SUBSCRIBE). Judul panjang → `fs: .8`.
2. **Post seri IG** (`seri_latin_peny.html`): latar hitam, Bebas Neue, "Ep NN", judul latin 2 baris, بِإِذْنِ اللهِ · إِنْ شَاءَ اللهُ, avatar + label PENYAMPAI, HD 2160×2700.
3. Gaya lain yang pernah diminta: islamic art, mini vlog, hitam + Arab, bulan, air, kucing, carousel quote, cover buku, cover gaya terbaru (kaca pembesar).

## 9. Penamaan & pengiriman
- **Setiap versi nama file baru, jangan menimpa** (v2, v3, …).
- Kirim: video final, cover YouTube, cover Reel, post seri IG, laporan cek sumber, lalu tawarkan caption.
- Caption: judul YouTube, caption pembuka yang memancing (hook), poin isi dengan emoji, ajakan komentar/bagikan/subscribe, **5 hashtag** paling berpengaruh (mis. `#taubat #istighfar #tahajjud #kajianislam #mengenalalquran`).

## 10. Gaya standar terbaru (dipakai mulai Ep12 — hasil Ep11 yang disetujui "Bagus")
**Dasar = gaya Ep10 (2D hitam + kuning) + lapisan referensi `ref.js` (dari video referensi "The Night Journey").** Salin `episode/ep11/` (ep11.js + ref.js + index.html + engine.js + full.sh) sebagai titik awal.
1. **Bar bab di atas tengah** (`ref.js`): judul episode huruf kapital kecil + 6–8 segmen bab (mis. PEMBUKA · NAFSU · NIKMAT · PERANG · 5 KESULITAN · CINTA · TAUBAT · PENUTUP) yang terisi kuning sesuai bagian yang sedang dibahas. Tentukan bab dari alur transkrip.
2. **Latar astrolab samar**: lingkaran garis tipis kuning (opasitas 0.05–0.12) berputar pelan + ±70 bintang berkedip. Tidak boleh mengganggu keterbacaan.
3. **Garis bercahaya lembut** (drop-shadow kuning) HANYA pada ilustrasi garis (diagram, rangka, timeline, root-cause, segi lima) — bukan pada teks.
4. **Visual per kalimat**: setiap 2–4 detik ada elemen baru yang muncul tepat saat katanya diucapkan (kartu, panah, stabilo, ikon, poin). Daftar/enumerasi dari penyampai = kartu bernomor kiri → kanan yang muncul satu per satu (contoh Ep11: 14 kotak nikmat muncul tiap "Allah ﷻ…").
5. **Ilustrasi garis 2D sebagai pengganti 3D**: rangka tulang rusuk dengan bara merah berdenyut (nafsu), diagram segi lima dengan sosok di tengah (lima perkara), garis waktu "awal penciptaan → kiamat", cermin, lensa mata cinta/benci, kerumunan titik, ruang terkunci dengan sorot cahaya.
6. **⛔ 3D (Three.js / bloom) DITOLAK** — "terlalu terang, sakit mata". Jangan dipakai lagi kecuali pengguna memintanya.
7. ID gradien/elemen SVG harus unik per pemanggilan (mis. `emb${t0}`), kalau tidak efek kedua tidak tampil.

## 11. Alur kerja per episode (urutan yang disukai pengguna)
1. Terima MP3 + transkrip bertimestamp (boleh per detik). Cek durasi MP3.
2. **Cek sumber** semua hadis/atsar/syair di Maktabah Syamilah (belakang layar): kitab, jilid, halaman, derajat. Lafaz yang "kurang terdengar" → jangan ditebak; tampilkan terjemahan saja, atau usulkan syair masyhur yang cocok dan minta konfirmasi.
3. Bila pengguna minta **"sheet by sheet dulu, jangan render"**: kirim dokumen sheet-by-sheet (waktu · kode · ucapan · visual · catatan sumber) **+ foto storyboard per sheet** (`node render.js preview …` lalu dijadikan lembar 3×4 bernomor). Pengguna biasanya ingin MELIHAT FOTO, bukan hanya teks.
4. Bangun adegan → cek sintaks → `overlap.js` seluruh durasi (0 baris) → cek foto preview (tidak ada layar kosong > 2 dtk, tidak ada bug gradien).
5. Render final (`full.sh`), cek durasi/volume/foto, kirim: video + cover dosier YT & Reel + post seri IG + caption.
6. Laporkan hasil cek sumber di chat (derajat lemah/palsu disebut di chat & tab pencarian, bukan dikoreksi di layar).
7. Simpan semuanya ke repo (episode/epN, hasil/EpN_Dokumen, transkrip, skill).

## 12. Rumus caption SEO (mudah dicari · berlaku mulai Ep13)
Pencarian TikTok/IG/YouTube membaca KATA KUNCI di judul & caption → kata yang diketik orang wajib ada di depan.
1. **Judul YouTube**: kata kunci pencarian di depan, dipisah `|` (contoh: "Kisah Sapi Betina Nabi Musa & Keutamaan Surah Al-Baqarah | Arti Alif Lam Mim | Tafsir Al-Baqarah Ayat 1-2"). Pakai frasa yang biasa dicari: *keutamaan surah …*, *tafsir … ayat …*, *arti …*, *kisah nabi …*, *doa …*, *hukum …*, *cara …*.
2. **Baris pertama caption** = kata kunci utama + emoji (yang tampil sebelum "lihat selengkapnya").
3. **Baris kedua** = hook penasaran ("Ternyata…", "Kenapa…?", "Pantesan…").
4. **Poin isi** pakai ✅ + sumber (HR./QS.) — tiap poin mengandung kata kunci turunan.
5. **Ajakan**: 💬 "Tulis AAMIIN…" · 📌 simpan & bagikan.
6. **5 hashtag** (data hashtag paling konsisten 2025–2026): `#fyp #islam #kajianislam` + 1 topik (`#kisahislami` untuk kisah · `#dakwahislam` untuk nasihat · `#doa` untuk doa) + `#mengenalalquran`.
7. **Kata kunci tambahan** (YouTube → kolom tag): 6–8 frasa pencarian (nama surah, keutamaan, tafsir ayat, tokoh kisah, "kajian islam", "ngaji online").
8. Cek tren terbaru sebelum unggah: ketik kata kunci di kolom cari TikTok/YouTube → pakai saran otomatis yang muncul paling atas.

## 13. Short vertikal (Reels/TikTok/Shorts) — STANDAR (disetujui pengguna setelah Short Ep2 v5)
Template terbaru: `kit/short_vertikal/ep2_v4/index.html` (+ `render.js`, `overlap.js`, `sfx_split.py`). Panduan langkah: `kit/short_vertikal/CARA_BUAT_SHORT.md`.
1. **Format**: 1080×1920, durasi **2:50 (170 dtk)** kecuali pengguna minta lain. Konten penting di y 250–1500 (aman dari UI aplikasi).
2. **Pakai suara asli penyampai** (potongan terbaik dari MP3 episode, ±150–160 dtk) — pilih bagian berisi daftar/poin praktis yang utuh dan berakhir di kalimat yang tuntas.
3. **Hook 1 · penasaran (0–3 dtk)**: kalimat menohok + jumlah poin (contoh: "rajin baca Al-Qur'an… tapi pahalanya bisa **BERKURANG?** 😳 · 5 adab yang sering dilupakan 👇" + kotak 01–05).
4. **Hook 2 · ajakan (3–6 dtk)**: "sebelum mulai… bantu kami 🙏" + tombol ❤️ LIKE · ＋/✓ FOLLOW · 🔔 SUBSCRIBE yang ditekan satu per satu (animasi pop) + "📺 video lengkapnya **klik di bawah ini**" dengan panah ⬇ memantul (mengarah ke tautan "video terkait" di kiri bawah).
5. **Isi**: suara mulai detik 6 (offset audio = waktu_audio − (awal_potongan − 6)). Tiap poin: header "ADAB/POIN KE-n" bernomor berwarna, lafaz Arab per kata dengan stabilo, teks kinetik per kalimat, kartu/ikon/alur 3 langkah, penghitung "n/5" di HUD. Visual baru tiap 2–4 dtk, sinkron kata per kata.
6. **Penutup (±7 dtk)**: ringkasan semua poin (kotak ikon bernomor) + tombol LIKE/FOLLOW/SUBSCRIBE lagi + "masih banyak … lainnya 📖 · tonton video lengkapnya → klik di bawah ini ⬇".
7. **Audio**: ⛔ TANPA musik latar/dengungan. Hanya suara (loudnorm I=-16, TP=-1.5, adelay 6000) + SFX keras (`BK=0 FK=1 python3 sfx_split.py 170 fxonly.wav sfx.json`, volume 2.2) + `alimiter=limit=0.84:level=0`, fade-out 1,4 dtk. Puncak ≤ −1 dB.
8. **Cek**: `overlap.js` seluruh durasi langkah 0,25 dtk = 0 baris + foto preview sebelum render.
9. **Kirim** video + caption singkat gaya viral (STOP/pantesan/ternyata + ajakan komentar "AAMIIN"/simpan/kirim + 5 hashtag: `#fyp #dakwahislam #<topik> #pengingatdiri #mengenalalquran`) + pengingat: di YouTube Shorts pilih "Video terkait" → video episode lengkap; di TikTok/IG taruh tautan di bio/komentar tersemat.
10. Setiap versi nama file baru (`SHORT_EpN_vX_…`), jangan menimpa.

---

## Riwayat permintaan pengguna (urut)
- Masukkan foto bulat kecil di samping @alurziyadahku; jaraknya dijauhkan.
- Mulai Ep3 masukkan foto saya di video.
- Abdul Malik bin Marwan khalifah ke-10 — jangan diubah, sesuaikan saja; urutkan khalifah dengan benar.
- Ubah tampilan seluruh layar, jangan ada abu-abu yang merusak mata.
- Buat cover, caption, 5 hashtag yang paling berpengaruh supaya banyak yang nonton.
- Cover gaya cover buku yang bagus dengan penulis yang rapi; cover model quotes/carousel (1 slide); cover yang pas dengan hasil video.
- Naikkan sedikit lagi volume seluruh SFX (diminta berulang: Ep4, Ep5, Ep7, Ep9).
- Ep5: tambahkan 20–30 kode visual terbaik, terapkan untuk semua episode selanjutnya; ganti MP3 dengan rekaman yang lebih bagus.
- Cover yang menceritakan semua isi video; buat juga untuk Ep1, Ep2, Ep3.
- Ep1: cover islamic art ala Pinterest; mini vlog; latar hitam + judul + penjelasan bahasa Arab; cover bulan ukuran post IG; gaya air; gaya kucing (fokus tengah) + ringkasan adegan.
- Seri berkelanjutan ala "Satu Hari Satu Hadits": Ep1 "Kehormatan Al-Qur'an", di bawahnya بِإِذْنِ اللهِ · إِنْ شَاءَ اللهُ, foto kecil sebagai penyampai, HD; versi judul latin Ep2–Ep5; label PENYAMPAI.
- Ep6: olah sampai final; deskripsi, caption, hashtag ringkas padat yang bikin meledak; cover seperti dulu yang menceritakan isi video.
- Ep7: tab pencarian sumber → kembalikan gaya lama, lebih detail, kamera menzoom semua data.
- Ep8: gabungkan analisa iklan MotionLah secara profesional; gaya Ep7 + 8 gaya ilustrasi; tanpa kartun & scene ilustrasi; teks / kode tidak boleh menimpa teks lain (contoh: label kinetic-type tertabrak bismillah).
- Cover versi lama + versi terbaru; tambahkan versi seri PENYAMPAI.
- Ep9: buat sampai final; cover seri IG + cover dosier lama; **jangan chalkboard, world-map, coin-dial**; visual & kode harus sesuai kata per kata, profesional, agar penonton tidak bosan dan bisa berimajinasi.
- Ep9: jangan gunakan (tampilan) Maktabah Syamilah — pakai tab browser seperti sebelumnya, lebih detail & terperinci; dari Syamilah ambil poin pentingnya saja.
- Ep9: tambahkan lagi semua SFX, ganti MP3 dengan yang baru.
- Ep9: perbaiki teks yang tertimpa di bar-chart — **peringatan terakhir, jangan terulang**; perbaiki bagian yang dikirim gambar saja.
- Simpan semua skill, perintah, prompt, aset untuk video selanjutnya (arsip ini).
- Ep10: lanjut sampai final, tambahkan apa yang patut, buat terlihat seperti editor profesional.
- Ep10: caption yang bisa menambah like & view (rumus di bagian 12).
- Ep1: buat short video < 3 menit dari Ep1 (dibuat dari catatan sheet Ep1 karena rekaman tidak ada).
- Contoh 3D (CSS) → "tidak cocok"; contoh 3D Three.js meja investigasi → lalu Ep11 dengan 3D → **dibatalkan: terlalu terang, sakit mata**.
- Ep11: lanjut dengan gaya Ep10 + 3D paling bagus → minta **sheet by sheet dulu, jangan render** → "mana photonya, saya mau lihat" (kirim foto storyboard per sheet).
- Ep11: "buat saja seperti Ep10 lengkap, tambahkan visual yang paling bagus setiap detik per detik kalimatnya".
- Ep11: tambahkan sedikit dari video referensi (The Night Journey) agar video lebih baik → bar bab, latar astrolab, garis bercahaya. Hasil: **"Bagus"** → jadikan standar episode selanjutnya.
- Ep12: lanjut sampai final, buat lebih bagus lagi sebagai pro editor dengan berbagai macam visual (dipakai: jalan lurus bercabang, grafik naik-turun, kartu doa bersyarat إِنْ كَانَ خَيْرًا لِي, EKG, tetes vs lautan ilmu, gerbang surga, 73 titik, lapisan ilmu, dll).
- Ep12: tambahkan kode style yang disepakati dahulu (daftar poin 13 skill) → Ep12 v2 memakai 19 kode sepakat; minta foto per sheet dulu, jangan render; lalu "lanjut render sampai final".
- Short Ep2: gaya short Ep1 + hook awal ajakan LIKE · FOLLOW · SUBSCRIBE dan panah "video lengkapnya klik di bawah ini" (mengarah ke tautan video terkait), diulang di penutup. Template: kit/short_vertikal/ep2 (pakai suara asli, potongan audio diberi offset 3,5 dtk setelah hook).
- Short Ep2 v2: durasi 2:45; hook penasaran 0–3 dtk ("rajin baca Al-Qur'an… tapi pahalanya bisa BERKURANG? 😳 · 5 adab yang sering dilupakan") lalu CTA like/follow/subscribe + panah klik di bawah (3–6 dtk), isi 5 adab dengan suara asli, penutup ringkasan + CTA.
- Short Ep2 v3: "tambahkan sound sfx-nya, kenapa senyap" → untuk SHORT: pisahkan jalur musik & SFX (kit/short_vertikal/sfx_split.py, env BK/FK), campur suara (loudnorm -16) + musik 0.45 + SFX 2.2 + alimiter limit=0.84 level=0. Jangan campur bed+sfx lalu volume 0.5 (SFX jadi senyap).
- Short Ep2 v4: durasi 2:50 (suara diteruskan sampai 2:46 audio, poin 06 'memperdengarkan bacaan ke diri sendiri'), SFX keras.
- Short Ep2 v5: "suara dengungan dihapus, merusak pendengaran" → musik latar/drone DIHAPUS untuk semua video selanjutnya; hanya suara + SFX.
- Simpan perintah short (Ep2) untuk episode selanjutnya → bagian 13 di atas menjadi standar short.
- Cover short Ep2 (`kit/covers/short_cover.html`): vertikal HD 2160×3840, hook judul + daftar poin bernomor berikon + PENYAMPAI + ▶ TONTON; isi penting di area tengah agar aman dipotong 4:5 di grid IG.
- Ep13: lanjutkan Ep13 (Surah Al-Baqarah · kisah sapi betina · Alif Lam Mim · ayat 2) → standar penuh: 20 kode sepakat, tab pencarian, bar bab, audio TANPA dengungan (full.sh baru: fxonly × 2.0 + limiter; salin dari episode/ep13).
- Ep13: ganti caption ke yang sedang terkenal agar mudah dicari + hashtag → rumus caption SEO (bagian 12) diterapkan untuk episode selanjutnya.
- Ep14: "lanjut seperti biasa, tambahkan tab pencarian, lebih bagus" (Petunjuk takwa sehari-hari: makan, pakaian, berhias, nikah, rumah tangga) → 20 kode sepakat, tab pencarian hadis namishah (detail 7 baris), bar bab 6 bab, audio tanpa dengungan, cover config 14. Catatan: batang grafik "pembanding" pakai isian kuning transparan, BUKAN abu-abu.
- Ep14 v2: "suara MP3 jadi 90% (tadinya 80%), kecilkan sedikit semua SFX" → suara: EQ tambahan tutup separuh sisa selisih ke kurva acuan (skills/rekaman-suara-kajian/eq90.py, frac 0.5) + loudnorm I=-15 (naik 1 dB); SFX volume 2.0 → 1.6 (−1,9 dB). STANDAR BARU video panjang: suara I=-15, fxonly × 1.6.
- Ep15: "lanjutkan ep15" (nusyuz bertahap, khulu', hadis Tsauban, Al-Hujurat 11–12, Al-Baqarah 275–276, 4 jenis riba) → 23 kode sepakat, tab pencarian hadis Tsauban, audio standar baru (suara I=-15, SFX ×1.6), cover config 15. Ayat yang di transkrip "kurang terdengar" hanya ditampilkan bila identitasnya pasti dari terjemahan sesudahnya (An-Nisa 34, Al-Hujurat 11, هُدًى لِلْمُتَّقِينَ); celah 2:05–2:17 tanpa teks ayat.
- Ep16: "lanjut ep16" (jual beli diridai, tiga rida, buah di pohon, mutaffifin, pendakwah lupa diri, sedekah terang/sembunyi, janji pejabat, atsar Umar, hadis imarah) → 22 kode sepakat, tab pencarian hadis Abu Hurairah, audio standar (suara I=-15, SFX ×1.6), cover config 16.
- Short Ep3: "buatkan short EP3 gaya ep2" → standar Short Ep2 v5 (2:50, hook 0–3, CTA 3–6, 3 tahap bernomor, penutup ringkasan + CTA). Audio dua potongan Ep3 (90.0–189.2 + 222.1–282.6), daftar khalifah dilewati; suara I=-15, SFX ×1.8, tanpa dengung. File: kit/short_vertikal/ep3/index.html.
- Short Ep3 v2: "tambahkan cover di dalam video awal + ajakan like, comment, sub + isi yang dibahas" → STANDAR SHORT BARU: cover short tampil 0–1.5 dtk (HUD disembunyikan), hook 1.5–3, ajakan 3–6 = tombol LIKE · COMMENT · SUBSCRIBE + daftar "DI VIDEO INI" + panah klik di bawah; penutup ajak tulis komentar. File: kit/short_vertikal/ep3_v2/index.html, cover kit/covers/short_cover_ep3.html.
- Ep17: "lanjut ep17" (amanah pejabat An-Nisa 58, hadis pemimpin terbelenggu, buah takwa Ath-Thalaq 2–3, Al-Baqarah 282, Al-Maidah 27, emas laki-laki, semir rambut, taubat, Al-Baqarah 194, Ali Imran 133, ungkapan iman telanjang) → 23 kode sepakat, tab pencarian hadis Ahmad, cover config 17. Ungkapan "iman telanjang" ditampilkan sebagai UNGKAPAN (versi marfu lemah/maudhu).
- Ep18: "lanjut ep18" (file MP3 bernama EP17v2): Al-Baqarah 3–5, aqim vs shalli, 5 kunci petunjuk, iman & ghaib, iman naik turun (sinyal HP), hadis zina/khamr (al-Hakim; dha'if menurut al-Albani — ditampilkan dua penilaian), لا يزني الزاني (Bukhari-Muslim), daging dari haram (ath-Thabarani), Al-Isra 32, Al-Baqarah 219, korupsi & munafik → 22 kode, cover config 18.
- Ep19: "lanjutkan ep19, lebih bagus" (kunci 2–4: menegakkan salat vs sekadar salat, definisi iqamah ulama suluk, batal/haram/makruh, وقاربوا, hadis "kam min qa'im" (Ihya; lafaz tak ditemukan persis), "ma 'aqala minha" (Abu Dawud semakna), infak halal, harta haram dikembalikan, hadis mursal "man ashaba malan min ma'tsam", taubat riba 4 langkah, 104 kitab (hadis Abu Dzar, sangat lemah)) → 23 kode, 2 tab pencarian, cover config 19.
- Ep20: "lanjut ep20, lebih baik & mewah, sebagai editor profesional" (An-Nisa 103, Al-Isra 78 busur matahari 5 waktu, sebelum/sesudah waktu, Al-Ma'un 4–5 + atsar Sa'd (mauquf), dimaafkan vs berdosa, hadis lima salat (Malik/Abu Dawud/an-Nasa'i), hadirnya hati, ihsan, Thaha 14, khusyuk, khidaj, hadis qudsi tawadhu' (al-Bazzar; diperselisihkan)) → 22 kode, 2 tab pencarian, cover config 20. Lafaz hadis 6:54–7:10 kurang terdengar → tidak ditulis.
- Ep21: "lanjut ep21, lebih baik, editor profesional" (kunci 5 yakin akhirat: Sahl at-Tustari, venn iman/yakin, perjalanan akhirat, القبر أول منزل (Tirmidzi 2308), Al-Mu'minun 15–16, Al-Hajj 7, Adh-Dhuha 4, تعلموا اليقين (mursal lemah), jalisul muqinin, Al-Baqarah 5, Ali Imran 185, jam pasir, dua gerbang, sumpah Abu Darda, Bal'am/Barshisha/Kirkirah (Bukhari 3074), Ar-Rum 40, 3 doa (doa pertama = atsar Abu Bakar, Ibnu Abi Syaibah), tahlil) → 23 kode, cover config 21.
- Ep22: "lanjut ep22, lebih baik, higher quality" (Surah Ali Imran: Madaniyah, 200 ayat, hadis Jumat (ath-Thabarani; dha'if), "fahuwa ghaniy" (ad-Darimi), Ali Imran 33 + pohon 4 pilihan, 5 keistimewaan Adam + Al-Baqarah 31/34/35/36/37, Al-A'raf 23, tamak vs qana'ah, hadis halakat ar-rijal (Ahmad; dha'if) & ta'isa abdu az-zaujah (al-'Iraqi: tak ada asal), al-Hasan al-Bashri (Ihya), doa Rajab-Sya'ban) → 19 kode, 2 tab pencarian, cover config 22 "TAMAK VS QANA'AH". Nabi/malaikat tidak digambar.
- Short Ep4: "buatkan short ep4" → standar short v2 (cover 0–1.5, hook, like·comment·sub + isi 4 mazhab, penutup). Audio Ep4 268.0–411.9 (4 mazhab basmalah) + 556.2–570.6 (bonus: surga berkata). File: kit/short_vertikal/ep4/index.html, cover kit/covers/short_cover_ep4.html.
- Ep23: "lanjut ep23, lebih bagus, banyak aset kata per kata" (Ali Imran 33-37: 4 pilihan Allah, Nabi Nuh rasul pertama & terpanjang umur, keluarga Ibrahim, pohon keluarga 'Imran (teks saja), ذُرِّيَّةً بَعْضُهَا مِنْ بَعْضٍ + rantai silsilah Nuh/Ibrahim/Musa + nasab Rasulullah ﷺ sampai Adam, ciri orang tua saleh, roadmap mendidik anak, hadis Fathimah "ألا ترى رجلا ولا يراها رجل" (Kanz al-'Ummal 16/601, Jam'ul Jawami' 18/232; ad-Dailami, ada perawi matruk → sangat lemah), nazar muharrar (tidak berlaku di syariat kita, sesuai ucapan penyampai), kelahiran Maryam, mihrab & rezeki) → 21 adegan/16 kode, cover config 23 "RAHASIA ANAK SALEH", stamp "AYAT 33-37". Nabi/Maryam tidak digambar.
- Short Ep5: "buatkan short untuk ep5" → standar short v2 (cover 0–1.5, hook "membaca bismillah bisa HARAM?!", like·comment·sub + isi 4 hukum + bonus jamban, penutup). Audio Ep5 26.53–154.85 (4 hukum + lafaz menyesuaikan + doa masuk jamban) + 192.6–197.69 (tidak hafal doa → bismillah saja cukup). 2:27. File: kit/short_vertikal/ep5/index.html, cover kit/covers/short_cover_ep5.html.
- Ep24: "lanjut ep24, lebih profesional editor" (Surah An-Nisa: surah ke-4, Madaniyah, 176 ayat; isi tentang perempuan; atsar Ibnu Mas'ud 5 ayat (Abu 'Ubaid hlm. 277, al-Hakim 2/334, al-Baihaqi Syu'ab 4/76); An-Nisa 31; HR. Muslim 233; adh-Dhahabi al-Kaba'ir; Ibnu 'Abbas 70/700; 6 tanda dosa besar; zina, mencuri, qadzf, membunuh; hadis surga berbicara & 8 golongan (al-'Iraqi: tak ditemukan selengkap itu → lemah, sebagian makna shahih); taubat) → 28 adegan/25 kode, 2 tab pencarian, cover config 24 "DOSA BESAR 6 TANDANYA".
- Short Ep6: "buatkan ep06 short" → standar short v2. MP3 asli hilang (container reset) → suara diambil dari arsip Ep06.mp4, dengungan latar dibuang (highpass 150 Hz ×2 + notch 164.8 Hz). Audio 249.33–359.21 (atsar Ibnu Mas'ud, 19 huruf, Al-Muddatstsir 26–30, 19 vs 19) + 464.92–491.85 (bonus: alhamdulillah harga nikmat, marfu'-nya lemah · Ibnu Rajab). 2:30. File: kit/short_vertikal/ep6/index.html, cover kit/covers/short_cover_ep6.html.
- Catatan pemulihan: bila /home/claude kosong, salin kit/fonts → /home/claude/fonts, kit/covers → /home/claude/covers, kit/engine/user_photo.jpg → /home/claude/proj10/; arsip video: git clone --filter=blob:none --no-checkout --depth 1 -b arsip-video, lalu `git reset -q` sebelum menambah file.
- Ep25: "lanjut ep25, lebih baik dari ep24, editor profesional" (hadis qudsi surga berbicara & 8 golongan: pecandu khamr, pezina, qattat/namimah, dayyuts, syurthi, mukhannats, qathi' rahim, ingkar sumpah/pejabat; al-'Iraqi: Ibnu Abi ad-Dunya (ash-Shamt) dari Ibnu 'Umar, selengkap ini lemah; penguat Ahmad 5117, an-Nasa'i 2562, Bukhari 6056/Muslim 105, Bukhari 5984/Muslim 2556, Muslim 2128, Bukhari 5886; kuasa penuh Allah; An-Nisa 31; tanda laknat; hadis suap (Abu Dawud 3580/Tirmidzi 1337 shahih; tambahan "ar-ra'isy" Ahmad 22399 lemah); suap untuk menolak zalim (an-Nihayah); tasyabbuh Bukhari 5885 (asli "la'ana Rasulullah"); halaqa wa shalaqa wa kharaqa Muslim 104 (penyampai: sharakha); "laisa minna man ghassya" (ar-Rafi'i dari 'Ali, lemah; penguat Muslim 101/102); "la iman liman la amanata lah" (Ahmad/Ibnu Hibban 194, hasan)) → 39 adegan/28 kode, 2 tab pencarian, header golongan + progres 8 kotak, cover config 25 "8 GOLONGAN TAK MASUK", stamp "8 GOLONGAN". Foto penyampai diganti versi HD (2160px, dipertajam); avatar bulat dilonggarkan (112%, seluruh badan terlihat) atas permintaan user.

## RESEP HEMAT KREDIT (berlaku mulai Ep26)
Catatan user setelah Ep25 (1 video ≈ 1.6k kredit). Wajib diikuti di setiap episode berikutnya:
1. SATU TUGAS BARU PER EPISODE. User mengirim MP3 + transkrip + semua aset (foto, dll.) di pesan pertama. Jangan menyambung sesi lama yang panjang. Aturan & kit diambil dari repo ini; jangan membaca ulang semua episode lama — cukup episode/ep25 sebagai template (salin ep25.js lalu ganti isinya).
2. SATU KALI RENDER PENUH. Semua perubahan (foto, judul, teks) harus final sebelum `bash full.sh`. Jika ada aset baru yang menyusul, tanyakan dulu sebelum render.
3. PRATINJAU SECUKUPNYA. overlap.js (4 paralel) tetap wajib; pemeriksaan visual cukup 2–3 lembar kontak 3×4 di bagian rawan (tab pencarian, adegan padat, penutup), bukan seluruh durasi.
4. CEK SUMBER TERBATAS. Cukup 3–4 hadis/ayat utama di shamela.ws, kecuali user meminta lebih atau menyebutkan daftar hadis yang ingin dicek.
5. CUKUP 1 TAB PENCARIAN KITAB per episode (bukan 2), kecuali diminta.
6. ARSIP VIDEO TANPA MENGUNDUH VIDEO LAMA. Pada 8 Des 2026, `git fetch --depth 1 --filter=blob:none` di repo ini tetap menarik sekitar 990 MB; jangan ulangi secara buta. Baca metadata ref/commit/tree lewat GitHub API saja, buat blob MP4 baru lokal, bangun ulang root tree memakai `git mktree --missing`, lalu buat commit dengan parent branch terkini. Tandai commit lama sebagai shallow. Sebelum push, `GIT_NO_LAZY_FETCH=1 git rev-list --objects NEW --not CURRENT` harus hanya memuat commit baru, tree baru, dan MP4 baru. Jalankan `git push --dry-run`, pastikan fast-forward, lalu push tanpa `--force`. Pastikan MP4 di bawah 100 MB dan tidak ada blob video lama yang ikut ditransfer.
7. HEMAT LANGKAH: gabungkan perintah dalam satu eksekusi, hindari membaca gambar berulang, dan jangan membuat versi ulang sampul kecuali ada masalah yang terlihat.

- Ep28: “Dari Satu Jiwa Menuju Ikatan Keluarga” (An-Nisa:1) → 59 adegan/29 kode visual, satu tab “◆ pustaka kitab”, MP3 utuh 09:59,8; final H.264 1920×1080/30 fps, AAC stereo. QS An-Nisa:1 dan Tafsir al-Tabari diperiksa; hadis Ibn Mas‘ud cocok dengan Bukhari 3208/Muslim 2643a. Dialog janin “aku yang dizalimi” belum terverifikasi; riwayat Jubb al-Huzn yang ditemukan berbeda dan lemah; Al-Adab al-Mufrad 63 sanadnya sangat lemah. Storyboard, source, dan dossier di `episode/ep28/`; tiga cover dan caption di `hasil/Ep28_Dokumen/`. MP4 disimpan sebagai `Ep28.mp4` di branch `arsip-video` (commit `2e882eb2329bea9beb4375dd3f96bfba68fbecc4`).

- Ep29: “Kisah Talam dari Langit” (Surah Al-Ma’idah 112–115; adab panggilan QS An-Nur 24:63) → 58 adegan/26 kode visual, storyboard diselaraskan hingga 557,166 detik; empat pemeriksaan `overlap.js` lulus dengan nol benturan/galat. Audio pengguna dipakai utuh, tanpa musik/dengung, hanya SFX. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz, 09:17,165; video stream 557,100 detik (selisih 65 ms dari audio/container), ukuran 62.040.782 byte. At-Tirmidzi 3061: marfū‘ dinilai gharīb, jalur mauqūf lebih sahih menurut at-Tirmidzi; atsar panjang talam disebut *gharīb jiddan* oleh Ibn Katsir; perbedaan rincian dan pendapat salaf dicatat dalam dossier. Cover YouTube diperbaiki sebagai v2 dengan hook satu baris, thumbnail v2, cover Reel, post seri IG, dan caption SEO 5 hashtag. MP4 tersimpan pada branch `arsip-video`, commit `73d09a4e03689f8da7618ccb492a76abb5759b2d`; source/transkrip/MP3/dossier/storyboard/contact sheets ada di `episode/ep29/`, dokumen/aset di `hasil/Ep29_Dokumen/`. Tidak ada unggahan ke media sosial.

- Ep31: “Mengenal Al-Qur’an · Surah Al-An‘ām (QS 6:136)” → 41 beat/27 kode visual, satu tab “◆ pustaka kitab”, MP3 utuh 08:47,882. Render H.264 1920×1080/30 fps, AAC stereo 44,1 kHz; durasi kontainer 527,881995 detik, 71.487.288 byte; tanpa musik/dengung, hanya SFX ×1,6. Pemeriksaan overlap empat rentang 0,5 detik plus sampel akhir: nol benturan/galat; tiga contact sheet 3×4 dan frame final diperiksa. QS 6:136 serta Tafsir Ibn Kathir diperiksa; angka 165 adalah hitungan Kūfan, riwayat Makki/Madani dan hitungan ayat lain bervariasi; riwayat yang dinisbatkan kepada Anas dinilai palsu oleh Ibn al-Qaysarānī dan al-Albānī; redaksi sejenis juga dinukil sebagai ucapan al-Sha‘bī. Nasihat terkait wali/pernikahan terdapat dalam *Iḥyā’ ‘Ulūm al-Dīn* karya al-Ghazālī. Perbedaan dicatat dalam dossier dan tidak mengubah ucapan penceramah pada layar. Source, transkrip, MP3, dossier, storyboard, pratinjau, QC, caption dan aset cover tersimpan di `episode/ep31/` serta `hasil/Ep31_Dokumen/`. MP4 tersimpan sebagai `Ep31.mp4` pada branch `arsip-video`, commit `e60f2483b48ea5649f12878eb21c65fa346704c2`. Tidak ada unggahan ke media sosial.

- Ep32: “Mengenal Al-Qur’an · Surah Al-An‘ām (QS 6:137, 6:59)” → 59 beat/29 kode visual, satu tab “◆ pustaka kitab”, MP3 utuh. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz; kontainer 599,733 detik, 80.370.406 byte. Empat rentang `overlap.js` pada langkah 0,5 detik: nol benturan/galat; jumlah sampel per kanal hasil dekode MP3 dan AAC akhir sama. Tanpa musik/dengung, hanya SFX ×1,6; pengukuran akhir I=-14,7 LUFS/TP=-1,4 dBFS. QS 6:137, An-Naḥl 16:58–59, QS 6:59, Tafsir al-Qurṭubī 6:59, al-Bukhārī 1039 dan Muslim 2230 diperiksa. Abu Dawud 5146 ditampilkan Sunnah.com dengan penilaian da‘if al-Albānī; *‘Awn al-Ma‘būd* menukil jalur al-Ḥākim dan menyebut Ibn Ḥudayr tidak dikenal. Redaksi tiga putri Musnad Aḥmad 14247 memiliki variasi penilaian; Abu Dawud 5147 adalah redaksi lain. Source, input, dossier, storyboard, pratinjau dan QC ada di `episode/ep32/`; sampul dan caption di `hasil/Ep32_Dokumen/`. MP4 `Ep32.mp4` tersimpan di branch `arsip-video`, commit `88e119ef9c97278c0a9609cfd4ce94c6ebb94997`. Tidak ada unggahan ke media sosial.

- Ep33 (versi terbaru): “Mengenal Al-Qur’an · Surah Al-A‘rāf 46–47 — Amal Kecil Jangan Diremehkan” → 52 beat/24 kode visual, satu tab “◆ pustaka kitab”, MP3 pengguna 593,815510 detik. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz; kontainer 593,800 detik, 17.814 frame, 75.097.897 byte. SHA-256 `8b3c7e3d3a06ac03b43160e117a4a8814b39ba99423f7c4d6f85a8d35bcd625e`. Empat rentang `overlap.js` pada langkah 0,5 detik lulus dengan 0 benturan/galat; delapan frame final dan tiga contact sheet storyboard diperiksa. PCM sumber dan AAC final sama-sama 26.185.728 sampel per kanal; loudness final −14,71 LUFS/TP −1,40 dBTP. Tanpa musik/dengung, hanya SFX ×1,6. Tafsir amal baik-buruk seimbang adalah salah satu pendapat tentang aṣḥāb al-A‘rāf; sumber kisah perempuan yang memberi minum anjing menyebut ia diampuni, sedangkan transkrip menyebut ia dimasukkan ke surga. Ucapan pada layar tidak diubah dan lafaz Arab yang kurang pasti tidak dilengkapi. Rujukan ada di dossier; storyboard, source, MP3/transkrip, QC, sampul, thumbnail, post seri IG, dan caption tersimpan di `episode/ep33/` serta `hasil/Ep33_Dokumen/`. `Ep33.mp4` branch `arsip-video` diperbarui pada commit `e50b2b4d7c193ca8b4c92112ec463c1e7de3ee41`. Tidak ada unggahan ke media sosial.
- Ep34 v1: “Timbangan Amal” (QS Al-A‘rāf 7:8–9 dan 7:199) → 82 beat, satu tab “◆ pustaka kitab”, MP3 utuh 599,902041 detik. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz; kontainer 599,900 detik, 17.997 frame, 42.646.839 byte; SHA-256 `e63e28a0dda40da41faa8fc6e3e7f90ab5b07df88e3722d18b40911b4d98278d`. Empat rentang overlap dan sebelas frame QC lulus; PCM sumber dan final sama-sama 26.454.016 sampel per kanal. Koreksi setelah umpan balik: peta SFX v1 kosong dan FX peak/RMS 0, jadi klaim SFX dalam laporan v1 tidak akurat. MP4 v1 tetap disimpan.
- Ep34 v2: gambar H.264 sama persis dengan v1 (elementary-stream SHA-256 `0bda32e0e653a526f0d11a71e193b21931d5f3583e1ae5c2087f848c61c33f3a`); AAC stereo 44,1 kHz, durasi 599,900 detik, 17.997 frame video, 42.634.518 byte; SHA-256 `72cd411a48a80540436cefbc5da532ef90857774c56ac37ad6b1ac7ba3f494e8`. MP3 tetap utuh, 26.454.016 sampel per kanal. Peta berisi 343 cue SFX dari awal hingga 596,9 detik; FX WAV peak 0,5163/RMS 0,01099. Loudness −14,9 LUFS, LRA 1,5 LU, true peak −1,4 dBFS; decode penuh lulus; tanpa musik/dengung. Source, skrip remix, peta SFX, dan laporan QC disimpan bersama v1 di `episode/ep34/` dan `hasil/Ep34_Dokumen/`; `Ep34.mp4` diperbarui pada branch `arsip-video`. Cover post IG v2 2160×2700 mengikuti contoh Ep33; file baru dan layout HTML disimpan di `episode/ep34/` serta `hasil/Ep34_Dokumen/`, dengan cover v1 tetap dipertahankan.


- Ep35 v2: “Kisah Perang Badar” (QS Al-Anfal 8:1 dan 8:17) → 101 beat, tiga kode per beat, 29 label unik. MP3 berdurasi 597,211429 detik dipertahankan; PCM sumber dan AAC final sama-sama menghasilkan 26.335.232 sampel per kanal. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz, 17.916 frame, durasi kontainer 597,200 detik, 49.073.748 byte; SHA-256 `216d2c930ca2c8071fc4c8cc8c00ad69a68d742b4f3ffe672ca795760cf2ed5a`. Peta SFX berisi 707 cue termasuk 292 draw; tanpa musik/dengung, SFX ×1,6. Loudness −14,6 LUFS/LRA 1,7 LU/TP −1,4 dBFS; decode penuh lulus. Empat overlap scan 0,5 detik menghasilkan nol benturan/galat; contact sheet 3×4 dan lima frame final diperiksa. Source, MP3/transkrip, storyboard, QC, cover, dan caption tersimpan di `episode/ep35/` serta `hasil/Ep35_Dokumen/`; cover post IG v2 2160×2700 mengikuti komposisi Ep33; cover post IG v3 memakai judul “PERANG BADAR” dengan teks “313 VS 1000” tepat di bawahnya; cover post IG v4 menambahkan heading “SEJARAH ISLAM” di atas “PERANG BADAR”; cover v5 menampilkan “SEJARAH ISLAM” sebagai judul besar di atas “PERANG BADAR”, lalu “313 VS 1000”; cover post IG v6 menyamakan ukuran font dan warna putih kedua baris judul; semua versi cover disimpan terpisah; video diarsipkan sebagai `Ep35.mp4` pada branch `arsip-video`, commit `1113942b38b955c0f5c8359c707137e17e76f9d4`.

- Ep36 v1: “Tafsir Surah At-Taubah 9:104 | Taubat, Sedekah dan Kisah Ka‘b bin Malik” → 104 beat/30 kode visual unik, tiga kode per beat, satu tab “◆ pustaka kitab”. MP3 asli dan transkrip byte-identik dengan unggahan pengguna; durasi MP3 489,221224 detik. Final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz; kontainer 489,233 detik, 14.677 frame, 50.355.634 byte; SHA-256 `41fdd16dbd1b7e453e3a4473f8f3584377f444f5be707624d4d344b6ee23785d`. PCM sumber dan AAC final sama-sama 21.572.608 sampel per kanal; loudness −14,58 LUFS/LRA 1,50 LU/TP −1,47 dBTP. Peta berisi 911 cue SFX, FX-only peak/RMS 0,516296/0,019542; SFX ×1,6, tanpa musik/dengung. Empat overlap scan 0,5 detik menghasilkan nol benturan/galat; decode penuh lulus; tiga contact sheet dan frame penutup diperiksa. QS At-Taubah 9:104 dan konteks QS 9:118 dipisahkan; Bukhari 4418 dan Muslim 121 dicatat dengan konteks/redaksi masing-masing di dossier. Source, MP3/transkrip, storyboard, dossier, QC, tiga cover v2, dan caption v1 ada di `episode/ep36/` serta `hasil/Ep36_Dokumen/`; `Ep36.mp4` di branch `arsip-video`, commit `0ae04061f2d7db90827f1a9e35d5da7bfb55b27b`.

- Ep36 v2: mix audio baru dengan gain SFX ×1,3 (sekitar 1,80 dB lebih rendah daripada v1 ×1,6) atas permintaan pengguna; video stream identik dengan v1 (SHA-256 `f88b68d65cabccbd4f0dc0c2fefdee98ed68df06b455b4bd7259a1a1a73fd85f`). MP3 dan AAC final sama-sama 21.572.608 sampel per kanal; final H.264 1920×1080/30 fps, AAC stereo 44,1 kHz, durasi 489,233 detik, 50.353.466 byte; SHA-256 `77442661962c930f57280f7156f218844d4e9cf80d7c6f13a4f5b75b9ad5e1f0`. Loudness −14,74 LUFS/LRA 1,40 LU/TP −1,54 dBTP; decode penuh lulus. Cover post IG v3 2160×2700 mengikuti komposisi contoh pengguna; source HTML dan renderer disimpan. QC v2 dan remix script ada di `episode/ep36/`; `Ep36.mp4` pada branch `arsip-video` diperbarui, commit `ac63c5dd393a8dfb9a848ec28642f7c64b2b05db`.

## 14. Standar berkelanjutan untuk episode berikutnya
1. Sebelum memulai episode, baca ulang `PROMPT_DAN_ATURAN.md` dan skill produksi kajian yang berlaku. Jika ada pertentangan, utamakan arahan terbaru pengguna dan standar terbaru dalam file ini. Mulai produksi setelah MP3 dan transkrip episode terbaru diunggah; cocokkan durasi dan timestamp, lalu gunakan keduanya sebagai sumber utama.
2. Pertahankan suara asli dan makna ucapan. Jangan memotong/menulis ulang audio tanpa izin, menebak lafaz yang tidak jelas, atau mengoreksi ucapan penyampai di layar. Periksa sumber ayat/hadis/atsar yang benar-benar dibahas dan laporkan perbedaan secara terpisah.
3. Terapkan standar desain, audio, penghematan kredit, dan QC yang telah disepakati di atas; gunakan mesin/aset episode lama sebagai template teknis, bukan sebagai isi. Bangun storyboard, ritme, visual/kode, riset, judul, cover, dan caption yang khusus mengikuti MP3 serta transkrip episode baru. Jika SFX digunakan, pastikan peta event tidak kosong dan FX-only WAV memiliki peak/RMS di atas nol sebelum mux.
4. Ikuti arahan terbaru pengguna tentang storyboard dan render. Jika diminta langsung render setelah storyboard, lanjutkan tanpa meminta persetujuan tambahan; jika diminta sheet-by-sheet atau menunggu, ikuti permintaan itu.
5. Lakukan pratinjau terarah, pemeriksaan `overlap.js`, QC audio/video, dan render hemat satu kali bila memungkinkan. Untuk cover, sesuaikan hierarki teks, ukuran, dan margin aman dengan isi serta platform; cek crop pada ukuran tujuan.
6. Arsipkan source, transkrip, dossier, storyboard/QC, cover/caption, dan hasil final pada `episode/epN/` serta `hasil/EpN_Dokumen/` dan cabang video sesuai resep arsip. Jadikan perubahan sebagai aturan lintas episode hanya bila memang reusable/diarahkan pengguna; koreksi khusus satu episode tetap lokal.
