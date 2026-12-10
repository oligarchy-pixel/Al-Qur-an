#!/usr/bin/env python3
import json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT.parent.parent / 'ep34' / 'source' / 'ep34.js'

def sec(s):
    m, rest = s.split(':')
    return int(m) * 60 + float(rest)

# Waktu mulai mengikuti transkrip. Kata kunci, angka, dan nama hanya diambil dari ucapan.
rows = [
('0:00.2','SURAH AL-ANFAL','Mengenal Al-Qur’an · Episode 35','Pembukaan kajian','الْقُرْآنُ الْكَرِيمُ','book','/teaser','intro'),
('0:09.3','SURAH KE-8','Surah Al-Anfal','Urutan surah sebagaimana disebut penyampai',['٨','AL-ANFAL'],'badge','/kinetic-type','visual'),
('0:15.0','SURAH MADANIYYAH','Diturunkan sesudah hijrah ke Madinah','Keterangan yang disampaikan penceramah',['مَدَنِيَّةٌ','MEKAH → MADINAH'],'timeline','/timeline','visual'),
('0:22.2','JUMLAH AYAT','Tujuh puluh lima ayat','Angka mengikuti ucapan penyampai',['٧٥','AYAT'],'measure','/infographic','visual'),
('0:26.4','MAKNA AL-ANFAL','Harta yang didapat melalui perang','Disebut juga harta rampasan perang',['الْأَنْفَالُ','HARTA PERANG'],'layers','/exploded-view','visual'),
('0:32.9','PEMBAGIAN HARTA','Pembahasan tentang pembagian harta perang','Pengantar menuju QS Al-Anfal ayat 1',['GHANIMAH','PEMBAGIAN'],'flowchart','/flowchart','visual'),
('0:39.3','BACAAN QS AL-ANFAL 8:1','', 'Teks Arab dicocokkan manual dengan ayat yang dirujuk',[], 'book','/scripture','verse'),
('0:52.1','PERTANYAAN TENTANG GHANIMAH','Para sahabat bertanya tentang harta rampasan perang','Ringkasan terjemahan dari ucapan penceramah',['PERTANYAAN','JAWABAN'],'question','/quote','visual'),
('0:59.3','MILIK ALLAH DAN RASUL-NYA','Jawaban yang dibacakan dalam penjelasan ayat','Teks mengikuti ucapan penceramah',['اللَّهُ','الرَّسُولُ'],'balance','/balance','visual'),
('1:00.4','HAK PEMBAGIAN','Penceramah menjelaskan siapa yang berhak membagi','Frasa diringkas dari penjelasan lisan',['HARTA','PEMBAGIAN'],'decision','/decision-matrix','visual'),
('1:06.7','DAMAIKANLAH','Takut kepada Allah dan damaikan pertengkaran','Bagian makna QS Al-Anfal 8:1',['اتَّقُوا اللَّهَ','أَصْلِحُوا'],'links','/checklist','visual'),
('1:14.1','TAAT KEPADA ALLAH DAN RASUL','Jika kalian beriman','Penjelasan lanjutan atas ayat',['طَاعَةٌ','إِيمَانٌ'],'path','/roadmap','visual'),
('1:18.8','KONTEKS PERANG BADAR','Sebagian ulama tafsir mengaitkan ayat dengan Badar','Penyampaian mengikuti ucapan penceramah',['الْأَنْفَالُ','بَدْرٌ'],'book','/citation','visual'),
('1:25.2','PERISTIWA BADAR','Mengingat kembali peperangan Badar','Sebuah peristiwa besar dalam penuturan kajian',['ذِكْرَى','بَدْرٌ'],'night-sky','/night-timeline','visual'),
('1:28.0','ANTARA MEKAH DAN MADINAH','Badar disebut sebagai tempat di antara keduanya','Diagram garis lokal, bukan peta wilayah luas',['مَكَّةُ','بَدْرٌ','الْمَدِينَةُ'],'path','/diagram','visual'),
('1:30.2','17 RAMADAN','Hari Jumat · 19 bulan selepas hijrah','Angka dan urutan mengikuti ucapan penyampai',['الْجُمُعَةُ','١٧ رَمَضَان','١٩ بَعْدَ الْهِجْرَة'],'timeline','/timeline','visual'),
('1:38.9','313 PASUKAN','Jumlah yang disebut untuk pasukan kaum Muslimin','Tampilkan sebagai angka dalam ceramah',['٣١٣','PASUKAN'],'measure','/bar-chart','visual'),
('1:47.5','240 ORANG MADINAH','Sisanya dari kaum Muhajirin','Pembagian jumlah sebagaimana disebut penyampai',['٢٤٠','MADINAH','MUHAJIRIN'],'split','/split-screen','visual'),
('1:59.0','DUA KUDA · TUJUH PULUH UNTA','Perlengkapan perjalanan yang disebut penceramah','Angka ditampilkan sesuai ucapan',['٢ KUDA','٧٠ UNTA'],'mosaic','/mosaic','visual'),
('2:05.0','BERGANTIAN MENUNGGANG','Sebagian berjalan','Perjalanan digambarkan sebagai urutan titik dan jalur',['BERGANTIAN','BERJALAN'],'cycle','/cycle','visual'),
('2:11.0','KURANG LEBIH SERIBU','Jumlah kelompok Quraisy dalam ceramah','Angka disebut sebagai perkiraan oleh penceramah',['≈١٠٠٠','ORANG'],'measure','/chart','visual'),
('2:12.3','PERLENGKAPAN QURAISY','100 pasukan berkuda · 700 unta · 600 baju rantai','Semua angka mengikuti ucapan penceramah',['١٠٠ KUDA','٧٠٠ UNTA','٦٠٠ BAJU RANTAI'],'layers','/layers','visual'),
('2:18.6','CONTOH HARGA UNTA','Lima juta seekor · dikali tujuh ratus','Contoh hitung yang diucapkan penyampai',['٥ JUTA','× ٧٠٠'],'ledger','/infographic','visual'),
('2:25.9','DUA KELOMPOK BERTEMU','Mereka bertemu di Badar','Diagram abstrak tanpa figur atau rekonstruksi perang',['٣١٣','≈١٠٠٠'],'versus','/versus','visual'),
('2:36.6','SEBELUM PEPERANGAN','Tiga orang jagoan maju lebih dahulu','Penjelasan kebiasaan perang sebagaimana diceritakan',['٣','SATU PER SATU'],'ladder','/ladder','visual'),
('2:43.1','SATU LAWAN SATU','Barulah perang besar dimulai','Urutan mengikuti ucapan penceramah',['١','١'],'versus','/versus','visual'),
('2:50.0','TIGA ORANG DARI QURAISY','Ahli silat dan ahli pedang, menurut ceramah','Nama ditampilkan sebagai teks saja',['٣','QURAISY'],'badge','/badge','visual'),
('2:53.7','UTBAH BIN RABI‘AH','Nama yang disebut penceramah','Tanpa menggambarkan individu',['عُتْبَةُ بْنُ رَبِيعَة'],'dossier','/dossier','visual'),
('2:56.0','SYAIBAH BIN RABI‘AH','Kemudian al-Walid bin Utbah','Nama mengikuti transkrip',['شَيْبَةُ','الْوَلِيدُ'],'layers','/layers','visual'),
('3:02.3','TIGA JAGOAN','Mereka menentang kaum Muslimin','Susunan tiga nama sebagai label, bukan tokoh gambar',['عُتْبَةُ','شَيْبَةُ','الْوَلِيدُ'],'mosaic','/mosaic','visual'),
('3:07.0','SIAPA YANG MAJU?','Pertanyaan dari pihak Quraisy','Teks ringkas mengikuti ucapan',['مَنْ يَتَقَدَّمُ؟'],'question','/kinetic-type','visual'),
('3:08.8','TIGA ORANG ANSAR','Abdullah bin Rawahah · Sa‘d bin Mu‘adh · seorang Ansar','Nama ditampilkan sebagai teks saja',['عَبْدُ اللَّهِ','سَعْدٌ','أَنْصَارِيٌّ'],'dossier','/mosaic','visual'),
('3:14.8','BUKAN ORANG MEKAH','Utbah berkata bahwa mereka orang Madinah','Kutipan diringkas dari ucapan penceramah',['مَكَّةُ','الْمَدِينَةُ'],'split','/quote','visual'),
('3:23.0','KAMI TIADA MUSUH DENGAN MADINAH','Ucapan yang dinisbatkan kepada Utbah dalam ceramah','Teks ringkas, tanpa menambah dialog',['مَدِينَةٌ','خُصُومَةٌ'],'speech','/kinetic-type','visual'),
('3:28.1','MEREKA MUNDUR','Tiga orang pertama kembali','Urutan adegan sesuai penuturan',['٣','مُنْسَحِبُونَ'],'path','/flowchart','visual'),
('3:33.1','UBAYDAH BIN AL-HARITS','Nama pertama dari kelompok yang maju kemudian','Tanpa menggambarkan individu',['عُبَيْدَةُ بْنُ الْحَارِث'],'dossier','/dossier','visual'),
('3:39.0','UBAYDAH ↔ UTBAH','Pasangan yang disebut penceramah','Label dan garis penghubung abstrak',['عُبَيْدَةُ','عُتْبَةُ'],'links','/blueprint','visual'),
('3:41.4','HAMZAH BIN ABDUL MUTTALIB','Menghadapi Syaibah bin Rabi‘ah','Nama ditampilkan tanpa visualisasi individu',['حَمْزَةُ','شَيْبَةُ'],'links','/exploded-view','visual'),
('3:48.5','ALI BIN ABI TALIB','Menghadapi al-Walid bin Utbah','Nama ditampilkan tanpa visualisasi individu',['عَلِيٌّ','الْوَلِيدُ'],'links','/diagram','visual'),
('3:53.6','DUEL DIMULAI','Perang satu lawan satu','Hanya garis abstrak dan nama pasangan',['١ ↔ ١','ثَلَاثَةُ أَزْوَاجٍ'],'versus','/versus','visual'),
('3:58.2','HAMZAH MENANG','Menurut ucapan, tanpa luka sedikit pun','Tidak ada adegan duel atau tubuh manusia',['نَجَاةٌ','غَلَبَةٌ'],'badge','/badge','visual'),
('4:01.7','ALI MENANG','Al-Walid dilumpuhkan, menurut ceramah','Tidak ada adegan duel atau tubuh manusia',['غَلَبَةٌ','بِلَا جِرَاحٍ'],'balance','/balance','visual'),
('4:05.8','UBAYDAH TERLUKA','Ia berhasil membunuh lawannya, lalu terluka','Penuturan tetap dalam bentuk teks simbolik',['مُصَابٌ','جِرَاحٌ'],'callout','/callout','visual'),
('4:12.2','SYUHADA BADAR','Penceramah menyebut Ubaydah wafat sebagai syahid','Tanpa menggambarkan jenazah atau individu',['عُبَيْدَةُ','بَدْرٌ'],'dossier','/citation','visual'),
('4:17.1','HASIL DUEL PEMBUKA','Penceramah menyebut pihak Muslim menang','Rangkuman bagian duel',['٣','مُقَابَلَاتٌ'],'balance','/balance','visual'),
('4:24.8','PERANG BERKEMBANG','Sesudah duel, peperangan berkecamuk','Simbol garis dan titik abstrak, tanpa figur',['بَعْدَ الْمُبَارَزَةِ','الْقِتَالُ'],'night-sky','/night-timeline','visual'),
('4:28.5','PANAH · TOMBAK · PEDANG','Tiga jenis senjata disebut dalam ceramah','Objek hanya sebagai garis sederhana, tanpa orang',['سَهْمٌ','رُمْحٌ','سَيْفٌ'],'exploded-view','/exploded-view','visual'),
('4:34.4','313 LAWAN 1000','Perbandingan jumlah menurut penceramah','Tidak menyimpulkan peluang atau hasil dari rasio',['٣١٣','مُقَابِلَ','≈١٠٠٠'],'versus','/bar-chart','visual'),
('4:42.9','KEMAH KECIL','Penceramah menyebut Abu Bakar dan Sa‘d bin Mu‘adh mendampingi','Teks dan siluet kemah kosong; tidak menggambar orang',['أَبُو بَكْرٍ','سَعْدُ بْنُ مُعَاذ'],'tent','/blueprint','visual'),
('4:47.9','يَا حَيُّ يَا قَيُّومُ','Lafaz yang disebut dalam ceramah','Tidak menggambarkan Nabi atau posisi salat',['يَا حَيُّ','يَا قَيُّومُ'],'book','/scripture','visual'),
('4:51.6','DOA DALAM KAJIAN','Sesudah salat, penceramah menuturkan doa','Kartu kata mengikuti ucapan Indonesia',['يَا رَبِّ','يَوْمَ بَدْرٍ'],'quote','/poetry','visual'),
('4:58.5','ANDAIKATA HARI INI KALAH','Penggalan doa yang terdengar','Kata ditampilkan mengikuti ucapan, tanpa tambahan lafaz',['إِنْ خَسِرْنَا','لَا يُعْبَدُ اللَّهُ'],'quote','/iceberg','visual'),
('5:00.5','PERANG HABIS-HABISAN','Penekanan penceramah pada beratnya keadaan','Visual simbolik, tanpa menggambarkan perang langsung',['مَصِيرٌ','ثَبَاتٌ'],'threshold','/contrast','visual'),
('5:03.9','“ISLAM AKAN MATI”','Jika kalah, menurut kata penceramah','Kutipan tetap mengikuti transkrip',['خَسَارَةٌ','إِسْلَامٌ'],'quote','/quote','visual'),
('5:11.2','DOA DIULANG','Allah tidak akan disembah di bumi selama-lamanya','Teks mengikuti pengulangan yang terdengar',['عِبَادَةٌ','فِي الْأَرْضِ'],'orbit','/cycle','visual'),
('5:15.5','SESEGENGGAM TANAH','Penceramah menuturkan perintah mengambil tanah','Malaikat tidak digambarkan; hanya kata dan tekstur bidang datar',['قَبْضَةٌ','تُرَابٌ'],'layers','/layers','visual'),
('5:19.2','AMBILLAH TANAH','Ucapan “wahai Muhammad” mengikuti transkrip','Tanpa menggambar Nabi atau malaikat',['خُذْ','تُرَابًا'],'quote','/callout','visual'),
('5:22.7','TANAH DILEMPARKAN','Penceramah mengatakan seluruh lawan terkena','Partikel berupa titik abstrak, bukan tubuh atau wajah',['ذَرَّاتٌ','تَصِلُ'],'wave','/diagram','visual'),
('5:29.0','MATA · TELINGA · MULUT · HIDUNG','Bagian yang disebut dalam ucapan','Titik callout abstrak; tidak menggambar tubuh manusia',['عَيْنٌ','أُذُنٌ','فَمٌ','أَنْفٌ'],'callout','/callout','visual'),
('5:34.6','MEREKA BERLARI','Penceramah menyebut mereka lari kocar-kacir','Garis jalur menjauh, tanpa siluet manusia',['فِرَارٌ','تَفَرُّقٌ'],'path','/flowchart','visual'),
('5:36.0','BADAR DIMENANGKAN','Kemenangan dinisbatkan dalam ceramah kepada Nabi dan sahabat','Tanpa melukis individu atau malaikat',['بَدْرٌ','نَصْرٌ'],'badge','/badge','visual'),
('5:41.5','70 TEWAS · 70 TAWANAN','Angka sebagaimana disebut dalam sejarah oleh penceramah','Klaim ditampilkan sebagai ucapan, tidak ditambah rincian',['٧٠','٧٠'],'bar','/bar-chart','visual'),
('5:49.0','ABBAS BIN ABDUL MUTTALIB','Disebut sebagai salah satu tawanan','Nama sebagai teks saja',['الْعَبَّاسُ','أَسِيرٌ'],'dossier','/dossier','visual'),
('5:56.0','ABUL-‘AS IBN AR-RABI‘','Penceramah menyebutnya sebagai tawanan','Nama ditampilkan tanpa rekonstruksi tokoh',['أَبُو الْعَاصِ','أَسِيرٌ'],'dossier','/layers','visual'),
('6:03.4','ZAINAB BINTI RASULULLAH','Penceramah menyebut hubungan keluarga Abul-‘As','Nama sebagai teks saja; tidak menggambar individu',['زَيْنَبُ','أُسْرَةٌ'],'links','/tree','visual'),
('6:10.8','14 MUSLIM GUGUR','Termasuk Ubaydah bin al-Harits, menurut ceramah','Angka mengikuti ucapan penceramah',['١٤','عُبَيْدَةُ'],'measure','/infographic','visual'),
('6:13.1','HARTA TERTINGGAL','Kuda · unta · pedang · tombak · baju besi','Benda disajikan sebagai label dan bentuk garis',['خَيْلٌ','إِبِلٌ','سُيُوفٌ','رِمَاحٌ','دُرُوعٌ'],'mosaic','/mosaic','visual'),
('6:19.9','REBUTAN HARTA','Penceramah mengatakan sebagian sahabat sibuk berebut','Gunakan garis tarik dua arah tanpa tokoh',['تَنَازُعٌ','غَنَائِمُ'],'versus','/versus','visual'),
('6:23.9','MENYELESAIKAN PERSELISIHAN','Mereka diperintahkan bertanya kepada Rasul','Jalur dari pertanyaan ke jawaban',['سُؤَالٌ','جَوَابٌ'],'flowchart','/flowchart','visual'),
('6:30.6','MEREKA BERTANYA','Tentang harta rampasan perang','Ringkasan ayat dan pertanyaan',['الْأَنْفَالُ','مَنْ يَقْسِمُ؟'],'question','/search','visual'),
('6:37.0','MILIK ALLAH DAN RASUL-NYA','Jawaban ayat kembali disebut','Teks sesuai ucapan penceramah',['اللَّهُ','الرَّسُولُ'],'balance','/scripture','visual'),
('6:41.0','SEMUA DIKEMBALIKAN','Penceramah menyebut harta dikumpulkan kembali','Alur benda ke satu titik, tanpa figur',['إِرْجَاعٌ','غَنَائِمُ'],'flowchart','/flowchart','visual'),
('6:42.7','PEDANG · BAJU · UNTA · KUDA','Contoh benda yang disebut penyampai','Daftar muncul dari kiri ke kanan',['سَيْفٌ','دِرْعٌ','إِبِلٌ','خَيْلٌ'],'mosaic','/exploded-view','visual'),
('6:51.7','BERDAMAILAH','Jangan berebut harta','Ajakan yang diulang dalam ceramah',['أَصْلِحُوا','لَا تَتَنَازَعُوا'],'links','/balance','visual'),
('6:57.5','JANGAN BERKELAHI','Penceramah mengulang larangan','Teks ringkas, tanpa dramatisasi',['لَا تَخْتَصِمُوا'],'speech','/kinetic-type','visual'),
('6:59.6','TAATLAH JIKA BERIMAN','Kepada Allah dan Rasul-Nya','Penggalan penjelasan QS 8:1',['أَطِيعُوا','إِنْ كُنْتُمْ مُؤْمِنِينَ'],'check','/checklist','visual'),
('7:06.0','HARTA KEMUDIAN DIBAGI','Penceramah beralih kepada pembagian','Bagian berikutnya dari alur kajian',['قَسْمٌ','حُقُوقٌ'],'decision','/decision-matrix','visual'),
('7:08.5','PESERTA BADAR','Sebagian harta untuk orang yang ikut perang','Kategori sesuai ucapan penyampai',['أَهْلُ بَدْرٍ'],'badge','/badge','visual'),
('7:11.2','ANAK YATIM','Salah satu kelompok penerima yang disebut','Teks dan kartu bernomor',['يَتِيمٌ'],'mosaic','/mosaic','visual'),
('7:13.0','FAKIR MISKIN','Dan orang yang putus perjalanan','Nama kategori mengikuti ceramah',['فَقِيرٌ','ابْنُ السَّبِيلِ'],'layers','/layers','visual'),
('7:20.3','RASUL DAN KELUARGANYA','Penceramah menyebut bagian untuk beliau dan keluarga','Tanpa menggambar orang atau keluarga tertentu',['الرَّسُولُ','أَهْلُهُ'],'tree','/tree','visual'),
('7:24.1','KEMULIAAN AHLI BADAR','Penceramah menyebut sebuah hadis sahih','Tab sumber tampil pada bagian hadis berikut',['أَهْلُ بَدْرٍ','حَدِيثٌ'],'citation','/citation','visual'),
('7:31.5','◆ pustaka kitab','','Satu tab pencarian, empat hasil, dan panel rincian',['QS 8:1','Bukhari 4274','Bukhari 6168'],'search','/search','source'),
('7:48.8','TIDAK MASUK NERAKA','Ucapan penceramah tentang peserta Badar','Teks dipertahankan; tidak menggambarkan alam gaib',['أَهْلُ بَدْرٍ','مَغْفِرَةٌ'],'shield','/shield','visual'),
('7:53.7','CINTA KEPADA AHLI BADAR','Penceramah mengajak mencintai dan mengenang mereka','Kata-kata tanpa menggambar sahabat',['مَحَبَّةٌ','أَهْلُ بَدْرٍ'],'heart','/mindmap','visual'),
('8:00.8','MENCINTAI AHLI BADAR','Penceramah menyebut fadilat dan berkah','Ungkapan mengikuti penuturan, bukan janji tambahan',['فَضْلٌ','بَرَكَةٌ'],'orbit','/orbit','visual'),
('8:06.7','MENGINGAT KISAH BADAR','Suka, memperingati, dan menceritakan peristiwa','Kartu hadir satu per satu',['حُبٌّ','ذِكْرَى','حِكَايَةٌ'],'cards','/checklist','visual'),
('8:13.5','SEORANG LAKI-LAKI DATANG','Pembuka pertanyaan dalam riwayat','Tanpa menggambarkan orang yang disebut',['سُؤَالٌ','مَحَبَّةٌ'],'question','/teaser','visual'),
('8:17.8','MENCINTAI SUATU KAUM','Namun tidak mampu beramal seperti mereka','Pertanyaan yang disampaikan penceramah',['مَحَبَّةٌ','عَمَلٌ'],'split','/split-screen','visual'),
('8:29.1','CINTA DAN KEMAMPUAN','Penceramah memberi contoh cinta kepada Rasul dan ahli Badar','Nama dan tema sebagai teks saja',['مَحَبَّةٌ','أَهْلُ بَدْرٍ'],'balance','/balance','visual'),
('8:36.0','BERSAMA YANG DICINTAI','Hadis yang disebut dalam bahasa Indonesia','Teks Arabnya diverifikasi pada dossier sumber',['الْمَرْءُ مَعَ مَنْ أَحَبَّ'],'quote','/quote','visual'),
('8:50.7','JAUHI KESOMBONGAN','Takabur dan riya disebut dalam ceramah','Hubungkan peringatan dengan jumlah pasukan yang sedikit',['تَكَبُّرٌ','رِيَاءٌ'],'iceberg','/iceberg','visual'),
('8:54.8','JUMLAH YANG SEDIKIT','Penceramah mengingatkan agar tidak membanggakan diri','Ringkasan bagian tersebut',['٣١٣','لَا تَكَبُّرَ'],'balance','/contrast','visual'),
('9:02.1','BUKAN KALIAN YANG BERPERANG','Penceramah mengaitkan makna dengan pertolongan Allah','Hanya nomor ayat; teks ayat tidak dilafalkan penuh',['QS 8:17','نَصْرٌ'],'citation','/scripture','visual'),
('9:09.6','BUKAN KALIAN YANG MELEMPAR','Penceramah kembali merujuk pertolongan Allah','Tanpa rekonstruksi Nabi atau pihak yang dilempari',['رَمْيٌ','نَصْرٌ'],'callout','/callout','visual'),
('9:14.8','PERTOLONGAN DARIPADA ALLAH','Penegasan penutup dari penjelasan QS Al-Anfal','Visual abstrak, tanpa menggambarkan Allah',['نَصْرٌ','اللَّهُ'],'rays','/flowchart','visual'),
('9:18.5','SAMPAI BERJUMPA LAGI','إِنْ شَاءَ اللَّهُ','Penutup kajian mulai terdengar',['إِنْ شَاءَ اللَّهُ'],'path','/kinetic-type','visual'),
('9:22.4','DOA UNTUK BERKUMPUL BERSAMA','Penyampai menyebut Rasulullah, ahli Badar, dan orang tercinta','Teks saja; tidak ada figur yang digambar',['رَسُولُ اللَّهِ','أَهْلُ بَدْرٍ','مَنْ نُحِبُّ'],'links','/tree','visual'),
('9:35.5','آمِينَ يَا اللَّهُ','Lafaz doa yang terdengar','Doa penutup mengikuti audio',['آمِينَ'],'book','/poetry','visual'),
('9:36.2','آمِينَ يَا رَبَّ الْعَالَمِينَ','Lafaz doa yang terdengar','Doa penutup mengikuti audio',['آمِينَ','رَبُّ الْعَالَمِينَ'],'orbit','/quote','visual'),
('9:53.0','وَالسَّلَامُ عَلَيْكُمْ','Salam penutup sebagaimana terdengar','Lafaz salam mengikuti audio',['وَرَحْمَةُ اللَّهِ','وَبَرَكَاتُهُ'],'seal','/teaser','outro'),
]

