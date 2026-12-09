# Laporan QC video final — Ep34 v2

Versi v2 memperbaiki keluhan bahwa SFX tidak terdengar. Gambar tetap sama persis dengan v1; audio ceramah penuh kini dicampur dengan efek suara yang diselaraskan pada beat visual.

## Berkas dan spesifikasi

Nama berkas: `FINAL_Ep34_Timbangan_Amal_HD_v2.mp4`. Kontainer MP4 berisi video H.264 1920×1080 pada 30 fps dan audio AAC stereo 44,1 kHz. Durasi kontainer 599,900 detik dengan 17.997 frame. Ukuran 42.634.518 byte, di bawah batas arsip 100 MB. SHA-256 MP4: `72cd411a48a80540436cefbc5da532ef90857774c56ac37ad6b1ac7ba3f494e8`.

Decode penuh menggunakan FFmpeg selesai tanpa galat.

## Pemeriksaan audio dan SFX

MP3 asli dicampur utuh tanpa pemotongan atau pergeseran waktu. Audio sumber dan final masing-masing berisi 26.454.016 sampel per kanal setelah didekode ke PCM stereo 44,1 kHz. Loudness final terukur −14,9 LUFS, LRA 1,5 LU, dan true peak −1,4 dBFS. Tidak ada musik latar atau dengungan.

Peta baru berisi 343 cue dari 0,15 hingga 596,9 detik: 156 `click`, 80 `mark`, 74 `draw`, 26 `tick`, 6 `paper`, dan 1 `beep`. Cue mengikuti masuknya diagram, teks dan kartu, ayat, tab sumber, serta penutup. FX-only WAV tidak senyap: peak 0,5163, RMS 0,01099, dengan 14,93% sampel bernilai nonzero.

## Pemeriksaan visual

Stream video H.264 v1 dan v2 memiliki SHA-256 elementary stream yang sama: `0bda32e0e653a526f0d11a71e193b21931d5f3583e1ae5c2087f848c61c33f3a`. Video tidak dirender ulang atau diubah. Karena itu, hasil pemeriksaan empat rentang overlap dan sebelas frame representatif pada [laporan QC v1](laporan_qc_final_ep34.md) tetap berlaku.

## Catatan koreksi v1

Pemeriksaan ulang setelah masukan pengguna memastikan bahwa peta SFX v1 kosong dan track `fxonly_ep34.wav` memiliki peak serta RMS 0. Kalimat pada laporan awal yang menyatakan “hanya suara dan SFX” tidak akurat untuk v1. Video v1 tetap disimpan tanpa perubahan; audio dengan SFX tersedia pada [video v2](../FINAL_Ep34_Timbangan_Amal_HD_v2.mp4).
