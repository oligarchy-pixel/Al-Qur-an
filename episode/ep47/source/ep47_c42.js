// ===== EP42 · komponen baru: pelacak "yang pertama", nyamuk Namrudz, pandang bawah/atas, sedikit yang bersyukur =====
const F10=['SANDAL','CELANA','KUMIS','KUKU','SIWAK','HIJRAH','ISTINJA','UBAN','KHITAN','TAMU'];
// pelacak 10 hal "yang pertama" (gaya tracker Ep41, 10 kotak)
function firstBeat(b){frame(b.head,b.t,b.z);const n0=b.n,LS=b.list||F10,NW=(1620-(LS.length-1)*8)/LS.length;
 LS.forEach((q,i)=>{live(b.t+.05,b.z,`left:${150+i*(NW+8)}px;top:330px;width:${NW}px;height:74px;border:3px solid ${i===n0-1?YL:i<n0-1?GR:'#fff'};border-radius:10px`,`<div class="q" style="${WR};font:800 18px Inter;line-height:1.1"><div style="font:900 22px Inter">${i+1}</div>${q}</div>`,(n,lt)=>{const on=i===n0-1&&lt>.25;n.style.background=on?YL:'#000';n.querySelector('.q').style.color=on?'#000':i<n0-1?GR:'#fff';n.style.opacity*=i>n0-1?.45:1;});});
 sfx(b.t+.3,'click',.5);
 quiet(()=>arw(node(esc(b.ar),`left:230px;top:450px;width:1460px;text-align:center;font-size:${b.fs||76}px;color:#fff;line-height:1.5`),b.arAt,b.arDur||2,{t1:b.z}));sfx(b.arAt,'mark',.5);
 lineAt(b.tr,b.trAt,b.z,'left:300px;top:640px;width:1320px',{fs:44,color:YL});sfx(b.trAt,'click',.4);
 (b.ext||[]).forEach((e,i)=>{lineAt(e[0],e[1],b.z,`left:300px;top:${740+i*70}px;width:1320px`,{fs:32,color:e[2]||'#fff',weight:700});sfx(e[1],'mark',.35);});
 live(b.t+.4,b.z,'left:1500px;top:860px;width:260px;text-align:right',`<div style="font:900 120px Inter;color:${YL};opacity:.18;line-height:1">${String(n0).padStart(2,'0')}</div>`);}
