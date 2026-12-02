# Laporan QC Final — Ep32

## Hasil video

Video final: `FINAL_Ep32_Mengenal_Alquran_Surah_Al_Anam_137_An_Nahl_58_59_Al_Anam_59_HD.mp4`.

Kontainer berdurasi **599,733 detik** dengan **17.992 frame** pada 30 fps. Video H.264 berukuran 1920×1080; audio AAC stereo 44,1 kHz. Ukuran berkas **80.370.406 byte** (sekitar 76,7 MiB), masih di bawah batas 100 MB untuk arsip video. Durasi kontainer 14 ms lebih panjang daripada metadata MP3 karena pembulatan ke batas frame 30 fps.

## Audio

MP3 pengguna berdurasi metadata 599,719184 detik. Perbandingan hasil dekode PCM stereo s16 menunjukkan jumlah sampel per kanal sama persis untuk MP3 sumber dan audio pada MP4 final: **26.445.824 sampel**. Ekor audio sumber terjaga; tidak ada ujaran baru. Normalisasi pipeline I=-15 / TP=-1,5, hanya SFX ×1,6 dengan limiter, tanpa musik atau dengung. Pengukuran akhir EBU R128 pada AAC: **I=-14,7 LUFS**, LRA 2,2 LU, true peak **-1,4 dBFS**.

## Teks dan gambar

`overlap.js` dijalankan untuk seluruh 599,719184 detik dalam empat rentang dengan langkah 0,5 detik. Keempat berkas hasil kosong: **0 benturan dan 0 galat halaman**.

Contact sheet QC merangkum tujuh sampel dari pembuka, ayat, bagian riwayat, transisi menuju QS 6:59, tab sumber, doa akhir, dan outro. Frame sumber dan doa akhir diperiksa terpisah pada ukuran pratinjau; label “◆ pustaka kitab” terlihat dan tidak ada nama perpustakaan atau derajat hadis di layar. Bagian Arab yang ditandai tidak pasti tetap tidak dilengkapi. Fade visual akhir berlangsung di dalam ekor audio tanpa menambahkan ujaran.

## Berkas pemeriksaan

- `QC/ContactSheet_QC.jpg` — tujuh sampel video final.
- `QC/frames/` — frame sampel individual.
- `QC/ebur128.log` — hasil pengukuran loudness.
- `QC/ov1.txt` sampai `QC/ov4.txt` — keluaran kosong pemeriksaan overlap.
- SHA-256 MP4: `d026e83f7833e70afe7c4ab7764a2d51c3dfaab99df2eea69d1602fc49fa0c1f`.
