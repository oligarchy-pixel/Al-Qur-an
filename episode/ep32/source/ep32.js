// EP32 · MENGENAL AL-QUR'AN · AL-AN'AM 137, AN-NAHL 58–59, AL-AN'AM 59
// MP3 sumber utuh; visual 2D hitam/putih/kuning; tanpa musik dan tanpa figur selain foto penyampai.
// Teks Arab bertanda tidak pasti di transkrip tidak direkonstruksi atau ditampilkan.
const W = '#ffffff', YL = Y, CREAM = '#f7f2e7';
const at = (m,s) => m*60+s;
const fullW = 'left:0;top:0';
const line = (t0,t1,css,text,o={}) => kin(node('',css+`;font:${o.w||760} ${o.fs||40}px Inter;color:${o.c||W};line-height:${o.lh||1.2};text-align:${o.align||'center'}`,'dimmable'),text,t0,{iv:o.iv||.018,marks:o.m||[],t1});
const arabic = (text,css,t0,dur,t1,marks=[]) => arw(node(text,css+';font-family:Amiri,serif;direction:rtl;unicode-bidi:isolate'),text,t0,dur,{t1,marks});
const frame = (title,t0,t1) => label(title,t0+.04,'left:160px;top:278px',t1);
const route = (pts,col=YL,sw=4) => LN(pts,{s:col,sw,del:.12});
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
      s+=route([[350,720],[650,720],[950,720],[1250,720],[1550,720]],W,3)+[350,650,950,1250,1550].map((x,i)=>dot(x,720,i===2?14:9,i===2?YL:W,.15+i*.16)).join(''); break;
    case 'blueprint':
      s+=route([[420,785],[690,640],[950,785],[1220,640],[1500,785]],YL,4)+route([[420,835],[690,690],[950,835],[1220,690],[1500,835]],W,2); break;
    case 'soil':
      [625,695,765,835].forEach((y,i)=>s+=route([[390,y],[1530,y]],i%2?W:YL,i===1?4:2));
      s+=route([[960,590],[960,835]],W,3)+[610,760,1115,1320].map((x,i)=>dot(x,665+(i%2)*120,7,i%2?YL:W,.3+i*.2)).join(''); break;
    case 'fork':
      s+=route([[960,575],[960,660],[630,770]],W,4)+route([[960,660],[1290,770]],YL,4)+halo(960,575,26,W,.2)+dot(630,770,12,YL,.65)+dot(1290,770,12,W,.85); break;
    case 'matrix':
      [[570,620],[990,620],[570,760],[990,760]].forEach((p,i)=>s+=BOX(p[0],p[1],350,100,{s:i===0?YL:W,sw:3,r:9,del:i*.1})); break;
    case 'shelves':
      s+=route([[480,620],[1440,620]],YL,4)+route([[480,735],[1440,735]],W,3)+route([[480,850],[1440,850]],YL,4);
      [540,710,880,1050,1220,1390].forEach((x,i)=>s+=BOX(x,648+(i%2)*20,75,57,{s:i%2?W:YL,sw:3,r:4,del:i*.08})); break;
    case 'balance':
      s+=route([[960,575],[960,780]],W,5)+route([[600,620],[1320,620]],YL,5)+route([[650,620],[600,745]],W,3)+route([[1270,620],[1320,745]],W,3)+route([[510,750],[690,750]],YL,4)+route([[1230,750],[1410,750]],W,4)+route([[820,820],[1100,820]],W,5); break;
    case 'house':
      s+=route([[650,710],[960,560],[1270,710],[1270,835],[650,835],[650,710]],W,4)+BOX(885,735,150,100,{s:YL,sw:4,r:4})+route([[700,720],[1220,720]],YL,3); break;
    case 'book':
      s+=`<path d="M960 620 Q760 550 560 610 V810 Q770 750 960 820 Q1150 750 1360 810 V610 Q1160 550 960 620Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1600"/>`+route([[960,620],[960,820]],W,3)+route([[650,675],[840,700]],W,2)+route([[1080,700],[1270,675]],YL,2); break;
    case 'rings':
      s+=halo(960,700,82,YL,.1)+halo(960,700,160,W,.3)+halo(960,700,238,YL,.55)+route([[650,850],[960,850],[1270,850]],W,3); break;
    case 'five':
      [560,760,960,1160,1360].forEach((x,i)=>{s+=halo(x,700,45,i===2?YL:W,.1+i*.12);s+=dot(x,700,8,i===2?YL:W,.45+i*.12);});
      s+=route([[560,780],[1360,780]],YL,3); break;
    case 'clock':
      s+=halo(960,700,160,W,.2)+route([[960,700],[960,585]],YL,5)+route([[960,700],[1058,748]],W,5)+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4,x=960+Math.cos(a)*143,y=700+Math.sin(a)*143;return dot(x,y,5,i%2?W:YL,.1+i*.1);}).join(''); break;
    case 'rain':
      s+=route([[670,690],[810,690],[850,650],[900,640],[940,670],[1020,670],[1060,630],[1120,640],[1160,685],[1300,685]],W,4)+[810,960,1110].map((x,i)=>route([[x,735],[x-22,800]],i===1?YL:W,4)).join(''); break;
    case 'pin':
      s+=halo(960,700,100,YL,.15)+route([[960,570],[960,830]],W,4)+route([[880,675],[1040,675]],W,4)+dot(960,700,10,YL,.55)+route([[700,845],[960,845],[1220,845]],YL,3); break;
    case 'warning':
      s+=BOX(690,605,540,220,{s:YL,sw:4,r:8})+route([[960,650],[960,745]],W,8)+dot(960,790,7,YL,.4); break;
    case 'layers':
      s+=BOX(500,600,920,70,{s:W,sw:3,r:6})+BOX(590,690,740,70,{s:YL,sw:3,r:6,del:.2})+BOX(680,780,560,70,{s:W,sw:3,r:6,del:.4}); break;
    case 'network':
      [0,1,2,3,4].forEach(i=>{const x=560+i*200;s+=route([[960,680],[x,770]],i%2?W:YL,3)+dot(x,770,11,i%2?W:YL,.2+i*.15);});s+=halo(960,680,35,YL,.15); break;
    case 'focus':
      s+=halo(960,700,84,YL,.1)+route([[960,540],[960,610]],W,3)+route([[960,790],[960,860]],W,3)+route([[680,700],[870,700]],W,3)+route([[1050,700],[1240,700]],YL,3); break;
    case 'stairs':
      s+=BOX(520,760,210,100,{s:W,sw:3})+BOX(730,700,210,160,{s:YL,sw:3})+BOX(940,640,210,220,{s:W,sw:3})+BOX(1150,580,210,280,{s:YL,sw:3}); break;
    case 'shield':
      s+=`<path d="M960 570 L1125 630 V740 Q1110 820 960 865 Q810 820 795 740 V630Z" fill="none" stroke="${YL}" stroke-width="4" data-d="950"/>`+route([[900,715],[945,760],[1030,665]],W,5); break;
    case 'soundwave':
      [0,1,2,3,4,5,6].forEach(i=>{const x=590+i*125,h=[50,105,150,95,170,115,55][i];s+=route([[x,730-h/2],[x,730+h/2]],i%2?W:YL,8);});
      s+=route([[540,830],[1380,830]],W,2); break;
    case 'split':
      s+=route([[960,560],[960,845]],YL,4)+BOX(400,610,450,170,{s:W,sw:3})+BOX(1070,610,450,170,{s:YL,sw:4}); break;
    default:
      s+=BOX(620,600,680,260,{s:YL,sw:4,r:10})+route([[620,730],[1300,730]],W,3);
  }
  return sv(t0,t1,s,fullW,1920,1080,.8);
}

