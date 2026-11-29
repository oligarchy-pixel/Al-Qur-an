// =====================================================================
// EP29 · MENGENAL AL-QUR'AN · QS AL-MA'IDAH 112–115
// Audio pengguna dipertahankan utuh. Visual 2D abstrak; tanpa menggambar
// Allah, Nabi, Hawariyyun, malaikat, Sahabat, atau individu lain.
const W = '#ffffff', YL = Y, CREAM = '#f7f2e7';
const fullW = 'left:0;top:0';
const line = (t0, t1, css, text, o = {}) => kin(
  node('', css + `;font:${o.w || 760} ${o.fs || 42}px Inter;color:${o.c || W};line-height:${o.lh || 1.25};text-align:${o.align || 'left'}`),
  text, t0, { iv: o.iv || .03, marks: o.m || [], t1 }
);
const card = (html, css, t0, t1, kind = 'up', sound = 'click') => {
  const n = node(html, css, 'dimmable'); show(n, t0, kind, t1); sfx(t0, sound, .48); return n;
};
const tile = (title, body, color = YL, w = 440, fs = 31) =>
  `<div style="width:${w}px;min-height:152px;border:3px solid ${color};border-radius:12px;padding:20px 23px;background:rgba(8,13,29,.96)"><div class="mono" style="font-size:16px;color:${color};letter-spacing:.1em">${title}</div><div style="font:800 ${fs}px Inter;color:#fff;margin-top:12px;line-height:1.18">${body}</div></div>`;
