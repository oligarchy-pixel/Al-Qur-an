"""Naskah narasi bahasa Melayu (Malaysia) untuk video 05, 06 dan 08, beserta slot waktunya."""
SAW = "sallallahu alaihi wasallam"

# ---------- 08 Salamah bin al-Akwa' (slot mengikut SUBS dalam salamah_short.py) ----------
V08 = [
    (0.3, 4.8, "Seorang lelaki, menentang perompak berkuda."),
    (5.4, 11.0, "Kisah Salamah bin al-Akwa', radhiallahu anhu. Pelari dari Dzi Qarad."),
    (11.6, 20.0, "Menjelang subuh, Salamah bin al-Akwa' keluar menuju al-Ghabah, di pinggir kota Madinah."),
    (20.4, 23.3, "Seorang pembantu datang tergesa-gesa membawa berita:"),
    (23.4, 29.0, f"Unta-unta Rasulullah {SAW} telah dirampas oleh kabilah Ghatafan!"),
    (29.4, 37.8, "Perompak berkuda menggiring unta-unta itu jauh dari Madinah."),
    (38.4, 41.6, "Salamah naik ke atas bukit dan berseru tiga kali:"),
    (41.8, 47.6, "Ya Sabahah! Seruannya kedengaran hingga ke seluruh Madinah."),
    (48.4, 53.8, "Lalu dia mengejar mereka seorang diri, berlari tanpa kuda."),
    (54.0, 61.8, "Akulah putera al-Akwa'! Hari ini hari binasanya orang-orang yang tercela."),
    (62.4, 70.0, "Dia seorang pemanah yang tepat. Panah demi panah membuatkan perompak kelam-kabut."),
    (76.4, 85.8, "Setiap kali ada penunggang yang berpatah balik mengejarnya, dia berlindung di sebalik pokok lalu memanah."),
    (86.4, 90.2, "Satu demi satu, unta-unta itu berjaya dirampas kembali."),
    (90.4, 95.0, "Untuk lari lebih pantas, mereka membuang lebih tiga puluh jubah dan tiga puluh lembing."),
    (95.2, 99.8, "Salamah menandakan semuanya dengan timbunan batu."),
    (100.4, 111.8, "Di sebuah celah gunung yang sempit, dia naik ke atas dan menghujani mereka dengan batu."),
    (112.4, 115.8, "Pasukan berkuda kaum muslimin pun tiba:"),
    (115.9, 123.8, "al-Akhram al-Asadi, Abu Qatadah, dan al-Miqdad bin al-Aswad, radhiallahu anhum."),
    (124.4, 129.6, "Menjelang matahari terbenam, perompak tiba di mata air Dzi Qarad untuk minum."),
    (129.8, 135.8, "Salamah terus mengusir mereka, hingga tiada setitis pun sempat mereka minum."),
    (136.4, 139.8, f"Rasulullah {SAW} bersabda:"),
    (140.0, 145.8, "Pasukan berkuda terbaik kita hari ini ialah Abu Qatadah, dan pejalan kaki terbaik kita ialah Salamah."),
    (146.0, 151.8, "Baginda memberinya dua bahagian sekaligus: bahagian penunggang kuda dan bahagian pejalan kaki."),
    (152.4, 155.8, "Keberanian, kepantasan dan keikhlasan seorang sahabat."),
    (156.0, 160.0, "Ikuti alurziyadahku untuk kisah sahabat seterusnya."),
]

# ---------- 05 Nama-nama malaikat ----------
# (nama, tugas ringkas) mengikut susunan ANGELS dalam render.py 05
ANGELS_MS = [
    ("Jibril.", "Menyampaikan wahyu kepada para nabi dan rasul."),
    ("Mikail.", "Mengatur rezeki makhluk dan menurunkan hujan."),
    ("Israfil.", "Meniup sangkakala pada hari kiamat."),
    ("Izrail.", "Mencabut nyawa apabila tiba ajalnya."),
    ("Munkar.", "Menyoal manusia di alam kubur."),
    ("Nakir.", "Menyoal manusia di alam kubur bersama Munkar."),
    ("Raqib.", "Mencatat amal kebaikan manusia."),
    ("Atid.", "Mencatat amal buruk manusia."),
    ("Malik.", "Menjaga pintu neraka."),
    ("Ridwan.", "Menjaga pintu syurga."),
    ("Kiraman Katibin.", "Para pencatat mulia seluruh amalan manusia."),
    ("Zabaniyah.", "Para malaikat penyeksa di dalam neraka."),
    ("Harut dan Marut.", "Diturunkan di Babil sebagai ujian bagi manusia."),
    ("Darda'il.", "Mencari hamba yang berdoa dan bertaubat."),
    ("Hamalatul Arasy.", "Para pemikul Arasy Allah."),
    ("Hafazah.", "Menjaga manusia, siang dan malam."),
    ("Jundullah.", "Bala tentera Allah yang membantu orang beriman."),
    ("Malaikat Rahim.", "Meniupkan roh dan mencatat takdir janin."),
    ("Haffun.", "Mengelilingi Arasy sambil bertasbih."),
    ("Khazanah.", "Para penjaga syurga dan neraka."),
]
V05_INTRO = "Kenali nama-nama malaikat dan tugas mereka. Beriman kepada malaikat ialah rukun iman yang kedua."
V05_OUTRO = "Simpan dan kongsikan sebagai peringatan. Ikuti alurziyadahku untuk peringatan harian."

# ---------- 06 Silsilah ----------
V06_HOOK = f"Inilah salasilah nasab Baginda Rasulullah {SAW}, hingga kepada Nabi Adam alaihissalam."
V06_FAM = ("Ayahanda baginda, Abdullah bin Abdul Muttalib. Bonda baginda, Aminah binti Wahb. "
           "Datuk baginda, Abdul Muttalib dan Wahb bin Abdu Manaf.")
# teks bagi setiap nama, mengikut susunan ITEMS dalam render.py 06
ITEMS_MS = [
    f"Baginda Rasulullah {SAW}, Muhammad bin Abdullah.",
    "Abdullah, ayahanda baginda.", "Abdul Muttalib.", "Hasyim.", "Abdu Manaf.", "Qusai.", "Kilab.", "Murrah.", "Ka'ab.", "Lu'ai.",
    "Ghalib.", "Fihr, digelar Quraisy.", "Malik.", "An-Nadhr.", "Kinanah.", "Khuzaimah.", "Mudrikah.", "Ilyas.", "Mudhar.", "Nizar.",
    "Ma'ad.", "Adnan. Nasab hingga Adnan disepakati para ulama.",
    "Udd.", "Muqawwam.", "Nahur.", "Tairah.", "Ya'rub.", "Yasyjub.", "Nabit.",
    "Nabi Ismail alaihissalam.", "Nabi Ibrahim alaihissalam, Khalilullah.",
    "Tarah, dikenali juga sebagai Azar.", "Nahur.", "Sarug.", "Ra'u.", "Falij.", "Abir, Nabi Hud alaihissalam.", "Syalih.",
    "Arfakhsyad.", "Sam.", "Nabi Nuh alaihissalam.", "Lamik.", "Matusyalakh.", "Nabi Idris alaihissalam.", "Yarid.", "Mahlail.",
    "Qainan.", "Anusy.", "Nabi Syith alaihissalam.", "Nabi Adam alaihissalam, bapa seluruh umat manusia.",
]
V06_OUTRO = "Simpan dan kongsikan sebagai peringatan. Ikuti alurziyadahku."