function verseBeat(b) {
  frame(b.head,b.t,b.z);
  paper(b.t+.12,'left:210px;top:370px;width:1500px;height:390px;padding:26px 34px',`<div class="hd" style="color:#000">${b.kicker||'KUTIPAN ARAB'} · ${b.ref||'AL-QUR’AN'}</div>`,b.z);
  if(b.ar) arabic(b.ar,'left:270px;top:475px;width:1380px;text-align:center;font-size:'+(b.fs||48)+'px;line-height:1.65;color:#111',b.arAt??b.t+.35,b.arDur??Math.min(6.5,(b.z-b.t)*.74),b.arEnd??b.z);
  if(b.ar2) arabic(b.ar2,'left:300px;top:630px;width:1320px;text-align:center;font-size:'+(b.fs2||38)+'px;line-height:1.5;color:#111',b.ar2At,b.ar2Dur||1.3,b.z);
  if(b.trans) line(b.transAt??b.t+.4,b.z,'left:290px;top:680px;width:1340px',b.trans,{fs:b.transFs||28,iv:.018,c:'#111',align:'center'});
  if(b.extra) line(b.extraAt,b.z,'left:300px;top:800px;width:1320px',b.extra,{fs:25,iv:.025,c:YL,align:'center'});
  chip(b.ref||'AL-QUR’AN',b.t+.25,'left:790px;top:830px',b.z,'#7a5a12');
}
function contentBeat(b) {
  frame(b.head,b.t,b.z);
  diagram(b.t+.16,b.z,b.shape||'focus');
  if(b.copy) line(b.copyAt??b.t+.25,b.z,'left:295px;top:395px;width:1330px;min-height:95px',b.copy,{fs:b.fs||40,iv:b.iv||.017,c:b.color||W,w:800,align:'center'});
  if(b.sub) line(b.subAt??b.t+.5,b.z,'left:370px;top:505px;width:1180px;min-height:50px',b.sub,{fs:b.subFs||27,iv:.014,c:YL,w:650,align:'center'});
  if(b.items) rail(b.items,b.railAt??b.t+.42,b.z,b.railTop||650,{width:1490,height:160,gap:b.gap});
  if(b.ref) chip(b.ref,b.t+.45,'left:820px;top:830px',b.z,'#7a5a12');
}
function sourceBeat(b) {
  const TAB={type:1.0,scan:4.4,res:10.2,click:14.6,det:16.0};
  searchFind(b.t,b.z,{
    tabTitle:'Ep32 · pemeriksaan sumber',css:'left:210px;top:110px',
    q:'مَفَاتِحُ الْغَيْبِ خَمْسٌ',count:4,pick:1,shelfPick:1,scroll:0,times:TAB,
    shelf:[
      ['Al-Qur’an · 6:59','القرآن'],
      ['Al-Qurṭubī · 6:59','القرطبي'],
      ['Bukhārī · 1039','البخاري'],
      ['Muslim · 2230','مسلم'],
      ['Tafsir · 6:59','التفسير']
    ],
    results:[
      {title:'Al-Qur’an · Al-An‘ām 6:59',tag:'AYAT',ar:'مَفَاتِحُ الْغَيْبِ لَا يَعْلَمُهَا إِلَّا هُوَ',sub:'Petikan ayat tentang kunci perkara gaib.'},
      {title:'Al-Qurṭubī · Tafsir 6:59',tag:'TAFSIR',ar:'مَفَاتِحُ الْغَيْبِ خَمْسٌ',sub:'Memuat keterangan lima perkara gaib.'},
      {title:'Ṣaḥīḥ al-Bukhārī · 1039',tag:'HADIS',ar:'مِفْتَاحُ الْغَيْبِ خَمْسٌ',sub:'Riwayat Ibn ‘Umar tentang perkara yang tidak diketahui.'},
      {title:'Ṣaḥīḥ Muslim · 2230',tag:'HADIS',ar:'مَنْ أَتَى عَرَّافًا فَسَأَلَهُ',sub:'Riwayat tentang mendatangi peramal dan bertanya.'}
    ],
    det:{title:'PENELUSURAN · AL-AN‘ĀM 6:59',ar:'مَفَاتِحُ الْغَيْبِ',rows:[
      ['01 · AYAT','QS 6:59 · “kunci-kunci gaib”.'],
      ['02 · TAFSIR','Al-Qurṭubī menukil riwayat lima perkara.'],
      ['03 · HADIS','Al-Bukhārī 1039 · Ibn ‘Umar.'],
      ['04 · VARIAN','Daftar Bukhārī 1039 berbeda dari petikan tafsir.'],
      ['05 · KANDUNGAN','Apa yang tersembunyi dalam rahim.'],
      ['06 · PERAMAL','Muslim 2230 · bertanya kepada ‘arrāf.'],
      ['07 · CATATAN','Penjelasan audio dibedakan dari redaksi sumber.']
    ],quote:'◆ PUSTAKA KITAB · PENELUSURAN SUMBER'}
  });
  camTour(b.t,b.z,TAB);
}

