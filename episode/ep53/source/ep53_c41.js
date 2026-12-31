// ===== EP41 · komponen baru: awan & kilat, perisai tasbih, pertanyaan si kafir, sambaran, gerbang surga ‘Adn, pelacak 8 sifat, "meskipun… tetap…", zoom hisab =====
const BOLT=(c,w=110)=>`<svg width="${w}" height="${w*1.7}" viewBox="0 0 110 187"><path d="M62 0 L18 98 H52 L30 187 L104 70 H64 L88 0Z" fill="${c}"/></svg>`;
const CLOUD=(c)=>`<svg width="520" height="220" viewBox="0 0 520 220"><path d="M90 200 Q20 200 25 150 Q30 100 95 108 Q110 40 190 48 Q240 0 310 35 Q380 10 410 80 Q500 80 495 145 Q490 200 420 200Z" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round"/></svg>`;
function flash(t0,dur=.35){live(t0,t0+dur,'left:0;top:0;width:1920px;height:1080px;z-index:1;pointer-events:none','<div class="f" style="width:100%;height:100%;background:#e9f23a"></div>',(n,lt)=>{n.querySelector('.f').style.opacity=.22*(1-lt/dur)*(lt<.08?lt/.08:1);});}
// ---------- arti ar-ra‘d: guruh/guntur
function thunderBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:700px;top:330px;width:520px;height:220px',CLOUD('#fff'),(n,lt,t)=>{n.style.transform=`translateX(${Math.sin(t*.8)*10}px)`;});
 b.bolts.forEach((bt,i)=>{live(bt,bt+.9,`left:${880+(i%2?70:-40)}px;top:520px;width:110px;height:190px`,BOLT(YL),(n,lt)=>{n.style.opacity=lt<.12?1:lt<.2?.2:lt<.3?1:clamp(1-(lt-.3)/.5);});flash(bt);sfx(bt,'impact',.8);});
 live(b.arAt,b.z,'left:260px;top:720px;width:1400px;text-align:center',`<div class="ar" style="font-size:96px;color:${YL};line-height:1.3">الرَّعْدُ</div>`);sfx(b.arAt,'mark',.5);
 lineAt(b.mean,b.meanAt,b.z,'left:300px;top:880px;width:1320px',{fs:48,color:'#fff'});sfx(b.meanAt,'impact',.5);}
// ---------- perisai tasbih menolak sambaran
function boltShieldBeat(b){frame(b.head,b.t,b.z);quiet(()=>arw(node(esc(b.ar),`left:230px;top:335px;width:1460px;text-align:center;font-size:48px;color:#fff;line-height:1.5`),b.arAt,b.arDur,{t1:b.z}));
 if(b.tr)lineAt(b.tr,b.trAt,b.z,'left:300px;top:430px;width:1320px',{fs:32,color:YL,weight:700});
 live(b.shAt,b.z,'left:760px;top:600px;width:400px;height:300px',`<svg width="400" height="300"><path d="M200 20 L360 80 V170 Q350 260 200 290 Q50 260 40 170 V80Z" fill="#000" stroke="${YL}" stroke-width="7"/></svg><div class="ar" style="position:absolute;left:40px;top:105px;width:320px;text-align:center;font-size:40px;color:${YL};line-height:1.4">سُبْحَانَ اللَّهِ<br>وَبِحَمْدِهِ</div>`,(n,lt,t)=>{const k=eo(lt/.4),hit=t>=b.hit?Math.exp(-(t-b.hit)*6):0;n.style.transform=`scale(${.7+.3*k+.06*hit})`;});sfx(b.shAt,'stamp',.5);
 live(b.hit-.35,b.z,'left:905px;top:470px;width:110px;height:190px',BOLT(OR),(n,lt,t)=>{const d=t-b.hit;n.style.transform=d<0?`translateY(${(1+d/.35)*120-120}px)`:`translate(${-d*900}px,${-d*500}px) rotate(${-d*240}deg)`;n.style.opacity=d<0?1:clamp(1-d/.6);});
 flash(b.hit);sfx(b.hit,'impact',.9);punch(b.hit,b.hit+1,960,560,1.05);
 lineAt(b.res,b.hit+.5,b.z,'left:300px;top:930px;width:1320px',{fs:40,color:GR});if(b.ref)chip(b.ref,b.t+1,'left:1330px;top:640px',b.z,'#b8913f');}
