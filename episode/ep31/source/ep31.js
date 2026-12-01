// EP31 · MENGENAL AL-QUR'AN · SURAH AL-AN'AM
// MP3 pengguna dipakai penuh; visual editorial 2D, tanpa musik/dengung.
// Tidak menggambar Allah, nabi, sahabat, malaikat, Maryam, atau individu.
const W = '#ffffff', YL = Y, CREAM = '#f7f2e7';
const fullW = 'left:0;top:0';
const line = (t0,t1,css,text,o={}) => kin(node('',css+`;font:${o.w||760} ${o.fs||40}px Inter;color:${o.c||W};line-height:${o.lh||1.2};text-align:${o.align||'center'}`,'dimmable'),text,t0,{iv:o.iv||.018,marks:o.m||[],t1});
const arabic = (text,css,t0,dur,t1,marks=[]) => arw(node(text,css+';font-family:Amiri,serif;direction:rtl;unicode-bidi:isolate'),text,t0,dur,{t1,marks});
const frame = (title,t0,t1) => label(title,t0+.04,'left:160px;top:278px',t1);
const route = (pts,col=YL,sw=4) => LN(pts,{s:col,sw,del:.15});
const halo = (cx,cy,r,col=YL,delay=0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${col}" stroke-width="3" data-d="${Math.ceil(2*Math.PI*r)}" data-del="${delay}"/>`;
const dot = (cx,cy,r=9,col=YL,delay=0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" data-f="${delay}"/>`;

function rail(items,t0,t1,top=650,opts={}) {
  const gap=items.length>4?10:18;
  const fs=items.some(x=>String(x).length>20)?23:(items.length>3?27:31);
  const html=`<div style="display:flex;justify-content:center;align-items:stretch;gap:${gap}px;width:100%;height:100%">${items.map((x,i)=>
   `<div class="railCard" data-i="${i}" style="flex:1;min-width:0;max-width:440px;min-height:138px;border:3px solid ${i===0?YL:W};border-radius:10px;background:#000;padding:16px 14px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
     <span style="font:700 16px 'DejaVu Sans Mono';letter-spacing:.12em;color:${YL}">${String(i+1).padStart(2,'0')}</span>
     <span style="font:800 ${fs}px Inter;color:#fff;line-height:1.13;margin-top:9px">${String(x)}</span>
   </div>`).join('')}</div>`;
  const n=node(html,`left:${opts.left||220}px;top:${top}px;width:${opts.width||1480}px;height:${opts.height||166}px`,'dimmable');
  const stagger=opts.gap||Math.min(2.25,Math.max(.6,(t1-t0)/(items.length+1)));
  items.forEach((_,i)=>sfx(t0+.28+i*stagger,'click',.48));
  item(t0,t1,n,(lt,t,it)=>{
    n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);
    n.querySelectorAll('.railCard').forEach((e,i)=>{const k=clamp((lt-.16-i*stagger)/.3);e.style.opacity=k;e.style.transform=`translateY(${(1-eo(k))*22}px)`;e.style.borderColor=k>.7?YL:W;});
  });
  return n;
}

function diagram(t0,t1,kind) {
  let s=DEFS;
  switch(kind) {
    case 'timeline':
      s+=route([[350,725],[650,725],[950,725],[1250,725],[1550,725]],W,3)+[350,650,950,1250,1550].map((x,i)=>dot(x,725,i===2?14:9,i===2?YL:W,.2+i*.2)).join('');break;
    case 'animals': {
      s+=route([[480,690],[1440,690]],W,3);
      [620,960,1300].forEach((x,i)=>{const c=i===1?YL:W;s+=`<path d="M${x-105} 665 Q${x-95} 620 ${x-35} 622 L${x+34} 622 Q${x+92} 624 ${x+102} 661 L${x+120} 668 L${x+101} 680 L${x-96} 680Z" fill="none" stroke="${c}" stroke-width="4"/><path d="M${x-62} 678 L${x-58} 727 M${x+50} 678 L${x+54} 727" fill="none" stroke="${c}" stroke-width="4"/>`;});
      s+=route([[548,744],[1430,744]],YL,3);break;
    }
    case 'field':
      for(let i=0;i<7;i++) s+=`<path d="M360 ${610+i*43} Q700 ${570+i*43} 960 ${610+i*43} T1560 ${610+i*43}" fill="none" stroke="${i%2?W:YL}" stroke-width="${i===3?4:2}" data-d="1220" data-del="${(i*.1).toFixed(1)}"/>`;
      s+=route([[960,575],[740,520]],W,3)+route([[960,575],[1180,520]],YL,3)+halo(960,575,26,W,.2);break;
    case 'split':
      s+=route([[960,520],[960,825]],YL,4)+BOX(370,555,460,235,{s:W,sw:3})+BOX(1090,555,460,235,{s:YL,sw:4})+route([[530,675],[780,675]],W,4)+route([[1140,675],[1400,675]],YL,4);break;
    case 'layers':
      s+=BOX(480,590,960,80,{s:W,sw:3})+BOX(580,690,760,80,{s:YL,sw:3,del:.25})+BOX(680,790,560,70,{s:W,sw:3,del:.5});break;
    case 'balance':
      s+=route([[960,535],[960,765]],W,5)+route([[600,570],[1320,570]],YL,5)+route([[650,570],[590,710]],W,3)+route([[1270,570],[1330,710]],W,3)+route([[500,715],[700,715]],YL,4)+route([[1220,715],[1420,715]],W,4)+route([[810,800],[1110,800]],W,5);break;
    case 'flow':
      [400,815,1230].forEach((x,i)=>s+=BOX(x,615,290,150,{s:i===1?YL:W,sw:4}));s+=route([[690,690],[815,690]],YL,5)+route([[1105,690],[1230,690]],YL,5);break;
    case 'bars':
      s+=route([[470,815],[1450,815]],W,3)+BOX(550,650,210,165,{s:W,sw:3,fill:'#000'})+BOX(855,600,210,215,{s:YL,sw:4,fill:'#000'})+BOX(1160,690,210,125,{s:W,sw:3,fill:'#000'})+route([[655,635],[655,815]],W,2)+route([[960,585],[960,815]],YL,2)+route([[1265,675],[1265,815]],W,2);break;
    case 'network':
      [0,1,2,3,4,5].forEach(i=>{const a=i*Math.PI/3,x=960+Math.cos(a)*250,y=680+Math.sin(a)*130;s+=route([[960,680],[x,y]],i%2?W:YL,3)+dot(x,y,11,i%2?W:YL,.2+i*.12);});s+=halo(960,680,43,YL,.4);break;
    case 'stairs':
      s+=BOX(500,735,210,100,{s:W,sw:3})+BOX(710,675,210,160,{s:YL,sw:3})+BOX(920,615,210,220,{s:W,sw:3})+BOX(1130,555,210,280,{s:YL,sw:3})+route([[1340,835],[1510,835]],W,3);break;
    case 'book':
      s+=`<path d="M960 610 Q760 540 560 600 V810 Q770 750 960 820 Q1150 750 1360 810 V600 Q1160 540 960 610Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1600"/>`+route([[960,610],[960,820]],W,3)+route([[650,665],[840,690]],W,2)+route([[1080,690],[1270,665]],YL,2);break;
    case 'mirror':
      s+=BOX(700,530,520,300,{s:W,sw:3,r:230})+route([[960,500],[960,860]],YL,3)+route([[610,700],[700,700]],W,3)+route([[1220,700],[1310,700]],YL,3);break;
    case 'check':
      [610,850,1090,1330].forEach((x,i)=>{s+=BOX(x,620,150,150,{s:i===0?YL:W,sw:3});s+=route([[x+30,695],[x+62,725],[x+119,655]],YL,4);});break;
    case 'rings':
      s+=halo(960,690,80,YL,.1)+halo(960,690,155,W,.35)+halo(960,690,230,YL,.6)+route([[650,845],[960,845],[1270,845]],W,3);break;
    case 'night':
      s+=halo(960,685,130,W,.15)+route([[960,685],[960,590]],YL,4)+route([[650,825],[850,825],[1050,825],[1250,825]],YL,3)+[650,850,1050,1250].map((x,i)=>dot(x,825,8,W,.2+i*.3)).join('');break;
    case 'grid':
      [0,1,2,3].forEach(i=>[0,1,2,3].forEach(j=>s+=BOX(620+j*170,590+i*70,145,50,{s:(i+j)%2?W:YL,sw:2,del:(i*4+j)*.05})));break;
    case 'road':
      s+=route([[400,780],[640,660],[880,780],[1120,660],[1360,780],[1600,660]],W,5)+route([[400,840],[640,720],[880,840],[1120,720],[1360,840],[1600,720]],YL,3);break;
    case 'focus':
      s+=halo(960,685,82,YL,.1)+route([[960,505],[960,585]],W,3)+route([[960,785],[960,865]],W,3)+route([[680,685],[870,685]],W,3)+route([[1050,685],[1240,685]],YL,3);break;
    default:
      s+=BOX(620,565,680,260,{s:YL,sw:4})+route([[620,695],[1300,695]],W,3);
  }
  return sv(t0,t1,s,fullW,1920,1080,.75);
}

function verseBeat(b) {
  frame(b.head,b.t,b.z);
  paper(b.t+.12,'left:210px;top:370px;width:1500px;height:390px;padding:26px 34px',`<div class="hd" style="color:#5a4d39">KUTIPAN ARAB · ${b.ref||'AL-QUR’AN'}</div>`,b.z);
  if(b.ar) arabic(b.ar,'left:270px;top:475px;width:1380px;text-align:center;font-size:'+(b.fs||50)+'px;line-height:1.72;color:#111',b.arAt??b.t+.35,b.arDur??Math.min(4.2,(b.z-b.t)*.72),b.arEnd??b.z);
  if(b.ar2) arabic(b.ar2,'left:300px;top:630px;width:1320px;text-align:center;font-size:'+(b.fs2||39)+'px;line-height:1.55;color:#111',b.ar2At,b.ar2Dur||1.2,b.z);
  chip(b.ref||'AL-QUR’AN',b.t+.25,'left:790px;top:800px',b.z,'#7a5a12');
}
function contentBeat(b) {
  frame(b.head,b.t,b.z);
  diagram(b.t+.16,b.z,b.shape||'focus');
  if(b.copy) line(b.t+.25,b.z,'left:295px;top:395px;width:1330px;min-height:95px',b.copy,{fs:b.fs||40,iv:b.iv||.017,c:b.color||W,w:800,align:'center'});
  if(b.sub) line(b.t+.5,b.z,'left:370px;top:505px;width:1180px;min-height:50px',b.sub,{fs:b.subFs||27,iv:.014,c:YL,w:650,align:'center'});
  if(b.items) rail(b.items,b.t+.42,b.z,b.railTop||650,{width:1490,height:160,gap:b.gap});
  if(b.ref) chip(b.ref,b.t+.45,'left:820px;top:830px',b.z,'#7a5a12');
}
function sourceBeat(b) {
  const TAB={type:1.0,scan:4.4,res:10.2,click:14.6,det:16.0};
  searchFind(b.t,b.z,{
    tabTitle:'Episode 31 · penelusuran sumber',css:'left:210px;top:110px',
    q:'من زوج كريمته من فاسق',count:4,pick:3,shelfPick:2,scroll:0,times:TAB,
    shelf:[
      ['Al-Qur’an · Al-An‘ām 6:136','القرآن'],
      ['Tafsir Ibn Kathir · 6:136','ابن كثير'],
      ['Ihya · Adab al-Nikah','إحياء علوم الدين'],
      ['Shu‘ab al-Iman','شعب الإيمان'],
      ['Tadhkirat al-Huffaz','تذكرة الحفاظ']
    ],
    results:[
      {title:'Al-Qur’an · Al-An‘ām 6:136',tag:'AYAT',ar:'مِنَ الْحَرْثِ وَالْأَنْعَامِ نَصِيبًا',sub:'Ayat tentang bagian hasil tanaman dan ternak.'},
      {title:'Ibn Kathir · Tafsir 6:136',tag:'TAFSIR',ar:'فَمَا كَانَ لِشُرَكَائِهِمْ فَلَا يَصِلُ',sub:'Uraian tentang pembagian hasil tanaman dan ternak.'},
      {title:'Al-Ghazali · Ihya · Adab al-Nikah',tag:'NASIHAT',ar:'آدَابُ النِّكَاحِ',sub:'Pertimbangan wali dalam memilih calon suami.'},
      {title:'Al-Bayhaqi · Shu‘ab al-Iman',tag:'ATSAR AL-SHA‘BI',ar:'مَنْ زَوَّجَ كَرِيمَتَهُ مِنْ فَاسِقٍ',sub:'Redaksi sejenis dinukil sebagai ucapan al-Sha‘bi.'}
    ],
    det:{title:'PENELUSURAN · AL-AN‘ĀM 6:136',ar:'مُرَاجَعَةُ الْمَصَادِرِ',rows:[
      ['01 · AYAT','QS 6:136 · hasil tanaman dan ternak.'],
      ['02 · TAFSIR','Ibn Kathir menguraikan pembagian hasil.'],
      ['03 · HITUNGAN','165 Kūfan; 167 Makki/Madani; 164 Syami/Basri.'],
      ['04 · TURUN','Riwayat tentang pengecualian ayat tidak tunggal.'],
      ['05 · ANAS','Jalur tercatat dalam Ibn Hibban, Ibn ‘Adi, Ibn al-Jawzi.'],
      ['06 · AL-SHA‘BI','Redaksi sejenis dinukil sebagai atsar dalam Shu‘ab al-Iman.'],
      ['07 · AL-GHAZALI','Ihya · Kitāb Ādāb al-Nikāḥ · nasihat bagi wali.']
    ],quote:'◆ PUSTAKA KITAB · REDAKSI DITELUSURI TERPISAH'}
  });
  camTour(b.t,b.z,TAB);
}

const B=[
 {t:0,z:7.2,code:'/dossier',mode:'intro',head:'MENGENAL AL-QUR’AN · EPISODE 31',copy:'SURAH AL-AN‘ĀM',sub:'QS 6:136 · BAGIAN HASIL LADANG DAN TERNAK'},
 {t:7.2,z:16.3,code:'/kinetic-type',head:'PEMBUKAAN · SURAH KEENAM',copy:'Surah keenam dalam Al-Qur’an',items:['01','02','03','04','05','06 · AL-AN‘ĀM'],shape:'timeline',fs:42,gap:.7},
 {t:16.3,z:33.1,code:'/timeline',head:'PENGANTAR SURAH',copy:'Turun sebelum hijrah · menurut penuturan',items:['MAKKAH','6 AYAT · MADANIYAH','MADINAH'],shape:'timeline',fs:37,gap:2.8},
 {t:33.1,z:47.5,code:'/badge',head:'AL-AN‘ĀM · JUMLAH AYAT',copy:'165 ayat',sub:'Hitungan yang disebut penceramah',items:['UNTA','SAPI','KAMBING'],shape:'animals',fs:62,gap:1.1},
 {t:47.5,z:56.4,code:'/mosaic',head:'NAMA SURAH · AL-AN‘ĀM',copy:'Hewan ternak disebut dalam surah',items:['الْأَنْعَام','ULANGAN KATA','JUDUL SURAH'],shape:'grid',fs:39,gap:1.2},
 {t:56.4,z:65.4,code:'/callout',head:'RUJUKAN UTAMA',copy:'QS Al-An‘ām · ayat 136',sub:'Hasil tanaman · ternak · pembagian bagian',items:['RUJUKAN','BACAAN AYAT'],shape:'focus',ref:'QS 6:136'},
 {t:65.4,z:70.4,code:'/scripture',mode:'verse',head:'SEBELUM QS AL-AN‘ĀM · 6:136',ref:'QS 6:136',ar:'أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ',fs:48,arDur:3.8,ar2:'وَجَعَلُوا لِلَّهِ مِمَّا ذَرَأَ',ar2At:69.5,ar2Dur:.75,fs2:37},
 {t:70.4,z:80.4,code:'/scripture',mode:'verse',head:'QS AL-AN‘ĀM · 6:136',ref:'QS 6:136',ar:'مِنَ الْحَرْثِ وَالْأَنْعَامِ نَصِيبًا فَقَالُوا هَٰذَا لِلَّهِ بِزَعْمِهِمْ وَهَٰذَا لِشُرَكَائِنَا فَمَا كَانَ لِشُرَكَائِهِمْ فَلَا يَصِلُ',fs:41,arDur:8.7},
 {t:80.4,z:91.3,code:'/citation',mode:'verse',head:'QS AL-AN‘ĀM · 6:136',ref:'QS 6:136',ar:'إِلَى اللَّهِ وَمَا كَانَ لِلَّهِ فَهُوَ يَصِلُ إِلَىٰ شُرَكَائِهِمْ سَاءَ مَا يَحْكُمُونَ',fs:44,arDur:8.0},
 {t:91.3,z:99.8,code:'/field',head:'PENJELASAN PENCERAMAH · QS 6:136',copy:'Bagian hasil ladang dan ternak',sub:'Ditetapkan untuk Allah dan sekutu',items:['الْحَرْث','الْأَنْعَام','نَصِيبًا'],shape:'field',fs:42,gap:1.4},
 {t:99.8,z:114.5,code:'/split-screen',head:'PEMBAGIAN MENURUT AYAT',copy:'“Ini untuk Allah” · “ini untuk berhala kami”',sub:'Bagian sekutu tidak diserahkan kepada Allah',items:['BAGIAN','SEKUTU','PERBANDINGAN'],shape:'split',fs:37,gap:1.8},
 {t:114.5,z:131.8,code:'/layers',head:'CONTOH LISAN · HASIL TERNAK',copy:'Unta · hasilnya digunakan di jalan Allah',sub:'Sedekah · fakir miskin · anak yatim',items:['HASIL','SEDEKAH','BANTUAN'],shape:'layers',fs:38,gap:2.0},
 {t:131.8,z:139.5,code:'/balance',head:'BAGIAN YANG LAIN',copy:'Hasil ternak untuk berhala',sub:'Dua alokasi dalam ilustrasi penceramah',items:['UNTUK ALLAH','UNTUK BERHALA'],shape:'balance',fs:38,gap:1.6},
 {t:139.5,z:153.4,code:'/infographic',head:'KETIKA SATU BAGIAN KOSONG',copy:'Hasil dari bagian “Allah” dipindahkan',sub:'Diserahkan kepada penjaga berhala · menurut contoh',items:['HASIL ADA','DIALIHKAN'],shape:'flow',fs:37,gap:2.0},
 {t:153.4,z:166.5,code:'/bar-chart',head:'DUA KEADAAN · CONTOH LISAN',copy:'“Allah Mahakaya” · alasan yang disebutkan',sub:'Jika hasil untuk berhala tersedia, tetap dipertahankan',items:['HASIL A','HASIL B','ALOKASI'],shape:'bars',fs:36,gap:2.1},
 {t:166.5,z:178.2,code:'/callout',head:'PENUTUP CONTOH AYAT',copy:'Tidak menyerahkan bagian untuk jalan Allah',sub:'سَاءَ مَا يَحْكُمُونَ · penutup QS 6:136',items:['BAGIAN','KEPUTUSAN'],shape:'focus',fs:36,gap:2.2},
 {t:178.2,z:194.4,code:'/reflection',head:'AJAKAN MERENUNG',copy:'Periksa kembali keputusan kita',sub:'Adakah pilihan kita menyerupai contoh tadi?',items:['TINGKAH LAKU','KEPUTUSAN','RENUNGAN'],shape:'mirror',fs:41,gap:2.0},
 {t:194.4,z:210.8,code:'/mosaic',head:'CONTOH · EKONOMI SEDANG BAIK',copy:'Makan · pakaian · jalan-jalan · perhiasan',sub:'Sosial dan keagamaan juga berjalan',items:['MAKAN','PAKAIAN','JALAN','PERHIASAN','SOSIAL','AGAMA'],shape:'grid',fs:35,gap:1.75},
 {t:210.8,z:230.1,code:'/decision-matrix',head:'SAAT USAHA MEROSOT',copy:'Yang pertama kadang dikurangi: urusan keagamaan',sub:'Bantuan dibatasi · kebutuhan lain tetap',items:['USAHA TURUN','BANTUAN','KEAGAMAAN'],shape:'bars',fs:38,gap:2.1},
 {t:230.1,z:246.6,code:'/quote',head:'CONTOH JAWABAN · PENUTURAN',copy:'“Maaf, ekonomiku sedang tidak baik.”',sub:'Kondisi ini dikhawatirkan menyerupai contoh ayat',items:['MINTA TOLONG','MENOLAK','RENUNGAN'],shape:'split',fs:38,gap:2.0},
 {t:246.6,z:252.0,code:'/citation',head:'NASIHAT · QS 6:136',copy:'“Keputusan yang sangat jahat.”',sub:'Penjelasan penceramah atas ayat',items:['NASIHAT','KEPUTUSAN'],shape:'focus',fs:36,gap:1.1},
 {t:252.0,z:269.0,code:'/roadmap',head:'PENDIDIKAN DUA ANAK · CONTOH LISAN',copy:'Sekolah umum · sekolah agama/pesantren',sub:'Ketika ekonomi lancar, dua jalur diteruskan',items:['UMUM','AGAMA','KEDUANYA'],shape:'stairs',fs:36,gap:1.9},
 {t:269.0,z:282.9,code:'/decision-matrix',head:'KETIKA EKONOMI MEROSOT',copy:'Sekolah agama yang biasanya dihentikan',sub:'Sekolah umum diteruskan · menurut contoh audio',items:['UMUM','AGAMA','PILIHAN'],shape:'split',fs:37,gap:1.8},
 {t:282.9,z:303.7,code:'/blueprint',head:'JIKA HARUS MENGHENTIKAN SEKOLAH',copy:'“Hentikan keduanya” · atau lanjutkan belajar agama',sub:'Saran ini ditampilkan sebagai penjelasan penceramah',items:['PILIHAN A','PILIHAN B','PERTIMBANGAN'],shape:'flow',fs:34,gap:2.3},
 {t:303.7,z:321.5,code:'/layers',head:'RANGKUMAN PENCERAMAH',copy:'Bagian untuk Allah jangan dikurangi',sub:'Jika perlu berhemat · kurangi semua pos',items:['JANGAN HAPUS','KURANGI SEMUA','TETAP ADA'],shape:'layers',fs:38,gap:2.0},
 {t:321.5,z:337.1,code:'/bar-chart',head:'CONTOH ANGGARAN BULANAN',copy:'Rp200 ribu · makan · kebutuhan · sedekah',sub:'Tiga pos bernilai sama dalam ilustrasi audio',items:['MAKAN · 200 RIBU','PAKAIAN · 200 RIBU','SEDEKAH · 200 RIBU'],shape:'bars',fs:32,gap:2.2},
 {t:337.1,z:356.0,code:'/balance',head:'SAAT PENGHASILAN TIDAK LANCAR',copy:'Semua pos dikurangi · alokasi ibadah tidak dihapus',sub:'سَاءَ مَا يَحْكُمُونَ · keputusan yang tidak baik',items:['PENGELUARAN','IBADAH','SEDEKAH'],shape:'balance',fs:36,gap:2.2},
 {t:356.0,z:365.0,code:'/checklist',head:'KEPUTUSAN YANG BAIK · CONTOH LISAN',copy:'Sedekah · membantu orang · menolong tetangga',sub:'Sisihkan ruang untuk berbuat baik',items:['SEDEKAH','BANTUAN','TETANGGA'],shape:'check',fs:36,gap:1.25},
 {t:365.0,z:377.3,code:'/choice',head:'CONTOH · MENERIMA MENANTU',copy:'Dua orang datang melamar',sub:'Pertimbangan agama dan keadaan hidup',items:['PELAMAR 01','PELAMAR 02'],shape:'split',fs:40,gap:2.0},
 {t:377.3,z:393.4,code:'/versus',head:'DUA PILIHAN · MENURUT CERAMAH',copy:'Agama baik · hidup sederhana  /  kaya · agama diremehkan',sub:'Kontras sesuai ucapan, tanpa menggambar individu',items:['AGAMA BAIK','KAYA','AGAMA DIREMEHKAN'],shape:'split',fs:33,gap:2.0},
 {t:393.4,z:396.9,code:'/callout',head:'PENILAIAN PENCERAMAH',copy:'“سَاءَ مَا يَحْكُمُونَ”',sub:'Pilihan yang disebutnya jahat',items:['DUNIA','AGAMA'],shape:'focus',fs:41,gap:1.0},
 {t:396.9,z:436.9,code:'/search',mode:'source',head:'◆ PUSTAKA KITAB'},
 {t:436.9,z:447.7,code:'/roadmap',head:'DOA · PENUTUP PEMBAHASAN',copy:'Kekuatan iman · menjadi hamba yang bertakwa',sub:'Insyaallah · Surah Al-An‘ām dilanjutkan',items:['IMAN','TAKWA','KAJIAN BERIKUTNYA'],shape:'timeline',fs:37,gap:1.8},
 {t:447.7,z:462.5,code:'/poetry',head:'السَّلَامُ عَلَيْكَ يَا نَبِيَّ اللَّهِ',copy:'السَّلَامُ عَلَيْكَ يَا رَسُولَ اللَّهِ',sub:'Tipografi Arab · tanpa menggambar Nabi',items:['السَّلَامُ عَلَيْكَ','يَا نَبِيَّ اللَّهِ'],shape:'rings',fs:36,gap:4.0},
 {t:462.5,z:477.6,code:'/quote',head:'السَّلَامُ عَلَيْكَ يَا حَبِيبَ اللَّهِ',copy:'السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللَّهِ الصَّالِحِينَ',sub:'Pola geometri tipis · lafaz mengikuti audio',items:['حَبِيبَ اللَّهِ','عِبَادِ اللَّهِ الصَّالِحِينَ'],shape:'rings',fs:31,gap:4.0},
 {t:477.6,z:489.9,code:'/kinetic-type',head:'ذِكْرٌ',copy:'لَا إِلَهَ إِلَّا اللَّهُ',sub:'Diulang mengikuti suara penceramah',items:['لَا إِلَهَ إِلَّا اللَّهُ','لَا إِلَهَ إِلَّا اللَّهُ','لَا إِلَهَ إِلَّا اللَّهُ'],shape:'rings',fs:48,gap:3.5},
 {t:489.9,z:504.8,code:'/prayer',head:'ذِكْرٌ وَكَلِمَةُ الْحَقِّ',copy:'مُحَمَّدٌ رَسُولُ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ',sub:'كَلِمَةُ الْحَقِّ عَلَيْهَا نَحْيَا وَعَلَيْهَا نَمُوتُ وَعَلَيْهَا نُبْعَثُ',items:['كَلِمَةُ الْحَقِّ','عَلَيْهَا نَحْيَا','عَلَيْهَا نَمُوتُ'],shape:'night',fs:32,gap:3.2},
 {t:504.8,z:511.8,code:'/du\'a',head:'دُعَاءٌ لِفِلَسْطِين',copy:'اللَّهُمَّ انْصُرْ إِخْوَانَنَا الْمُجَاهِدِينَ فِي فِلَسْطِين',sub:'Tipografi dan garis cahaya · tanpa peta/gambaran konflik',items:['دُعَاءٌ','فِلَسْطِين'],shape:'night',fs:34,gap:2.4},
 {t:511.8,z:518.5,code:'/prayer',head:'دُعَاءٌ',copy:'وَخُصُوصًا',sub:'Lafaz berikutnya kurang pasti di transkrip; tidak ditebak.',items:['الْمُسْلِمِينَ','الْمُسْلِمَاتِ'],shape:'focus',fs:49,gap:2.4},
 {t:518.5,z:525.5,code:'/dossier',mode:'outro',head:'PENUTUP · EPISODE 31',copy:'MENGENAL AL-QUR’AN · SURAH AL-AN‘ĀM',sub:'QS 6:136 · BAGIAN HASIL LADANG DAN TERNAK',ar:'وَالْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ',arAt:518.7,arDur:4.0,arEnd:522.85,ar2:'وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ',ar2At:522.9,ar2Dur:2.1,arEnd2:525.25},
 {t:525.5,z:527.882449,code:'/teaser',head:'MENGENAL AL-QUR’AN · EPISODE 31',copy:'SURAH AL-AN‘ĀM',sub:'@alurziyadahku',items:['بِإِذْنِ اللَّهِ'],shape:'focus',fs:32,gap:.6}
];

// Validasi urutan, durasi penuh, dan rentang jumlah kode visual.
if(Math.abs(B[0].t)>1e-6||Math.abs(B[B.length-1].z-TOTAL)>0.002) throw new Error('Rentang visual tidak menutup durasi Ep31.');
for(let i=1;i<B.length;i++) if(Math.abs(B[i].t-B[i-1].z)>.002) throw new Error(`Celah/overlap adegan antara beat ${i} dan ${i+1}`);
function renderBeat(b,i){
  scene(b.t,b.z,{cut:i%3===0?'none':'clean'});
  codeTag(b.t,b.z,String(i+1).padStart(2,'0'),b.code);
  if(b.mode==='source'){sourceBeat(b);return;}
  if(b.mode==='verse'){verseBeat(b);return;}
  if(b.mode==='intro'){
    label(b.head,b.t+.05,'left:600px;top:220px',b.z);
    mePol('left:190px;top:365px',b.t+.18,b.z,-3,330);
    line(b.t+.3,b.z,'left:600px;top:400px;width:1120px',b.copy,{fs:72,c:YL,align:'left',iv:.019});
    line(b.t+1.15,b.z,'left:605px;top:515px;width:1100px',b.sub,{fs:27,align:'left',iv:.015});
    rail(['EPISODE 31','SURAH AL-AN‘ĀM','QS 6:136'],b.t+.9,b.z,690,{left:600,width:1120,height:125,gap:1.3});
    diagram(b.t+.4,b.z,'timeline');return;
  }
  if(b.mode==='outro'){
    label(b.head,b.t+.05,'left:600px;top:260px',b.z);
    mePol('left:200px;top:355px',b.t+.15,b.z,-3,320);
    line(b.t+.2,b.z,'left:620px;top:375px;width:1120px',b.copy,{fs:39,c:YL,align:'left',iv:.018});
    line(b.t+.3,b.z,'left:620px;top:450px;width:1120px',b.sub,{fs:25,align:'left',iv:.014});
    if(b.ar) arabic(b.ar,'left:620px;top:565px;width:1110px;text-align:center;font-size:39px;color:#fff',b.arAt,b.arDur,b.arEnd);
    if(b.ar2) arabic(b.ar2,'left:620px;top:640px;width:1110px;text-align:center;font-size:35px;color:#fff',b.ar2At,b.ar2Dur,b.arEnd2);
    sub2('left:640px;top:760px',b.t+.5,b.z);
    return;
  }
  contentBeat(b);
}
B.forEach(renderBeat);
const USED_CODES=new Set(B.map(x=>x.code));
if(USED_CODES.size<20||USED_CODES.size>30) throw new Error('Jumlah kode visual Ep31 di luar batas 20–30: '+USED_CODES.size);
