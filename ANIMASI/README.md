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

## Seri 25 episode (nomor 09–33)
Semua episode dibuat dengan `seri/make.py` dari data `seri/episodes.py`, memakai pustaka adegan dan 25 gaya visual di `seri/lib.py`.
Produksi seluruhnya: `python3 seri/batch.py 9 33` (hasil langsung diarsipkan ke `DAFTAR-VIDEO/` dan di-commit).

| No. | Kisah | Gaya | Sumber utama |
|---|---|---|---|
| 09 | Sumayyah binti Khayyath | wayang senja | Diriwayatkan Al-Hakim · Sirah Ibnu Hisyam |
| 10 | Bilal bin Rabah | tinta & cat air | Sahih Al-Bukhari Nomor 1149 |
| 11 | Abdullah bin Mas'ud | neon | Sunan Ibnu Majah Nomor 138 · Sirah Ibnu Ishaq |
| 12 | Umar bin al-Khaththab | papan kapur | Sahih Al-Bukhari 3684 · Sunan At-Tirmidzi 3681 |
| 13 | Ja'far bin Abi Thalib | cetak biru | Musnad Ahmad Nomor 1740 · Surah Maryam Ayat 1 |
| 14 | Mus'ab bin Umair | piksel retro | Sahih Al-Bukhari Nomor 1276 Dan 3925 |
| 15 | Hijrah dan Gua Tsur | film sepia | Surah At-Taubah Ayat 40 · Sahih Al-Bukhari 3653 |
| 16 | Abdurrahman bin Auf | kaca patri | Sahih Al-Bukhari Nomor 2048 |
| 17 | Salman al-Farisi | manuskrip emas | Surah Al-Hujurat Ayat 13 · Musnad Ahmad 23737 |
| 18 | Perang Badar | cahaya bulan | Surah Ali Imran Ayat 123 · Sahih Muslim 1763 |
| 19 | Sa'ad bin Abi Waqqash | poster duotone | Sahih Al-Bukhari 2905 · Sahih Al-Bukhari 3728 |
| 20 | Perang Uhud | lukisan pasir | Surah Ali Imran Ayat 152 · Sahih Al-Bukhari 3039 |
| 21 | Anas bin an-Nadhr | mozaik | Surah Al-Ahzab Ayat 23 · Sahih Al-Bukhari 2805 |
| 22 | Handzalah bin Abi Amir | krayon | Sahih Ibnu Hibban · Al-Mustadrak Al-Hakim |
| 23 | Thalhah bin Ubaidillah | komik | Sahih Al-Bukhari 3724 · Sunan At-Tirmidzi 1692 |
| 24 | Perang Khandaq | cukil kayu | Surah Al-Ahzab Ayat 9 · Sahih Al-Bukhari 4106 |
| 25 | Bai'atur Ridwan | origami | Surah Al-Fath Ayat 18 · Sahih Al-Bukhari 4154 |
| 26 | Ali bin Abi Thalib di Khaibar | zamrud & emas | Sahih Al-Bukhari 3701 · Sahih Muslim 2406 |
| 27 | Khalid bin al-Walid di Mu'tah | teater bayang merah | Sahih Al-Bukhari 4262, 4265, Dan 3757 |
| 28 | Fathu Makkah | gambar garis | Surah Al-Isra Ayat 81 · Sahih Al-Bukhari 4287 |
| 29 | Perang Hunain | vektor senja | Surah At-Taubah Ayat 25–26 · Sahih Al-Bukhari 2864 |
| 30 | Utsman bin Affan | kabut mimpi | Sunan At-Tirmidzi 3701 Dan 3703 |
| 31 | Ka'ab bin Malik | relief batu | Surah At-Taubah Ayat 118 · Sahih Al-Bukhari 4418 |
| 32 | Abu Bakar ash-Shiddiq | sketsa pensil | Sunan At-Tirmidzi Nomor 3675 |
| 33 | Abu Ubaidah bin al-Jarrah | cat minyak | Sahih Al-Bukhari 3744 · Sahih Al-Bukhari 5729 |

## Arsip satu file
`python3 ANIMASI/arsip.py` membangun `ARSIP.html` dan folder `_situs_arsip/` (tidak di-commit) dari semua folder `DAFTAR-VIDEO/NN_Judul/`
(video `.mp4`, cover `*cover*.png`, caption `*caption_EN.txt` / `*caption_ID.txt`). Nama seri tambahan bisa diberi lewat `_info.json` berisi `{"series": "Nama Seri"}`.

Versi claude.ai terdiri dari halaman utama dan beberapa halaman Jilid (maks. 256 MiB per halaman, 32 MiB per file; video lebih besar dipotong
`NN_bagianK.mp4` dan disatukan kembali oleh halaman saat diunduh). Lokasi tiap video dicatat di `ANIMASI/arsip_lokasi.json`;
episode baru otomatis ditaruh di jilid terakhir yang masih muat, atau di jilid baru (slug kosong = halaman belum dibuat).

Setelah episode baru: jalankan `arsip.py`, lalu unggah ulang `_situs_arsip/utama/index.html` dan isi folder jilid tujuan
(index.html, cover, video) ke halaman claude.ai yang slug-nya tercatat di `arsip_lokasi.json`. Halaman memakai izin `downloads`.
