// ===== EP43 storyboard: Surah Al-Hijr · kaum Tsamud & unta dari batu · semua ditanya · salat dihisab pertama =====
const B5=['LAPANG HIDUP','AMAN KUBUR','KITAB KANAN','SHIRATH KILAT','TANPA HISAB'];
const R=[
{t:.2,m:'intro',head:'MENGENAL AL-QUR’AN · EPISODE 43'},
{t:6.7,m:'counter',head:'SURAH AL-HIJR',lbl:'URUTAN DALAM AL-QUR’AN · SURAH KE',val:15,dur:1.4,sub:'Surah Al-Hijr · سُورَةُ الْحِجْرِ',subAt:1.5},
{t:15.4,m:'tl',head:'SURAH MAKKIYYAH',nodes:[['MAKKAH','surah ini diturunkan'],['HIJRAH','berpindah'],['MADINAH','sesudah hijrah']],act:0,sub:'مَكِّيَّةٌ · diturunkan sebelum hijrah',subAt:2.0},
{t:22.54,m:'counter',head:'JUMLAH AYAT',lbl:'AYAT DALAM SURAH AL-HIJR',val:99,dur:1.3,sub:'وَآيَاتُهَا تِسْعٌ وَتِسْعُونَ آيَةً',subAt:1.4},
{t:27.34,emo:['❓',200,640,120],emoAt:.4,m:'k',head:'NAMA SURAH',text:'MENGAPA [AL-HIJR]?',sub:'karena menceritakan Ash-habul Hijr',ar:'أَصْحَابُ الْحِجْرِ',shape:'question'},
{t:33.42,m:'tl',head:'LETAK KOTA HIJR',nodes:[['MADINAH','الْمَدِينَةُ'],['HIJR','الْحِجْرُ'],['SYAM','الشَّامُ']],act:1,sub:'kota di antara Madinah, Hijaz, dan Syam',subAt:1.6,codes:['/timeline','/draw-path','/card-stack']},
{t:40.14,emo:['🏜️',250,600,120],emoAt:.5,m:'c',head:'PENDUDUK HIJR',copy:'Kabilah Tsamud, kaum Nabi Saleh AS',sub:'قَبِيلَةُ ثَمُودَ · قَوْمُ صَالِحٍ',items:['KABILAH TSAMUD','KAUM NABI SALEH AS'],shape:'tent'},
{t:48.58,m:'path',head:'NABI KELIMA',top:'Nabi Saleh AS, nabi kelima dari 25 nabi yang wajib diimani',steps:[['NABI ADAM',57.4],['NABI IDRIS',58.1],['NABI NUH',58.8],['NABI HUD',59.5],['NABI SALEH',60.1,1]],codes:['/path-steps','/draw-path','/impact']},
{t:60.5,m:'path',head:'SILSILAH NABI SALEH AS',top:'Sebagaimana disampaikan penyampai kajian',steps:[['SALEH',60.8],['UBAID',61.4],['AS',62.0],['MASIH',62.7],['ABID',63.3],['TSAMUD',64.6],['AMIR',65.4],['IRAM',66.2],['SYAM',67.0],['NUH AS',67.8,1]],codes:['/path-steps','/family-tree','/impact']},
{t:68.98,m:'k',head:'DIUTUS KEPADA KAUMNYA',text:'MENYEMBAH [BERHALA]',ar:'فَأَرْسَلَ اللَّهُ صَالِحًا إِلَى قَوْمِهِ',shape:'seal'},
{t:75.36,m:'verse',head:'ALLAH BERFIRMAN',ref:'AL-HIJR 15:80-81',ar:'وَلَقَدْ كَذَّبَ [أَصْحَابُ الْحِجْرِ] الْمُرْسَلِينَ وَآتَيْنَاهُمْ آيَاتِنَا فَكَانُوا عَنْهَا [مُعْرِضِينَ]',arAt:78.0,arDur:14.5,fs:50,am:[80.4,91.6],tr:'Penduduk Hijr mendustakan para rasul; diberi tanda-tanda, mereka [berpaling]',trAt:93.4,tm:[95.0]},
{t:96.08,m:'bubble',head:'SYARAT DARI KAUM TSAMUD',q:'“Wahai Saleh, kami mau beriman kepadamu…”',sub:'“…asalkan engkau beri tanda kebenaranmu” · “Apa yang kalian minta?”',subAt:3.9,marks:[]},
{t:110.68,m:'tri',head:'PERMINTAAN MEREKA',fs:32,h:300,cards:[['','UNTA DARI BATU','batu besar di sebuah gunung',111.2,OR,'01'],['','UNTANYA BESAR','harus unta yang besar',115.2,OR,'02'],['','LANGSUNG BERANAK','begitu keluar',117.0,OR,'03'],['','ANAK SEBESAR INDUK','sama besar',119.4,OR,'04']],foot:['“Kalau bisa, kami akan percaya kepada Tuhanmu”',121.7],codes:['/question-cards','/card-stack','/impact']},
{t:125.78,m:'rock',head:'MUKJIZAT NABI SALEH AS',l1:'Nabi Saleh berdoa kepada Allah',okAt:128.1,crackAt:129.9,camelAt:132.1,calfAt:134.0,l2:['Seekor unta besar keluar, langsung beranak sama besar',134.4],stamp:'SESUAI PERMINTAAN',sameAt:139.7,codes:['/rock-split','/camel-draw','/stamp']},
{t:141.6,m:'vs',head:'SESUDAH MUKJIZAT',L:{k:'SEBAGIAN KECIL',v:'BERIMAN'},R:{k:'SEBAGIAN BESAR',v:'TETAP INGKAR'},neg:true,gap:3.0},
{t:147.86,emo:['🐪',250,600,120],emoAt:.5,m:'c',head:'PESAN NABI SALEH AS',copy:'“Jangan ganggu unta ini”',sub:'siapa yang mengganggunya mendatangkan azab Allah',items:['JANGAN GANGGU','AZAB ALLAH'],shape:'shield'},
{t:156.52,m:'k',head:'MEREKA MENENTANG',text:'UNTA [DISEMBELIH]',neg:true,sub:'“Wahai Saleh, mana azab Allah yang engkau janjikan?”',shape:'seal'},
{t:166.0,m:'k',head:'ALLAH BERFIRMAN',text:'JAWABAN [ALLAH]',shape:'book'},
{t:169.0,m:'verse',head:'ALLAH BERFIRMAN',ref:'AL-HIJR 15:82',ar:'وَكَانُوا يَنْحِتُونَ مِنَ الْجِبَالِ [بُيُوتًا] [آمِنِينَ]',arAt:169.1,arDur:4.4,fs:66,am:[171.6,173.0],tr:'Memahat gunung menjadi rumah, merasa [aman] di dalamnya',trAt:173.8,tm:[176.5]},
{t:178.88,m:'shout',head:'SUARA YANG DAHSYAT · AL-HIJR 15:83-84',ar1:'فَأَخَذَتْهُمُ الصَّيْحَةُ مُصْبِحِينَ',ar1At:179.0,ar1Dur:3.6,ar2:'فَمَا أَغْنَىٰ عَنْهُمْ مَا كَانُوا يَكْسِبُونَ',ar2At:186.0,ar2Dur:4.4,shoutAt:181.2,stamp:'SEMUA MATI',stampAt:186.3,codes:['/sound-wave','/shake','/stamp']},
{t:193.68,m:'c',head:'YANG DISELAMATKAN',copy:'Allah menyelamatkan Nabi Saleh AS dan orang-orang beriman',items:['NABI SALEH AS','ORANG BERIMAN'],shape:'shield'},
{t:200.08,m:'c',head:'JEJAKNYA MASIH ADA',copy:'Bekas tempat kaum Nabi Saleh masih ada sampai sekarang',items:['AL-HIJR','SAMPAI SEKARANG'],shape:'tent'},
{t:205.98,m:'verse',head:'IBNU ‘UMAR MERIWAYATKAN',pre:'HR. ',ref:'AL-BUKHARI & MUSLIM',ar:'لَا تَدْخُلُوا [مَسَاكِنَ الَّذِينَ ظَلَمُوا أَنْفُسَهُمْ] إِلَّا أَنْ تَكُونُوا [بَاكِينَ]',arAt:212.5,arDur:9.0,fs:54,am:[216.5,221.0],tr:'Jangan masuki tempat orang yang diazab, [kecuali sambil menangis]',trAt:229.8,tm:[235.0]},
{t:239.56,m:'k',head:'ALLAH BERFIRMAN',text:'SEMUA [DITANYA]',shape:'book'},
{t:243.0,m:'verse',head:'ALLAH BERFIRMAN',ref:'AL-HIJR 15:92-93',ar:'فَوَرَبِّكَ [لَنَسْأَلَنَّهُمْ أَجْمَعِينَ] عَمَّا كَانُوا [يَعْمَلُونَ]',arAt:243.1,arDur:10.8,fs:58,am:[247.0,252.8],tr:'Demi Tuhanmu, Kami pasti [menanyai mereka semua] tentang yang mereka [kerjakan]',trAt:249.0,tm:[250.5,253.2]},
{t:254.16,m:'steps',head:'SETIAP LANGKAH',ar:'مَا مِنْ عَبْدٍ يَخْطُو خَطْوَةً إِلَّا سُئِلَ عَنْهَا مَا أَرَادَ بِهَا',arAt:254.3,arDur:9.0,steps:[255.5,257.0,258.5,260.0,261.5,263.0],tr:'Ditanya: apa tujuannya, ke mana ia melangkah',trAt:262.5,ref:'RIWAYAT ABU NU‘AIM',codes:['/footsteps','/word-reveal','/question-cards']},
{t:265.58,m:'k',head:'BUKAN KARENA',text:'ALLAH [TIDAK TAHU]',neg:true,shape:'question'},
{t:268.12,m:'vs',head:'MENGAPA DITANYA?',L:{k:'ORANG BERTAKWA',v:'DISENANGKAN HATINYA'},R:{k:'ORANG INGKAR',v:'DIKECEWAKAN'},neg:false,gap:3.4},
{t:275.76,m:'k',head:'INGATLAH',text:'SETIAP [LANGKAH] DITANYA',shape:'clock'},
{t:279.86,m:'verse',head:'YANG PERTAMA DIHISAB',pre:'HR. ',ref:'AT-TIRMIDZI & AN-NASA’I',ar:'أَوَّلُ مَا يُحَاسَبُ عَلَيْهِ الْعَبْدُ [الصَّلَاةُ]',arAt:283.0,arDur:4.0,fs:72,am:[286.5],tr:'Yang pertama kali dihisab adalah [salat]',trAt:287.4,tm:[288.8]},
{t:290.0,m:'verse',head:'YAHYA BIN SA‘ID BERKATA',pre:'ATSAR · ',ref:'AL-MUWATHTHA’',ar:'بَلَغَنِي أَنَّ أَوَّلَ مَا يُنْظَرُ فِيهِ مِنْ عَمَلِ الْمَرْءِ الصَّلَاةُ فَإِنْ [قُبِلَتْ] مِنْهُ نُظِرَ فِيمَا بَقِيَ وَإِنْ [لَمْ تُقْبَلْ] مِنْهُ لَمْ يُنْظَرْ فِي شَيْءٍ مِنْ عَمَلِهِ',arAt:290.1,arDur:10.5,fs:44,am:[295.8,298.4]},
{t:301.06,emo:['🕌',250,600,120],emoAt:.5,m:'k',head:'SEBAB',text:'SALAT [TIANG] AGAMA',shape:'bar'},
{t:305.9,m:'flow',head:'SALAT MENENTUKAN',rows:[['SALAT DITERIMA','AMAL LAIN DIPERIKSA',305.9],['SALAT DITOLAK','AMAL LAIN TERTOLAK',309.5]]},
{t:316.66,m:'verse',head:'HADIS LAIN',pre:'RIWAYAT · ',ref:'IHYA’ ‘ULUMIDDIN',ar:'إِنَّ أَوَّلَ مَا يُنْظَرُ مِنْ عَمَلِ الْعَبْدِ يَوْمَ الْقِيَامَةِ الصَّلَاةُ فَإِنْ وُجِدَتْ [تَامَّةً] … وَإِنْ وُجِدَتْ [نَاقِصَةً] رُدَّتْ عَلَيْهِ وَسَائِرُ عَمَلِهِ',arAt:316.8,arDur:15.0,fs:46,am:[324.5,329.0]},
{t:335.84,m:'vs',head:'KEADAAN SALAT',L:{k:'DIDAPATI SEMPURNA',v:'AMAL LAIN DITERIMA'},R:{k:'DIDAPATI KURANG',v:'SELURUH AMAL TIDAK DILIHAT'},neg:true,gap:4.2},
{t:350.14,m:'k',head:'KARENA ITU',text:'PELAJARI [SALAT]',sub:'bersungguh-sungguh belajar dan mengerjakannya',shape:'book'},
{t:357.72,m:'check',head:'MELAKSANAKAN SALAT DENGAN BAIK',rows:[['الشُّرُوطُ وَالْأَرْكَانُ','SYARAT, RUKUN & ADAB'],['الْمُبْطِلَاتُ','HINDARI PEMBATAL'],['الْحَلَالُ','PAKAIAN, TEMPAT, BADAN HALAL'],['الْخُشُوعُ','KHUSYUK · HADIRKAN HATI']],at:[358.0,362.3,365.4,372.7],badge:'DITERIMA SEKADAR HADIR HATI',badgeAt:17.6},
{t:380.2,m:'tri',head:'PENYEMPURNA SALAT',fs:32,arFs:44,h:320,cards:[['قَبْلِيَّة','SUNAH QABLIYAH','sebelum fardu',381.6,YL,'01'],['بَعْدِيَّة','SUNAH BA‘DIYAH','sesudah fardu',382.9,'#fff','02'],['','SALAT BERJEMAAH','penyempurna terakhir',385.4,GR,'03']],codes:['/card-stack','/stack-reveal','/impact']},
{t:388.32,m:'verse',head:'SALAT TETANGGA MASJID',pre:'RIWAYAT · ',ref:'AD-DARAQUTHNI',ar:'لَا صَلَاةَ لِجَارِ الْمَسْجِدِ [إِلَّا فِي الْمَسْجِدِ]',arAt:388.5,arDur:4.0,fs:70,am:[391.0],tr:'Belum sempurna salat tetangga masjid, [kecuali di masjid]',trAt:393.0,tm:[396.4]},
{t:398.42,m:'nbr',head:'SIAPA TETANGGA MASJID?',at:[400.6,401.8,402.9,403.9],sub:'kira-kira empat puluh rumah ke setiap arah',subAt:400.2,codes:['/radius-map','/arrow','/count-up']},
{t:405.54,m:'vs',head:'SALAT BERJEMAAH',L:{k:'LAKI-LAKI',v:'SEMPURNAKAN DENGAN BERJEMAAH'},R:{k:'PEREMPUAN',v:'DI RUMAH LEBIH BAIK',list:['jika ke masjid, harus ada yang menjaga']},neg:false,gap:3.7},
{t:415.64,m:'c',head:'SEMOGA KITA',copy:'Menanyakan keadaan diri, bersemangat salat, dan sungguh-sungguh mempelajarinya',items:['MUHASABAH','SEMANGAT','BELAJAR'],shape:'mirror'},
{t:424.04,m:'source',head:'CEK SUMBER'},
{t:437.1,m:'k',head:'TOLONG KAMI, YA ALLAH',text:'SUNGGUH-SUNGGUH [SALAT]',shape:'rays'},
{t:443.0,emo:['✨',250,600,120],emoAt:.5,m:'k',head:'DINUKIL DARI PARA ULAMA',text:'BALASAN [SALAT]',sub:'bagi yang bersungguh-sungguh dalam salat',shape:'garden'},
{t:448.4,m:'first',n:1,list:B5,head:'BALASAN SALAT · 1 / 5',ar:'يُرْفَعُ عَنْهُ ضِيقُ الْعَيْشِ',arAt:448.5,arDur:2.4,tr:'Kesulitan hidup diangkat, hati diberi ketenangan',trAt:450.4,ext:[['Dinukil para ulama, tanpa sanad (lihat cek sumber)',451.8,'#b8913f']],codes:['/tracker','/word-reveal','/highlight-verse']},
{t:454.44,m:'first',n:2,list:B5,head:'BALASAN SALAT · 2 / 5',ar:'يُرْفَعُ عَنْهُ عَذَابُ الْقَبْرِ',arAt:454.5,arDur:2.4,tr:'Azab kubur diangkat darinya',trAt:455.6},
{t:458.3,m:'first',n:3,list:B5,emo:['📖',190,720,110],emoAt:1.5,head:'BALASAN SALAT · 3 / 5',ar:'يُعْطَى كِتَابَهُ بِيَمِينِهِ',arAt:458.4,arDur:2.4,tr:'Catatan amal diberikan dengan tangan kanan',trAt:460.0,ext:[['…dan hatinya merasa tenang',464.0]]},
{t:468.08,m:'first',n:4,list:B5,emo:['⚡',190,720,110],emoAt:1.6,head:'BALASAN SALAT · 4 / 5',ar:'يَمُرُّ عَلَى الصِّرَاطِ كَالْبَرْقِ الْخَاطِفِ',arAt:468.2,arDur:3.0,tr:'Melewati shirath secepat kilat yang menyambar',trAt:470.0},
{t:473.82,m:'first',n:5,list:B5,emo:['🚪',190,720,110],emoAt:1.4,head:'BALASAN SALAT · 5 / 5',ar:'يَدْخُلُ الْجَنَّةَ بِغَيْرِ حِسَابٍ',arAt:473.9,arDur:2.4,tr:'Masuk surga tanpa pertanyaan dan hisab',trAt:475.4},
{t:478.12,m:'k',head:'TERLEBIH LAGI',text:'SALAT [BERJEMAAH]',sub:'itulah yang Allah berikan bagi yang bersungguh-sungguh',shape:'rays'},
{t:487.32,m:'tri',head:'YANG JUGA DITANYA',ar:'مِنْ أَيْنَ اكْتَسَبَهُ وَفِيمَ أَنْفَقَهُ',arAt:491.1,arDur:4.0,arFs:44,fs:40,h:300,cards:[['وَيُسْأَلُ عَنْ مَالِهِ','HARTA','dari mana · ke mana',487.5,YL,'01'],['وَكَذَلِكَ جَاهُهُ','PANGKAT','bagaimana didapat · untuk apa',493.6,BL,'02']],foot:['Semakin banyak nikmat, semakin banyak pertanyaannya',499.3],codes:['/question-cards','/card-stack','/impact']},
{t:505.74,m:'k',head:'SEMUA PERKARA',text:'DITANYA OLEH [ALLAH]',shape:'scales'},
{t:507.74,m:'verse',head:'HAK YANG DITUNTUT',pre:'MAKNA RIWAYAT · ',ref:'AHMAD',ar:'لَا يَنْبَغِي لِأَحَدٍ أَنْ يَدْخُلَ الْجَنَّةَ وَعَلَيْهِ [مَظْلِمَةٌ]',arAt:508.0,arDur:6.0,fs:60,am:[513.2],tr:'Belum masuk surga selama ada yang [menuntut haknya]',trAt:514.4,tm:[515.8]},
{t:516.68,m:'verse',head:'RASULULLAH ﷺ BERSABDA',pre:'HR. ',ref:'AL-BUKHARI',ar:'مَنْ كَانَتْ عِنْدَهُ [مَظْلِمَةٌ] لِأَخِيهِ مِنْ عِرْضِهِ أَوْ شَيْءٍ [فَلْيَتَحَلَّلْهُ] مِنْهُ الْيَوْمَ قَبْلَ أَنْ لَا يَكُونَ دِينَارٌ وَلَا دِرْهَمٌ',arAt:516.8,arDur:9.5,fs:44,am:[518.6,522.6],tr:'Segeralah minta [kehalalan] dan maaf di dunia, sebelum tak berlaku di akhirat',trAt:527.0,tm:[528.2]},
{t:533.82,m:'c',head:'MASUK SURGA TIDAK MUDAH',copy:'Kita harus benar-benar bersih dari segala dosa',items:['BERSIH','DARI DOSA'],shape:'door'},
{t:538.1,m:'check',head:'BERSUNGGUH-SUNGGUHLAH',rows:[['التَّوْبَةُ','PERBANYAK TOBAT'],['الْعَفْوُ','MINTA MAAF KEPADA MANUSIA'],['الْإِصْلَاحُ','LIHAT DIRI & PERBAIKI']],at:[539.3,541.2,542.6],badge:'YA ALLAH, TOLONGLAH AKU',badgeAt:6.2},
{t:546.5,m:'c',head:'SAMPAI JUMPA',copy:'Insya Allah kita berjumpa kembali pada kesempatan berikutnya',items:['SAMPAI JUMPA'],shape:'door'},
{t:550.3,m:'doa',head:'DOA',ar:'اللَّهُمَّ اغْفِرْ لَنَا ذُنُوبَنَا وَلِوَالِدَيْنَا وَارْحَمْهُمَا كَمَا رَبَّيَانَا صَغِيرًا',arAt:.1,arDur:4.6},
{t:555.4,m:'doa',head:'DOA',ar:'وَلِجَمِيعِ الْمُسْلِمِينَ وَالْمُسْلِمَاتِ وَالْمُجَاهِدِينَ وَالشُّهَدَاءِ وَالصَّالِحِينَ',arAt:.1,arDur:4.4},
{t:561.76,m:'doa',head:'DOA',ar:'اللَّهُمَّ إِنَّا نَسْأَلُكَ رِضَاكَ وَالْجَنَّةَ وَنَعُوذُ بِكَ مِنْ سَخَطِكَ وَالنَّارِ',arAt:.1,arDur:4.5},
{t:566.56,m:'outro',head:'TERIMA KASIH'}
];
const DC={intro:['/teaser','/polaroid','/kinetic-type'],c:['/explainer','/live-caption','/card-stack'],k:['/live-caption','/marker','/punch-zoom'],verse:['/scripture','/word-reveal','/highlight-verse'],counter:['/counter','/tick-count','/punch-zoom'],tl:['/timeline','/draw-path','/card-stack'],chain:['/flow-chain','/card-stack','/impact'],vs:['/split-panel','/versus','/badge'],source:['/tab-search','/dolly-zoom','/pustaka-kitab'],flow:['/flow-rows','/arrow','/impact'],bubble:['/speech-bubble','/kinetic-type','/paper'],doa:['/doa-card','/word-reveal','/glow'],outro:['/end-card','/subscribe','/polaroid'],check:['/checklist','/mark','/stamp']};
Object.assign(DC,{first:['/tracker','/word-reveal','/highlight-verse'],tri:DC.tri||['/card-stack','/word-reveal','/impact'],even:DC.even||['/flow-rows','/arrow','/impact'],path:['/path-steps','/draw-path','/impact'],dialog:['/dialog','/word-reveal','/speech-bubble'],few:['/dot-grid','/spotlight','/word-reveal'],look:['/split-panel','/arrow','/badge'],gnat:['/gnat-flight','/dot-grid','/stamp']});
const B=R.map((b,i)=>({...b,z:R[i+1]?.t??TOTAL43}));
for(let i=1;i<B.length;i++)if(B[i].t<=B[i-1].t)throw new Error('urutan beat '+i);
B.forEach((b,i)=>{b.mode=b.m;b.codes=(b.codes||DC[b.m]).slice(0,3);if(b.emo)b.codes[2]='/emoji-pop';if((b.t>=75.36&&b.t<96.08)||(b.t>=169&&b.t<205.98)||b.t>=550.3)b.codes[1]='/night-sky';if(b.m==='verse')b.codes[2]='/highlight-verse';});
B.forEach((b,i)=>codeTag(b.t,b.z,i+1,b.codes));
function addCardSfx(b,t0){if(!b.items?.length)return;const step=Math.min(2,Math.max(.72,(b.z-t0)/(b.items.length+1)));b.items.forEach((_,i)=>sfx(t0+.12+i*step,'click',.3));}
function render43(b){scene(b.t,b.z,{cut:'none'});const M={intro:introBeat,verse:verseBeat,k:kineticBeat,counter:counterBeat,bubble:bubbleBeat,tl:timelineBeat,doa:doaBeat,source:sourceBeat,outro:outroBeat,vs:versusBeat,chain:chainBeat,flow:flowBeat,check:checkBeat,tri:triBeat,thunder:thunderBeat,boltshield:boltShieldBeat,ask:askBeat,strike:strikeBeat,family:familyBeat,qual:qualBeat,even:evenBeat,zoom:zoomBeat,first:firstBeat,gnat:gnatBeat,look:lookBeat,few:fewBeat,path:pathBeat,dialog:dialogBeat,rock:rockBeat,shout:shoutBeat,steps:stepsBeat,nbr:nbrBeat};
 if(b.m==='c'){contentBeat(b);if(b.shape)sfx(b.t+.1,'draw',.55);if(b.copy)sfx(b.t+.24,'mark',.3);addCardSfx(b,b.t+.42);return;}M[b.m](b);}
B.forEach(b=>{render43(b);if(b.emo)emoPop(b);});
