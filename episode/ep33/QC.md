# QC Final — Ep33

## File dan aliran media

MP4: `Ep33.mp4` pada branch `arsip-video`, commit `b892d5b96855f010ec7d80f60b4e00f85fc5abd1`.

- Video: H.264, 1920×1080, 30 fps; durasi stream/kontainer 528,000 detik.
- Audio: AAC, stereo, 44.100 Hz; durasi stream/kontainer 528,000 detik.
- Ukuran: 67.701.977 byte (sekitar 64,57 MiB).
- SHA-256 MP4: `7328d3926f25051385720a4c4692da03d494adeb99d79de9fa933d63a89a8130`.
- Decode penuh video dan audio dengan FFmpeg: lulus tanpa galat.

## Kesetiaan audio dan level

MP3 pengguna dipertahankan tanpa pemotongan atau penulisan ulang. PCM hasil decode MP3 sumber dan AAC final masing-masing memiliki tepat 23.283.712 sampel per kanal, setara 527,975329 detik pada 44,1 kHz. Ini memastikan tidak ada sampel audio sumber yang hilang; durasi kontainer dibulatkan pada 528,000 detik.

Pengukuran aliran AAC final: integrated loudness −14,76 LUFS dan true peak −1,35 dBTP. Mix disiapkan pada sasaran −15 LUFS/−1,5 dBTP; hasil akhir AAC berada 0,15 dB di atas sasaran true-peak nominal. Audio tetap memakai suara rekaman asli dan SFX pada gain ×1,6, tanpa musik atau dengung.

## Gambar dan tumpang-tindih

Empat rentang pemeriksaan `overlap.js` dengan langkah 0,5 detik lulus: nol benturan dan nol galat; log kosong. Tiga contact sheet 3×4, frame per beat, still outro, serta sampel final pada 0,5; 3; 70; 200; 300; 433,1; dan 527 detik ditinjau. Pembuka stabil, kutipan ayat, bagian ekonomi, tab sumber bertanda “◆ pustaka kitab”, dan outro terbaca serta tidak terpotong pada sampel.

Frame sampel final disimpan di `QC/`; lembar storyboard ada pada [storyboard Ep33](../../episode/ep33/storyboard.md). Catatan sumber ada di [dossier pemeriksaan sumber](CEK_SUMBER_EP33.md).

## Arsip GitHub

Unggah ke branch `arsip-video` berhasil. GitHub memberi peringatan rekomendasi karena berkas video melampaui 50 MB; ukuran tetap di bawah batas 100 MB yang digunakan resep arsip proyek.