// ---------- pertanyaan si kafir
function askBeat(b){frame(b.head,b.t,b.z);lineAt(b.top,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:38,color:'#fff'});
 quiet(()=>arw(node(esc(b.ar),`left:260px;top:430px;width:1400px;text-align:center;font-size:56px;color:${YL}`),b.arAt,b.arDur,{t1:b.z}));
 lineAt(b.tr,b.trAt,b.z,'left:300px;top:530px;width:1320px',{fs:32,color:'#fff',weight:700});
 b.qs.forEach((q,i)=>{const n=node(`<div style="${WR}"><div style="font:900 64px Inter;color:${OR};line-height:1">?</div><div style="font:800 30px Inter;color:#fff;margin-top:10px;line-height:1.15">${esc(q[0])}</div></div>`,`left:${230+i*370}px;top:640px;width:340px;height:210px;border:3px solid ${OR};border-radius:16px;background:#000`,'dimmable');show(n,q[1],'up',b.z,.35);sfx(q[1],'click',.5);});}
// ---------- sambaran petir
function strikeBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.3,b.z,'left:300px;top:350px;width:1320px',{fs:40,color:'#fff'});
 live(b.t+.2,b.z,'left:700px;top:420px;width:520px;height:220px',CLOUD(OR),(n,lt,t)=>{n.style.transform=`translateX(${Math.sin(t*3)*6}px)`;});
 live(b.hit,b.z,'left:880px;top:600px;width:160px;height:272px',BOLT(YL,160),(n,lt)=>{n.style.opacity=lt<.1?1:lt<.18?.15:lt<.28?1:clamp(1-(lt-.6)/.8)*.9+.1;});
 flash(b.hit,.5);flash(b.hit+.25,.3);sfx(b.hit,'impact',1);sfx(b.hit+.25,'impact',.7);punch(b.hit,b.hit+1.4,960,560,1.08);
 stamp(b.stamp,'left:1240px;top:700px;z-index:4',b.hit+.5,b.z,OR);sfx(b.hit+.5,'stamp',.7);
 if(b.l2)lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:920px;width:1320px',{fs:40,color:OR});}
// ---------- gerbang surga ‘Adn dan keluarga (lingkaran nama, tanpa figur)
function familyBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>sv(b.gate,b.z,`<path d="M760 880 V560 Q760 390 960 390 Q1160 390 1160 560 V880" fill="none" stroke="${YL}" stroke-width="8" data-d="1400"/><path d="M810 880 V575 Q810 445 960 445 Q1110 445 1110 575 V880" fill="none" stroke="${GR}" stroke-width="4" data-d="1200" data-del=".4"/>`+lineSvg(560,880,1360,880,'#fff',4,.2),fullW,1920,1080,1.1));sfx(b.gate,'draw',.6);
 live(b.gate+.6,b.z,'left:760px;top:470px;width:400px;text-align:center',`<div class="ar" style="font-size:52px;color:${YL};line-height:1.35">جَنَّاتُ عَدْنٍ</div><div style="font:900 30px Inter;color:#fff">SURGA ‘ADN</div>`);sfx(b.gate+.6,'impact',.6);
 const P=b.ppl.length;b.ppl.forEach((p,i)=>{const sx=i%2?1500:240,sy=420+Math.floor(i/2)*220+(P===1?120:0);
  live(p[1],b.z,`left:${sx}px;top:${sy}px;width:200px;height:200px`,`<div style="width:170px;height:170px;margin:0 auto;border-radius:50%;border:5px solid ${i%2?'#fff':GR};display:flex;align-items:center;justify-content:center;text-align:center;font:900 26px Inter;color:#fff;background:#000;line-height:1.1;padding:10px">${esc(p[0])}</div>`,(n,lt,t)=>{const k=eo(lt/.4),m=eo((t-b.gather)/1.2);const tx=(860-sx)*m,ty=(640-sy)*m+(i-(P-1)/2)*0;n.style.transform=`translate(${tx+(i-(P-1)/2)*m*118}px,${ty}px) scale(${(.5+.5*k)*(1-.35*m)})`;});sfx(p[1],'click',.5);});
 sfx(b.gather,'whoosh',.6);sfx(b.gather+1.2,'impact',.7);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:920px;width:1320px',{fs:38,color:GR});
 if(b.top)lineAt(b.top,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:36,color:'#fff'});}
