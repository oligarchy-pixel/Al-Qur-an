// EP34 · TIMBANGAN AMAL · QS AL-A‘RĀF 7:8–9 & 7:199
// Audio pengguna utuh; hanya narasi asli dan SFX ringan. Semua ilustrasi abstrak 2D tanpa figur.
const W='#fff', YL=Y, CREAM='#f7f2e7', TOTAL34=599.902041;
const at=(m,s)=>m*60+s;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fullW='left:0;top:0';
const frame=(title,t0,t1)=>label(title,t0+.04,'left:160px;top:278px',t1);
function lineAt(text,t0,t1,css,opt={}){const n=node(esc(text),css+`;font:${opt.weight||800} ${opt.fs||40}px Inter;color:${opt.color||W};line-height:${opt.lh||1.16};text-align:${opt.align||'center'};white-space:normal`,'dimmable');return show(n,t0,opt.move||'up',t1,.38);}
const lineSvg=(x1,y1,x2,y2,col=YL,sw=5,del=0)=>`<path d="M${x1} ${y1} L${x2} ${y2}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" data-d="${Math.ceil(Math.hypot(x2-x1,y2-y1))}" data-del="${del}"/>`;
const circ=(cx,cy,r,col=YL,del=0,sw=4)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${col}" stroke-width="${sw}" data-d="${Math.ceil(2*Math.PI*r)}" data-del="${del}"/>`;
const dot=(cx,cy,r=8,col=YL,del=0)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" data-f="${del}"/>`;
const rect=(x,y,w,h,col=YL,del=0,sw=4)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="none" stroke="${col}" stroke-width="${sw}" data-d="${2*(w+h)}" data-del="${del}"/>`;
function diagram(t0,t1,kind){
 let s='';
 switch(kind){
 case 'balance':
 case 'scales': s+=lineSvg(960,650,960,786,W,5)+lineSvg(650,660,1270,660,YL,6)+lineSvg(690,660,635,755,W,3)+lineSvg(690,660,745,755,W,3)+lineSvg(1230,660,1175,755,YL,3)+lineSvg(1230,660,1285,755,YL,3)+lineSvg(585,755,795,755,W,4)+lineSvg(1125,755,1335,755,YL,4)+lineSvg(860,786,1060,786,W,5)+lineSvg(900,818,1020,818,W,3)+dot(960,660,11,YL,.4);break;
 case 'measure': s+=lineSvg(490,748,1430,748,W,3)+Array.from({length:13},(_,i)=>lineSvg(520+i*72,748,520+i*72,748-(i%3===0?72:34),i%3===0?YL:W,3,.1+i*.08)).join('')+dot(990,748,12,YL,.7)+circ(990,705,46,YL,.4,3);break;
 case 'tongue': s+=Array.from({length:7},(_,i)=>{const x=650+i*105,h=[45,86,120,75,148,96,52][i];return lineSvg(x,720-h/2,x,720+h/2,i%2?W:YL,8,.1+i*.1)}).join('')+lineSvg(620,820,1300,820,W,2,.5);break;
 case 'akhlaq': s+=circ(960,720,74,YL,.1,4)+circ(960,720,142,W,.3,3)+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return lineSvg(960+Math.cos(a)*160,720+Math.sin(a)*160,960+Math.cos(a)*255,720+Math.sin(a)*255,i%2?W:YL,3,.35+i*.07)}).join('')+dot(960,720,11,YL,.8);break;
 case 'book': s+=`<path d="M960 630 Q760 570 560 625 V800 Q760 750 960 815 Q1160 750 1360 800 V625 Q1160 570 960 630Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1500"/>`+lineSvg(960,630,960,815,W,3,.25)+lineSvg(630,690,850,705,W,2,.5)+lineSvg(630,725,850,740,W,2,.6)+lineSvg(1070,705,1290,690,YL,2,.7)+lineSvg(1070,740,1290,725,YL,2,.8);break;
 case 'threshold': s+=rect(600,635,720,190,W,.1,4)+lineSvg(960,640,960,820,YL,4,.5)+dot(840,730,10,W,.6)+dot(1080,730,10,YL,.9)+lineSvg(785,840,1135,840,W,3,1);break;
 case 'branch': s+=lineSvg(960,810,960,700,W,4,.1)+lineSvg(960,700,700,610,YL,4,.35)+lineSvg(960,700,1220,610,W,4,.55)+lineSvg(960,700,960,590,YL,4,.75)+[700,960,1220].map((x,i)=>circ(x,i===1?590:610,28,i===1?YL:W,.8+i*.12,3)).join('');break;
 case 'ledger': s+=rect(730,615,420,235,W,.1,4)+lineSvg(940,615,940,850,YL,.0?5:3,.3)+lineSvg(780,675,900,675,W,3,.5)+lineSvg(780,720,900,720,W,3,.7)+lineSvg(990,675,1100,675,YL,3,.9)+lineSvg(990,720,1100,720,YL,3,1.1)+[0,1,2].map(i=>circ(1235+i*44,755,22,YL,1.2+i*.12,3)).join('');break;
 case 'coins': s+=rect(785,700,350,150,YL,.3,4)+lineSvg(785,700,960,635,W,4,.1)+lineSvg(1135,700,960,635,W,4,.2)+[0,1,2,3].map(i=>circ(865+i*63,660-(i%2)*28,24,i%2?W:YL,.5+i*.17,3)).join('');break;
 case 'path': s+=lineSvg(460,780,700,780,W,3,.1)+lineSvg(700,780,860,680,YL,5,.3)+lineSvg(860,680,1080,680,W,3,.5)+lineSvg(1080,680,1250,590,YL,5,.7)+lineSvg(1250,590,1480,590,W,3,.9)+[460,860,1250,1480].map((x,i)=>dot(x,[780,680,590,590][i],i===3?12:8,i%2?YL:W,1+i*.15)).join('');break;
 case 'links': s+=circ(695,720,74,W,.1,4)+circ(875,720,74,YL,.3,4)+circ(1055,720,74,W,.5,4)+circ(1235,720,74,YL,.7,4)+lineSvg(760,720,810,720,YL,5,.8)+lineSvg(940,720,990,720,W,5,1)+lineSvg(1120,720,1170,720,YL,5,1.2);break;
 case 'speech': s+=lineSvg(600,660,860,660,W,7,.1)+lineSvg(600,710,760,710,YL,5,.25)+lineSvg(1060,660,1320,660,YL,7,.45)+lineSvg(1180,710,1320,710,W,5,.65)+lineSvg(900,635,1020,735,W,3,.85)+lineSvg(1020,635,900,735,YL,3,1.05);break;
 case 'door': s+=rect(790,590,340,260,W,.1,4)+lineSvg(960,600,960,840,YL,.0?6:4,.4)+circ(1060,720,9,YL,.8,3)+lineSvg(700,850,1220,850,W,3,1);break;
 case 'shield': s+=`<path d="M960 585 L1120 645 V735 Q1110 815 960 865 Q810 815 800 735 V645Z" fill="none" stroke="${YL}" stroke-width="4" data-d="920"/>`+lineSvg(890,735,945,780,W,5,.4)+lineSvg(945,780,1040,670,W,5,.7);break;
 case 'orbit': s+=circ(960,720,56,YL,.1,4)+circ(960,720,125,W,.3,3)+circ(960,720,205,YL,.5,2)+lineSvg(740,720,1180,720,W,2,.7)+dot(960,720,10,YL,.9);break;
 case 'rays': s+=lineSvg(960,610,960,835,YL,5,.1)+lineSvg(845,722,1075,722,W,5,.3)+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return lineSvg(960+Math.cos(a)*132,722+Math.sin(a)*132,960+Math.cos(a)*240,722+Math.sin(a)*240,i%2?W:YL,.0?5:3,.35+i*.08)}).join('');break;
 case 'seal': s+=circ(960,720,120,YL,.2,4)+circ(960,720,82,W,.4,3)+lineSvg(910,720,950,760,YL,.6,5)+lineSvg(950,760,1020,675,W,.8,5);break;
 case 'bracket': s+=lineSvg(670,640,670,820,W,4,.1)+lineSvg(670,640,820,640,W,4,.25)+lineSvg(670,820,820,820,W,4,.4)+lineSvg(1250,640,1250,820,YL,4,.55)+lineSvg(1100,640,1250,640,YL,4,.7)+lineSvg(1100,820,1250,820,YL,4,.85)+lineSvg(820,730,1100,730,YL,5,1);break;
 case 'wave': s+=Array.from({length:11},(_,i)=>{const x=610+i*70,h=38+88*Math.abs(Math.sin(i*1.3));return lineSvg(x,720-h/2,x,720+h/2,i%2?YL:W,6,.1+i*.1)}).join('');break;
 case 'question': s+=circ(960,720,132,W,.1,3)+circ(960,720,205,YL,.3,2)+lineSvg(960,515,960,555,YL,.45,4)+lineSvg(760,720,805,720,W,.6,3)+lineSvg(1115,720,1160,720,YL,.75,3)+dot(960,720,10,YL,.9)+[0,1,2,3,4,5].map(i=>{const a=i*Math.PI/3;return dot(960+Math.cos(a)*255,720+Math.sin(a)*255,6,i%2?W:YL,1+i*.08)}).join('');break;
 case 'lock': s+=`<path d="M835 700 V660 Q835 575 960 575 Q1085 575 1085 660 V700" fill="none" stroke="${YL}" stroke-width="5" data-d="420" data-del=".1"/>`+rect(790,690,340,180,W,.35,5)+circ(960,760,17,W,.65,4)+lineSvg(960,777,960,815,W,4,.8);break;
 default: s+=circ(960,720,95,YL,.1,4)+lineSvg(760,720,860,720,W,3,.35)+lineSvg(1060,720,1160,720,YL,3,.55)+dot(960,720,10,YL,.7);
 }
 const keep=SFX.length;const n=sv(t0,t1,s,fullW,1920,1080,.85);SFX.length=keep;return n;
}
function cards(items,t0,t1,opts={}){
 const gap=items.length>4?10:16, fs=items.some(x=>String(x).length>21)?22:(items.length>3?25:29), width=opts.width||1480, left=opts.left||220, top=opts.top||820, height=opts.height||128;
 const n=node(`<div style="display:flex;justify-content:center;align-items:stretch;gap:${gap}px;width:100%;height:100%">${items.map((x,i)=>`<div class="card34" data-i="${i}" dir="auto" style="flex:1;min-width:0;max-width:430px;border:2px solid ${i===0?YL:W};border-radius:8px;background:#000;padding:13px 12px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center"><span style="font:600 14px 'DejaVu Sans Mono';letter-spacing:.1em;color:${YL}">${String(i+1).padStart(2,'0')}</span><span style="font:800 ${fs}px Inter,Amiri;color:#fff;line-height:1.08;margin-top:7px">${esc(x)}</span></div>`).join('')}</div>`,`left:${left}px;top:${top}px;width:${width}px;height:${height}px`,'dimmable');
 const step=Math.min(2.0,Math.max(.72,(t1-t0)/(items.length+1)));
 item(t0,t1,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.querySelectorAll('.card34').forEach((e,i)=>{const k=clamp((lt-.12-i*step)/.28);e.style.opacity=k;e.style.transform=`translateY(${(1-eo(k))*18}px)`;e.style.borderColor=k>.7?YL:W;});});return n;
}
function contentBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:290px;top:383px;width:1340px;min-height:60px',{fs:b.fs||38,color:b.color||W});if(b.sub)lineAt(b.sub,b.t+.7,b.z,'left:360px;top:482px;width:1200px;min-height:48px',{fs:b.subFs||25,color:YL,weight:650});diagram(b.t+.1,b.z,b.shape||'orbit');if(b.items&&b.items.length)cards(b.items,b.t+.42,b.z,{top:825,height:124,width:1500,left:210});if(b.ref)chip(b.ref,b.t+.65,'left:815px;top:972px',b.z,'#7a5a12');}
function verseBeat(b){
 frame(b.head,b.t,b.z);
 const p=node(`<div style="font:700 19px 'DejaVu Sans Mono';letter-spacing:.13em;color:#111">AL-QUR’AN · ${b.ref}</div><div class="verse34 ar" style="margin-top:18px;font-size:${b.fs||39}px;line-height:1.72;text-align:center;color:#111;width:100%">${esc(b.ar)}</div>`,`left:210px;top:350px;width:1500px;height:460px;padding:28px 44px;background:${CREAM};color:#111;border-radius:6px;box-shadow:0 26px 70px rgba(0,0,0,.62)`,'paper dimmable');
 show(p,b.t+.12,'up',b.z,.5);const el=p.querySelector('.verse34'),keep=SFX.length;arw(el,b.ar,b.t+.46,b.arDur||3.4,{t1:b.z});SFX.length=keep;chip(b.ref,b.t+.35,'left:825px;top:856px',b.z,'#7a5a12');
}
function sourceBeat(b){
		const T={type:1.25,scan:2.5,res:3.7,click:4.9,det:5.5};const keep=SFX.length;
	searchFind(b.t,b.z,{tabTitle:'Penelusuran · Al-A‘rāf',css:'left:210px;top:110px',q:'الأعراف 8–9 · الميزان · حسن الخلق',count:5,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Al-Qur’an · ayat','القرآن'],['Ṣaḥīḥ al-Bukhārī','البخاري'],['Jāmi‘ at-Tirmidhī','الترمذي'],['Ṣaḥīḥ Muslim','مسلم'],['Tafsīr al-Ṭabarī','الطبري']],results:[{title:'Al-Qur’an · Al-A‘rāf 7:8–9',tag:'AYAT',ar:'وَالْوَزْنُ يَوْمَئِذٍ الْحَقُّ',sub:'Redaksi ayat tentang timbangan amal.'},{title:'Ṣaḥīḥ al-Bukhārī · 6406',tag:'ZIKIR',ar:'سُبْحَانَ اللَّهِ وَبِحَمْدِهِ',sub:'Dua kalimat yang ringan di lisan dan berat di timbangan.'},{title:'Jāmi‘ at-Tirmidhī · 2003',tag:'AKHLAK',ar:'حُسْنُ الْخُلُقِ',sub:'Akhlak baik berat dalam timbangan amal.'},{title:'Ṣaḥīḥ al-Bukhārī · 5984 & 6056',tag:'ADAB',ar:'قَاطِعُ الرَّحِمِ · قَتَّاتٌ',sub:'Riwayat tentang memutus hubungan dan namimah.'}],det:{title:'CATATAN RIWAYAT & TAFSIR',ar:'أَصْحَابُ الْأَعْرَافِ',rows:[['01 · AYAT','QS Al-A‘rāf 7:8–9; QS Al-A‘rāf 7:199.'],['02 · ZIKIR','Bukhārī 6406: dua zikir yang disebut dalam redaksi riwayat.'],['03 · AKHLAK','At-Tirmidhī 2003: akhlak baik berat dalam timbangan.'],['04 · NAMIMAH','Bukhārī 6056: larangan qattāt.'],['05 · SILATURAHMI','Bukhārī 5984: ancaman bagi pemutus hubungan.'],['06 · AL-A‘RĀF','At-Ṭabarī 7:46 menukil beberapa pendapat.'],['07 · PERBEDAAN','Riwayat 40 hari, 40 salat, dan 100 salawat punya redaksi berbeda; rincian ada di dossier.']],quote:'◆ pustaka kitab'}});
	SFX.length=keep;camTour(b.t,b.z,T);
}
function introBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:245px;top:375px',b.t+.15,b.z,-2,315);SFX.length=keep;lineAt('TIMBANGAN AMAL',b.t+.35,b.z,'left:670px;top:395px;width:1000px',{fs:74,color:YL,align:'left'});lineAt('SURAH AL-A‘RĀF · EPISODE 34',b.t+1,b.z,'left:674px;top:500px;width:990px',{fs:30,color:W,weight:650,align:'left'});cards(['QS 7:8–9','ZIKIR','AKHLAK'],b.t+.8,b.z,{top:670,left:635,width:1070,height:120});}
function outroBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:270px;top:390px',b.t+.12,TOTAL34,-2,225);SFX.length=keep;lineAt('SAMPAI BERTEMU KEMBALI',b.t+.25,b.z,'left:610px;top:430px;width:1110px',{fs:43,color:YL,align:'left'});lineAt('DOA & SALAM PENUTUP',b.t+.55,b.z,'left:615px;top:510px;width:1080px',{fs:24,color:W,weight:650,align:'left'});const k=SFX.length;sub2('left:770px;top:690px',b.t+Math.max(1.1,(b.z-b.t)*.52),TOTAL34);SFX.length=k;}
function outroTextBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:610px;top:430px;width:1100px',{fs:b.fs||42,color:YL,align:'left'});if(b.sub)lineAt(b.sub,b.t+.55,b.z,'left:615px;top:510px;width:1080px',{fs:b.subFs||26,color:W,weight:650,align:'left'});}
function outroSalamBeat(b){frame(b.head,b.t,b.z);lineAt('السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ',b.t+.2,b.z,'left:600px;top:450px;width:1120px',{fs:40,color:W,align:'center'});}
const RAW=[
{t:0,head:'KAJIAN AL-QUR’AN · EPISODE 34',mode:'intro',shape:'book'},
{t:5,head:'MELANJUTKAN PEMBAHASAN SURAH',copy:'SURAH AL-A‘RĀF',sub:'Sebuah kajian tentang ayat dan timbangan amal',items:['AL-QUR’AN','AL-A‘RĀF'],shape:'book'},
{t:8.6,head:'AYAT 8 DAN 9',copy:'Timbangan amal pada hari itu',sub:'Pembahasan beralih kepada QS Al-A‘rāf 7:8–9',items:['٨','٩'],shape:'measure'},
{t:17.2,head:'BACAAN AYAT · QS AL-A‘RĀF 7:8–9',mode:'verse',ref:'QS 7:8–9',ar:'وَالْوَزْنُ يَوْمَئِذٍ الْحَقُّ ۖ فَمَنْ ثَقُلَتْ مَوَازِينُهُ فَأُولَٰئِكَ هُمُ الْمُفْلِحُونَ ۝ وَمَنْ خَفَّتْ مَوَازِينُهُ فَأُولَٰئِكَ الَّذِينَ خَسِرُوا أَنْفُسَهُمْ بِمَا كَانُوا بِآيَاتِنَا يَظْلِمُونَ',arDur:4.5,fs:37},
{t:27.5,head:'TIMBANGAN YANG BENAR',copy:'Pada hari itu, timbangan tidak menzalimi',sub:'Keadilan menjadi tema utama ayat',items:['الْحَقُّ','TIDAK ZALIM'],shape:'balance'},
{t:33.5,head:'SEBERAT ZARAH',copy:'Kebaikan yang memberatkan timbangan',sub:'Penceramah mengingatkan hasil amal baik',items:['ذَرَّةٌ','مِيزَانٌ'],shape:'measure'},
{t:41.1,head:'HASIL TIMBANGAN',copy:'Yang berat beruntung · yang ringan merugi',sub:'Makna yang dijelaskan penceramah dari QS 7:8–9',items:['BERUNTUNG','MERUGI'],shape:'balance'},
{t:49.3,head:'AMALIAH YANG MEMBERATKAN',copy:'Beberapa amalan yang disebut dalam kajian',sub:'Zikir dan akhlak baik',items:['ذِكْرٌ','خُلُقٌ'],shape:'orbit'},
{t:56.8,head:'ZIKIR YANG RINGAN DI LISAN',copy:'سُبْحَانَ اللَّهِ وَبِحَمْدِهِ',sub:'Kalimat zikir yang dibacakan penceramah',items:['تَسْبِيحٌ','حَمْدٌ'],shape:'tongue',fs:36},
{t:65.6,head:'DUA KALIMAT YANG BERAT',copy:'سُبْحَانَ اللَّهِ الْعَظِيمِ',sub:'Ungkapan yang disebut ringan di lisan',items:['لِسَانٌ','مِيزَانٌ'],shape:'measure',fs:38},
{t:77.4,head:'AKHLAK YANG BAIK',copy:'حُسْنُ الْخُلُقِ',sub:'Nilainya tinggi dalam timbangan amal',items:['حُسْنٌ','خُلُقٌ'],shape:'akhlaq',fs:40},
{t:85.5,head:'SIAPAKAH PENGHUNI AL-A‘RĀF?',copy:'Penceramah menyebut beberapa pendapat',sub:'Tafsir memuat lebih dari satu penjelasan',items:['سُؤَالٌ','أَقْوَالٌ'],shape:'question'},
{t:92.7,head:'SALAH SATU PENDAPAT',copy:'Amal baik dan buruk yang seimbang',sub:'Disebut sebagai salah satu tafsiran',items:['حَسَنَاتٌ','سَيِّئَاتٌ'],shape:'balance'},
{t:99.6,head:'RIWAYAT YANG DISAMPAIKAN',copy:'Perang tanpa izin orang tua',sub:'Rincian cerita mengikuti ucapan penceramah',items:['إِذْنٌ','وَالِدَانِ'],shape:'branch'},
{t:112.1,head:'PILIHAN YANG BERAT',copy:'Orang tua melarang · anak tetap pergi',sub:'Dua arah keputusan dalam cerita',items:['مَنْعٌ','ذَهَابٌ'],shape:'path'},
{t:123,head:'ANTARA DUA HAK',copy:'Penceramah mengaitkan kisah dengan al-A‘rāf',sub:'Riwayat ditampilkan sebagai cerita yang disebut dalam ceramah',items:['الْبِرُّ','الْجِهَادُ'],shape:'threshold'},
{t:128.4,head:'KISAH TENTANG UTANG',copy:'Orang saleh wafat sebelum melunasinya',sub:'Contoh yang dibawakan dalam kajian',items:['عِبَادَةٌ','دَيْنٌ'],shape:'ledger'},
{t:139,head:'UTANG YANG BELUM TERBAYAR',copy:'Ia tidak memiliki harta untuk melunasi',sub:'Transkrip juga menyebut tiada kerabat yang mampu membayar',items:['حَقٌّ','أَمَانَةٌ'],shape:'coins'},
{t:148.2,head:'TANGGUNGAN DI DUNIA',copy:'Pembahasan beralih kepada amalan dan dosa',sub:'Jeda gambar pendek sebelum bagian berikutnya',items:['حِسَابٌ','عَمَلٌ'],shape:'threshold'},
{t:155.4,head:'AMAL DAN ANCAMAN',copy:'Penceramah menyebut janji serta ancaman',sub:'Riwayat yang diuraikan berbeda-beda redaksinya',items:['وَعْدٌ','وَعِيدٌ'],shape:'balance'},
{t:160.8,head:'DUA SISI YANG DISEBUT',copy:'Amalan yang dijanjikan · dosa yang mengancam',sub:'Kontras penuturan penceramah',items:['عَمَلٌ','ذَنْبٌ'],shape:'bracket'},
{t:167.4,head:'CONTOH AMALAN',copy:'Empat rakaat sebelum dan sesudah Zuhur',sub:'Disebut sebagai amalan dalam ceramah',items:['قَبْلَ','الظُّهْرِ','بَعْدَ'],shape:'measure'},
{t:174.5,head:'RANGKAIAN RAKAAT',copy:'Empat rakaat qabliyah · empat ba‘diyah',sub:'Urutan sebagaimana dijelaskan penceramah',items:['٤','٤'],shape:'ledger'},
{t:180.7,head:'40 SALAT DI MASJID NABAWI',copy:'Riwayat yang disebut penceramah',sub:'Visual abstrak; tanpa rekonstruksi masjid atau peristiwa',items:['٤٠','صَلَاةً'],shape:'measure'},
{t:189.1,head:'SALAT BERJEMAAH',copy:'Penceramah menyebut empat puluh hari',sub:'Rincian redaksi sumber dicatat terpisah',items:['٤٠','يَوْمًا'],shape:'measure'},
{t:192.9,head:'MENJAGA TAKBIR PERTAMA',copy:'Tidak masbuk · tidak alpa, menurut penuturan',sub:'Satu rentang waktu digambarkan sebagai garis',items:['تَكْبِيرَةٌ','جَمَاعَةٌ'],shape:'path'},
{t:199.6,head:'EMPAT PULUH HARI',copy:'Urutan waktu dalam penjelasan penceramah',sub:'Bukan gambaran atau jaminan visual',items:['بِدَايَةٌ','مُوَاظَبَةٌ','نِهَايَةٌ'],shape:'measure'},
{t:206.7,head:'SALAWAT SETIAP HARI',copy:'Seratus kali atau lebih, menurut ceramah',sub:'Keutamaan khusus ini dibahas dalam dossier sumber',items:['١٠٠','صَلَوَاتٌ'],shape:'orbit'},
{t:214.3,head:'AMAL DAN PENGHALANG',copy:'Penceramah menyandingkan janji dengan ancaman dosa',sub:'Tanpa menggambar surga atau neraka',items:['أَمَلٌ','مَسْؤُولِيَّةٌ'],shape:'threshold'},
{t:220.1,head:'BAGIAN BERIKUTNYA',copy:'Contoh dosa yang disebut: bakhil',sub:'Dari amalan menuju adab terhadap sesama',items:['بُخْلٌ','عَطَاءٌ'],shape:'coins'},
{t:224.3,head:'SIFAT BAKHIL',copy:'Penceramah mengingatkan ancamannya',sub:'Tanpa mempermalukan atau menggambar seseorang',items:['حِفْظُ الْمَالِ','الْجُودُ'],shape:'coins'},
{t:229.9,head:'MENAHAN HARTA',copy:'Mempertahankan harta dengan mengorbankan harga diri',sub:'Makna bakhil sebagaimana dijelaskan dalam rekaman',items:['مَالٌ','كَرَامَةٌ'],shape:'lock'},
{t:236.7,head:'HARGA DIRI DAN AGAMA',copy:'Ucapan buruk dibiarkan demi mempertahankan harta',sub:'Contoh penceramah: agama dan diri dicaci',items:['دِينٌ','مَالٌ'],shape:'bracket'},
{t:244.7,head:'SAUDARA YANG MEMERLUKAN BANTUAN',copy:'Kebutuhan orang lain hadir di hadapan kita',sub:'Titik perhatian berpindah dari simpanan ke manfaat',items:['حَاجَةٌ','عَوْنٌ'],shape:'branch'},
{t:251.6,head:'KAMPUNG DAN PERBEDAAN HARTA',copy:'Satu orang lebih berada daripada tetangganya',sub:'Gambarkan sebagai perbandingan, bukan tokoh',items:['أُسْرَةٌ','جَارٌ'],shape:'measure'},
{t:258.5,head:'KEBUTUHAN BERSAMA',copy:'Anak yatim · fakir miskin · renovasi masjid',sub:'Tiga tujuan sumbangan yang disebut dalam audio',items:['يَتِيمٌ','فَقِيرٌ','مَسْجِدٌ'],shape:'branch'},
{t:264.2,head:'SUMBANGAN BULANAN',copy:'Warga kampung ikut menyumbang',sub:'Kotak amal dan angka waktu sebagai simbol',items:['شَهْرٌ','صَدَقَةٌ'],shape:'coins'},
{t:271.5,head:'DARI SATU RUMAH KE RUMAH LAIN',copy:'Sumbangan beredar di tengah warga',sub:'Rangkaian kecil muncul satu demi satu',items:['مُشَارَكَةٌ','مَنْفَعَةٌ'],shape:'links'},
{t:279,head:'KETIKA GILIRAN TIBA',copy:'Orang itu tidak ikut menyumbang',sub:'Kontras antara kesempatan dan keputusan',items:['طَلَبٌ','رَفْضٌ'],shape:'bracket'},
{t:284.1,head:'MENOLAK BANTUAN',copy:'Simpanan tetap ditahan',sub:'Ilustrasi benda saja, tanpa karikatur',items:['عَطَاءٌ','إِمْسَاكٌ'],shape:'lock'},
{t:289.3,head:'LEBIH MAMPU DARIPADA YANG LAIN',copy:'Contoh yang dijelaskan penceramah',sub:'Perbandingan visual tidak menetapkan jumlah',items:['كَثْرَةٌ','مَسْؤُولِيَّةٌ'],shape:'measure'},
{t:296.8,head:'HARTA UNTUK MENYELAMATKAN',copy:'Harta dicari agar menjadi manfaat',sub:'Arah kisah berubah dari memiliki ke berbagi',items:['مَالٌ','خَيْرٌ'],shape:'path'},
{t:301.7,head:'IBADAH DAN MUAMALAH',copy:'Rajin beribadah saja bukan alasan mengabaikan hak',sub:'Pengantar menuju hubungan kekerabatan',items:['عِبَادَةٌ','حُقُوقٌ'],shape:'balance'},
{t:307.8,head:'MEMUTUS SILATURAHMI',copy:'لَا يَدْخُلُ الْجَنَّةَ قَاطِعُ الرَّحِمِ',sub:'Hadis yang disebut penceramah',items:['صِلَةٌ','قَطْعٌ'],shape:'links',fs:34},
{t:314.9,head:'QĀṬI‘U AR-RAḤIM',copy:'Hubungan keluarga yang terputus',sub:'Penceramah memberi contoh tentang keluarga',items:['وَالِدَانِ','إِخْوَةٌ'],shape:'links'},
{t:323.5,head:'BERSENGKETA DENGAN KERABAT',copy:'Orang tua · saudara · sepupu',sub:'Visual hubungan sebagai simpul yang saling terhubung',items:['أُسْرَةٌ','قَرَابَةٌ'],shape:'links'},
{t:332.9,head:'NAMIMAH · ADU DOMBA',copy:'لَا يَدْخُلُ الْجَنَّةَ قَتَّاتٌ',sub:'Ucapan yang memecah hubungan',items:['قَوْلٌ','فُرْقَةٌ'],shape:'speech',fs:34},
{t:340.2,head:'DAMPAK PERKATAAN',copy:'Kata-kata dapat merenggangkan hubungan',sub:'Garis ujaran yang terputus sebagai simbol',items:['لِسَانٌ','أَثَرٌ'],shape:'speech'},
{t:347.7,head:'RANGKUMAN CERITA AL-A‘RĀF',copy:'Pendapat · kisah · contoh yang disebut penceramah',sub:'Bukan satu daftar penghuni yang disepakati semua mufasir',items:['عَمَلٌ','دَيْنٌ','عَلَاقَةٌ'],shape:'balance'},
{t:356.9,head:'RENDAH HATI PARA SAHABAT',copy:'Penceramah menyebut Badar, Khandaq, dan Uhud',sub:'Tidak menampilkan atau menggambar sahabat',items:['بَدْرٌ','خَنْدَقٌ','أُحُدٌ'],shape:'orbit'},
{t:363.9,head:'SEANDAINYA TERBUNUH',copy:'Dalam penuturan penceramah, mereka berharap di al-A‘rāf',sub:'Simbol berupa cakrawala dan ruang jeda',items:['أَمَلٌ','تَوَاضُعٌ'],shape:'threshold'},
{t:371.8,head:'TAWADUK KEPADA ALLAH',copy:'Tidak membayangkan surga sebagai hak diri',sub:'Renungan yang disampaikan penceramah',items:['تَوَاضُعٌ','رَجَاءٌ'],shape:'balance'},
{t:377.2,head:'IBADAH ADALAH PERTOLONGAN',copy:'Kemampuan beribadah datang dengan pertolongan Allah',sub:'Gunakan jalur sederhana; tanpa menggambarkan Allah',items:['عَوْنٌ','عِبَادَةٌ'],shape:'path'},
{t:384.6,head:'JANGAN LUPA KEPADA ALLAH',copy:'Nikmat dan pengampunan disebut dalam kajian',sub:'Peralihan dari tawaduk kepada rasa syukur',items:['ذِكْرٌ','مَغْفِرَةٌ'],shape:'orbit'},
{t:390.9,head:'AIB DITUTUPI',copy:'Penceramah mengingatkan tentang ampunan',sub:'Lapisan terbuka satu demi satu',items:['سَتْرٌ','عَفْوٌ'],shape:'bracket'},
{t:398.2,head:'JANGAN MELUPAKAN AMPUNAN',copy:'Kesadaran atas dosa dan harapan',sub:'Visual tetap simbolik dan tenang',items:['ذَنْبٌ','مَغْفِرَةٌ'],shape:'seal'},
{t:408.3,head:'HIDAYAH DAN PETUNJUK',copy:'Ibadah berlangsung dengan hidayah Allah',sub:'Penceramah mengajak bersyukur',items:['هِدَايَةٌ','شُكْرٌ'],shape:'path'},
{t:414,head:'BERSYUKUR ATAS KEMAMPUAN BERAMAL',copy:'Bukan amal yang berdiri sendiri',sub:'Penekanan pada hidayah dan petunjuk Allah',items:['عَمَلٌ','هِدَايَةٌ'],shape:'balance'},
{t:427.5,head:'AL-A‘RĀF DAN SYAFAAT',copy:'Penceramah menuturkan mereka akhirnya masuk surga',sub:'Visual berupa pintu terbuka; tanpa figur atau gambaran alam gaib',items:['إِذْنٌ','شَفَاعَةٌ'],shape:'door'},
{t:439.5,head:'◆ pustaka kitab',mode:'source'},
{t:450.8,head:'BACAAN AYAT · QS AL-A‘RĀF 7:199',mode:'verse',ref:'QS 7:199',ar:'خُذِ الْعَفْوَ وَأْمُرْ بِالْعُرْفِ وَأَعْرِضْ عَنِ الْجَاهِلِينَ',arDur:3.4,fs:50},
{t:457.6,head:'AMBILLAH KEMAAFAN',copy:'Jadilah orang yang pemaaf',sub:'Makna ayat yang dijelaskan penceramah',items:['عَفْوٌ','سَمَاحَةٌ'],shape:'seal'},
{t:460.6,head:'JADILAH ORANG YANG PEMAAF',copy:'خُذِ الْعَفْوَ',sub:'Penjelasan penceramah atas perintah dalam ayat',items:['عَفْوٌ','سَمَاحَةٌ'],shape:'seal'},
{t:466.2,head:'MEMAAFKAN YANG MENYAKITI',copy:'Ucapan dan perlakuan buruk',sub:'Penceramah mengajak memberi maaf',items:['أَذًى','عَفْوٌ'],shape:'bracket'},
{t:473.7,head:'MEMINTA DAN MEMBERI MAAF',copy:'Orang meminta maaf · kesalahan dimaafkan',sub:'Perbuatan yang digambarkan dengan garis yang menyatu',items:['طَلَبُ الْعَفْوِ','قَبُولٌ'],shape:'links'},
{t:478.2,head:'PEMAAF DAN IBADAH',copy:'Penceramah menyebut rajin salat dan beribadah',sub:'Nasihat ini tidak menggantikan kewajiban ibadah',items:['عِبَادَةٌ','عَفْوٌ'],shape:'balance'},
{t:485.5,head:'PEMAAF, TETAP TAAT BERIBADAH',copy:'Penceramah menegaskan pemaaf tetap rajin salat',sub:'Dua unsur berjalan bersama dalam penjelasan',items:['صَلَاةٌ','سَمَاحَةٌ'],shape:'bracket'},
{t:493.2,head:'وَأْمُرْ بِالْعُرْفِ',copy:'Ajak orang berbuat baik',sub:'Perintah berikutnya dalam QS 7:199',items:['مَعْرُوفٌ','دَعْوَةٌ'],shape:'branch',fs:38},
{t:501.7,head:'SIKAP KERAS DAN DENDAM',copy:'Penceramah bertanya bagaimana nasihat diterima',sub:'Jalur yang tertutup dibandingkan dengan jalan terbuka',items:['غَضَبٌ','نُصْحٌ'],shape:'path'},
{t:508.9,head:'PEMAAF MENYAMPAIKAN KEBAIKAN',copy:'Nasihat disampaikan tanpa menyimpan dendam',sub:'Jika diterima, alhamdulillah',items:['عَفْوٌ','مَعْرُوفٌ'],shape:'links'},
{t:521.3,head:'JIKA NASIHAT TAK DITERIMA',copy:'Penceramah berkata: tidak menjadi masalah',sub:'Tetap mengajak kepada kebaikan',items:['نُصْحٌ','صَبْرٌ'],shape:'threshold'},
{t:528.2,head:'BERPALING DARI ORANG JAHIL',copy:'وَأَعْرِضْ عَنِ الْجَاهِلِينَ',sub:'Bagian terakhir dari QS 7:199',items:['إِعْرَاضٌ','حِلْمٌ'],shape:'path',fs:35},
{t:535.3,head:'BERPALING BUKAN MENELANTARKAN',copy:'Penceramah menjelaskan arti berpaling',sub:'Bukan membiarkan orang tanpa perhatian',items:['اِهْتِمَامٌ','حِلْمٌ'],shape:'branch'},
{t:543.2,head:'SETIAP MAKSIAT DISEBUT JAHIL',copy:'Penjelasan yang dinisbatkan penceramah kepada ar-Rāzī',sub:'Ungkapan mengikuti transkrip ceramah',items:['مَعْصِيَةٌ','جَهْلٌ'],shape:'question'},
{t:552.5,head:'GELAR BUKAN JAMINAN',copy:'Profesor, doktor, atau keturunan saleh tetap bertanggung jawab',sub:'Perbuatan tetap menjadi ukuran',items:['عِلْمٌ','عَمَلٌ'],shape:'measure',fs:32},
{t:561,head:'JANGAN MEMBALAS KEBURUKAN',copy:'Ejekan · gibah · fitnah',sub:'Pertanyaan penceramah dijawab dengan “tidak”',items:['قَوْلٌ','رَدٌّ'],shape:'speech'},
{t:569.4,head:'MEMOHON AMPUN BAGI SESAMA',copy:'Tetap berdoa agar mereka diampuni Allah',sub:'Akhir nasihat tentang menghadapi perilaku jahil',items:['دُعَاءٌ','مَغْفِرَةٌ'],shape:'orbit'},
{t:576.9,head:'SAMPAI BERTEMU KEMBALI',mode:'outro',copy:'Doa penutup mengikuti audio',sub:'Lafaz yang kurang pasti tidak ditulis di layar',items:['دُعَاءٌ','سَلَامٌ'],shape:'orbit'},
{t:580.6,head:'DOA PENUTUP',mode:'outroText',copy:'Narasi doa mengikuti rekaman asli',sub:'Tanpa tambahan lafal Arab di layar'},
{t:587.9,head:'DOA & AMPUNAN',mode:'outroText',copy:'Penutup kajian disertai doa',sub:'Audio ceramah tetap dipertahankan utuh'},
{t:594.6,head:'DOA MENUJU SALAM',mode:'outroText',copy:'Menjelang salam penutup',sub:'Suara asli diteruskan hingga akhir'},
{t:596.7,head:'SALAM PENUTUP',mode:'outroSalam'}
];
const B=RAW.map((b,i)=>({...b,z:RAW[i+1]?.t??TOTAL34}));
if(B.length!==82)throw new Error(`Jumlah beat Ep34 seharusnya 82; ditemukan ${B.length}`);
if(Math.abs(B[0].t)>1e-8||Math.abs(B[B.length-1].z-TOTAL34)>.002)throw new Error('Storyboard tidak menutup durasi audio.');
for(let i=1;i<B.length;i++)if(Math.abs(B[i].t-B[i-1].z)>.002)throw new Error(`Celah/overlap beat ${i}: ${B[i-1].z} != ${B[i].t}`);
function addCardSfx(b,t0){if(!b.items?.length)return;const step=Math.min(2,Math.max(.72,(b.z-t0)/(b.items.length+1)));b.items.forEach((_,i)=>sfx(t0+.12+i*step,'click',.3));}
function scheduleBeatSfx(b){
 if(b.mode==='source'){
  const q='الأعراف 8–9 · الميزان · حسن الخلق',typeAt=b.t+1.25;
  sfx(b.t+.2,'click',.7);for(let i=0;i<q.length;i+=2)sfx(typeAt+i*.05,'tick',.55);
  sfx(b.t+2.5,'draw',.6);sfx(b.t+3.7,'beep',.35);sfx(b.t+4.9,'click',.9);sfx(b.t+5.5,'paper',.6);return;
 }
 if(b.mode==='verse'){
  const d=b.arDur||3.4;sfx(b.t+.12,'paper',.55);sfx(b.t+.35,'click',.3);sfx(b.t+.46,'mark',.45);
  for(let i=1;i<=3;i++)sfx(b.t+.46+d*i/4,'tick',.3);return;
 }
 if(b.mode==='intro'){sfx(b.t+.15,'paper',.6);sfx(b.t+.35,'mark',.35);addCardSfx(b,b.t+.8);return;}
 if(b.mode==='outro'){const sub=b.t+Math.max(1.1,(b.z-b.t)*.52);sfx(b.t+.12,'paper',.55);sfx(b.t+.25,'mark',.35);sfx(sub+1.2,'click',.6);return;}
 if(b.mode==='outroText'){if(b.copy)sfx(b.t+.24,'mark',.3);if(b.sub)sfx(b.t+.55,'tick',.2);return;}
 if(b.mode==='outroSalam'){sfx(b.t+.2,'paper',.45);return;}
 if(b.shape)sfx(b.t+.1,'draw',.55);if(b.copy)sfx(b.t+.24,'mark',.3);addCardSfx(b,b.t+.42);
}
// Event map disinkronkan ke masuknya diagram, kartu, ayat, pencarian, dan penutup.
B.forEach(scheduleBeatSfx);
function renderBeat(b,i){scene(b.t,b.z,{cut:'none'});if(b.mode==='intro'){introBeat(b);return;}if(b.mode==='outro'){outroBeat(b);return;}if(b.mode==='outroText'){outroTextBeat(b);return;}if(b.mode==='outroSalam'){outroSalamBeat(b);return;}if(b.mode==='verse'){verseBeat(b);return;}if(b.mode==='source'){sourceBeat(b);return;}contentBeat(b);}
B.forEach(renderBeat);
