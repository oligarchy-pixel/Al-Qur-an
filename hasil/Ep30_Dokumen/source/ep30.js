// =====================================================================
// EP30 · MENGENAL AL-QUR'AN · QS AL-MA'IDAH
// MP3 pengguna dipertahankan utuh. Visual 2D abstrak; tidak menggambar
// Allah, Nabi Isa, Maryam, Sahabat, malaikat, Hawariyyun, atau individu.
const W = '#ffffff', YL = Y, CREAM = '#f7f2e7';
const fullW = 'left:0;top:0';
const line = (t0, t1, css, text, o = {}) => kin(
  node('', css + `;font:${o.w || 760} ${o.fs || 40}px Inter;color:${o.c || W};line-height:${o.lh || 1.2};text-align:${o.align || 'center'}`),
  text, t0, { iv: o.iv || .03, marks: o.m || [], t1 }
);
const arabic = (text, css, t0, dur, t1, marks = []) => arw(
  node(text, css + ';font-family:Amiri,serif;direction:rtl;unicode-bidi:isolate'), t0, dur, { t1, marks }
);
const frame = (title, t0, t1) => label(title, t0 + .05, 'left:160px;top:278px', t1);
const route = (pts, col = YL, sw = 4) => LN(pts, {s:col,sw,del:.22});
const halo = (cx, cy, r, col = YL, delay = 0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${col}" stroke-width="3" data-d="${Math.ceil(2*Math.PI*r)}" data-del="${delay}"/>`;
const dot = (cx, cy, r = 9, col = YL, delay = 0) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" data-f="${delay}"/>`;

function rail(items, t0, t1, top = 565, opts = {}) {
  const gap = items.length > 3 ? 14 : 22;
  const fs = items.some(x => String(x).length > 16) ? 24 : (items.length > 3 ? 27 : 31);
  const html = `<div style="display:flex;justify-content:center;align-items:stretch;gap:${gap}px;width:100%;height:100%">${items.map((x,i)=>
    `<div class="railCard" data-i="${i}" style="flex:1;min-width:0;max-width:440px;min-height:142px;border:3px solid ${i===0?YL:W};border-radius:10px;background:#000;padding:22px 18px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
      <span style="font:700 17px 'DejaVu Sans Mono';letter-spacing:.12em;color:${YL}">${String(i+1).padStart(2,'0')}</span>
      <span style="font:800 ${fs}px Inter;color:#fff;line-height:1.16;margin-top:10px">${String(x)}</span>
    </div>`).join('')}</div>`;
  const n = node(html, `left:${opts.left || 220}px;top:${top}px;width:${opts.width || 1480}px;height:${opts.height || 166}px`, 'dimmable');
  items.forEach((_,i)=>sfx(t0 + .35 + i*(opts.gap || .7),'click',.55));
  item(t0,t1,n,(lt,t,it)=>{
    n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);
    n.querySelectorAll('.railCard').forEach((e,i)=>{
      const k=clamp((lt-.22-i*(opts.gap || .7))/.28);
      e.style.opacity=k;
      e.style.transform=`translateY(${(1-eo(k))*22}px)`;
      e.style.borderColor=k>.7?YL:W;
    });
  });
  return n;
}