// nyamuk kecil (garis sederhana)
const GNAT=c=>`<svg width="90" height="70" viewBox="0 0 90 70"><ellipse cx="45" cy="40" rx="20" ry="7" fill="${c}"/><circle cx="22" cy="38" r="6" fill="${c}"/><path d="M16 38 L2 44" stroke="${c}" stroke-width="3"/><path class="w1" d="M45 36 Q35 6 58 4 Q60 22 45 36Z" fill="none" stroke="${c}" stroke-width="3"/><path class="w2" d="M50 36 Q62 10 82 14 Q76 30 50 36Z" fill="none" stroke="${c}" stroke-width="3"/><path d="M35 45 L28 64 M45 46 L45 66 M55 45 L64 64" stroke="${c}" stroke-width="2.5"/></svg>`;
function gnatBeat(b){frame(b.head,b.t,b.z);
 // papan nama raja (tanpa figur)
 live(b.t+.2,b.z,'left:660px;top:330px;width:600px;height:220px;border:4px solid #fff;border-radius:18px;background:#000',`<div style="${WR}"><svg width="140" height="70" viewBox="0 0 140 70"><path d="M10 60 L20 12 L48 40 L70 6 L92 40 L120 12 L130 60Z" fill="none" stroke="${OR}" stroke-width="6" stroke-linejoin="round"/></svg><div style="font:900 44px Inter;color:#fff;margin-top:8px">NAMRUDZ</div><div class="ar" style="font-size:34px;color:${OR}">نَمْرُودُ بْنُ كَنْعَانَ</div></div>`,(n,lt,t)=>{const sh=t>=b.inAt&&t<b.endAt?Math.sin(t*38)*7*(1+(t-b.inAt)*.15):0;n.style.transform=`translateX(${sh}px) scale(${.85+.15*eo(lt/.4)})`;if(t>=b.endAt){n.style.opacity*=1-.6*clamp((t-b.endAt)/.6);n.style.filter=`grayscale(${clamp((t-b.endAt)/.6)})`;}});sfx(b.t+.2,'impact',.5);
 // puluhan ribu tentara: grid kotak kecil
 let h='';for(let i=0;i<240;i++){h+=`<i style="position:absolute;left:${(i%40)*30}px;top:${Math.floor(i/40)*24}px;width:20px;height:14px;background:#fff;opacity:0"></i>`;}
 live(b.armyAt,b.z,'left:360px;top:620px;width:1200px;height:150px',h,(n,lt,t)=>{n.querySelectorAll('i').forEach((d,i)=>{d.style.opacity=clamp((lt-i*.004)/.2)*(t>=b.endAt?.15:.55);});});sfx(b.armyAt,'whoosh',.5);
 chip('PULUHAN RIBU TENTARA',b.armyAt+.3,'left:780px;top:790px',b.z,'#b8913f');
 // seekor nyamuk terbang masuk
 const P=[[1720,300],[1500,450],[1380,330],[1180,420],[1010,420]];
 live(b.gnatAt,b.z,'left:0;top:0;width:90px;height:70px',GNAT(YL),(n,lt,t)=>{const u=clamp((t-b.gnatAt)/Math.max(.5,b.inAt-b.gnatAt));const k=Math.min(P.length-2,Math.floor(u*(P.length-1))),f=u*(P.length-1)-k;const x=P[k][0]+(P[k+1][0]-P[k][0])*eio(f),y=P[k][1]+(P[k+1][1]-P[k][1])*eio(f)+Math.sin(t*14)*8;
  n.style.transform=`translate(${x}px,${y}px) scale(${t>=b.inAt?Math.max(0,1-(t-b.inAt)/.4):1})`;n.querySelectorAll('.w1,.w2').forEach((w,j)=>w.style.opacity=(Math.sin(t*60+j*2)>0)?1:.3);});sfx(b.gnatAt,'whoosh',.6);
 lineAt(b.l1,b.gnatAt+.2,b.z,'left:300px;top:870px;width:1320px',{fs:40,color:'#fff'});sfx(b.inAt,'impact',.7);
 if(b.l2)lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:940px;width:1320px',{fs:34,color:YL,weight:700});
 stamp(b.stamp,'left:1240px;top:430px;z-index:4',b.endAt,b.z,OR);sfx(b.endAt,'stamp',.8);punch(b.endAt,b.endAt+1.2,960,560,1.06);}
// pandang ke bawah (dunia) dan ke atas (agama)
function lookBeat(b){frame(b.head,b.t,b.z);
 [['DUNIA','PANDANG YANG DI BAWAH','إِلَى مَنْ هُوَ دُونَهُ',b.downAt,1,BL],['AGAMA','PANDANG YANG DI ATAS','إِلَى مَنْ هُوَ فَوْقَهُ',b.upAt,0,YL]].forEach(([k,v,ar,at,down,col],i)=>{const x=i?985:215;
  const n=node(`<div style="position:absolute;left:30px;top:24px;font:700 22px 'DejaVu Sans Mono';letter-spacing:.14em;color:${col}">${k}</div><div class="ar" style="position:absolute;left:0;top:64px;width:100%;text-align:center;font-size:46px;color:#fff">${ar}</div><div style="position:absolute;left:0;top:300px;width:100%;text-align:center;font:900 34px Inter;color:${col}">${v}</div>`,`left:${x}px;top:340px;width:720px;height:380px;border:3px solid ${col};border-radius:16px;background:#000`,'dimmable');show(n,at,'up',b.z,.4);sfx(at,'click',.5);
  live(at+.3,b.z,`left:${x+310}px;top:470px;width:100px;height:130px`,`<svg width="100" height="130"><path d="${down?'M50 5 V110 M15 75 L50 115 L85 75':'M50 125 V20 M15 55 L50 15 L85 55'}" fill="none" stroke="${col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>`,(m,lt,t)=>{m.style.transform=`translateY(${(down?1:-1)*Math.sin(t*3)*10}px)`;});sfx(at+.3,'whoosh',.4);});
 live(b.resAt,b.z,'left:410px;top:770px;width:1100px;height:130px;border-radius:16px;background:'+YL,`<div style="${WR}"><div class="ar" style="font-size:44px;color:#000;line-height:1.2">صَابِرًا وَشَاكِرًا</div><div style="font:900 30px Inter;color:#000">DICATAT SABAR &amp; SYUKUR</div></div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(lt/.35)})`;});sfx(b.resAt,'impact',.7);}