# Fix one malformed tuple introduced intentionally as a visual description field.
clean = []
for r in rows:
    if len(r) == 9 and isinstance(r[4], list):
        # tuple: time, head, copy, sub, items, shape, code, mode
        pass
    elif len(r) == 9 and isinstance(r[4], str) and isinstance(r[5], str):
        # legacy accidentally emitted one extra string in the camel-example row
        r = (r[0], r[1], r[2], r[3], [r[4], r[5]], r[6], r[7], r[8])
    if len(r) != 8:
        raise ValueError(f'Beat tuple length {len(r)}: {r[:3]}')
    t, head, copy, sub, items, shape, code, mode = r
    b = {'t': sec(t), 'head': head, 'copy': copy, 'sub': sub, 'items': items, 'shape': shape, 'code': code}
    if mode == 'intro': b['mode'] = 'intro'
    elif mode == 'verse':
        b.update({'mode':'verse','ref':'QS 8:1','ar':'يَسْـَٔلُونَكَ عَنِ ٱلْأَنفَالِۖ قُلِ ٱلْأَنفَالُ لِلَّهِ وَٱلرَّسُولِۖ فَٱتَّقُواْ ٱللَّهَ وَأَصْلِحُواْ ذَاتَ بَيْنِكُمۡۖ وَأَطِيعُواْ ٱللَّهَ وَرَسُولَهُۥٓ إِن كُنتُم مُّؤْمِنِينَ','arDur':11.8,'fs':39})
    elif mode == 'source': b['mode'] = 'source'
    elif mode == 'outro': b['mode'] = 'outro'
    clean.append(b)