function diagram(t0,t1,kind) {
  let s = DEFS;
  switch(kind) {
    case 'triad':
      s += route([[570,650],[840,570],[1080,570],[1350,650]],W)+route([[570,650],[960,765],[1350,650]],YL,3)+
        [570,960,1350].map((x,i)=>BOX(x-92,560,184,124,{s:i===1?YL:W,sw:4})).join(''); break;
    case 'timeline':
      s += route([[360,710],[620,710],[880,710],[1140,710],[1400,710],[1640,710]],W)+
        [360,620,880,1140,1400,1640].map((x,i)=>dot(x,710,i===2?13:9,i===2?YL:W,.2+i*.25)).join(''); break;
    case 'layers':
      s += BOX(570,510,780,82,{s:W,sw:3})+BOX(650,615,620,82,{s:YL,sw:3,del:.35})+BOX(730,720,460,82,{s:W,sw:3,del:.7}); break;
    case 'flow':
      s += BOX(350,570,290,150,{s:W,sw:3})+BOX(815,570,290,150,{s:YL,sw:4})+BOX(1280,570,290,150,{s:W,sw:3})+
        route([[640,645],[815,645]],YL,5)+route([[1105,645],[1280,645]],YL,5); break;
    case 'balance':
      s += route([[960,485],[960,740]],W,5)+route([[650,545],[1270,545]],YL,5)+route([[705,545],[650,670]],W,3)+route([[1215,545],[1270,670]],W,3)+
        route([[555,675],[745,675]],YL,4)+route([[1175,675],[1365,675]],YL,4)+route([[820,760],[1100,760]],W,5)+route([[960,740],[820,800]],W,4)+route([[960,740],[1100,800]],W,4); break;
    case 'split':
      s += route([[960,430],[960,830]],YL,4)+BOX(350,500,470,245,{s:W,sw:3})+BOX(1100,500,470,245,{s:W,sw:3}); break;
    case 'bars':
      s += route([[490,790],[1430,790]],W,3)+BOX(610,640,250,150,{s:W,sw:3,fill:'#000'})+BOX(1060,480,250,310,{s:YL,sw:4,fill:'#000'})+
        route([[735,635],[735,790]],W,2)+route([[1185,475],[1185,790]],YL,2); break;
    case 'network':
      s += [0,1,2,3,4,5,6].map(i=>{const a=i*Math.PI*2/7,x=960+Math.cos(a)*255,y=635+Math.sin(a)*145;return route([[960,635],[x,y]],i%2?W:YL,2)+dot(x,y,10,i%2?W:YL,.2+i*.16);}).join('')+halo(960,635,45,YL,.4); break;
    case 'document':
      s += BOX(600,475,720,315,{s:W,sw:4})+route([[700,565],[1220,565]],YL,4)+route([[700,635],[1110,635]],W,3)+route([[700,695],[1160,695]],W,3); break;
    case 'road':
      s += route([[430,795],[620,695],[810,795],[1000,695],[1190,795],[1380,695],[1570,795]],W,6)+
        route([[430,845],[620,745],[810,845],[1000,745],[1190,845],[1380,745],[1570,845]],YL,4); break;
    case 'night':
      s += halo(960,625,125,W,.15)+route([[960,625],[960,540]],YL,4)+route([[960,625],[1030,625]],W,3)+
        route([[650,760],[850,760],[1050,760],[1250,760]],YL,3)+[650,850,1050,1250].map((x,i)=>dot(x,760,8,W,.5+i*.32)).join(''); break;
    case 'bowl':
      s += `<path d="M620 620 Q960 900 1300 620" fill="none" stroke="${W}" stroke-width="5" data-d="1030" data-del=".2"/>`+
        route([[665,620],[1255,620]],YL,4)+halo(960,610,58,W,.6)+route([[760,735],[1160,735]],YL,3); break;
    case 'grid':
      s += [0,1,2,3].map(i=>[0,1,2,3].map(j=>BOX(650+j*155,500+i*70,135,55,{s:(i+j)%2?W:YL,sw:2,del:(i*4+j)*.08})).join('')).join(''); break;
    case 'rings':
      s += halo(960,640,65,YL,.1)+halo(960,640,130,W,.35)+halo(960,640,195,YL,.65)+route([[650,820],[960,820],[1270,820]],W,3); break;
    case 'checks':
      s += [0,1,2,3].map(i=>BOX(530+i*220,590,150,150,{s:i===0?YL:W,sw:3})).join('')+
        [0,1,2,3].map(i=>route([[560+i*220,665],[590+i*220,695],[650+i*220,625]],YL,4)).join(''); break;
    case 'stairs':
      s += BOX(520,705,210,105,{s:W,sw:3})+BOX(730,635,210,175,{s:YL,sw:3})+BOX(940,565,210,245,{s:W,sw:3})+BOX(1150,495,210,315,{s:YL,sw:3}); break;
    case 'pages':
      s += BOX(500,525,400,250,{s:W,sw:3})+BOX(1020,525,400,250,{s:YL,sw:3})+route([[900,650],[1020,650]],YL,4); break;
    case 'dots':
      s += route([[420,690],[680,690],[940,690],[1200,690],[1500,690]],W,3)+[420,680,940,1200,1500].map((x,i)=>dot(x,690,i===2?15:10,i===2?YL:W,.2+i*.25)).join(''); break;
    case 'focus':
      s += halo(960,635,70,YL,.1)+route([[960,430],[960,520]],W,3)+route([[960,750],[960,835]],W,3)+route([[620,635],[850,635]],W,3)+route([[1070,635],[1300,635]],W,3); break;
    default:
      s += BOX(620,525,680,260,{s:YL,sw:4})+route([[620,655],[1300,655]],W,3);
  }
  return sv(t0,t1,s,fullW,1920,1080,.8);
}

function quoteCard(b) {
  frame(b.head,b.t,b.z);
  paper(b.t+.08,'left:185px;top:382px;width:1550px;height:445px;padding:30px 36px',
    '<div class="hd">TEKS ARAB · RUJUKAN TERCANTUM</div>',b.z);
  arabic(b.ar,'left:255px;top:470px;width:1410px;text-align:center;font-size:'+(b.fs||49)+'px;line-height:1.72;color:#111',b.arAt||b.t+.3,b.arDur||3.4,b.z,b.marks||[]);
  if (b.copy) line(b.copyAt||b.t+2.1,b.z,'left:290px;top:700px;width:1340px',b.copy,{fs:b.copyFs||31,c:'#111',w:700,align:'center'});
  chip(b.ref,b.t+.25,'left:735px;top:840px',b.z,YL);
}

function speechCard(b) {
  frame(b.head,b.t,b.z);
  diagram(b.t+.35,b.z,b.shape||'split');
  paper(b.t+.12,'left:370px;top:405px;width:1180px;height:225px;padding:24px 30px',
    `<div class="hd">${b.label||'PENJELASAN PENYAMPAI'}</div>`,b.z);
  if (b.copy) line(b.t+.45,b.z,'left:420px;top:510px;width:1080px',b.copy,{fs:b.fs||37,c:'#111',w:760});
  if (b.items) rail(b.items,b.t+.55,b.z,690,{width:1390,height:150,gap:1.0});
}

