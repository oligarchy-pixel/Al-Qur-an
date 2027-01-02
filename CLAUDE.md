# Perintah tetap untuk kanal @alurziyadahku

Dokumen ini dibaca otomatis oleh Claude di setiap sesi. Berlaku untuk SETIAP video, termasuk episode baru.

## Setiap video/episode baru WAJIB punya
1. **Narasi suara AI bahasa Inggris.** Suaranya `en-US-ChristopherNeural` (pria, berat, tenang; paling mirip voice-over Inggris episode 02–07).
2. **Subtitle bahasa Melayu (Malaysia) beranimasi mengetik.** Isinya terjemahan dari yang diucapkan AI. Huruf muncul satu per satu mengikuti suara, rata tengah, tidak menimpa teks layar.
3. **Teks di layar tetap bahasa Indonesia.**
4. **Cover HD** (`NN_cover_9x16.png` atau `NN_cover_EN.png`).
5. **Caption + hashtag dalam bahasa Inggris** (`NN_caption_EN.txt`).
6. **Masuk arsip unduhan.** Arsip terdiri dari `ARSIP.html` dan halaman arsip claude.ai (video mp4, cover, caption yang bisa diunduh).

Cara menjalankannya ada di `ANIMASI/narasi/NARASI.md`.
- Seri kisah sahabat: `python3 ANIMASI/seri/batch.py N N` mengerjakan poin 1–6 otomatis. Syaratnya, entri episode di `episodes.py` punya kunci `narasi`.
- Setelah itu, unggah video, cover, dan index ke halaman arsip claude.ai (langkahnya di NARASI.md).

## Aturan isi
- **Jangan menyingkat sebutan kehormatan.**
  - Teks Indonesia: "shalallahu alaihi wasallam" (bukan SAW atau ﷺ), "alaihissalam", "radhiyallahu 'anhu", "Hadis Riwayat …", "Surah … ayat …".
  - Narasi Inggris dan subtitle Melayu: "sallallahu alaihi wasallam", "radhiyallahu anhu" / "radhiallahu anhu".
- **Jangan menggambarkan:** para nabi dan malaikat tidak digambarkan; sahabat tanpa wajah; tidak ada kekerasan grafis.
- **Suara:** suara narasi AI (atau voice-over asli) harus terdengar jelas dan paling menonjol.
  - Efek suara (SFX) boleh, asal lembut dan sesuai isi episode: langkah, derap kuda, air, jangkrik, halaman kitab, denting lembut, dan sejenisnya.
  - Efek jauh lebih pelan dari narasi (puncak sekitar −30 dBFS sebelum dicampur) dan diredam lagi saat narasi berbicara.
  - Tidak boleh ada musik latar, pad, dengung (drone), dentuman rendah, angin atau desis yang terus-menerus, atau efek yang bising.
    Semua bunyi di bawah 150 Hz dibuang.
  - Suara narasi disaring: bunyi rendah di bawah 70 Hz dan desis dibuang.
  - Semua ini otomatis lewat `ANIMASI/narasi/sfx.py` (efek per jenis adegan) dan `inti.py` (`bersih_suara()`, `campur()`).
- **Tampilan:** teks di tengah; watermark @alurziyadahku rapi dan tidak mengganggu.
- **Arsip:** setiap video disimpan di `DAFTAR-VIDEO/NN_Judul/` dengan nomor berurutan.
- **Git:** commit dan push setelah setiap pekerjaan.