# Pilih kode visual dari label yang disepakati; komposisi mengikuti isi beat.
recode={'/chart':'/bar-chart','/mosaic':'/layers','/cycle':'/flowchart','/diagram':'/blueprint','/contrast':'/versus','/poetry':'/quote','/orbit':'/mindmap','/tree':'/flowchart'}
for b in clean:
    b['code']=recode.get(b['code'],b['code'])
    if isinstance(b.get('items'), str):
        b['items']=[b['items']]
shape_alias={}
for b in clean:
    b['shape']=shape_alias.get(b['shape'],b['shape'])
special_shapes={233.6:'duel',282.9:'tent',315.5:'soil',322.7:'scatter',426.0:'division'}
for b in clean:
    if b['t'] in special_shapes: b['shape']=special_shapes[b['t']]
    if b['t']==444.1:
        b['copy']='Penceramah menyebut sebuah hadis'
        b['sub']='Rujukan hadis yang disebut penceramah'

def extra_codes(b):
    text=' '.join(str(b.get(k,'')) for k in ('head','copy','sub','items')).lower()
    if b.get('mode') == 'source':
        candidates=['/citation','/checklist']
    elif b.get('mode') == 'verse' or 'ayat' in text or 'qs 8:' in text:
        candidates=['/citation','/callout']
    elif any(x in text for x in ('duel','satu lawan satu','utbah','syaibah','ansar','hamzah','ali bin','ubaydah','ubaydah')):
        candidates=['/versus','/split-screen']
    elif any(x in text for x in ('doa','berdoa','amin','آمِينَ','يَا رَبِّ')):
        candidates=['/poetry','/iceberg']
    elif any(x in text for x in ('tanah','lempar','mata','telinga','mulut','hidung')):
        candidates=['/blueprint','/callout']
    elif any(x in text for x in ('tawanan','tewas','gugur','wafat','syuhada')):
        candidates=['/timeline','/infographic']
    elif any(x in text for x in ('pasukan','kuda','unta','313','1000','1.000','jumlah','perlengkapan')):
        candidates=['/bar-chart','/infographic']
    elif any(x in text for x in ('harta','ghanimah','pembagian','pembagi','yatim','fakir','miskin','hak')):
        candidates=['/decision-matrix','/flowchart']
    elif any(x in text for x in ('cinta','dicintai','bersama yang','kasih')):
        candidates=['/mindmap','/venn']
    elif any(x in text for x in ('takabur','kesombongan','riya','sombong')):
        candidates=['/iceberg','/spectrum']
    elif any(x in text for x in ('badar','mekah','madinah','quraisy')):
        candidates=['/timeline','/citation']
    else:
        candidates=['/balance','/roadmap']
    out=[]
    for code in candidates+['/flowchart','/timeline','/callout','/citation','/infographic','/badge','/quote','/checklist']:
        if code != b['code'] and code not in out:
            out.append(code)
        if len(out)==2: break
    if len(out)!=2: raise ValueError(f"Tidak cukup kode pendamping untuk {b['head']}")
    return out

