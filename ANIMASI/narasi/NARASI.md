# Narasi AI bahasa Inggris + subtitle Melayu mengetik

Semua video @alurziyadahku memakai narasi bahasa Inggris dengan suara `en-US-ChristopherNeural` (edge-tts).
Di bawahnya ada subtitle bahasa Melayu (Malaysia) yang muncul huruf demi huruf, mengikuti waktu suara yang sebenarnya.
Teks di layar tetap bahasa Indonesia.

## File
| File | Isi |
|---|---|
| `sfx.py` | Efek suara lembut per episode: `sfx_seri(n, durasi)` memilih bunyi menurut jenis adegan di `episodes.py` (ride = derap kuda, night = jangkrik, scroll = halaman, market = gumam pasar + koin, dst.); `sfx_lain()` untuk video 01–08. Tanpa musik, dengung, atau dentuman; dibuang < 150 Hz; puncak −30 dBFS. |
| `inti.py` | `narasikan()`: suara TTS (disaring dengan `bersih_suara()`), tanpa musik latar atau efek (`LATAR_DB` mati), subtitle ASS mengetik, satu kali encode. `burn_subtitle()`: untuk video yang sudah bersuara. |
| `jalankan.py` | Jadwal waktu per video, lalu memanggil `inti.py`. `python3 jalankan.py semua` atau `python3 jalankan.py 9-33 1 5`. |
| `en_seri.py`, `ms_seri.py` | Narasi Inggris dan subtitle Melayu seri sahabat 09–33. |
| `en_lain.py`, `ms_lain.py`, `ms_akhirat.py` | Narasi dan subtitle video 01, 05, 06, 08. |
| `ms_vo_asli.py`, `waktu_vo_asli.json` | Video 02, 03, 04, 07 memakai voice-over Inggris asli. Waktunya diambil dari transkripsi (Whisper); yang ditambahkan hanya subtitle Melayu. |

Setiap folder video menyimpan:
- `_skrip/suara_latar.m4a`: musik dan efek asli tanpa narasi. Tidak dipakai lagi (video hanya berisi suara narasi); disimpan kalau suatu saat ingin dihidupkan dengan `NARASI_LATAR_DB=-40`.
- `_skrip/video_asli.sha`: hash git video tanpa subtitle. Videonya dipulihkan dari riwayat git, jadi narasi bisa diulang tanpa subtitle menumpuk.
- `_skrip/subtitle_melayu.ass`: file subtitle yang dipakai.

## Episode baru (seri sahabat)
1. Tambahkan entri di `ANIMASI/seri/episodes.py` seperti biasa, ditambah kunci `narasi`. Setiap slot berisi pasangan `(inggris, melayu)`:
   ```python
   narasi=dict(
       h=("Hook in English.", "Hook dalam bahasa Melayu."),                 # 0–3,2 detik
       t=("Name, radhiyallahu anhu.", "Nama, radhiallahu anhu."),          # judul 3,2–8,2 detik
       s=[("Scene 1 ...", "Adegan 1 ..."), ... 5 pasang ...],              # 7,2 detik per adegan
       q=("Closing quote. Narrated by ...", "Petikan. Hadis riwayat ..."),  # 10 detik
       l=("Lesson.", "Pengajaran."),                                       # 4 detik
   )   # penutup "Follow alurziyadahku..." ditambahkan otomatis
   ```
   Panjang kalimat: tiap adegan sekitar 14 kata bahasa Inggris. Kalau kalimat melebihi slot, log mencetak `LEWAT`; pendekkan teksnya.
2. Jalankan `python3 ANIMASI/seri/batch.py N N`. Prosesnya berurutan:
   - render;
   - narasi Inggris dan subtitle Melayu;
   - cover 9:16 dan caption EN + hashtag;
   - poster daftar;
   - `ARSIP.html`;
   - commit dan push.
3. **Unggah ke halaman arsip claude.ai.** Langkah ini butuh alat artifact Claude, jadi tidak bisa dari skrip:
   - Jalankan `python3 ANIMASI/arsip.py`. Perintah ini menghasilkan `_situs_arsip/<halaman>/`; halaman tujuan episode tercatat di `ANIMASI/arsip_lokasi.json`.
   - Dengan `publish_files`, unggah `v/NN*.mp4`, `c/NN_cover*.png`, dan `index.html` ke halaman jilid tujuan. Batasnya 64 MiB per kiriman, dan index.html dikirim terakhir.
   - Unggah juga `index.html` halaman utama.

## Video di luar seri (pola lain)
Tulis baris `(mula, akhir_maks, inggris, melayu)` dengan waktu dari teks layar di render.py, lalu tambahkan ke `PLAN` di `jalankan.py`.
- `margin_v=130, kotak=False` untuk latar gelap: subtitle di bawah watermark.
- `kotak=True` untuk latar terang: kotak gelap transparan di belakang teks.

Ganti suara lewat variabel lingkungan `NARASI_VOICE`, `NARASI_RATE`, dan `NARASI_PITCH`.
