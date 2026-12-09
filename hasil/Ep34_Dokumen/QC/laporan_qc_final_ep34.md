# Laporan QC video final — Ep34

Video final lolos pemeriksaan teknis, audio, dan visual pada 9 Desember 2026.

## Berkas dan spesifikasi

Nama berkas: `FINAL_Ep34_Timbangan_Amal_HD.mp4`. Kontainer MP4 berisi video H.264 1920×1080 pada 30 fps dan audio AAC stereo 44,1 kHz. Durasi kontainer 599,900 detik dengan 17.997 frame. Ukuran berkas 42.646.839 byte, di bawah batas arsip 100 MB.

Decode penuh menggunakan FFmpeg selesai tanpa galat.

## Pemeriksaan audio

MP3 sumber berdurasi 599,902041 detik. Setelah dekode ke PCM 16-bit stereo 44,1 kHz, sumber dan audio final masing-masing berisi 26.454.016 sampel per kanal. Jumlah sampelnya sama.

Loudness terintegrasi final terukur −15,0 LUFS, LRA 1,5 LU, dan true peak −1,4 dBFS. Narasi pengguna tetap utuh; tidak ada musik latar, hanya suara dan SFX.

## Pemeriksaan visual

Empat rentang pemeriksaan `overlap.js` mencakup durasi 0–599,5 detik dengan langkah 0,5 detik. Semua lulus dengan nol benturan teks dan nol galat browser. Sebelas frame final representatif ditinjau, termasuk pembuka, QS 7:8–9, visual namimah, tur kamera tab sumber, QS 7:199, dan salam penutup. Label sumber terbaca persis “◆ pustaka kitab”.

Pranala storyboard relatif berhasil diperiksa pada kedua salinan repo. Lembar storyboard dan dossier sumber disimpan terpisah.

Frame QC: [pembuka](final_frames/final_opening.jpg), [QS 7:8–9](final_frames/final_ayat89.jpg), [tab sumber](final_frames/final_sumber_start.jpg), [rincian sumber](final_frames/final_sumber_late.jpg), [QS 7:199](final_frames/final_ayat199.jpg), [visual namimah](final_frames/final_namimah.jpg), dan [penutup](final_frames/final_salam.jpg).

## Integritas berkas

SHA-256 MP4: `e63e28a0dda40da41faa8fc6e3e7f90ab5b07df88e3722d18b40911b4d98278d`.

Salinan identik disimpan di `episode/ep34/` dan `hasil/Ep34_Dokumen/`. MP4 arsip terpisah akan disimpan sebagai `Ep34.mp4` pada branch `arsip-video`.


## Addendum — koreksi SFX setelah umpan balik pengguna

Pemeriksaan ulang menemukan peta SFX v1 kosong dan track FX memiliki peak serta RMS 0. Karena itu, pernyataan di atas bahwa v1 berisi “suara dan SFX” tidak akurat. Berkas MP4 v1 tetap dipertahankan tanpa perubahan; versi yang sudah diperbaiki tersedia pada [video v2](../FINAL_Ep34_Timbangan_Amal_HD_v2.mp4) dan [laporan QC v2](laporan_qc_final_ep34_v2.md).