const B=[
 {t:at(0,0),z:at(0,13.2),code:'/dossier',mode:'intro',head:'MENGENAL AL-QUR’AN · EPISODE 32',copy:'SURAH AL-AN‘ĀM',sub:'QS 6:137 · AN-NAḤL 58–59 · AL-AN‘ĀM 59'},
 {t:at(0,13.2),z:at(0,26.3),code:'/blueprint',head:'SURAH AL-AN‘ĀM · LANJUTAN',copy:'Ayat 137 · perilaku musyrik Mekah',sub:'Konteks sesuai penuturan penceramah',items:['SURAH AL-AN‘ĀM','AYAT 137','PENGANTAR'],shape:'timeline',fs:39,gap:1.8},
 {t:at(0,26.3),z:at(0,29.2),code:'/scripture',mode:'verse',head:'PEMBUKAAN BACAAN AYAT',kicker:'ISTI‘ĀDZAH',ref:'SEBELUM QS 6:137',ar:'أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ',fs:44,arDur:2.1},
 {t:at(0,29.2),z:at(0,42.5),code:'/scripture',mode:'verse',head:'QS AL-AN‘ĀM · AYAT 137',ref:'QS 6:137',ar:'وَكَذَٰلِكَ زَيَّنَ لِكَثِيرٍ مِنَ الْمُشْرِكِينَ قَتْلَ أَوْلَادِهِمْ شُرَكَاؤُهُمْ لِيُرْدُوهُمْ وَلِيَلْبِسُوا عَلَيْهِمْ دِينَهُمْ وَلَوْ شَاءَ اللَّهُ مَا فَعَلُوهُ فَذَرْهُمْ وَمَا يَفْتَرُونَ',fs:42,arDur:11.8},
 {t:at(0,42.5),z:at(0,55.8),code:'/contrast',head:'PENJELASAN PENCERAMAH · AYAT 137',copy:'Setan memperindah perbuatan membunuh anak',sub:'Penceramah mengaitkan contoh dengan anak perempuan',items:['KELAKUAN JAHILIAH','ANAK PEREMPUAN','PENJELASAN LISAN'],shape:'soil',fs:38,gap:1.8},
 {t:at(0,55.8),z:at(0,59.9),code:'/flowchart',head:'CONTOH PERILAKU JAHILIAH',copy:'Anak perempuan baru lahir dikubur hidup-hidup',sub:'Visual abstrak: lapisan tanah · tanpa korban digambarkan',items:['KELAHIRAN','KEPUTUSAN KEJAM'],shape:'soil',fs:34,gap:1.8},
 {t:at(0,59.9),z:at(1,2.5),code:'/callout',head:'PENCERAMAH BERTANYA · “KARENA APA?”',copy:'Dihasut oleh setan-setan mereka',items:['HASUTAN','ALASAN YANG DISEBUT'],shape:'fork',fs:39,gap:1.2},
 {t:at(1,2.5),z:at(1,8),code:'/timeline',head:'RUJUKAN BERIKUTNYA · AN-NAḤL',copy:'Penceramah merujuk ayat 58',sub:'Lalu beralih ke ayat 59',items:['QS 16:58','QS 16:59'],shape:'timeline',fs:39,gap:1.4},
 {t:at(1,8),z:at(1,19.3),code:'/scripture',mode:'verse',head:'SURAH AN-NAḤL · AYAT 58',ref:'QS 16:58',ar:'وَإِذَا بُشِّرَ أَحَدُهُمْ بِالْأُنْثَىٰ ظَلَّ وَجْهُهُ مُسْوَدًّا وَهُوَ كَظِيمٌ',fs:48,arDur:8.7,trans:'Dikabarkan anak perempuan; wajahnya menghitam dan ia menahan marah.',transAt:at(1,13.6),transFs:24},
 {t:at(1,19.3),z:at(1,21.4),code:'/callout',mode:'verse',head:'AN-NAḤL · PENJELASAN AYAT',kicker:'POTONGAN YANG DIULANG',ref:'QS 16:58',ar:'وَهُوَ كَظِيمٌ',fs:50,arDur:.8,trans:'“Menahan kemarahan.”',transAt:at(1,19.5),transFs:30},
 {t:at(1,21.4),z:at(1,30.4),code:'/scripture',mode:'verse',head:'SURAH AN-NAḤL · AYAT 59',ref:'QS 16:59',ar:'يَتَوَارَىٰ مِنَ الْقَوْمِ مِنْ سُوءِ مَا بُشِّرَ بِهِ أَيُمْسِكُهُ عَلَىٰ هُونٍ أَمْ يَدُسُّهُ فِي التُّرَابِ أَلَا سَاءَ مَا يَحْكُمُونَ',fs:43,arDur:8.0},
 {t:at(1,30.4),z:at(1,36.2),code:'/decision-matrix',head:'يَتَوَارَىٰ · BERSEMBUNYI',copy:'Menghindar dari keramaian',sub:'Karena menganggap kabar itu jahat',items:['KABAR','MENJAUH'],shape:'matrix',fs:38,gap:1.1},
 {t:at(1,36.2),z:at(1,42.5),code:'/iceberg',head:'MALU DI TENGAH MASYARAKAT',copy:'“Kalau aku tahan anak ini…”',sub:'Keputusan yang digambarkan dalam ayat',items:['ANAK','MALU','MASYARAKAT'],shape:'layers',fs:35,gap:1.2},
 {t:at(1,42.5),z:at(1,46.7),code:'/warning',head:'PILIHAN KEJAM DALAM PENUTURAN',copy:'Dikubur hidup-hidup ke tanah',sub:'Teks saja · tanpa visual anak atau individu',items:['KEPUTUSAN KEJAM'],shape:'warning',fs:38,gap:.7},
 {t:at(1,46.7),z:at(1,51.9),code:'/citation',head:'QS 16:59 · PENUTUP AYAT',copy:'“Sungguh buruk keputusan mereka.”',sub:'أَلَا سَاءَ مَا يَحْكُمُونَ',items:['QS 16:59','PENUTUP'],shape:'focus',fs:36,gap:1.2,ref:'QS 16:59'},
 {t:at(1,51.9),z:at(1,57.7),code:'/versus',head:'ALASAN YANG DITERANGKAN',copy:'Mereka tidak setuju mempunyai anak perempuan',sub:'Konteks masyarakat Quraisy dalam penuturan',items:['KEHENDAK','ANAK PEREMPUAN'],shape:'balance',fs:35,gap:1.2},
 {t:at(1,57.7),z:at(2,5.1),code:'/infographic',head:'ALASAN YANG DISEBUT AHLI TAFSIR',copy:'Takut fakir · takut miskin',sub:'Disampaikan sebagai penjelasan, bukan teks ayat',items:['FAKIR','MISKIN'],shape:'balance',fs:40,gap:1.6},
 {t:at(2,5.1),z:at(2,13.9),code:'/layers',head:'ALASAN EKONOMI · DAFTAR PENCERAMAH',copy:'Tak dibawa perang · kerja · ternak · jualan',sub:'Urutan mengikuti audio',items:['PERANG','BEKERJA','TERNAK','BERJUALAN'],shape:'matrix',fs:30,gap:1.3},
 {t:at(2,13.9),z:at(2,23.5),code:'/mosaic',head:'KEBIASAAN SOSIAL YANG DISEBUT',copy:'Tradisi membatasi kehadiran di pasar',sub:'Lalu disebut larangan tampil di masyarakat',items:['PASAR','BERDAGANG','TAMPIL'],shape:'shelves',fs:32,gap:1.6},
 {t:at(2,23.5),z:at(2,32.9),code:'/versus',head:'PERBANDINGAN DALAM PENUTURAN',copy:'Perempuan ramai berjualan',sub:'Penceramah mengomentari kebiasaan di tempatnya',items:['BERJUALAN','DAYA TARIK','ORANG DATANG'],shape:'split',fs:33,gap:1.6},
 {t:at(2,32.9),z:at(2,46.8),code:'/balance',head:'MASA JAHILIAH · RASA RUGI',copy:'Tidak ingin istri atau anak perempuan dilihat',sub:'Lalu disebut rasa rugi saat mendapat anak perempuan',items:['TIDAK DILIHAT','DIANGGAP RUGI'],shape:'balance',fs:35,gap:2.1},
 {t:at(2,46.8),z:at(2,59.2),code:'/timeline',head:'KEBIASAAN YANG MASIH BERLANJUT',copy:'Orang baru masuk Islam ikut bersedih',sub:'Kabar kelahiran anak perempuan',items:['MASA JAHILIAH','MASUK ISLAM','KABAR & KESEDIHAN'],shape:'timeline',fs:31,gap:2.4},
 {t:at(2,59.2),z:at(3,8.8),code:'/dossier',head:'KABAR GEMBIRA · NUKILAN NASIHAT',copy:'Baginda Rasulullah menyampaikan hadis',sub:'Tanpa menggambarkan Nabi atau individu lain',items:['NASIHAT','KABAR GEMBIRA','ANAK PEREMPUAN'],shape:'focus',fs:36,gap:2.1},
 {t:at(3,8.8),z:at(3,17.3),code:'/quote',mode:'verse',head:'POTONGAN RIWAYAT · LAFAZ TIDAK PASTI DIHILANGKAN',kicker:'POTONGAN ARAB YANG JELAS',ref:'RIWAYAT YANG DISEBUT PENCERAMAH',ar:'مَنْ كَانَتْ لَهُ أُنْثَى فَلَمْ يَئِدْهَا وَلَمْ يُهِنْهَا … أَدْخَلَهُ الْجَنَّةَ',fs:46,arDur:7.6},
 {t:at(3,17.3),z:at(3,18.8),code:'/citation',head:'ATRIBUSI YANG DIUCAPKAN PENCERAMAH',copy:'رَوَاهُ أَبُو دَاوُدَ وَالْحَاكِمُ',sub:'Sumber disebut di audio · tanpa menampilkan derajat',items:['أَبُو دَاوُدَ','الْحَاكِمُ'],shape:'book',fs:31,gap:.5},
 {t:at(3,18.8),z:at(3,29.2),code:'/quote',head:'MAKNA YANG DITERJEMAHKAN PENCERAMAH',copy:'Tidak dikubur · tidak dihinakan',sub:'Lalu tidak direndahkan daripada anak laki-laki',items:['TIDAK DIKUBUR','TIDAK DIHINAKAN','TIDAK DIRENDAHKAN'],shape:'shield',fs:35,gap:1.4},
 {t:at(3,29.2),z:at(3,33.2),code:'/scripture',mode:'verse',head:'POTONGAN RIWAYAT YANG JELAS',kicker:'LANJUTAN TERJEMAHAN',ref:'TANPA MELENGKAPI LAFAZ LAIN',ar:'أَدْخَلَهُ الْجَنَّةَ',fs:58,arDur:2.2,ar2:'“Dimasukkan ke dalam surga.”',ar2At:at(3,30.7),ar2Dur:2.1,fs2:33},
 {t:at(3,33.2),z:at(3,43.7),code:'/citation',head:'NASIHAT · MENGHAPUS RASA MALU',copy:'Malu · merasa hina · merasa rugi',sub:'Rangkaian mengikuti ucapan penyampai',items:['MALU','HINA','RUGI'],shape:'balance',fs:37,gap:1.7},
 {t:at(3,43.7),z:at(3,55.0),code:'/scripture',mode:'verse',head:'HADIS TENTANG MENGASUH TIGA ANAK',ref:'REDAKSI YANG TERDENGAR JELAS',ar:'مَنْ كَانَ لَهُ ثَلَاثُ بَنَاتٍ يُؤْوِيهِنَّ وَيَرْحَمُهُنَّ وَيَكْفُلُهُنَّ وَجَبَتْ لَهُ الْجَنَّةُ الْبَتَّةَ',fs:42,arDur:10.1},
 {t:at(3,55.0),z:at(4,1.1),code:'/checklist',head:'PERTANYAAN TENTANG DUA ANAK',copy:'فَإِنْ كَانَتِ اثْنَتَيْنِ؟ · قَالَ: اثْنَتَيْنِ',sub:'Ujung pertanyaan tidak dipastikan · ditandai elipsis',items:['ثَلَاثٌ','اثْنَتَانِ','…'],shape:'five',fs:34,gap:1.6},
 {t:at(4,1.1),z:at(4,9.0),code:'/quote',mode:'verse',head:'VARIAN REDAKSI YANG DISEBUT DI AUDIO',kicker:'LAFAZ YANG JELAS',ref:'AHMAD · VARIAN ABU DAWUD',ar:'فَأَدَّبَهُنَّ فَأَحْسَنَ إِلَيْهِنَّ وَزَوَّجَهُنَّ فَلَهُ الْجَنَّةُ',fs:43,arDur:6.8},
 {t:at(4,9.0),z:at(4,29.2),code:'/roadmap',head:'PENDIDIKAN · KASIH SAYANG · TANGGUNG JAWAB',copy:'Tempat tinggal · pendidikan baik · mengajarkan agama',sub:'Pernikahan dengan orang yang baik agamanya',items:['TEMPAT TINGGAL','PENDIDIKAN AGAMA','KASIH SAYANG','PILIHAN BAIK'],shape:'stairs',fs:29,gap:2.8},
 {t:at(4,29.2),z:at(4,48.8),code:'/prayer',head:'DOA DAN HARAPAN ORANG TUA',copy:'Semoga mampu mendidik anak dengan ilmu agama',sub:'Memohon pertolongan, kasih sayang, dan surga',items:['ILMU AGAMA','PERTOLONGAN','KASIH SAYANG','SURGA'],shape:'rings',fs:31,gap:2.8},
 {t:at(4,48.8),z:at(5,2.3),code:'/checklist',head:'SATU · DUA · TIGA ANAK',copy:'“Dua pun · satu pun”',sub:'Dengan syarat dididik seperti penjelasan tadi',items:['٣ · TIGA','٢ · DUA','١ · SATU'],shape:'dotline',fs:40,gap:2.2},
 {t:at(5,2.3),z:at(5,14.9),code:'/roadmap',head:'PENDIDIKAN ANAK · BUKAN DILEPASKAN',copy:'Anak laki-laki dan perempuan perlu dididik',sub:'Penceramah mengingatkan agar tidak dibiarkan',items:['DIDIK','JAGA','BIMBING'],shape:'stairs',fs:35,gap:1.8},
 {t:at(5,14.9),z:at(5,33.3),code:'/layers',head:'IKHTIAR ORANG TUA',copy:'Bersungguh-sungguh menjaga · berdoa · memohon pertolongan',sub:'Pendidikan yang baik, terutama pendidikan agama',items:['JAGA','BERDOA','MOHON PERTOLONGAN','DIDIK AGAMA'],shape:'layers',fs:30,gap:2.5},
 {t:at(5,33.3),z:at(5,43.5),code:'/iceberg',head:'RANGKUMAN PERILAKU JAHILIAH',copy:'Sebagian perilaku Quraisy yang buruk',sub:'Penceramah menegaskan: tidak semua perilaku buruk',items:['CONTOH BURUK','TIDAK SEMUA'],shape:'split',fs:35,gap:1.6},
 {t:at(5,43.5),z:at(5,50.2),code:'/contrast',head:'KEBIASAAN YANG DINILAI BAIK',copy:'Ada kebiasaan yang disempurnakan oleh Islam',sub:'Penceramah memperkenalkan sikap jujur',items:['KEBIASAAN BAIK','DISEMPURNAKAN'],shape:'balance',fs:34,gap:1.3},
 {t:at(5,50.2),z:at(5,52.4),code:'/kinetic-type',head:'صِدْقُ الْحَدِيثِ',copy:'KEJUJURAN DALAM BERKATA',sub:'Frasa yang diucapkan penceramah',items:['صِدْقُ','الْحَدِيثِ'],shape:'soundwave',fs:34,gap:.65},
 {t:at(5,52.4),z:at(6,1.7),code:'/soundwave',head:'KEJUJURAN MESKI BERMUSUHAN',copy:'Tidak mau berdusta di hadapan musuh',sub:'Makna mengikuti kisah dalam audio',items:['JUJUR','DI TENGAH MUSUH'],shape:'soundwave',fs:38,gap:1.6},
 {t:at(6,1.7),z:at(6,13.0),code:'/quote',head:'CONTOH YANG DICERITAKAN',copy:'Abu Sufyan · Muhammad adalah أَمِينٌ',sub:'Ucapan “dipercaya” pada saat bermusuhan',items:['PERTANYAAN','JAWABAN'],shape:'focus',fs:37,gap:1.4},
 {t:at(6,13.0),z:at(6,22.5),code:'/badge',head:'SIKAP JUJUR DI TENGAH PERMUSUHAN',copy:'Kejujuran tetap dijaga',sub:'Sesuai contoh yang dituturkan',items:['JUJUR','MESKI BERMUSUHAN'],shape:'balance',fs:38,gap:1.4},
 {t:at(6,22.5),z:at(6,31.7),code:'/split-screen',head:'غَيْرَتُهُمْ عَلَى نِسَائِهِمْ',copy:'Perhatian terhadap istri dan anak perempuan',sub:'Sikap yang dibahas penceramah',items:['غَيْرَةٌ','KELUARGA'],shape:'house',fs:36,gap:1.3},
 {t:at(6,31.7),z:at(6,45.9),code:'/mindmap',head:'MENJAGA KELUARGA · PRIVASI RUMAH',copy:'Bertamu · tidak melihat istri atau anak perempuan',sub:'Penceramah membahas penjagaan rumah',items:['RUMAH','KELUARGA','PETUNJUK'],shape:'house',fs:34,gap:2.0},
 {t:at(6,45.9),z:at(7,6.2),code:'/timeline',head:'SURAH AL-AN‘ĀM · PETUNJUK',copy:'Arahan bagi manusia, khususnya orang beriman',sub:'Tujuan: keselamatan dunia dan akhirat',items:['PETUNJUK','ORANG BERIMAN','DUNIA & AKHIRAT'],shape:'network',fs:33,gap:2.2},
 {t:at(7,6.2),z:at(7,16.6),code:'/scripture',mode:'verse',head:'QS AL-AN‘ĀM · AYAT 59',ref:'QS 6:59 · PETIKAN AYAT',ar:'وَعِندَهُ مَفَاتِحُ الْغَيْبِ لَا يَعْلَمُهَا إِلَّا هُوَ',fs:48,arDur:7.5},
 {t:at(7,16.6),z:at(7,17.8),code:'/citation',head:'TERJEMAHAN AYAT · PENUTUP',copy:'Melainkan Allah',sub:'لَا يَعْلَمُهَا إِلَّا هُوَ',items:['إِلَّا هُوَ'],shape:'focus',fs:35,gap:.6,ref:'QS 6:59'},
 {t:at(7,17.8),z:at(7,31.1),code:'/infographic',head:'مَفَاتِحُ الْغَيْبِ خَمْسٌ',copy:'Kunci perkara gaib disebut ada lima',sub:'Urutan mengikuti penjelasan dalam audio',items:['01 · KANDUNGAN','02 · ESOK','03 · HUJAN','04 · TEMPAT WAFAT','05 · KIAMAT'],shape:'five',fs:26,gap:2.4,railAt:at(7,19.0)},
 {t:at(7,31.1),z:at(7,50.3),code:'/layers',head:'PERKARA PERTAMA · KANDUNGAN',copy:'Apa yang ada dalam rahim?',sub:'Tidak ada yang tahu persis selain Allah',subAt:at(7,46.6),items:['LAKI-LAKI · PEREMPUAN','SURGA · NERAKA','KAYA · MISKIN'],shape:'layers',fs:29,gap:3.0,railAt:at(7,37.2)},
 {t:at(7,50.3),z:at(8,6.3),code:'/timeline',head:'ESOK HARI · TURUNNYA HUJAN',copy:'Apa yang akan terjadi esok?',sub:'Kapan persisnya hujan turun?',items:['ESOK','HUJAN','WAKTU PASTI'],shape:'rain',fs:35,gap:4.5,railAt:at(7,50.7)},
 {t:at(8,6.3),z:at(8,11.7),code:'/clock',head:'WAKTU HUJAN · JAM · MENIT · DETIK',copy:'Tidak seorang pun tahu dengan persis',sub:'Sesuai penegasan penceramah dalam audio',items:['جَامِعٌ','دَقِيقَةٌ','ثَانِيَةٌ'],shape:'clock',fs:34,gap:1.0},
 {t:at(8,11.7),z:at(8,18.9),code:'/night-sky',head:'TEMPAT WAFAT',copy:'Di bumi mana seseorang akan meninggal?',sub:'Petikan yang dibacakan dalam audio',items:['بِأَيِّ أَرْضٍ تَمُوتُ'],shape:'pin',fs:35,gap:1.1},
 {t:at(8,18.9),z:at(8,27.8),code:'/night-sky',head:'WAKTU TERJADINYA KIAMAT',copy:'Tidak ada yang tahu secara persis kecuali Allah',sub:'Poin kelima dalam urutan penceramah',items:['مَتَى تَقُومُ السَّاعَةُ','إِلَّا اللَّهُ'],shape:'focus',fs:32,gap:1.4},
 {t:at(8,27.8),z:at(8,31.5),code:'/citation',head:'RANGKUMAN QS 6:59',copy:'Kunci perkara gaib hanya Allah yang tahu',sub:'Al-An‘ām · ayat 59',items:['الْغَيْبُ','عِلْمُ اللَّهِ'],shape:'focus',fs:34,gap:.9,ref:'QS 6:59'},
 {t:at(8,31.5),z:at(9,33.2),code:'/search',mode:'source',head:'◆ PUSTAKA KITAB'},
 {t:at(9,33.2),z:at(9,43.3),code:'/prayer',mode:'verse',head:'دُعَاءٌ · POTONGAN YANG JELAS',kicker:'DOA PENUTUP · LANJUTAN KURANG PASTI TIDAK DITULIS',ref:'AUDIO · 09:33.2–09:43.3',ar:'اللَّهُمَّ أَحْسِنْ عَاقِبَتَنَا فِي أُمُورِنَا كُلِّهَا وَأَجِرْنَا مِنْ خِزْيِ الدُّنْيَا وَعَذَابِ الْآخِرَةِ. اللَّهُمَّ بَارِكْ لَنَا فِي شَعْبَانَ …',fs:34,arDur:8.9},
 {t:at(9,43.3),z:at(9,53.7),code:'/callout',head:'دُعَاءٌ لِفِلَسْطِين · KALIMAT PENUTUP',copy:'اللَّهُمَّ انْصُرْ إِخْوَانَنَا الْمُجَاهِدِينَ فِي فِلَسْطِينَ',sub:'Dilanjutkan doa agar kalimat terakhir adalah syahadat',items:['فِلَسْطِين','لَا إِلَهَ إِلَّا اللَّهُ','مُحَمَّدٌ رَسُولُ اللَّهِ'],shape:'rings',fs:29,gap:2.0},
 {t:at(9,53.7),z:at(9,57.3),code:'/dossier',head:'السَّلَامُ عَلَيْكُمْ',copy:'وَرَحْمَةُ اللَّهِ',sub:'Penutup · Episode 32',items:['وَالسَّلَامُ عَلَيْكُمْ','وَرَحْمَةُ اللَّهِ'],shape:'focus',fs:40,gap:.8},
 {t:at(9,57.3),z:599.719184,code:'/teaser',mode:'outro',head:'MENGENAL AL-QUR’AN · EPISODE 32',copy:'@alurziyadahku',sub:'SURAH AL-AN‘ĀM · QS 6:137 · 6:59',items:['بِإِذْنِ اللَّهِ']}
];