code_shapes={
    '/balance':'balance','/bar-chart':'bar','/badge':'badge','/blueprint':'path',
    '/callout':'callout','/checklist':'check','/citation':'book','/decision-matrix':'decision',
    '/exploded-view':'layers','/flowchart':'flowchart','/iceberg':'iceberg','/infographic':'measure',
    '/kinetic-type':'quote','/layers':'layers','/mindmap':'orbit','/night-timeline':'timeline',
    '/poetry':'quote','/quote':'quote','/roadmap':'path','/scripture':'book','/search':'ledger',
    '/shield':'badge','/spectrum':'split','/split-screen':'split','/teaser':'question',
    '/timeline':'timeline','/versus':'versus','/venn':'links','/dossier':'ledger'
}
shape_alternates={
    '/balance':['versus','links','check'],'/bar-chart':['timeline','badge','flowchart'],
    '/badge':['check','shield','question'],'/blueprint':['flowchart','timeline','path'],
    '/callout':['question','speech','quote'],'/checklist':['cards','tree','check'],
    '/citation':['ledger','timeline','book'],'/decision-matrix':['flowchart','balance','check'],
    '/exploded-view':['mosaic','division','layers'],'/flowchart':['decision','path','timeline'],
    '/iceberg':['threshold','layers','tree'],'/infographic':['bar','timeline','badge'],
    '/kinetic-type':['speech','cards','quote'],'/layers':['mosaic','tree','division'],
    '/mindmap':['tree','links','orbit'],'/night-timeline':['night-sky','path','timeline'],
    '/poetry':['cards','book','quote'],'/quote':['cards','speech','book'],
    '/roadmap':['path','ladder','flowchart'],'/scripture':['book','ledger','quote'],
    '/search':['ledger','book','question'],'/shield':['check','badge','threshold'],
    '/spectrum':['split','versus','balance'],'/split-screen':['versus','balance','links'],
    '/teaser':['question','orbit','quote'],'/timeline':['night-sky','path','ladder'],
    '/versus':['split','balance','flowchart'],'/venn':['links','balance','split'],
    '/dossier':['ledger','book','cards']
}
def support_shapes(b, extras):
    used={b['shape']}
    result=[]
    generic=['timeline','flowchart','badge','quote','path','links','check','bar','decision','tree']
    for code in extras:
        options=[code_shapes[code],*shape_alternates.get(code,[]),*generic]
        shape=next((s for s in options if s not in used),None)
        if shape is None: raise ValueError(f"Tidak ada motif SVG berbeda untuk {b['head']} / {code}")
        used.add(shape); result.append(shape)
    return result