const arabic = (text, css, t0, dur, t1, marks = []) => arw(
  node(text, css + ';font-family:Amiri,serif;direction:rtl;unicode-bidi:isolate'), t0, dur, { t1, marks }
);
const halo = (cx, cy, r, col = YL, delay = 0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${col}" stroke-width="3" data-d="${Math.ceil(2*Math.PI*r)}" data-del="${delay}"/>`;
const dot = (cx, cy, r = 8, col = YL, delay = 0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" data-f="${delay}"/>`;
const frame = (t0, t1, title, footer) => {
  label(title, t0 + .05, 'left:160px;top:278px', t1);
  if (footer) chip(footer, t0 + .18, 'left:160px;top:900px', t1, YL);
};
const route = (pts, col = YL) => LN(pts, {s:col,sw:4,del:.25});

// 01 · identitas seri dan topik
scene(0,6.9,{cut:'none'});
label('MENGENAL AL-QUR’AN · EPISODE 29',.15,'left:160px;top:278px',6.9);
seg('SURAH AL-MA’IDAH',.42,'left:160px;top:382px;width:1180px',{size:82,iv:.04});
seg('KISAH TALAM DARI LANGIT',1.7,'left:160px;top:490px;width:1420px',{size:54,iv:.035,color:YL});
chip('AYAT 112–115 · AL-QUR’AN',3.2,'left:165px;top:640px',6.9,YL);
sv(.25,6.9,DEFS+halo(1510,560,110,YL,.1)+halo(1510,560,175,W,.8)+route([[1300,560],[1370,560],[1440,560],[1510,560],[1580,560],[1650,560]],YL),fullW,1920,1080,.8);

// 02 · pembukaan
scene(6.9,14.0,{cut:'clean'});
frame(6.9,14.0,'PEMBUKAAN','MELANJUTKAN PEMBAHASAN SURAH-SURAH');
line(7.1,14.0,'left:260px;top:420px;width:1400px;text-align:center','Pembahasan kembali berlanjut pada surah-surah di dalam Al-Qur’an.',{fs:42,m:[10.4]});
sv(7.2,14.0,DEFS+route([[450,690],[740,690],[960,690],[1180,690],[1470,690]],W)+[0,1,2,3,4].map(i=>dot(450+i*255,690,8,i===2?YL:W,.3+i*.3)).join(''),fullW,1920,1080,.7);

// 03 · surah kelima
scene(14.0,19.9,{cut:'none'});
frame(14.0,19.9,'URUTAN SURAH','NOMOR 05');
sv(14.15,19.9,DEFS+BOX(660,410,600,220,{s:YL,sw:5})+T(960,555,'٠٥',{f:.2,fs:90,c:YL,ff:'Amiri'})+T(960,720,'SURAH KE-5',{f:1.2,fs:30,c:W}),fullW,1920,1080,.8);

// 04 · Madaniyah, 120 ayat
scene(19.9,26.2,{cut:'clean'});
frame(19.9,26.2,'مَدَنِيَّةٌ · ١٢٠ آيَةً','MADANIYAH · 120 AYAT');
sv(20.05,26.2,DEFS+BOX(450,425,1020,210,{s:YL,sw:4})+T(710,520,'مَدَنِيَّةٌ',{f:.3,fs:49,c:YL,ff:'Amiri'})+T(710,582,'SETELAH HIJRAH',{f:1.1,fs:20,c:W})+route([[960,530],[1080,530]],W)+T(1230,555,'١٢٠',{f:1.3,fs:68,c:YL,ff:'Amiri'})+T(1230,620,'AYAT',{f:2.0,fs:20,c:W}),fullW,1920,1080,.8);

// 05 · arti kata dan konteks hidangan
scene(26.2,38.9,{cut:'none'});
frame(26.2,38.9,'الْمَائِدَةُ · TALAM','HIDANGAN · BUAH · LAUK · SAYUR');
sv(26.35,38.9,DEFS+BOX(550,420,820,175,{s:YL,sw:4})+T(960,535,'الْمَائِدَةُ',{f:.3,fs:63,c:YL,ff:'Amiri'})+
  route([[510,700],[730,700],[960,700],[1190,700],[1410,700]],W)+[0,1,2,3,4].map(i=>dot(510+i*225,700,9,i===2?YL:W,.5+i*.3)).join('')+
  T(960,820,'TALAM BERISI MAKANAN',{f:1.7,fs:28,c:W}),fullW,1920,1080,.8);

// 06 · ayat 112–115 menjadi sebab penamaan
scene(38.9,50.8,{cut:'clean'});
frame(38.9,50.8,'MENGAPA DINAMAI AL-MA’IDAH?','KISAH PADA AYAT 112–115');
line(39.1,50.8,'left:300px;top:395px;width:1320px;text-align:center','Kisah talam disebut dalam rangkaian ayat 112 sampai 115.',{fs:43,m:[44.5]});
steps(['١١٢','١١٣','١١٤','١١٥'],40.3,1.1,'left:510px;top:620px',50.8);

// 07 · isti'adhah
scene(50.8,53.2,{cut:'none'});
frame(50.8,53.2,'اسْتِعَاذَةٌ','MEMULAI BACAAN AYAT');
arabic('أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ','left:260px;top:430px;width:1400px;text-align:center;font-size:55px;color:#fff',50.9,1.7,53.2,[51.9]);

// 08 · QS 5:112 dibaca
scene(53.2,63.6,{cut:'clean'});
frame(53.2,63.6,'QS AL-MA’IDAH · AYAT 112','TEKS AYAT');
paper(53.3,'left:220px;top:380px;width:1480px;height:420px;padding:28px','<div class="hd">إِذْ قَالَ الْحَوَارِيُّونَ يَا عِيسَى ابْنَ مَرْيَمَ</div>',63.6);
arabic('إِذْ قَالَ الْحَوَارِيُّونَ يَا عِيسَى ابْنَ مَرْيَمَ هَلْ يَسْتَطِيعُ رَبُّكَ أَنْ يُنَزِّلَ عَلَيْنَا مَائِدَةً مِنَ السَّمَاءِ قَالَ اتَّقُوا اللَّهَ إِنْ كُنْتُمْ مُؤْمِنِينَ','left:280px;top:470px;width:1360px;text-align:center;font-size:42px;line-height:1.8;color:#151515',53.5,8.6,63.6,[57.8]);

// 09 · penjelasan awal ayat dan panggilan
scene(63.6,69.9,{cut:'none'});
frame(63.6,69.9,'يَا عِيسَى ابْنَ مَرْيَمَ','“WAHAI ISA, PUTRA MARYAM”');
line(63.8,69.9,'left:330px;top:405px;width:1260px;text-align:center','Para pengikut Nabi Isa memanggil beliau dengan sebutan “Wahai Isa, putra Maryam.”',{fs:39,m:[67.2]});
arabic('يَا عِيسَى ابْنَ مَرْيَمَ','left:480px;top:655px;width:960px;text-align:center;font-size:52px;color:#fff',64.0,1.5,69.9);

// 10 · perbandingan kedudukan yang diucapkan penyampai
scene(69.9,79.0,{cut:'clean'});
frame(69.9,79.0,'PENJELASAN PENYAMPAI','UCAPAN AUDIO');
line(70.1,79.0,'left:330px;top:460px;width:1260px;text-align:center','Nabi Isa berada di bawah kedudukan Nabi Muhammad ﷺ, menurut penyampai.',{fs:35,m:[72.1]});

// 11 · Allah tidak menegur panggilan «ya Isa»
scene(79.0,90.7,{cut:'none'});
frame(79.0,90.7,'PANGGILAN “يَا عِيسَى”','PENJELASAN PENYAMPAI');
sv(79.15,90.7,DEFS+halo(960,560,115,YL,.1)+T(960,580,'يَا عِيسَى',{f:.5,fs:60,c:YL,ff:'Amiri'})+T(960,730,'TIDAK DITEGUR · MENURUT AUDIO',{f:1.4,fs:22,c:W}),fullW,1920,1080,.7);

// 12 · analogi kesopanan lalu contoh panggilan «ya Muhammad»
scene(90.7,104.4,{cut:'clean'});
frame(90.7,104.4,'ANALOGI → CONTOH DALAM CERAMAH','ADAB MEMANGGIL RASULULLAH ﷺ');
line(90.9,94.4,'left:300px;top:390px;width:1320px;text-align:center','Kalau bahasa kita, seperti tidak sopan',{fs:38,m:[91.7]});
line(90.9,94.4,'left:300px;top:475px;width:1320px;text-align:center','memanggil nama secara langsung.',{fs:38,m:[92.7]});
sv(91.1,104.4,DEFS+route([[490,775],[730,775],[960,775],[1190,775],[1430,775]],W)+halo(960,775,95,YL,.7),fullW,1920,1080,.8);
arabic('يَا مُحَمَّدُ','left:560px;top:420px;width:800px;text-align:center;font-size:70px;color:#fff',94.5,1.1,104.4);
line(94.5,104.4,'left:350px;top:610px;width:1220px;text-align:center','Sahabat memanggil Rasulullah “يَا مُحَمَّد”.',{fs:38,m:[97.0]});

// 13 · ayat dan terjemahan yang diucapkan
scene(104.4,117.4,{cut:'none'});
frame(104.4,117.4,'QS AN-NUR · 24:63','TERJEMAHAN YANG DIUCAPKAN');
line(104.6,117.4,'left:300px;top:400px;width:1320px;text-align:center','Allah menurunkan ayat tentang adab memanggil Rasulullah.',{fs:38,m:[105.4]});
line(107.0,117.4,'left:300px;top:550px;width:1320px;text-align:center','“Jangan kalian berani memanggil Rasulullah',{fs:36,m:[108.0]});
line(107.0,117.4,'left:300px;top:630px;width:1320px;text-align:center','di antara kalian seperti kalian memanggil sebagian kalian.”',{fs:36,m:[110.6,114.0]});

// 14 · larangan memanggil Rasul dengan nama langsung
scene(117.4,129.7,{cut:'clean'});
frame(117.4,129.7,'JANGAN MEMANGGIL “يَا مُحَمَّد”','UCAPAN PENYAMPAI · QS 24:63');
arabic('يَا مُحَمَّدُ','left:560px;top:440px;width:800px;text-align:center;font-size:68px;color:#fff',117.6,1.2,129.7);
sv(117.75,129.7,DEFS+BOX(505,390,910,190,{s:W,sw:3})+route([[560,575],[1360,395]],YL)+route([[560,395],[1360,575]],YL),fullW,1920,1080,.7);
line(118.0,122.1,'left:300px;top:685px;width:1320px;text-align:center','Allah melarang panggilan “ya Muhammad”.',{fs:36,m:[119.2]});
line(122.1,129.7,'left:300px;top:685px;width:1320px;text-align:center','Menurut penyampai, Allah tidak memanggil Rasulullah “ya Muhammad”.',{fs:34,m:[124.1,127.0]});

// 15 · seruan «Nabi» dan «Rasul»
scene(129.7,136.6,{cut:'none'});
frame(129.7,136.6,'بِأَلْقَابِ التَّكْرِيمِ','SEBUTAN KEHORMATAN');
steps(['يَا أَيُّهَا الرَّسُولُ','يَا أَيُّهَا النَّبِيُّ'],129.9,2.2,'left:280px;top:510px',136.6);

// 16 · contoh panggilan nabi lain
scene(136.6,149.1,{cut:'clean'});
frame(136.6,149.1,'CONTOH SERUAN DALAM UCAPAN','ADAM · IBRAHIM · MUSA · ISA');
steps(['يَا آدَمُ','يَا إِبْرَاهِيمُ','يَا مُوسَى','يَا عِيسَى'],136.8,2.4,'left:210px;top:510px',149.1);

// 17 · contoh panggilan kepada Nabi Muhammad
scene(149.1,157.1,{cut:'none'});
frame(149.1,157.1,'يَا أَيُّهَا الرَّسُولُ · يَا أَيُّهَا النَّبِيُّ','RANGKUMAN PENYAMPAI');
sv(149.25,157.1,DEFS+BOX(310,465,600,160,{s:W,sw:4})+BOX(1010,465,600,160,{s:YL,sw:4,del:.4})+T(610,555,'يَا أَيُّهَا الرَّسُولُ',{f:.2,fs:39,c:W,ff:'Amiri'})+T(1310,555,'يَا أَيُّهَا النَّبِيُّ',{f:1,fs:39,c:YL,ff:'Amiri'})+route([[910,545],[960,545],[1010,545]],YL),fullW,1920,1080,.8);

// 18 · kembali kepada panggilan Hawariyyun
scene(157.1,163.3,{cut:'clean'});
frame(157.1,163.3,'يَا عِيسَى ابْنَ مَرْيَمَ','KEMBALI KE QS 5:112');
arabic('يَا عِيسَى ابْنَ مَرْيَمَ','left:360px;top:440px;width:1200px;text-align:center;font-size:62px;color:#fff',157.3,1.5,163.3,[159.1]);

// 19 · permintaan talam dari langit
scene(163.3,178.3,{cut:'none'});
frame(163.3,178.3,'مَائِدَةً مِنَ السَّمَاءِ','PERMINTAAN DALAM QS 5:112');
line(163.5,178.3,'left:300px;top:415px;width:1320px;text-align:center','“Wahai Isa, dapatkah Tuhanmu menurunkan talam kepada kami dari langit?”',{fs:40,m:[168.0,173.2]});
sv(163.7,178.3,DEFS+halo(960,670,75,YL,.2)+halo(960,670,145,W,.8)+halo(960,670,215,YL,1.4)+T(960,690,'مَائِدَةٌ',{f:1.9,fs:38,c:W,ff:'Amiri'}),fullW,1920,1080,.8);

// 20 · «bertakwalah kepada Allah»
scene(178.3,187.0,{cut:'clean'});
frame(178.3,187.0,'اتَّقُوا اللَّهَ','JAWABAN PADA QS 5:112');
arabic('قَالَ اتَّقُوا اللَّهَ إِنْ كُنْتُمْ مُؤْمِنِينَ','left:330px;top:420px;width:1260px;text-align:center;font-size:57px;color:#fff',178.5,2.7,187.0,[181.5]);
line(179.2,187.0,'left:340px;top:640px;width:1240px;text-align:center','“Takutlah kepada Allah jika kalian beriman.”',{fs:40,m:[183.8]});

// 21 · komentar atas permintaan
scene(187.0,191.1,{cut:'none'});
frame(187.0,191.1,'PENJELASAN PENYAMPAI','TENTANG PERMINTAAN');
chip('JANGAN MEMINTA YANG MACAM-MACAM',187.2,'left:450px;top:530px',191.1,YL);

// 22 · QS 5:113
scene(191.1,201.3,{cut:'clean'});
frame(191.1,201.3,'QS AL-MA’IDAH · AYAT 113','TEKS AYAT');
paper(191.2,'left:220px;top:390px;width:1480px;height:355px;padding:25px','<div class="hd">نُرِيدُ أَنْ نَأْكُلَ مِنْهَا · وَتَطْمَئِنَّ قُلُوبُنَا</div>',201.3);
arabic('قَالُوا نُرِيدُ أَنْ نَأْكُلَ مِنْهَا وَتَطْمَئِنَّ قُلُوبُنَا وَنَعْلَمَ أَنْ قَدْ صَدَقْتَنَا وَنَكُونَ عَلَيْهَا مِنَ الشَّاهِدِينَ','left:280px;top:485px;width:1360px;text-align:center;font-size:42px;line-height:1.7;color:#151515',191.35,9.2,201.3,[196.5]);

// 23 · tiga alasan para pengikut
scene(201.3,215.5,{cut:'none'});
frame(201.3,215.5,'ALASAN YANG DISEBUT DALAM AYAT','MAKAN · HATI TENTERAM · KESAKSIAN');
steps(['نَأْكُلُ · MAKAN','تَطْمَئِنَّ · TENTERAM','الشَّاهِدِينَ · SAKSI'],201.5,3.3,'left:230px;top:525px',215.5);

// 24 · QS 5:114, doa Isa
scene(215.5,230.6,{cut:'clean'});
frame(215.5,230.6,'QS AL-MA’IDAH · AYAT 114','دُعَاءُ عِيسَى عَلَيْهِ السَّلَامُ');
paper(215.6,'left:200px;top:380px;width:1520px;height:430px;padding:24px','<div class="hd">اللَّهُمَّ رَبَّنَا أَنْزِلْ عَلَيْنَا مَائِدَةً مِنَ السَّمَاءِ</div>',230.6);
arabic('قَالَ عِيسَى ابْنُ مَرْيَمَ اللَّهُمَّ رَبَّنَا أَنْزِلْ عَلَيْنَا مَائِدَةً مِنَ السَّمَاءِ تَكُونُ لَنَا عِيدًا لِأَوَّلِنَا وَآخِرِنَا وَآيَةً مِنْكَ وَارْزُقْنَا وَأَنْتَ خَيْرُ الرَّازِقِينَ','left:275px;top:470px;width:1370px;text-align:center;font-size:43px;line-height:1.8;color:#151515',215.75,13.2,230.6,[222.0]);

// 25 · desakan lalu doa
scene(230.6,237.8,{cut:'none'});
frame(230.6,237.8,'اللَّهُمَّ رَبَّنَا','PERMOHONAN NABI ISA · MENURUT AUDIO');
line(230.8,237.8,'left:320px;top:420px;width:1280px;text-align:center','Setelah didesak para pengikutnya, Nabi Isa berdoa kepada Allah.',{fs:38,m:[234.1]});
sv(231.0,237.8,DEFS+halo(960,660,115,YL,.3)+halo(960,660,195,W,1.0)+T(960,680,'دُعَاءٌ',{f:1.5,fs:43,c:YL,ff:'Amiri'}),fullW,1920,1080,.8);

// 26 · hari raya, tanda, dan rezeki
scene(237.8,251.5,{cut:'clean'});
frame(237.8,251.5,'MAKNA DOA ISA','HARI RAYA · TANDA · REZEKI');
steps(['عِيدًا · HARI RAYA','آيَةً · TANDA','ارْزُقْنَا · REZEKI'],238.0,3.6,'left:220px;top:520px',251.5);

// 27 · permohonan selesai, jawaban menyusul
scene(251.5,264.5,{cut:'none'});
frame(251.5,264.5,'PERMOHONAN · JAWABAN','QS AL-MA’IDAH · AYAT 115');
sv(251.65,264.5,DEFS+route([[450,650],[690,650],[900,650],[1110,650],[1350,650]],YL)+dot(450,650,11,W,.3)+dot(900,650,15,YL,1.0)+dot(1350,650,11,W,1.7)+T(450,770,'الدُّعَاءُ',{f:.5,fs:34,c:W,ff:'Amiri'})+T(1350,770,'الْجَوَابُ',{f:1.7,fs:34,c:YL,ff:'Amiri'}),fullW,1920,1080,.8);

// 28 · jawaban «Aku akan menurunkannya»
scene(264.5,268.0,{cut:'clean'});
frame(264.5,268.0,'قَالَ اللَّهُ','JAWABAN QS 5:115');
chip('إِنِّي مُنَزِّلُهَا عَلَيْكُمْ',264.65,'left:570px;top:520px',268.0,YL);

// 29 · ancaman jika ingkar
scene(268.0,284.7,{cut:'none'});
frame(268.0,284.7,'QS AL-MA’IDAH · AYAT 115','TEKS AYAT · PERINGATAN');
paper(268.1,'left:210px;top:390px;width:1500px;height:420px;padding:24px','<div class="hd">فَمَنْ يَكْفُرْ بَعْدُ مِنْكُمْ</div>',284.7);
arabic('قَالَ اللَّهُ إِنِّي مُنَزِّلُهَا عَلَيْكُمْ فَمَنْ يَكْفُرْ بَعْدُ مِنْكُمْ فَإِنِّي أُعَذِّبُهُ عَذَابًا لَا أُعَذِّبُهُ أَحَدًا مِنَ الْعَالَمِينَ','left:280px;top:475px;width:1360px;text-align:center;font-size:44px;line-height:1.8;color:#151515',268.2,15.7,284.7,[276.0]);

// 30 · pindah dari teks ayat ke riwayat tafsir
scene(284.7,295.0,{cut:'clean'});
frame(284.7,295.0,'فِي بَعْضِ التَّفَاسِيرِ','PENUTURAN KISAH · BUKAN TEKS AYAT');
chip('RIWAYAT YANG DIKUTIP DALAM CERAMAH',284.9,'left:470px;top:530px',295.0,YL);

// 31 · dua awan, talam di antaranya
scene(295.0,305.1,{cut:'none'});
frame(295.0,305.1,'بَيْنَ غَمَامَتَيْنِ','ATASNYA AWAN · DI BAWAHNYA AWAN');
sv(295.15,305.1,DEFS+route([[420,505],[590,465],[760,505],[930,465],[1100,505],[1270,465],[1500,505]],W)+
  route([[420,690],[590,730],[760,690],[930,730],[1100,690],[1270,730],[1500,690]],W)+BOX(740,555,440,75,{s:YL,sw:4})+T(960,608,'الْمَائِدَةُ',{f:1.0,fs:34,c:YL,ff:'Amiri'}),fullW,1920,1080,.9);

// 32 · penutup dan kedatangan
scene(305.1,310.5,{cut:'clean'});
frame(305.1,310.5,'عَلَيْهَا مِنْدِيلٌ','TALAM TURUN · TANPA PENGGAMBARAN TOKOH');
sv(305.25,310.5,DEFS+route([[960,380],[960,470],[960,560],[960,650],[960,740]],YL)+BOX(780,755,360,52,{s:W,sw:3})+T(960,875,'يَنْظُرُونَ',{f:1.6,fs:36,c:W,ff:'Amiri'}),fullW,1920,1080,.7);

// 33 · kekhawatiran Isa
scene(310.5,320.3,{cut:'none'});
frame(310.5,320.3,'خَشْيَةُ الْفِتْنَةِ','KEKHAWATIRAN YANG DINUKIL DALAM RIWAYAT');
line(310.7,320.3,'left:300px;top:390px;width:1320px;text-align:center','Riwayat menuturkan kekhawatiran Nabi Isa akan ujian bagi para pengikut.',{fs:37,m:[315.4]});
sv(310.9,320.3,DEFS+route([[360,700],[540,665],[720,710],[900,675],[1080,715],[1260,670],[1560,700]],YL)+halo(960,700,90,W,.9),fullW,1920,1080,.8);

// 34 · doa syukur
scene(320.3,327.9,{cut:'clean'});
frame(320.3,327.9,'اللَّهُمَّ اجْعَلْنِي مِنَ الشَّاكِرِينَ','DOA SYUKUR YANG DINUKIL');
arabic('اللَّهُمَّ اجْعَلْنِي مِنَ الشَّاكِرِينَ','left:310px;top:440px;width:1300px;text-align:center;font-size:57px;color:#fff',320.5,2.8,327.9,[323.4]);

// 35 · salat dan tangis, hanya motif lingkar abstrak
scene(327.9,333.1,{cut:'none'});
frame(327.9,333.1,'ثُمَّ صَلَّى وَبَكَى','PENUTURAN RIWAYAT');
sv(328.05,333.1,DEFS+halo(960,585,130,YL,.2)+halo(960,585,210,W,.8)+route([[820,765],[890,765],[960,765],[1030,765],[1100,765]],YL),fullW,1920,1080,.7);

// 36 · membuka penutup dan menyebut makanan
scene(333.1,345.6,{cut:'clean'});
frame(333.1,345.6,'وَكَشَفَ الْمِنْدِيلَ','BERANEKA HIDANGAN · MENURUT KISAH');
sv(333.25,345.6,DEFS+BOX(605,425,710,175,{s:YL,sw:4})+route([[690,470],[820,540],[960,560],[1100,540],[1230,470]],W)+
  T(960,745,'أَطْعِمَةٌ · فَوَاكِهُ',{f:1.5,fs:38,c:YL,ff:'Amiri'}),fullW,1920,1080,.9);
line(333.7,345.6,'left:350px;top:815px;width:1220px;text-align:center','Isi dan bentuk makanan mengikuti penuturan riwayat.',{fs:28,m:[339.8]});

// 37 · basmalah dan ajakan makan
scene(345.6,354.0,{cut:'none'});
frame(345.6,354.0,'بِسْمِ اللَّهِ خَيْرُ الرَّازِقِينَ','AJAKAN MAKAN YANG DINUKIL');
arabic('بِسْمِ اللَّهِ خَيْرُ الرَّازِقِينَ','left:310px;top:425px;width:1300px;text-align:center;font-size:56px;color:#fff',345.8,1.9,354.0,[348.0]);

// 38 · «engkau lebih dahulu»
scene(354.0,362.3,{cut:'clean'});
frame(354.0,362.3,'كُلْ أَنْتَ أَوَّلًا','“ENGKAU MAKAN DAHULU”');
line(354.2,362.3,'left:330px;top:420px;width:1260px;text-align:center','Para pengikut meminta Nabi Isa memulai lebih dahulu.',{fs:41,m:[358.1]});
sv(354.4,362.3,DEFS+BOX(430,655,1060,125,{s:W,sw:4})+T(960,735,'الْبِدَايَةُ أَوَّلًا',{f:.6,fs:33,c:YL,ff:'Amiri'}),fullW,1920,1080,.7);

// 39 · siapa yang meminta, dialah yang makan
scene(362.3,373.0,{cut:'none'});
frame(362.3,373.0,'يَأْكُلُ مِنْهَا مَنْ سَأَلَهَا','YANG MEMINTA, DIALAH YANG MAKAN');
arabic('يَأْكُلُ مِنْهَا مَنْ سَأَلَهَا','left:310px;top:420px;width:1300px;text-align:center;font-size:57px;color:#fff',362.5,2.7,373.0,[365.3]);
line(363.1,373.0,'left:380px;top:660px;width:1160px;text-align:center','Riwayat menggambarkan mereka takut untuk makan.',{fs:36,m:[368.0]});

// 40 · orang sakit dan fakir miskin dipanggil
scene(373.0,382.8,{cut:'clean'});
frame(373.0,382.8,'الْمَرْضَى · الْفُقَرَاءُ','ORANG SAKIT · FAKIR MISKIN');
steps(['الْمَرْضَى','الزَّمْنَى','الْفُقَرَاءُ'],373.2,2.6,'left:350px;top:520px',382.8);

// 41 · talam yang besar
scene(382.8,385.7,{cut:'none'});
frame(382.8,385.7,'رِزْقٌ وَاسِعٌ','“BESAR SUNGGUH TALAM INI”');
sv(382.9,385.7,DEFS+halo(960,610,70,YL,.1)+halo(960,610,140,W,.45)+halo(960,610,210,YL,.8),fullW,1920,1080,.5);

// 42 · penyembuhan yang dinukil
scene(385.7,401.0,{cut:'clean'});
frame(385.7,401.0,'مَعَ إِذْنِ اللَّهِ','KESEMBUHAN DALAM PENUTURAN RIWAYAT');
sv(385.85,401.0,DEFS+route([[310,650],[570,650],[830,650],[1090,650],[1350,650],[1610,650]],YL)+
  [0,1,2,3,4,5].map(i=>dot(310+i*260,650,10,i===3?YL:W,.35+i*.3)).join('')+
  T(570,515,'مَرِيضٌ',{f:.4,fs:28,c:W,ff:'Amiri'})+T(830,515,'أَعْرَجُ',{f:.9,fs:28,c:YL,ff:'Amiri'})+T(1090,515,'أَعْمَى',{f:1.4,fs:28,c:W,ff:'Amiri'})+T(1350,515,'أَبْرَصُ',{f:1.9,fs:28,c:YL,ff:'Amiri'})+
  T(960,815,'مَرَضٌ → عَافِيَةٌ',{f:2.5,fs:38,c:W,ff:'Amiri'}),fullW,1920,1080,.9);

// 43 · penyesalan orang yang tidak makan
scene(401.0,406.3,{cut:'none'});
frame(401.0,406.3,'وَنَدِمَ مَنْ لَمْ يَأْكُلْ','PENUTURAN KISAH');
arabic('وَنَدِمَ مَنْ لَمْ يَأْكُلْ','left:350px;top:430px;width:1220px;text-align:center;font-size:60px;color:#fff',401.2,1.6,406.3,[403.0]);

// 44 · dua kali sehari dan empat puluh hari, persis sebagai ucapan penyampai
scene(406.3,415.8,{cut:'clean'});
frame(406.3,415.8,'مَرَّتَيْنِ فِي الْيَوْمِ','MENURUT SEBAGIAN RIWAYAT · 40 HARI');
sv(406.45,415.8,DEFS+BOX(485,455,950,205,{s:YL,sw:4})+T(960,548,'٢ ×',{f:.25,fs:75,c:YL})+T(960,625,'SEHARI · SELAMA ٤٠ HARI',{f:1.2,fs:30,c:W})+route([[560,745],[760,745],[960,745],[1160,745],[1360,745]],W),fullW,1920,1080,.8);

// 45 · aturan untuk orang kaya, makan di tempat, tidak menyimpan
scene(415.8,430.6,{cut:'none'});
frame(415.8,430.6,'ATURAN SETELAH 40 HARI','TIDAK UNTUK ORANG KAYA · MAKAN DI TEMPAT');
steps(['لَا لِلْأَغْنِيَاءِ','كُلُوا فِي الْمَكَانِ','لَا تَدَّخِرُوا لِغَدٍ'],416.0,4.0,'left:195px;top:515px',430.6);

// 46 · hadis: terjemahan saja, lafaz Arab tidak ditebak
scene(430.6,441.3,{cut:'clean'});
frame(430.6,441.3,'JAMI‘ AT-TIRMIDZI · 3061','LAFAZ ARAB PADA TRANSKRIP KURANG PASTI');
line(430.8,441.3,'left:270px;top:390px;width:1380px;text-align:center','“Talam diturunkan dari langit dengan roti dan daging. Mereka diperintahkan agar tidak berkhianat dan tidak menyimpannya untuk esok.”',{fs:36,m:[433.4,437.0]});
chip('TERJEMAHAN · BUKAN KUTIPAN ARAB',431.3,'left:650px;top:755px',441.3,YL);

// 47 · syarat tidak berkhianat
scene(441.3,449.7,{cut:'none'});
frame(441.3,449.7,'لَا يَخُونُوا','JANGAN BERKHIANAT · JANGAN TAMAK');
sv(441.45,449.7,DEFS+BOX(450,465,1020,170,{s:YL,sw:4})+T(960,565,'أَمَانَةٌ',{f:.5,fs:49,c:YL,ff:'Amiri'})+T(960,635,'AMANAH ATAS REZEKI',{f:1.4,fs:23,c:W}),fullW,1920,1080,.8);

// 48 · kaya berpura-pura miskin
scene(449.7,458.0,{cut:'clean'});
frame(449.7,458.0,'CONTOH PELANGGARAN','ORANG KAYA BERKEDOK MISKIN · MENURUT AUDIO');
sv(449.85,458.0,DEFS+BOX(395,475,1130,180,{s:W,sw:4})+T(960,550,'غَنِيٌّ',{f:.3,fs:43,c:W,ff:'Amiri'})+route([[800,570],[900,570],[1020,570]],YL)+T(1170,550,'يَدَّعِي الْفَقْرَ',{f:1.3,fs:37,c:YL,ff:'Amiri'}),fullW,1920,1080,.8);

// 49 · membawa makanan dan menyimpan untuk esok
scene(458.0,467.8,{cut:'none'});
frame(458.0,467.8,'لَا تَحْمِلُوا · لَا تَدَّخِرُوا','TIDAK DIBAWA PULANG · TIDAK DISIMPAN');
steps(['إِلَى الْبَيْتِ · KE RUMAH','لِلْغَدِ · UNTUK ESOK'],458.2,3.4,'left:330px;top:525px',467.8);

// 50 · satu tab pustaka kitab, memeriksa ayat, hadis, atsar, dan QS 24:63
scene(467.8,494.5,{cut:'clean'});
const TAB29={type:.9,scan:4.4,res:8.2,click:10.5,det:12.0};
searchFind(467.8,494.5,{
  tabTitle:'Ep29 · pemeriksaan sumber',css:'left:210px;top:110px',
  q:'سورة المائدة حديث المائدة تفسير ابن كثير',count:4,pick:1,shelfPick:0,scroll:0,times:TAB29,
  shelf:[
    ['Al-Qur’an · Al-Ma’idah 112–115','المائدة'],
    ['Jami‘ at-Tirmidzi · 3061','الترمذي'],
    ['Tafsir Ibn Katsir · 5:115','ابن كثير'],
    ['Tafsir Ibn Katsir · An-Nur 24:63','النور']
  ],
  results:[
    {title:'QS Al-Ma’idah · 112–115',tag:'AYAT · TEKS DIVERIFIKASI',ar:'مَائِدَةً مِنَ السَّمَاءِ',sub:'Teks ayat utama; kisah di luar ayat diberi label penuturan.'},
    {title:'Ammar bin Yasir · at-Tirmidzi 3061',tag:'MARFU‘ DA‘IF · MAWQUF LEBIH SAHIH',ar:'خُبْزًا وَلَحْمًا · لَا يَدَّخِرُوا لِغَدٍ',sub:'At-Tirmidzi menyebut gharib; Darussalam menilai da‘if.'},
    {title:'Ibn Katsir · QS 5:115',tag:'أَثَرٌ غَرِيبٌ جِدًّا',ar:'سَلْمَانُ · وَهْبُ بْنُ مُنَبِّهٍ',sub:'Riwayat panjang Salman melalui Wahb; 40 hari disebut selang sehari.'},
    {title:'Ibn Katsir · QS An-Nur 24:63',tag:'DUA TAFSIRAN',ar:'يَا مُحَمَّدُ · يَا رَسُولَ اللَّهِ',sub:'Adab memanggil Rasul; tafsiran kedua terkait doa beliau.'}
  ],
  det:{
    title:'PEMERIKSAAN SUMBER · EP29',ar:'مُرَاجَعَةُ الْمَصَادِرِ',
    rows:[
      ['01 · AL-MA’IDAH','5:112–115 · teks ayat dicocokkan.'],
      ['02 · AT-TIRMIDZI 3061','Gharib; marfu‘ lemah; versi mauquf dinilai lebih sahih.'],
      ['03 · IBN KATSIR 5:115','Atsar Salman–Wahb: gharib jiddan.'],
      ['04 · 40 HARI','Atsar: selang sehari; audio menyebut sebagian riwayat dua kali sehari.'],
      ['05 · PENDAPAT','Mujahid dan al-Hasan: tidak turun; jumhur dan Ibn Katsir: turun.'],
      ['06 · AN-NUR 24:63','Dua tafsiran; adab panggilan adalah tafsiran yang dikuatkan Ibn Katsir.']
    ],quote:'◆ PUSTAKA KITAB · STATUS RIWAYAT DITAMPILKAN TERPISAH'
  }
});
camTour(467.8,494.5,TAB29);

// 51 · kesimpulan penyampai: nama surah
scene(494.5,499.1,{cut:'none'});
frame(494.5,499.1,'SURAH AL-MA’IDAH','KISAH TALAM YANG DIBAHAS');
chip('EPISODE 29 · AYAT 112–115',494.7,'left:730px;top:535px',499.1,YL);

// 52 · doa agar diberi pemahaman
scene(499.1,507.0,{cut:'clean'});
frame(499.1,507.0,'PEMAHAMAN ATAS AYAT-AYAT AL-QUR’AN','DOA PENUTUP PENYAMPAI');
line(499.3,507.0,'left:300px;top:410px;width:1320px;text-align:center','Semoga Allah memberi kita pemahaman atas ayat-ayat Al-Qur’an.',{fs:42,m:[503.1]});
sv(499.5,507.0,DEFS+halo(960,710,100,YL,.4)+halo(960,710,178,W,1.1)+T(960,725,'فَهْمٌ',{f:1.7,fs:44,c:YL,ff:'Amiri'}),fullW,1920,1080,.8);

// 53 · janji bertemu pada kesempatan berikutnya
scene(507.0,510.4,{cut:'none'});
frame(507.0,510.4,'إِلَى اللِّقَاءِ','BERTEMU LAGI PADA KESEMPATAN BERIKUTNYA');
line(507.2,510.4,'left:380px;top:485px;width:1160px;text-align:center','Insyaallah, berjumpa kembali pada kesempatan berikutnya.',{fs:40,m:[508.0]});

// 54 · shalawat pertama
scene(510.4,516.3,{cut:'clean'});
frame(510.4,516.3,'صَلَوَاتٌ عَلَى النَّبِيِّ ﷺ','SHALAWAT');
arabic('اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ','left:300px;top:445px;width:1320px;text-align:center;font-size:60px;color:#fff',510.6,2.0,516.3,[512.4]);

// 55 · shalawat diulang
scene(516.3,524.6,{cut:'none'});
frame(516.3,524.6,'اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا وَمَوْلَانَا مُحَمَّدٍ','SHALAWAT · BAGIAN BERIKUTNYA');
arabic('اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا وَمَوْلَانَا مُحَمَّدٍ','left:250px;top:440px;width:1420px;text-align:center;font-size:52px;color:#fff',516.5,2.8,524.6,[519.0]);

// 56 · rangkaian shalawat
scene(524.6,534.6,{cut:'clean'});
frame(524.6,534.6,'نَبِيُّنَا · حَبِيبُنَا · شَفِيعُنَا','RANGKAIAN SHALAWAT');
arabic('اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا وَنَبِيِّنَا وَحَبِيبِنَا وَشَفِيعِنَا','left:240px;top:435px;width:1440px;text-align:center;font-size:50px;color:#fff',524.8,3.2,534.6,[528.0]);

// 57 · rangkaian salawat diteruskan
scene(534.6,542.0,{cut:'none'});
frame(534.6,542.0,'قُرَّةُ أَعْيُنِنَا','SHALAWAT · BAGIAN PENUTUP');
arabic('وَقُرَّةِ أَعْيُنِنَا سَيِّدِنَا وَمَوْلَانَا مُحَمَّدٍ','left:250px;top:440px;width:1420px;text-align:center;font-size:51px;color:#fff',534.8,2.6,542.0,[537.0]);

// 58 · salam dan akhir. Frasa 09:08–09:11 yang kurang pasti tidak ditebak.
scene(542.0,557.165714,{cut:'clean'});
label('EP29 · PENUTUP',542.05,'left:160px;top:278px',557.165714);
mePol('left:235px;top:360px',542.2,557.165714,-3,300);
line(542.25,557.165714,'left:630px;top:405px;width:1120px','MENGENAL AL-QUR’AN · SURAH AL-MA’IDAH',{fs:33,c:YL});
line(542.45,557.165714,'left:630px;top:495px;width:1120px','TALAM DARI LANGIT · AYAT 112–115',{fs:31});
arabic('صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ','left:660px;top:600px;width:1050px;text-align:center;font-size:50px;color:#fff',542.6,1.5,557.165714);
sub2('left:660px;top:805px',542.8,557.165714);
// Makna baris akhir 09:08–09:11 tidak ditulis karena transkrip menandainya kurang pasti.
arabic('وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ','left:660px;top:690px;width:1050px;text-align:center;font-size:43px;color:#fff',551.75,2.8,557.165714);

// 26 kode visual per episode; satu kode aktif per adegan; tanpa kode terlarang.
const VISUAL_CODES=[
  '/kinetic-type','/scripture','/quote','/checklist','/dossier','/callout','/layers','/lineage','/water','/citation',
  '/timeline','/blueprint','/light-ray','/split-screen','/decision-matrix','/counter','/flowchart','/poetry','/search','/exploded-view',
  '/ladder','/balance','/night-timeline','/roadmap','/versus','/mosaic'
];
const CODE_SPANS=[
  [0,6.9],[6.9,14],[14,19.9],[19.9,26.2],[26.2,38.9],[38.9,50.8],[50.8,53.2],[53.2,63.6],[63.6,69.9],[69.9,79],
  [79,90.7],[90.7,104.4],[104.4,117.4],[117.4,129.7],[129.7,136.6],[136.6,149.1],[149.1,157.1],[157.1,163.3],[163.3,178.3],[178.3,187],
  [187,191.1],[191.1,201.3],[201.3,215.5],[215.5,230.6],[230.6,237.8],[237.8,251.5],[251.5,264.5],[264.5,268],[268,284.7],[284.7,295],
  [295,305.1],[305.1,310.5],[310.5,320.3],[320.3,327.9],[327.9,333.1],[333.1,345.6],[345.6,354],[354,362.3],[362.3,373],[373,382.8],
  [382.8,385.7],[385.7,401],[401,406.3],[406.3,415.8],[415.8,430.6],[430.6,441.3],[441.3,449.7],[449.7,458],[458,467.8],[467.8,494.5],
  [494.5,499.1],[499.1,507],[507,510.4],[510.4,516.3],[516.3,524.6],[524.6,534.6],[534.6,542],[542,557.165714]
];
const codeIds={}; let codeNo=0;
CODE_SPANS.forEach(([t0,t1],i)=>{const code=VISUAL_CODES[i%VISUAL_CODES.length]; if(!codeIds[code]) codeIds[code]=String(++codeNo).padStart(2,'0'); codeTag(t0,t1,codeIds[code],code);});