// ---------- pelacak 8 sifat penghuni surga ‘Adn (Ar-Ra‘d 13:20-22)
const Q8=['JANJI','SILATURAHIM','TAKUT ALLAH','TAKUT HISAB','SABAR','SALAT','INFAK','BALAS DENGAN BAIK'];
function qualBeat(b){frame(b.head,b.t,b.z);const n0=b.n;
 Q8.forEach((q,i)=>{live(b.t+.05,b.z,`left:${150+i*205}px;top:330px;width:195px;height:74px;border:3px solid ${i===n0-1?YL:i<n0-1?GR:'#fff'};border-radius:10px`,`<div class="q" style="${WR};font:800 18px Inter;line-height:1.1"><div style="font:900 22px Inter">${i+1}</div>${q}</div>`,(n,lt)=>{const on=i===n0-1&&lt>.25;n.style.background=on?YL:'#000';n.querySelector('.q').style.color=on?'#000':i<n0-1?GR:'#fff';n.style.opacity*=i>n0-1?.45:1;});});
 sfx(b.t+.3,'click',.5);
 quiet(()=>arw(node(esc(b.ar),`left:230px;top:478px;width:1460px;text-align:center;font-size:${b.fs||70}px;color:#fff;line-height:1.5`),b.arAt,b.arDur,{t1:b.z}));sfx(b.arAt,'mark',.5);
 lineAt(b.tr,b.trAt,b.z,'left:300px;top:690px;width:1320px',{fs:40,color:YL});sfx(b.trAt,'click',.4);
 (b.ext||[]).forEach((e,i)=>{lineAt(e[0],e[1],b.z,`left:300px;top:${790+i*70}px;width:1320px`,{fs:32,color:e[2]||'#fff',weight:700});sfx(e[1],'mark',.35);});
 if(b.ref!==false)chip('AR-RA‘D 13:'+(b.ayah||'20'),b.t+.4,'left:820px;top:410px',b.z,'#b8913f');}
// ---------- meskipun… tetap…
function evenBeat(b){frame(b.head,b.t,b.z);b.rows.forEach((r,i)=>{const y=350+i*140;
 const L=node(`<div style="${WR};font:800 30px Inter;color:#fff;line-height:1.15">${esc(r[0])}</div>`,`left:230px;top:${y}px;width:640px;height:118px;border:3px solid ${OR};border-radius:14px;background:#000`,'dimmable');show(L,r[2],'left',b.z,.35);
 const A=node('▶',`left:885px;top:${y+30}px;width:80px;font:900 48px Inter;color:${YL};text-align:center`,'dimmable');show(A,r[2]+.6,'fade',b.z,.3);
 const R=node(`<div style="${WR};font:900 36px Inter;color:#000">${esc(r[1])}</div>`,`left:980px;top:${y}px;width:710px;height:118px;border-radius:14px;background:${YL}`,'dimmable');show(R,r[2]+.9,'scale',b.z,.35);sfx(r[2],'click',.45);sfx(r[2]+.9,'impact',.5);});}