for b in clean:
    extras=extra_codes(b)
    b['codes']=[b['code'],*extras]
    b['supportShapes']=support_shapes(b,extras)
    if len(b['codes'])!=3: raise ValueError(f"Beat harus memiliki tiga kode: {b['head']}")

# Check monotonically increasing times and audio coverage.
assert clean[0]['t'] == 0.2 and len(clean) >= 90, (clean[0]['t'], len(clean))
assert all(clean[i]['t'] < clean[i+1]['t'] for i in range(len(clean)-1))
assert clean[-1]['t'] < 597.211429

# Reuse vetted Ep34 vector primitives and adjust the episode-specific source panel.
text = TEMPLATE.read_text(encoding='utf-8')
text = text.split('const RAW=[', 1)[0]
text = text.replace('function diagram(t0,t1,kind){','function diagram(t0,t1,kind,mini=null){',1)
draw_tail='const keep=SFX.length;const n=sv(t0,t1,s,fullW,1920,1080,.85);SFX.length=keep;return n;'
draw_repl='if(mini){const [mx,my,ms]=mini;s=`<g transform="translate(${mx} ${my}) scale(${ms}) translate(-960 -720)">${s}</g>`;}'+draw_tail
if draw_tail not in text: raise ValueError('Diagram SVG insertion point not found in Ep34 template')
text = text.replace(draw_tail,draw_repl,1)
old_content="function contentBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:290px;top:383px;width:1340px;min-height:60px',{fs:b.fs||38,color:b.color||W});if(b.sub)lineAt(b.sub,b.t+.7,b.z,'left:360px;top:482px;width:1200px;min-height:48px',{fs:b.subFs||25,color:YL,weight:650});diagram(b.t+.1,b.z,b.shape||'orbit');if(b.items&&b.items.length)cards(b.items,b.t+.42,b.z,{top:825,height:124,width:1500,left:210});if(b.ref)chip(b.ref,b.t+.65,'left:815px;top:972px',b.z,'#7a5a12');}"
new_content="function contentBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:290px;top:383px;width:1340px;min-height:60px',{fs:b.fs||38,color:b.color||W});if(b.sub)lineAt(b.sub,b.t+.7,b.z,'left:360px;top:482px;width:1200px;min-height:48px',{fs:b.subFs||25,color:YL,weight:650});diagram(b.t+.1,b.z,b.shape||'orbit');(b.supportShapes||[]).slice(0,2).forEach((kind,i)=>{const at=b.t+.34+i*.18;diagram(at,b.z,kind,i===0?[405,710,.28]:[1515,710,.28]);sfx(at,'draw',.35);});if(b.items&&b.items.length)cards(b.items,b.t+.42,b.z,{top:825,height:124,width:1500,left:210});if(b.ref)chip(b.ref,b.t+.65,'left:815px;top:972px',b.z,'#7a5a12');}"
if old_content not in text: raise ValueError('contentBeat template did not match expected version')
text = text.replace(old_content,new_content,1)
text = text.replace('TOTAL34', 'TOTAL35')
text = text.replace('TIMBANGAN AMAL', 'KISAH PERANG BADAR')
text = text.replace('EPISODE 34', 'EPISODE 35')
text = text.replace('SURAH AL-A‘RĀF', 'SURAH AL-ANFAL')
text = text.replace('TOTAL35=599.902041', 'TOTAL35=597.211429')
text = text.replace('QS 7:8–9', 'QS 8:1')
text = text.replace('EP34 · KISAH PERANG BADAR · QS AL-A‘RĀF 7:8–9 & 7:199', 'EP35 · KISAH PERANG BADAR · QS AL-ANFAL 8:1 & 8:17')
# Route Ep35 semantic motif names to the vetted SVG drawing primitives.
text = text.replace("case 'branch':", "case 'decision': case 'branch':")
text = text.replace("case 'measure':", "case 'bar': case 'measure':")
text = text.replace("case 'bracket':", "case 'split': case 'bracket':")
text = text.replace("case 'ledger':", "case 'dossier': case 'ledger':")
text = text.replace("case 'speech':", "case 'callout': case 'speech':")
text = text.replace("case 'seal':", "case 'check': case 'seal':")
text = text.replace("case 'orbit':", "case 'heart': case 'cards': case 'orbit':")
motifs = r""" case 'duel': s+=lineSvg(630,700,860,700,W,4,.1)+lineSvg(860,700,930,735,YL,4,.35)+lineSvg(1290,700,1060,700,W,4,.55)+lineSvg(1060,700,990,735,YL,4,.75)+lineSvg(936,715,984,763,YL,4,.95)+lineSvg(984,715,936,763,W,4,1.1)+circ(650,700,14,W,.2,3)+circ(1270,700,14,YL,.6,3);break;
 case 'division': s+=rect(825,600,270,72,YL,.1,3)+lineSvg(960,672,960,722,W,.25,3)+lineSvg(650,722,1270,722,W,.4,3)+[650,855,1065,1270].map((x,i)=>lineSvg(x,722,x,765,i%2?YL:W,.55+i*.08,3)+rect(x-55,765,110,62,i%2?YL:W,.75+i*.08,3)).join('');break;
 case 'tent': s+=`<path d="M620 820 L960 585 L1300 820 Z" fill="none" stroke="${YL}" stroke-width="5" data-d="1400"/><path d="M840 820 L960 680 L1080 820" fill="none" stroke="${W}" stroke-width="4" data-d="430"/>`+lineSvg(600,830,1320,830,W,3,.3)+lineSvg(960,585,960,680,YL,3,.5);break;
 case 'layers': s+=rect(750,600,420,86,YL,.1,4)+rect(690,690,540,86,W,.35,4)+rect(630,780,660,86,YL,.6,4)+lineSvg(810,642,1110,642,W,.75,3)+lineSvg(770,732,1150,732,YL,.9,3)+lineSvg(710,822,1210,822,W,1.05,3);break;
 case 'mosaic': s+=Array.from({length:6},(_,i)=>rect(610+(i%3)*240,635+Math.floor(i/3)*105,190,78,i%2?YL:W,.15+i*.12,3)).join('');break;
 case 'versus': s+=rect(585,655,320,170,W,.1,4)+rect(1015,655,320,170,YL,.35,4)+lineSvg(905,740,1015,740,YL,.6,5)+lineSvg(960,620,960,860,W,.85,2);break;
 case 'timeline': s+=lineSvg(550,735,1370,735,W,4,.1)+[600,790,960,1130,1320].map((x,i)=>circ(x,735,i===2?19:13,i%2?YL:W,.35+i*.13,3)+lineSvg(x,735,x,665+(i%2)*42,i%2?YL:W,.5+i*.1,2)).join('');break;
 case 'ladder': s+=lineSvg(810,600,810,850,W,5,.1)+lineSvg(1110,600,1110,850,YL,5,.3)+[0,1,2,3,4].map(i=>lineSvg(810,625+i*52,1110,625+i*52,i%2?W:YL,.5+i*.12,4)).join('');break;
 case 'badge': s+=circ(960,720,146,YL,.15,5)+circ(960,720,116,W,.35,3)+lineSvg(895,720,945,768,YL,.55,6)+lineSvg(945,768,1035,660,W,.75,6)+[0,1,2,3].map(i=>lineSvg(830+i*86,865,790+i*114,920,i%2?W:YL,.95+i*.1,3)).join('');break;
 case 'quote': s+=rect(655,630,610,185,W,.1,3)+circ(730,695,9,YL,.25,0)+circ(760,695,9,YL,.4,0)+lineSvg(805,680,1140,680,W,.55,3)+lineSvg(805,730,1080,730,YL,.7,3)+lineSvg(805,780,1160,780,W,.85,3);break;
 case 'flowchart': s+=rect(860,610,200,66,YL,.1,3)+lineSvg(960,676,960,720,W,.3,3)+lineSvg(700,720,1220,720,W,.45,3)+[700,960,1220].map((x,i)=>lineSvg(x,720,x,770,i%2?YL:W,.6+i*.1,3)+circ(x,800,27,i%2?YL:W,.8+i*.1,3)).join('');break;
 case 'tree': s+=lineSvg(960,820,960,685,YL,.1,5)+lineSvg(960,685,720,610,W,.35,4)+lineSvg(960,685,1200,610,W,.5,4)+lineSvg(960,685,960,580,YL,.65,4)+[720,960,1200].map((x,i)=>circ(x,i===1?580:610,24,i%2?YL:W,.8+i*.13,3)).join('')+circ(960,825,19,YL,1.1,3);break;
 case 'iceberg': s+=`<path d="M790 710 L960 580 L1130 710 L1300 760 L1180 840 L740 840 L620 760Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1600"/>`+lineSvg(600,735,1320,735,W,.3,4)+lineSvg(700,765,1220,765,W,.5,2);break;
 case 'night-sky': {const pts=[[690,680],[790,610],[870,760],[960,650],[1070,570],[1145,745],[1260,650]];s+=pts.slice(0,-1).map((p,i)=>lineSvg(p[0],p[1],pts[i+1][0],pts[i+1][1],i%2?YL:W,.1+i*.1,2)).join('')+pts.map((p,i)=>dot(p[0],p[1],i===3?11:7,i%2?YL:W,.8+i*.1)).join('');break;}
 case 'cards': s+=rect(740,610,390,210,YL,.1,4)+rect(780,650,390,210,W,.35,4)+rect(820,690,390,210,YL,.6,4)+lineSvg(870,745,1115,745,W,.8,3)+lineSvg(870,785,1060,785,W,.95,3);break;
"""
motifs += r""" case 'soil': s+=lineSvg(690,812,1230,812,W,.15,3)+[0,1,2,3,4,5,6,7,8,9,10].map((i)=>{const x=750+i*42,y=780-42*Math.abs(Math.sin(i*.67));return dot(x,y,5+(i%3)*2,i%2?YL:W,.3+i*.06)}).join('')+lineSvg(830,842,1090,842,YL,.9,3);break;
 case 'scatter': s+=lineSvg(700,815,960,700,W,.1,3)+lineSvg(960,700,1220,815,YL,.25,3)+Array.from({length:15},(_,i)=>{const x=770+(i*73)%380,y=745+(i*47)%88;return dot(x,y,4+(i%3),i%2?YL:W,.45+i*.04)}).join('')+circ(960,700,12,YL,1.1,3);break;
"""
text = text.replace(" case 'tongue':", motifs + " case 'tongue':")
source_fn = r'''function sourceBeat(b){
 const T={type:1.2,scan:2.8,res:5.0,click:7.0,det:8.0};const keep=SFX.length;
 searchFind(b.t,b.z,{tabTitle:'Pencarian · Al-Anfal',css:'left:210px;top:110px',q:'الأنفال 1 · غنائم بدر · أهل بدر',count:4,pick:2,shelfPick:1,scroll:0,times:T,shelf:[['Al-Qur’an · ayat','القرآن'],['Tafsir · Al-Anfal','التفسير'],['Kitab Al-Bukhari','البخاري'],['Riwayat Badar','بدر'],['Keutamaan cinta','المحبة']],results:[
 {title:'Al-Qur’an · Al-Anfal 8:1',tag:'AYAT',ar:'يَسْأَلُونَكَ عَنِ الْأَنْفَالِ',sub:'Ayat tentang pertanyaan mengenai harta rampasan.'},
 {title:'Al-Tafsir al-Wasit · al-Anfal',tag:'TAFSIR',ar:'الْغَنَائِمُ · غَنَائِمُ بَدْرٍ',sub:'Tafsir menyebut perselisihan pembagian selepas Badar.'},
 {title:'Al-Bukhari · 4274',tag:'BADAR',ar:'اعْمَلُوا مَا شِئْتُمْ فَقَدْ غَفَرْتُ لَكُمْ',sub:'Riwayat tentang Hatib dan peserta Perang Badar.'},
 {title:'Al-Bukhari · 6168',tag:'CINTA',ar:'الْمَرْءُ مَعَ مَنْ أَحَبَّ',sub:'“Seseorang bersama orang yang ia cintai.”'}
 ],det:{title:'CATATAN PEMERIKSAAN',ar:'أَهْلُ بَدْرٍ',rows:[
 ['01 · AYAT','QS Al-Anfal 8:1: pertanyaan tentang al-Anfal, takwa, islah, dan ketaatan.'],
 ['02 · KONTEKS','Al-Tafsir al-Wasit menempatkan pembahasan awal al-Anfal pada ghanimah Badar.'],
 ['03 · RIWAYAT','Al-Bukhari 4274 memuat peristiwa Hatib dan lafaz tentang peserta Badar.'],
 ['04 · REDAKSI','Lafaz “perbuatlah sesukamu, Aku telah mengampuni kalian” berada dalam riwayat tersebut.'],
 ['05 · CINTA','Al-Bukhari 6168: الْمَرْءُ مَعَ مَنْ أَحَبَّ.'],
 ['06 · AYAT LAIN','QS Al-Anfal 8:17 menyebut lemparan dan pertolongan Allah.'],
 ['07 · BATAS CEK','Angka pasukan dan rincian duel belum diperiksa satu per satu.']
 ],quote:'◆ pustaka kitab'}});
 SFX.length=keep;camTour(b.t,b.z,T);
}'''
text = re.sub(r'function sourceBeat\(b\)\{[\s\S]*?\n\}', source_fn, text, count=1)
# Replace the old generic intro/outro compositions with episode-specific visual language.
intro_fn = r'''function introBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:245px;top:360px',b.t+.15,b.z,-2,300);SFX.length=keep;lineAt('KISAH PERANG BADAR',b.t+.35,b.z,'left:650px;top:395px;width:1060px',{fs:72,color:YL,align:'left'});lineAt('SURAH AL-ANFAL · EPISODE 35',b.t+1,b.z,'left:654px;top:500px;width:1000px',{fs:30,color:W,weight:650,align:'left'});cards(['QS 8:1','313 LAWAN ≈1000','AHLI BADAR'],b.t+.8,b.z,{top:680,left:630,width:1080,height:120});}'''
text = re.sub(r'function introBeat\(b\)\{[^\n]*\}', intro_fn, text, count=1)
outro_fn = r'''function outroBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:270px;top:385px',b.t+.12,TOTAL35,-2,220);SFX.length=keep;lineAt('SALAM PENUTUP',b.t+.25,b.z,'left:610px;top:430px;width:1110px',{fs:43,color:YL,align:'left'});lineAt('DOA · BADAR · ORANG YANG DICINTAI',b.t+.55,b.z,'left:615px;top:510px;width:1080px',{fs:24,color:W,weight:650,align:'left'});const k=SFX.length;sub2('left:770px;top:690px',b.t+Math.max(1.1,(b.z-b.t)*.52),TOTAL35);SFX.length=k;}'''
text = re.sub(r'function outroBeat\(b\)\{[^\n]*\}', outro_fn, text, count=1)
# Correct episode-specific ayah card and intro references.
text = text.replace('function verseBeat(b){', 'function verseBeat(b){')
text += '\nconst RAW=' + json.dumps(clean, ensure_ascii=False, separators=(',', ':')) + ';\n'
text += r'''const B=RAW.map((b,i)=>({...b,z:RAW[i+1]?.t??TOTAL35}));
if(Math.abs(B[0].t-.2)>1e-8||Math.abs(B[B.length-1].z-TOTAL35)>.002)throw new Error('Storyboard Ep35 tidak menutup durasi audio.');
for(let i=1;i<B.length;i++)if(Math.abs(B[i].t-B[i-1].z)>.002)throw new Error(`Celah/overlap beat ${i}: ${B[i-1].z} != ${B[i].t}`);
function addCardSfx(b,t0){if(!b.items?.length)return;const step=Math.min(2,Math.max(.72,(b.z-t0)/(b.items.length+1)));b.items.forEach((_,i)=>sfx(t0+.12+i*step,'click',.3));}
function scheduleBeatSfx(b){
 if(b.mode==='source'){sfx(b.t+.2,'click',.7);sfx(b.t+2.8,'draw',.6);sfx(b.t+5.0,'beep',.35);sfx(b.t+7.0,'click',.9);sfx(b.t+8.0,'paper',.6);return;}
 if(b.mode==='verse'){sfx(b.t+.12,'paper',.55);sfx(b.t+.35,'click',.3);sfx(b.t+.46,'mark',.45);for(let i=1;i<=3;i++)sfx(b.t+.46+(b.arDur||3.4)*i/4,'tick',.3);return;}
 if(b.mode==='intro'){sfx(b.t+.15,'paper',.6);sfx(b.t+.35,'mark',.35);addCardSfx(b,b.t+.8);return;}
 if(b.mode==='outro'){sfx(b.t+.12,'paper',.55);sfx(b.t+.25,'mark',.35);return;}
 if(b.shape)sfx(b.t+.1,'draw',.55);if(b.copy)sfx(b.t+.24,'mark',.3);addCardSfx(b,b.t+.42);
}
B.forEach(scheduleBeatSfx);
const TAGS=B.map((b,i)=>{codeTag(b.t,b.z,i+1,b.codes||[b.code||'/diagram']);});
function renderBeat(b){scene(b.t,b.z,{cut:'none'});if(b.mode==='intro'){introBeat(b);return;}if(b.mode==='outro'){outroBeat(b);return;}if(b.mode==='verse'){verseBeat(b);return;}if(b.mode==='source'){sourceBeat(b);return;}contentBeat(b);}
B.forEach(renderBeat);
'''
(ROOT/'ep35.js').write_text(text,encoding='utf-8')

# Update time, title, script references in the copied engine HTML.
engine=(ROOT/'engine.js').read_text().replace('const TOTAL = 599.902041;','const TOTAL = 597.211429;')
(ROOT/'engine.js').write_text(engine)
html=(ROOT/'index.html').read_text()
html=html.replace('FILE 34 · TIMBANGAN AMAL','FILE 35 · PERANG BADAR')
html=html.replace('episode 34','episode 35').replace('Episode 34','Episode 35')
html=html.replace('src="ep34.js"','src="ep35.js"').replace('src="ref34.js"','src="ref35.js"')
(ROOT/'index.html').write_text(html)

unique_codes={code for b in clean for code in b['codes']}
print(f'Generated ep35.js with {len(clean)} beats; duration 597.211429s; {len(unique_codes)} visual-code labels; three codes per beat.')
