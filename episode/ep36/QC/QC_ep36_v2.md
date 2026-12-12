# Laporan QC Ep36 v2

## Hasil final

Berkas final v2: `hasil/Ep36_Dokumen/FINAL_Ep36_Surah_At-Taubah_HD_v2.mp4`. Video H.264 1920×1080 pada 30 fps, audio AAC stereo 44,1 kHz, durasi kontainer 489,233 detik (8:09,233), dan ukuran 50.353.466 byte.

SHA-256 MP4 v2: `77442661962c930f57280f7156f218844d4e9cf80d7c6f13a4f5b75b9ad5e1f0`.

Stream gambar v2 sama persis dengan v1. SHA-256 elementary video stream: `f88b68d65cabccbd4f0dc0c2fefdee98ed68df06b455b4bd7259a1a1a73fd85f`. Visual tidak dirender ulang; hanya audio yang diganti. Berkas v1 tetap tersedia.

## Audio

Atas permintaan pengguna, gain SFX diturunkan dari ×1,6 menjadi ×1,3, atau sekitar 1,80 dB lebih rendah daripada v1. Jalur ceramah memakai sumber dan pengaturan normalisasi yang sama. MP3 pengguna dipertahankan byte-identik sebagai input. Decode MP3 asli dan AAC final sama-sama menghasilkan 21.572.608 sampel per kanal.

Pengukuran final: −14,74 LUFS integrated, −1,54 dBTP true peak, dan LRA 1,40 LU. Campuran berisi ceramah serta SFX tanpa musik latar atau dengung. Decode penuh selesai dengan exit code 0 dan tanpa pesan error.

## Gambar dan aset

Empat overlap scan dan tiga contact sheet v2 yang telah lulus pada render v1 tetap berlaku karena stream gambar v2 identik byte-per-byte dengan v1. Cover post Instagram v3 dibuat mengikuti komposisi contoh pengguna pada kanvas 2160×2700. Source HTML dan renderer disimpan di `episode/ep36/source/`.