// hanya sedikit yang bersyukur: 100 titik, beberapa menyala
function fewBeat(b){frame(b.head,b.t,b.z);quiet(()=>arw(node(esc(b.ar),'left:260px;top:330px;width:1400px;text-align:center;font-size:62px;color:#fff'),b.arAt,b.arDur||2,{t1:b.z}));sfx(b.arAt,'mark',.5);
 const ON=[7,23,46,58,81];let h='';for(let i=0;i<100;i++){const x=(i%20)*44,y=Math.floor(i/20)*44;h+=`<div class="d" style="position:absolute;left:${x}px;top:${y}px;width:30px;height:30px;border-radius:50%;background:#fff;opacity:0"></div>`;}
 live(b.gridAt,b.z,'left:525px;top:460px;width:880px;height:220px',h,(n,lt,t)=>{n.querySelectorAll('.d').forEach((d,i)=>{const on=ON.includes(i)&&t>=b.hitAt;d.style.opacity=clamp((lt-i*.01)/.15)*(on?1:.3);d.style.background=on?YL:'#fff';d.style.transform=on?`scale(${1.25+.12*Math.sin(t*6+i)})`:'';});});sfx(b.gridAt,'whoosh',.5);sfx(b.hitAt,'impact',.6);
 lineAt(b.tr,b.hitAt+.2,b.z,'left:300px;top:720px;width:1320px',{fs:40,color:YL});chip(b.ref,b.t+.4,'left:830px;top:810px',b.z,'#b8913f');}
// ---------- override sumber Ep42
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'أول من اختتن · لا تنتفوا الشيب · بعوضة نمرود',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['al-Muwaththa’','مالك'],['Sunan Abi Dawud','أبو داود'],['al-Hidayah · Makki','مكي'],['al-Adab al-Mufrad','البخاري'],['Sunan at-Tirmidzi','الترمذي']],results:[
 {title:'al-Muwaththa’ · Sa‘id bin al-Musayyib',tag:'ATSAR',ar:'كَانَ إِبْرَاهِيمُ أَوَّلَ النَّاسِ ضَيَّفَ الضَّيْفَ وَأَوَّلَ النَّاسِ اخْتَتَنَ',sub:'Juga al-Adab al-Mufrad; al-Albani: sanadnya shahih, mauquf/maqthu‘.'},
 {title:'Sunan Abi Dawud · ‘Amr bin Syu‘aib',tag:'HASAN',ar:'لَا تَنْتِفُوا الشَّيْبَ فَإِنَّهُ نُورُ الْمُسْلِمِ',sub:'Juga Ahmad; Ibnu Hibban dari Abu Hurairah.'},
 {title:'al-Hidayah 6/3977 · Zaid bin Aslam',tag:'KISAH',ar:'فَبَعَثَ اللَّهُ بَعُوضَةً فَدَخَلَتْ مَنْخِرَهُ',sub:'Kisah nyamuk Namrudz dari riwayat tafsir (isra’iliyat).'},
 {title:'Akhbar az-Zaman · al-Mas‘udi',tag:'TANPA SANAD',ar:'وَقَلْبَكَ لِلرَّحْمَنِ اتَّخَذْنَاكَ خَلِيلًا',sub:'Dinukil al-Muhibbi; tidak dikenal sanadnya sebagai hadis.'}
 ],det:{title:'RINCIAN SUMBER',ar:'إِبْرَاهِيمُ · الشُّكْرُ',rows:[
 ['01 · AWA’IL','Khitan, kumis, uban, menjamu tamu: atsar Sa‘id bin al-Musayyib.'],
 ['02 · UBAN','“Tanda dari Malaikat Izrail”: tidak ditemukan dalam hadis.'],
 ['03 · NAMRUDZ','Kisah nyamuk: riwayat Zaid bin Aslam.'],
 ['04 · KUBUR','Pertanyaan “Siapa Ibrahim?”: tidak ditemukan sumbernya.'],
 ['05 · SYUKUR','“Man lam yasykurin nas”: at-Tirmidzi, hasan shahih.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