// ---------- zoom hisab: hari → jam → menit → detik
function zoomBeat(b){frame(b.head,b.t,b.z);lineAt('Jika Allah memeriksa hisab kita satu per satu…',b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:36,color:'#fff'});
 b.units.forEach((u,i)=>{const s=[1,.85,.72,.6][i],x=230+i*370;live(u[1],b.z,`left:${x}px;top:470px;width:340px;height:300px`,`<div style="width:${300*s}px;height:${300*s}px;margin:${150*(1-s)}px auto 0;border-radius:50%;border:5px solid ${i===3?OR:YL};display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="cv" style="font:900 ${70*s}px Inter;color:${i===3?OR:YL};line-height:1"></div><div style="font:800 ${30*s+4}px Inter;color:#fff;margin-top:6px">${esc(u[0])}</div></div>`,(n,lt,t)=>{n.style.transform=`scale(${.6+.4*eo(lt/.35)})`;n.querySelector('.cv').textContent=String(Math.floor((t*u[2])%u[3])).padStart(2,'0');});sfx(u[1],'tick',.6);
  if(i<3){const a=node('›',`left:${x+330}px;top:560px;width:50px;font:900 70px Inter;color:#fff;text-align:center`,'dimmable');show(a,b.units[i+1][1]-.2,'fade',b.z,.2);}});
 stamp(b.stamp,'left:700px;top:820px;z-index:4',b.stampAt,b.z,OR);sfx(b.stampAt,'impact',.9);punch(b.stampAt,b.stampAt+1.2,960,650,1.06);}
// ---------- override sumber Ep41
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'الرعد وعيد · فاذكروا الله · سبحان الله وبحمده',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['ad-Durr al-Mantsur','الدر المنثور'],['al-Mu‘jam al-Kabir','الطبراني'],['Tafsir Ibnu Katsir','ابن كثير'],['Silsilah adh-Dha‘ifah','الألباني'],['Shahih al-Bukhari','البخاري']],results:[
 {title:'ad-Durr al-Mantsur 4/624 · Ibnu Abi Hatim',tag:'MURSAL',ar:'إِنَّمَا الرَّعْدُ وَعِيدٌ مِنَ اللَّهِ فَإِذَا سَمِعْتُمُوهُ فَأَمْسِكُوا عَنِ الْحَدِيثِ',sub:'Dari ‘Ali bin al-Husain; sanad mursal (lemah).'},
 {title:'al-Mu‘jam al-Kabir 11/164 · ath-Thabarani',tag:'SANGAT LEMAH',ar:'إِذَا سَمِعْتُمُ الرَّعْدَ فَاذْكُرُوا اللَّهَ فَإِنَّهُ لَا يُصِيبُ ذَاكِرًا',sub:'al-Albani: dha‘if jiddan (adh-Dha‘ifah 2568).'},
 {title:'Tafsir Ibnu Katsir 8/122',tag:'ATSAR IBNU ‘ABBAS',ar:'مَنْ سَمِعَ صَوْتَ الرَّعْدِ فَقَالَ سُبْحَانَ اللَّهِ وَبِحَمْدِهِ لَمْ تُصِبْهُ صَاعِقَةٌ',sub:'Ucapan Ibnu ‘Abbas (Sa‘id bin Manshur, Ibnu al-Mundzir).'},
 {title:'Shahih al-Bukhari · dari ‘Aisyah',tag:'SHAHIH',ar:'مَنْ نُوقِشَ الْحِسَابَ عُذِّبَ',sub:'Diriwayatkan juga oleh Muslim.'}
 ],det:{title:'RINCIAN SUMBER',ar:'الرَّعْدُ · الْحِسَابُ',rows:[
 ['01 · DIAM','“Guruh ancaman dari Allah”: Ibnu Abi Hatim, mursal.'],
 ['02 · ZIKIR','“Berzikirlah”: ath-Thabarani; al-Albani: sangat lemah.'],
 ['03 · TASBIH','“Subhanallah wa bihamdih”: atsar Ibnu ‘Abbas.'],
 ['04 · PETIR','Kisah penanya “Tuhanmu dari apa?” disambar petir: al-Wahidi, Tafsir al-Basith 12/316.'],
 ['05 · HISAB','“Man nuqisya al-hisab ‘udzdzib”: al-Bukhari & Muslim.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