if(Math.abs(B[0].t)>1e-6||Math.abs(B[B.length-1].z-TOTAL)>.002) throw new Error('Rentang visual tidak menutup durasi Ep32.');
for(let i=1;i<B.length;i++) if(Math.abs(B[i].t-B[i-1].z)>.002) throw new Error(`Celah/overlap adegan antara beat ${i} dan ${i+1}`);
function renderBeat(b,i){
  scene(b.t,b.z,{cut:i%3===0?'none':'clean'});
  codeTag(b.t,b.z,String(i+1).padStart(2,'0'),b.code);
  if(b.mode==='source'){sourceBeat(b);return;}
  if(b.mode==='verse'){verseBeat(b);return;}
  if(b.mode==='intro'){
    label(b.head,b.t+.05,'left:600px;top:220px',b.z);
    mePol('left:190px;top:365px',b.t+.18,b.z,-3,330);
    line(b.t+.3,b.z,'left:600px;top:400px;width:1120px',b.copy,{fs:70,c:YL,align:'left',iv:.019});
    line(b.t+1.1,b.z,'left:605px;top:520px;width:1100px',b.sub,{fs:27,align:'left',iv:.015});
    rail(['EPISODE 32','AN-NAḤL 58–59','AL-AN‘ĀM 59'],b.t+1,b.z,690,{left:600,width:1120,height:125,gap:1.3});
    diagram(b.t+.4,b.z,'timeline');return;
  }
  if(b.mode==='outro'){
    frame(b.head,b.t,b.z);
    mePol('left:250px;top:410px',b.t+.12,b.z,-3,230);
    line(b.t+.2,b.z,'left:590px;top:430px;width:1080px',b.copy,{fs:46,c:YL,iv:.02});
    line(b.t+.3,b.z,'left:595px;top:510px;width:1070px',b.sub,{fs:25,iv:.015});
    sub2('left:760px;top:650px',b.t+.35,b.z);
    return;
  }
  contentBeat(b);
}
B.forEach(renderBeat);
const USED_CODES=new Set(B.map(x=>x.code));
if(USED_CODES.size<20||USED_CODES.size>30) throw new Error('Jumlah kode visual Ep32 di luar batas 20–30: '+USED_CODES.size);
