# ANIMASI — Kisah Para Sahabat (@alurziyadahku)

Animasi 2D sinematik yang dibuat dengan kode. Setiap kisah memakai mesin yang sama (`engine/anim2d.py`), jadi kisah baru cukup ditulis sebagai satu skrip adegan.

## Prinsip adab
- Karakter **tanpa wajah**: kepala berbalut sorban dan litsam (penutup wajah), hanya celah mata gelap.
- **Nabi, rasul, dan malaikat tidak digambarkan.** Sabda Rasulullah shalallahu alaihi wasallam hanya muncul sebagai teks.
- Nama mulia ditulis lengkap tanpa singkatan (shalallahu alaihi wasallam, radhiyallahu 'anhu).
- Setiap kisah menyebut sumbernya (misalnya Sahih Muslim nomor 1807).

## Daftar kisah
| No. | Kisah | Durasi | Sumber |
|---|---|---|---|
| 01 | Salamah bin al-Akwa' radhiyallahu 'anhu — Pelari dari Dzi Qarad (versi 16:9) | 1:16 | Sahih Muslim nomor 1807 |
| 01 | Salamah bin al-Akwa' — versi Short 9:16 lengkap (arsip: `DAFTAR-VIDEO/08_...`) | 2:45 | Sahih al-Bukhari nomor 4194, Sahih Muslim nomor 1807 |

## Isi mesin (`engine/anim2d.py`)
| Bagian | Isi |
|---|---|
| `Human(style)` | Karakter bertulang. Gaya siap pakai: `salamah`, `raider`, `muslim` (warna baju, sorban, syal, jubah, tempat panah). |
| Pose | `pose_run`, `pose_walk`, `pose_stand`, `pose_shout`, `pose_aim`, `pose_ride`, `pose_kneel`, `pose_throw` |
| `Horse(coat)` | Kuda dengan siklus derap (`gallop`) dan diam (`stand`); bisa ditunggangi dan membawa tombak. Warna: `bay`, `black`, `grey`, `dun`. |
| `Camel` | Unta dengan siklus jalan. |
| `Desert(palette)` | Latar gurun paralaks: langit, matahari, 3 lapis gunung/bukit, tanah berbatu, akasia, semak depan. Palet: `dawn`, `golden`, `sunset`. |
| Efek | `dust_puffs` (debu kaki kuda), `motes` (debu bercahaya), `camera` (zoom, guncang, blur gerak), `Post` (grading warna, vignet, grain) |
| Teks | `arabic`, `subtitle`, `spaced_text`, `place` |
| `Audio` | angin, derap kuda, langkah, panah lepas/menancap, dentum, genderang, pad, batu |
| `render_video` | render paralel 4 proses lalu gabung dengan audio |

## Cara membuat kisah baru
1. Salin `kisah-01-salamah/salamah.py` ke folder baru, misalnya `kisah-02-.../`.
2. Ganti fungsi adegan (`sc_...`), daftar `SCENES`, teks di `texts()`, dan suara di `make_audio()`.
3. Uji gambar diam: `python3 kisah.py still 3 10 20`
4. Render penuh: `python3 kisah.py full`

Font diambil dari folder `ANIM_FONTS` (paket npm `@fontsource/amiri`, `lora`, `space-mono`, `montserrat` versi 5.3.0).