const B = [
  {t:0,z:5,code:'/dossier',mode:'intro',head:'MENGENAL AL-QUR’AN · EPISODE 30',copy:'SURAH AL-MA’IDAH',sub:'TAUHID · KEPEMIMPINAN · KEADILAN · NIKMAT HALAL'},
  {t:5,z:9,code:'/kinetic-type',mode:'cards',head:'PEMBUKAAN',copy:'Melanjutkan pembahasan Surah Al-Ma’idah',items:['SURAH','PEMBAHASAN','EPISODE 30'],shape:'timeline'},
  {t:9,z:19,code:'/split-screen',mode:'cards',head:'POKOK AKIDAH',copy:'Nasihat dalam pembahasan tentang Nabi Isa',items:['TAUHID','AJARAN TENTANG TUHAN','KEMBALI KE SERUAN ALLAH'],shape:'triad'},
  {t:19,z:23.3,code:'/quote',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN PENYAMPAI · BUKAN TEKS AYAT',copy:'“Tuhan anak” · “Tuhan Bapa”',items:['TIGA','ANAK','BAPA'],shape:'split'},
  {t:23.3,z:29.9,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:72',ref:'QS 5:72',ar:'لَقَدْ كَفَرَ الَّذِينَ قَالُوا إِنَّ اللَّهَ هُوَ الْمَسِيحُ ابْنُ مَرْيَمَ',fs:45,arDur:4.0},
  {t:29.9,z:35.5,code:'/citation',mode:'speech',head:'TERJEMAHAN YANG DIUCAPKAN',label:'QS AL-MA’IDAH · 5:72',copy:'“Allah ialah Al-Masih putranya Maryam.”',shape:'pages',fs:38},
  {t:35.5,z:41,code:'/callout',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'PENUTURAN AUDIO',copy:'Makna “kafir” menurut penyampai',items:['PENJELASAN','BUKAN KUTIPAN AYAT'],shape:'focus',fs:34},
  {t:41,z:47.6,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:73',ref:'QS 5:73',ar:'لَقَدْ كَفَرَ الَّذِينَ قَالُوا إِنَّ اللَّهَ ثَالِثُ ثَلَاثَةٍ',fs:47,arDur:4.0},
  {t:47.6,z:52.8,code:'/quote',mode:'speech',head:'TERJEMAHAN YANG DIUCAPKAN',label:'UCAPAN PENYAMPAI · QS 5:73',copy:'“Allah salah satu dari tiga.”',shape:'triad',fs:38},
  {t:52.8,z:57.9,code:'/mindmap',mode:'cards',head:'PENJELASAN PENYAMPAI',copy:'Peralihan menuju keterangan tentang Isa',items:['AL-MASIH','ISA','MARYAM'],shape:'network'},
  {t:57.9,z:66.8,code:'/layers',mode:'cards',head:'PENJELASAN PENYAMPAI',copy:'Al-Masih Isa · utusan Allah · kalimat-Nya',items:['UTUSAN','KALIMAT','MARYAM'],shape:'layers'},
  {t:66.8,z:70,code:'/scripture',mode:'verse',head:'QS AN-NISA · 4:171',ref:'QS 4:171',ar:'أَلْقَاهَا إِلَى مَرْيَمَ وَرُوحٌ مِنْهُ',fs:54,arDur:2.6},
  {t:70,z:72.8,code:'/quote',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'PENJELASAN LISAN · QS 4:171',copy:'“Allah meniupkan ruh”',shape:'focus',fs:35},
  {t:72.8,z:74.8,code:'/scripture',mode:'verse',head:'QS AN-NISA · 4:171',ref:'QS 4:171',ar:'آمِنُوا بِاللَّهِ وَرُسُلِهِ',fs:58,arDur:1.7},
  {t:74.8,z:79.2,code:'/citation',mode:'speech',head:'QS 4:171 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Beriman kepada Allah dan rasul-rasul-Nya.',shape:'pages',fs:34},
  {t:79.2,z:82,code:'/scripture',mode:'verse',head:'QS AN-NISA · 4:171',ref:'QS 4:171',ar:'وَلَا تَقُولُوا ثَلَاثَةً انْتَهُوا خَيْرًا لَكُمْ',fs:49,arDur:2.4},
  {t:82,z:87.5,code:'/quote',mode:'speech',head:'QS 4:171 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Jangan mengatakan Tuhan itu tiga.',shape:'split',fs:35},
  {t:87.5,z:91.3,code:'/exploded-view',mode:'verse',head:'QS AN-NISA · 4:171',ref:'QS 4:171',ar:'إِنَّمَا اللَّهُ إِلَهٌ وَاحِدٌ سُبْحَانَهُ أَنْ يَكُونَ لَهُ وَلَدٌ',fs:47,arDur:3.3},
  {t:91.3,z:97.9,code:'/citation',mode:'speech',head:'QS 4:171 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Allah Maha Esa · Mahasuci dari mempunyai anak.',shape:'layers',fs:34},
  {t:97.9,z:110.5,code:'/callout',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'RUJUKAN · QS AL-MA’IDAH 5:116–118',copy:'Pertanyaan tentang penyembahan selain Allah',items:['RUJUKAN AYAT','PENJELASAN LISAN'],shape:'split',fs:35},
  {t:110.5,z:112.8,code:'/quote',mode:'speech',head:'JAWABAN DALAM PENUTURAN',label:'UCAPAN PENYAMPAI · BUKAN TEKS AYAT',copy:'“Tidak, ya Allah. Aku tidak menyuruh demikian.”',shape:'split',fs:31},
  {t:112.8,z:117.3,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:72',ref:'QS 5:72',ar:'وَقَالَ الْمَسِيحُ يَا بَنِي إِسْرَائِيلَ اعْبُدُوا اللَّهَ رَبِّي وَرَبَّكُمْ',fs:42,arDur:4.0},
  {t:117.3,z:123.4,code:'/citation',mode:'speech',head:'QS 5:72 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Beribadahlah kepada Allah, Tuhanku dan Tuhanmu.',shape:'pages',fs:34},
  {t:123.4,z:125.9,code:'/scripture',mode:'verse',head:'QS YUNUS · 10:106',ref:'QS 10:106',ar:'وَلَا تَدْعُ مِنْ دُونِ اللَّهِ مَا لَا يَنْفَعُكَ',fs:51,arDur:2.3},
  {t:125.9,z:133,code:'/quote',mode:'speech',head:'PENJELASAN PENYAMPAI · QS 10:106',label:'PENJELASAN LISAN · BUKAN TERJEMAH HARFIAH',copy:'Patung atau berhala selain Allah',shape:'split',fs:36},
  {t:133,z:137.7,code:'/versus',mode:'speech',head:'QS YUNUS · 10:106',label:'TERJEMAHAN LISAN',copy:'Tidak memberi manfaat.',items:['MANFAAT'],shape:'versus',fs:38},
  {t:137.7,z:151.1,code:'/cycle',mode:'cards',head:'DOA MEMOHON PETUNJUK',copy:'Mendoakan orang yang menyembah selain Allah',items:['DOA','PETUNJUK','MEMBUKA HATI'],shape:'rings'},
  {t:151.1,z:153.4,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:118',ref:'QS 5:118',ar:'إِنْ تُعَذِّبْهُمْ فَإِنَّهُمْ عِبَادُكَ',fs:49,arDur:1.1},
  {t:153.4,z:158,code:'/quote',mode:'speech',head:'QS 5:118 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Jika Engkau menyiksa mereka, mereka hamba-hamba-Mu.',shape:'focus',fs:32},
  {t:158,z:162,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:118',ref:'QS 5:118',ar:'وَإِنْ تَغْفِرْ لَهُمْ فَإِنَّكَ أَنْتَ الْعَزِيزُ الْحَكِيمُ',fs:47,arDur:3.5},
  {t:162,z:170.6,code:'/quote',mode:'speech',head:'QS 5:118 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Jika Engkau mengampuni mereka · Engkau Mahaperkasa, Mahabijaksana.',items:['AMPUNAN','PETUNJUK','MAHAPERKASA'],shape:'flow',fs:32},

  {t:170.6,z:181.1,code:'/dossier',mode:'cards',head:'BAB 02 · MEMILIH PEMIMPIN',copy:'Petunjuk Surah Al-Ma’idah tentang pilihan pemimpin',items:['AYAT','PENJELASAN','PENERAPAN'],shape:'timeline'},
  {t:181.1,z:194.8,code:'/roadmap',mode:'cards',head:'SKALA KEPEMIMPINAN',copy:'Dari kampung dan kota hingga negara',items:['KAMPUNG','KOTA','NEGARA'],shape:'stairs'},
  {t:194.8,z:202,code:'/quote',mode:'verse',head:'QS 5:51 · PEMBUKAAN BACAAN',ref:'اسْتِعَاذَةٌ',ar:'أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ',fs:48,arDur:4.4},
  {t:202,z:210.2,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:51',ref:'QS 5:51',ar:'يَا أَيُّهَا الَّذِينَ آمَنُوا لَا تَتَّخِذُوا الْيَهُودَ وَالنَّصَارَى أَوْلِيَاءَ بَعْضُهُمْ أَوْلِيَاءُ بَعْضٍ إِنَّ اللَّهَ لَا يَهْدِي الْقَوْمَ الظَّالِمِينَ',fs:38,arDur:7.3},
  {t:210.2,z:215.6,code:'/quote',mode:'speech',head:'QS 5:51 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Jangan menjadikan mereka sebagai pemimpin.',shape:'split',fs:35},
  {t:215.6,z:220.7,code:'/decision-matrix',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'PENERAPAN LISAN · KONTEKS AYAT',copy:'“Pemimpin bagi sebagian mereka” · menurut audio',items:['KONTEKS AYAT','PENJELASAN'],shape:'split',fs:33},
  {t:220.7,z:226.1,code:'/flowchart',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'PENERAPAN LISAN · KONTEKS AYAT',copy:'Bukan memimpin kaum beriman · menurut audio',items:['KONTEKS','BATASAN'],shape:'flow',fs:33},
  {t:226.1,z:227.6,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:51',ref:'QS 5:51',ar:'وَمَنْ يَتَوَلَّهُمْ مِنْكُمْ',fs:55,arDur:1.2},
  {t:227.6,z:235.3,code:'/decision-matrix',mode:'speech',head:'QS 5:51 · PENJELASAN PENYAMPAI',label:'PENERAPAN LISAN',copy:'Mengangkat sebagai pemimpin → “termasuk golongan mereka”',items:['PILIHAN','AKIBAT YANG DIUCAPKAN'],shape:'flow',fs:31},
  {t:235.3,z:238.2,code:'/quote',mode:'speech',head:'QS 5:51 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'“Termasuk daripada golongan mereka.”',shape:'split',fs:34},
  {t:238.2,z:240.1,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:51',ref:'QS 5:51',ar:'إِنَّ اللَّهَ لَا يَهْدِي الْقَوْمَ الظَّالِمِينَ',fs:47,arDur:1.6},
  {t:240.1,z:243.7,code:'/citation',mode:'speech',head:'QS 5:51 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Allah tidak memberi petunjuk kepada kaum yang zalim.',shape:'focus',fs:32},
  {t:243.7,z:248.5,code:'/roadmap',mode:'cards',head:'CONTOH JENJANG PEMIMPIN',copy:'Ketua RT · kepala desa · bupati · gubernur · presiden',items:['LINGKUNGAN','DAERAH','NEGARA'],shape:'stairs'},
  {t:248.5,z:254.9,code:'/checklist',mode:'speech',head:'PENJELASAN PENYAMPAI · PEMILIHAN',label:'UCAPAN AUDIO',copy:'Jika mendapat kesempatan memilih, pilih pemimpin seiman.',items:['TELITI','PILIH'],shape:'flow',fs:33},
  {t:254.9,z:259.6,code:'/callout',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'Kenali agama calon yang hendak dipilih.',items:['CALON','INFORMASI'],shape:'document',fs:34},
  {t:259.6,z:265.7,code:'/versus',mode:'cards',head:'FOKUS PENILAIAN · MENURUT AUDIO',copy:'Calon yang dipilih · bukan orang di sekitarnya',items:['ORANG DI SEKITAR','CALON'],shape:'split'},
  {t:265.7,z:269.6,code:'/citation',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'KLAIM LISAN · BUKAN KUTIPAN AYAT',copy:'Larangan non-Muslim memimpin kaum Muslim · ucapan penyampai',shape:'balance',fs:32},
  {t:269.6,z:274.9,code:'/callout',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'Teliti · jangan memilih calon yang menentang Allah.',items:['TELITI','PERTIMBANGKAN'],shape:'focus',fs:33},
  {t:274.9,z:281.5,code:'/quote',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO · TANPA ATRIBUSI HADIS',copy:'Nabi tidak menyukai kaum mukmin dipimpin yang tak beriman.',shape:'split',fs:32},
  {t:281.5,z:286.2,code:'/badge',mode:'cards',head:'SKENARIO YANG DIUCAPKAN',copy:'Jika semua calon pemimpin beragama Islam',items:['SEMUA CALON','ISLAM'],shape:'flow'},
  {t:286.2,z:293.1,code:'/checklist',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'Pemimpin perlu sadar dan menyayangi agamanya.',items:['AGAMA','TANGGUNG JAWAB'],shape:'document',fs:34},
  {t:293.1,z:299.7,code:'/mosaic',mode:'cards',head:'CONTOH LISAN · EMPAT CALON',copy:'Dua calon Kristen · dua calon Islam',items:['A','B','C','D'],shape:'grid'},
  {t:299.7,z:307.2,code:'/versus',mode:'cards',head:'CONTOH MUSYAWARAH · MENURUT AUDIO',copy:'Dua calon bermusyawarah menjadi satu pilihan',items:['MUNDUR','BERUNDING','BERSATU'],shape:'split'},
  {t:307.2,z:311.5,code:'/decision-matrix',mode:'cards',head:'TUJUAN YANG DIUCAPKAN',copy:'Memilih yang terbaik · suara tidak terpecah',items:['PILIH YANG TERBAIK','SUARA BERSATU'],shape:'flow'},
  {t:311.5,z:319.8,code:'/infographic',mode:'cards',head:'CONTOH LISAN · HASIL PEMILIHAN',copy:'Calon Kristen menang · penyampai menyebut dukungan pemilih Muslim',items:['HASIL','PENJELASAN PENYAMPAI'],shape:'decision'},
  {t:319.8,z:321,code:'/callout',mode:'speech',head:'PENILAIAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'“Nah, ini yang tidak boleh.”',shape:'focus',fs:36},
  {t:321,z:324.7,code:'/citation',mode:'cards',head:'PENGANTAR QS AL-MA’IDAH · 5:55',copy:'Beralih dari contoh pemilihan ke bacaan ayat',items:['PENJELASAN','RUJUKAN 5:55'],shape:'pages'},
  {t:324.7,z:335,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:55',ref:'QS 5:55',ar:'إِنَّمَا وَلِيُّكُمُ اللَّهُ وَرَسُولُهُ وَالَّذِينَ آمَنُوا الَّذِينَ يُقِيمُونَ الصَّلَاةَ وَيُؤْتُونَ الزَّكَاةَ وَهُمْ رَاكِعُونَ',fs:40,arDur:9.5},
  {t:335,z:349.2,code:'/layers',mode:'speech',head:'QS 5:55 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Salat · zakat · tunduk kepada Allah',items:['SALAT','ZAKAT','TUNDUK'],shape:'layers',fs:34},
  {t:349.2,z:352,code:'/citation',mode:'cards',head:'PENGANTAR QS AL-MA’IDAH · 5:56',copy:'Rujukan ayat berikutnya',items:['QS 5:56'],shape:'pages'},
  {t:352,z:359.3,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:56',ref:'QS 5:56',ar:'وَمَنْ يَتَوَلَّ اللَّهَ وَرَسُولَهُ وَالَّذِينَ آمَنُوا فَإِنَّ حِزْبَ اللَّهِ هُمُ الْغَالِبُونَ',fs:43,arDur:6.2},
  {t:359.3,z:369.3,code:'/quote',mode:'speech',head:'QS 5:56 · TERJEMAHAN LISAN',label:'PENJELASAN PENYAMPAI',copy:'Taat kepada Allah · menjadikan petunjuk-Nya sebagai pedoman',items:['PEDOMAN','PERTOLONGAN'],shape:'flow',fs:32},
  {t:369.3,z:374.4,code:'/versus',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'MAKNA “MENANG” · UCAPAN AUDIO',copy:'Selamat di dunia dan akhirat',items:['DUNIA','AKHIRAT'],shape:'versus',fs:36},
  {t:374.4,z:378.3,code:'/quote',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'Menang di dunia saja belum tentu menang.',shape:'split',fs:34},
  {t:378.3,z:387.3,code:'/roadmap',mode:'cards',head:'TRANSISI · PEMIMPIN YANG TAKWA',copy:'Dari memilih pemimpin ke tuntunan menegakkan keadilan',items:['MEMILIH','MEMIMPIN','BERLAKU ADIL'],shape:'timeline'},

  {t:387.3,z:407.5,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:8',ref:'QS 5:8',ar:'يَا أَيُّهَا الَّذِينَ آمَنُوا كُونُوا قَوَّامِينَ لِلَّهِ شُهَدَاءَ بِالْقِسْطِ وَلَا يَجْرِمَنَّكُمْ شَنَآنُ قَوْمٍ عَلَى أَلَّا تَعْدِلُوا اعْدِلُوا هُوَ أَقْرَبُ لِلتَّقْوَى وَاتَّقُوا اللَّهَ إِنَّ اللَّهَ خَبِيرٌ بِمَا تَعْمَلُونَ',fs:39,arDur:18.5},
  {t:407.5,z:410.1,code:'/balance',mode:'speech',head:'QS 5:8 · TERJEMAHAN LISAN',label:'UCAPAN PENYAMPAI',copy:'Jadilah penegak keadilan · berlaku adil saat bersaksi.',items:['ADIL','SAKSI'],shape:'balance',fs:31},
  {t:410.1,z:418,code:'/callout',mode:'speech',head:'QS 5:8 · LARANGAN BERLAKU TIDAK ADIL',label:'TERJEMAHAN YANG DIUCAPKAN',copy:'Ketidaksenangan kepada suatu kaum tidak membenarkan kezaliman.',shape:'balance',fs:32},
  {t:418,z:423.9,code:'/roadmap',mode:'speech',head:'QS 5:8 · KONSEKUENSI KEADILAN',label:'UCAPAN PENYAMPAI',copy:'“Adillah kamu” · adil lebih dekat kepada takwa.',items:['ADIL','TAKWA'],shape:'timeline',fs:33},
  {t:423.9,z:427,code:'/citation',mode:'speech',head:'QS 5:8 · PENUTUP AYAT',label:'UCAPAN PENYAMPAI',copy:'Allah mengetahui apa yang kalian perbuat.',shape:'focus',fs:33},
  {t:427,z:429.2,code:'/roadmap',mode:'cards',head:'TRANSISI · PEMILIHAN PEMIMPIN',copy:'Contoh berikut masih tentang pemilihan',items:['PEMILIHAN'],shape:'timeline'},
  {t:429.2,z:436.4,code:'/decision-matrix',mode:'cards',head:'CONTOH LISAN · PEMILIHAN',copy:'Calon A dan calon B · calon A terpilih',items:['CALON A','CALON B','HASIL'],shape:'flow'},
  {t:436.4,z:442.9,code:'/blueprint',mode:'cards',head:'CONTOH LISAN · PEMIMPIN TERPILIH',copy:'Jangan persulit warga yang tidak memilihnya',items:['MENANG','SEMUA WARGA'],shape:'document'},
  {t:442.9,z:448.2,code:'/bar-chart',mode:'cards',head:'CONTOH LISAN · LAYANAN DOKUMEN',copy:'KTP · hitungan hari berubah menjadi bulan',items:['2–3 HARI','1–2 BULAN'],shape:'bars'},
  {t:448.2,z:454,code:'/infographic',mode:'cards',head:'CONTOH LISAN · BANTUAN BERAS',copy:'Subsidi beras ditahan dari yang tidak mendukung',items:['BANTUAN','BERAS','DITAHAN'],shape:'flow'},
  {t:454,z:459.3,code:'/citation',mode:'speech',head:'PENJELASAN PENYAMPAI',label:'UCAPAN AUDIO',copy:'Allah melarang itu · keadaan yang akan terjadi.',shape:'timeline',fs:34},
  {t:459.3,z:465.1,code:'/split-screen',mode:'cards',head:'CONTOH LISAN · WARGA YANG BERBEDA PILIHAN',copy:'Tidak sejalan · tidak mendukung · tidak memilih',items:['PILIHAN BERBEDA','LAYANAN'],shape:'split'},
  {t:465.1,z:470.9,code:'/callout',mode:'speech',head:'CONTOH LISAN · DAMPAK PADA WARGA',label:'UCAPAN PENYAMPAI',copy:'Tidak disenangi · tidak ditolong · dipersulit.',items:['TIDAK DIBANTU','DIPERSULIT'],shape:'split',fs:32},
  {t:470.9,z:478,code:'/roadmap',mode:'cards',head:'CONTOH LISAN · PERBAIKAN JALAN',copy:'Jalan bagi pendukung · jalan bagi pihak lain',items:['RUAS A','RUAS B','PERBAIKAN'],shape:'road'},
  {t:478,z:482.4,code:'/balance',mode:'speech',head:'PENUTUP CONTOH · KEADILAN',label:'UCAPAN AUDIO',copy:'“Bila sudah menjadi pemimpin seperti ini…”',shape:'balance',fs:33},
  {t:482.4,z:486.2,code:'/callout',mode:'speech',head:'NASIHAT PENYAMPAI',label:'UCAPAN AUDIO',copy:'Jangan berbuat zalim.',shape:'focus',fs:38},

  {t:486.2,z:493.6,code:'/roadmap',mode:'cards',head:'BAB 04 · MENYIKAPI NIKMAT DUNIA',copy:'Petunjuk untuk mendekat kepada Allah',items:['PETUNJUK','IBADAH'],shape:'timeline'},
  {t:493.6,z:496.8,code:'/iceberg',mode:'cards',head:'NIKMAT DUNIA · TRANSISI',copy:'Menyikapi kenikmatan dunia',items:['DUNIA','NIKMAT'],shape:'balance'},
  {t:496.8,z:525,code:'/search',mode:'source',head:'◆ PUSTAKA KITAB'},
  {t:525,z:530.5,code:'/night-timeline',mode:'cards',head:'PENUTURAN CERAMAH · USUL IBADAH',copy:'Malam tanpa tidur · puasa pada siang hari',items:['MALAM','ISTIRAHAT','PUASA'],shape:'night'},
  {t:530.5,z:538.5,code:'/checklist',mode:'cards',head:'PENUTURAN CERAMAH · HIDUP SEDERHANA',copy:'Berjalan kaki · pakaian sederhana',items:['KENDARAAN','BERJALAN','PAKAIAN'],shape:'timeline'},
  {t:538.5,z:548.8,code:'/mosaic',mode:'cards',head:'PENUTURAN CERAMAH · MAKANAN',copy:'Makanan enak · makanan sederhana',items:['NIKMAT','SEDERHANA'],shape:'bowl'},
  {t:548.8,z:551.8,code:'/cycle',mode:'cards',head:'TRANSISI · QS AL-MA’IDAH 5:87',copy:'“Maka Allah pun menurunkan ayat.”',items:['PENUTURAN','AYAT'],shape:'pages'},
  {t:551.8,z:562,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:87',ref:'QS 5:87',ar:'يَا أَيُّهَا الَّذِينَ آمَنُوا لَا تُحَرِّمُوا طَيِّبَاتِ مَا أَحَلَّ اللَّهُ لَكُمْ وَلَا تَعْتَدُوا إِنَّ اللَّهَ لَا يُحِبُّ الْمُعْتَدِينَ',fs:39,arDur:7.2},
  {t:562,z:569.7,code:'/quote',mode:'speech',head:'QS 5:87 · TERJEMAHAN YANG DIUCAPKAN',label:'PENJELASAN PENYAMPAI',copy:'Jangan mengharamkan yang baik dan telah dihalalkan.',items:['YANG BAIK','DIHALALKAN'],shape:'layers',fs:33},
  {t:569.7,z:575.2,code:'/exploded-view',mode:'verse',head:'QS AL-MA’IDAH · 5:87',ref:'QS 5:87',ar:'وَلَا تَعْتَدُوا',copy:'Jangan melampaui batas · penjelasan lisan',fs:58,arDur:1.8,copyAt:571.2,copyFs:30},
  {t:575.2,z:582.8,code:'/scripture',mode:'verse',head:'QS AL-MA’IDAH · 5:88',ref:'QS 5:88',ar:'وَكُلُوا مِمَّا رَزَقَكُمُ اللَّهُ حَلَالًا طَيِّبًا',fs:49,arDur:4.2},
  {t:582.8,z:588.7,code:'/balance',mode:'verse',head:'QS AL-MA’IDAH · 5:88',ref:'QS 5:88',ar:'وَاتَّقُوا اللَّهَ الَّذِي أَنْتُمْ بِهِ مُؤْمِنُونَ',fs:51,arDur:3.2},
  {t:588.7,z:599.588571,code:'/diagram',mode:'outro',head:'PENUTUP · EPISODE 30',copy:'MENGENAL AL-QUR’AN · SURAH AL-MA’IDAH',sub:'TAUHID · PEMIMPIN · KEADILAN · NIKMAT HALAL',ar:'وَالْعَفْوُ مِنْكُمْ، وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ',arAt:592.8,arDur:3.7,arEnd:597.2}
];

function underRail(t0,t1,kind) {
  let s = DEFS;
  switch(kind) {
    case 'balance':
      s += route([[960,790],[960,835]],W,4)+route([[720,810],[1200,810]],YL,4)+route([[760,810],[720,844]],W,2)+route([[1160,810],[1200,844]],W,2)+route([[655,846],[785,846]],YL,3)+route([[1135,846],[1265,846]],YL,3)+route([[855,880],[1065,880]],W,4); break;
    case 'flow':
      s += route([[580,840],[840,840],[1080,840],[1340,840]],W,3)+[580,840,1080,1340].map((x,i)=>dot(x,840,9,i===2?YL:W,.2+i*.25)).join(''); break;
    case 'timeline':
      s += route([[460,850],[710,850],[960,850],[1210,850],[1460,850]],YL,3)+[460,710,960,1210,1460].map((x,i)=>dot(x,850,i===2?12:8,i===2?YL:W,.2+i*.25)).join(''); break;
    case 'bars':
      s += route([[620,890],[1300,890]],W,3)+BOX(720,830,145,60,{s:W,sw:3})+BOX(1055,785,145,105,{s:YL,sw:4}); break;
    case 'road':
      s += route([[620,855],[830,815],[1040,855],[1250,815]],W,4)+route([[620,890],[830,850],[1040,890],[1250,850]],YL,3); break;
    case 'night':
      s += halo(960,850,42,W,.15)+route([[960,850],[960,815]],YL,3)+route([[960,850],[988,850]],W,2)+[760,860,1160].map((x,i)=>dot(x,850,6,i===1?YL:W,.4+i*.3)).join(''); break;
    case 'bowl':
      s += `<path d="M780 820 Q960 930 1140 820" fill="none" stroke="${W}" stroke-width="4" data-d="550" data-del=".2"/>`+route([[805,820],[1115,820]],YL,3); break;
    case 'pages':
      s += route([[650,855],[850,855],[960,815],[1070,855],[1270,855]],W,3)+dot(650,855,8,YL,.1)+dot(1270,855,8,YL,.8); break;
    case 'split':
      s += route([[680,845],[920,845]],W,4)+route([[1000,845],[1240,845]],YL,4)+route([[960,800],[960,880]],W,2); break;
    case 'document':
      s += route([[760,815],[1160,815]],W,3)+route([[760,850],[1080,850]],YL,3)+route([[760,885],[1120,885]],W,3); break;
    case 'bars2':
      s += route([[700,885],[1220,885]],W,3)+BOX(770,835,110,50,{s:W,sw:3})+BOX(1040,805,110,80,{s:YL,sw:4}); break;
    default:
      s += route([[720,850],[960,850],[1200,850]],YL,3)+dot(720,850,8,W,.2)+dot(960,850,12,YL,.5)+dot(1200,850,8,W,.8);
  }
  sv(t0,t1,s,fullW,1920,1080,.6);
}

function renderBeat(b, i) {
  scene(b.t,b.z,{cut:i%3===0?'none':'clean'});
  codeTag(b.t,b.z,String(i+1).padStart(2,'0'),b.code);
  if (b.mode==='source') {
    const TAB={type:1.0,scan:4.1,res:8.5,click:11.1,det:12.4};
    searchFind(b.t,b.z,{
      tabTitle:'Episode 30 · pemeriksaan riwayat',css:'left:210px;top:110px',
      q:'عثمان بن مظعون لا تحرموا طيبات',count:4,pick:0,shelfPick:0,scroll:0,times:TAB,
      shelf:[
        ['Tafsir al-Tabari · QS 5:87','الطبري'],
        ['ad-Durr al-Manthur · QS 5:87','السيوطي'],
        ['Sahih al-Bukhari · 5063','البخاري'],
        ['Sahih al-Bukhari · 5074','البخاري']
      ],
      results:[
        {title:'At-Tabari · Jami‘ al-Bayan 10/514–521',tag:'ATSAR TAFSIR · RIWAYAT',ar:'عُثْمَانُ بْنُ مَظْعُونٍ وَأُنَاسٌ مِنَ الْمُسْلِمِينَ',sub:'Salah satu laporan tentang menahan diri dari beberapa kenikmatan.'},
        {title:'Ad-Durr al-Manthur · QS 5:87',tag:'KUMPULAN RIWAYAT',ar:'لَا تُحَرِّمُوا طَيِّبَاتِ مَا أَحَلَّ اللَّهُ لَكُمْ',sub:'Menghimpun beberapa versi laporan dengan rincian berbeda.'},
        {title:'Sahih al-Bukhari · 5063 · 67:1',tag:'SAHIH',ar:'أَصُومُ وَأُفْطِرُ · أُصَلِّي وَأَرْقُدُ',sub:'Riwayat tersendiri tentang tiga orang yang bertanya ibadah Nabi.'},
        {title:'Sahih al-Bukhari · 5074 · 67:12',tag:'SAHIH',ar:'رَدَّ رَسُولُ اللَّهِ التَّبَتُّلَ عَلَى عُثْمَانَ',sub:'Laporan Sa‘d tentang Utsman bin Maz‘un dan tabattul.'}
      ],
      det:{title:'PENELUSURAN · QS 5:87',ar:'مُرَاجَعَةُ الْمَصَادِرِ',rows:[
        ['01 · AYAT','QS Al-Ma’idah 5:87–88 · teks dicocokkan.'],
        ['02 · AT-TABARI','Jāmi‘ al-Bayān · jilid 10, hlm. 514–521.'],
        ['03 · ABU MALIK','Salah satu atsar menyebut Utsman dan sejumlah Muslim.'],
        ['04 · VERSI LAIN','Tafsir menghimpun laporan dengan rincian berbeda.'],
        ['05 · BUKHARI 5063','Riwayat tiga orang · Sahih al-Bukhari.'],
        ['06 · BUKHARI 5074','Riwayat Sa‘d tentang Utsman · Sahih al-Bukhari.'],
        ['07 · CATATAN','Derajat suatu jalur tidak dipindahkan ke jalur lain.']
      ],quote:'◆ PUSTAKA KITAB · RIWAYAT DIBACA TERPISAH'}
    });
    camTour(b.t,b.z,TAB);
    return;
  }
  if (b.mode==='intro') {
    label(b.head,b.t+.05,'left:600px;top:250px',b.z);
    mePol('left:225px;top:360px',b.t+.18,b.z,-3,300);
    line(b.t+.35,b.z,'left:620px;top:405px;width:1120px',b.copy,{fs:72,c:YL,align:'left'});
    line(b.t+1.3,b.z,'left:620px;top:510px;width:1120px',b.sub,{fs:28,align:'left'});
    rail(['EPISODE 30','SURAH AL-MA’IDAH'],b.t+1.0,b.z,660,{left:620,width:1120,height:135,gap:1.0});
    underRail(b.t+.4,b.z,'timeline');
    return;
  }
  if (b.mode==='verse') { quoteCard(b); return; }
  if (b.mode==='speech') { speechCard(b); return; }
  if (b.mode==='outro') {
    label(b.head,b.t+.05,'left:160px;top:278px',b.z);
    mePol('left:235px;top:360px',b.t+.15,b.z,-3,300);
    line(b.t+.3,b.z,'left:630px;top:405px;width:1120px',b.copy,{fs:34,c:YL,align:'left'});
    line(b.t+.55,b.z,'left:630px;top:485px;width:1120px',b.sub,{fs:26,align:'left'});
    arabic(b.ar,'left:650px;top:590px;width:1080px;text-align:center;font-size:46px;color:#fff',b.arAt,b.arDur||1.6,b.arEnd);
    sub2('left:650px;top:790px',b.t+.6,b.z);
    return;
  }
  frame(b.head,b.t,b.z);
  if (b.copy) line(b.t+.25,b.z,'left:275px;top:390px;width:1370px',b.copy,{fs:36,align:'center'});
  if (b.items) rail(b.items,b.t+.35,b.z,555,{width:1460,height:164,gap:Math.min(1.0,Math.max(.45,(b.z-b.t)/Math.max(1,b.items.length+1)))});
  underRail(b.t+.45,b.z,b.shape||'timeline');
}

B.forEach(renderBeat);

// 26 kode visual yang benar-benar dipakai; satu tag aktif pada satu adegan.
const USED_CODES = new Set(B.map(x=>x.code));
if (USED_CODES.size < 20 || USED_CODES.size > 30) throw new Error('Jumlah kode visual Ep30 di luar rentang 20–30: '+USED_CODES.size);
