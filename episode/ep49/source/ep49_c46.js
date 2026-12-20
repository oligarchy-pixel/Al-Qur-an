// ===== EP49 · komponen baru: iring-iringan cahaya, kalender Jumaat, pancaran cahaya, wirid harian, gua, 309 tahun, mahkota raja, simpang ancaman, pelita tujuh pemuda, jejak anjing, hijrah akidah, tiga yang tak bisa diandalkan, dua kunci, tingkat syirik, lintasan riya’, tiga sebab — tanpa figur manusia =====
const CAVE=(c,w=520)=>`<svg width="${w}" height="${w*.62}" viewBox="0 0 520 320"><path d="M10 312 L70 150 Q120 40 260 30 Q400 40 450 150 L510 312 Z" fill="#000" stroke="${c}" stroke-width="7" data-d="1200"/><path d="M150 312 Q150 150 260 140 Q370 150 370 312" fill="#05070f" stroke="${c}" stroke-width="5" data-d="600"/><path d="M0 312 H520" stroke="${c}" stroke-width="6"/></svg>`;
const LAMP=(c)=>`<svg width="56" height="80" viewBox="0 0 56 80"><path d="M28 6 Q40 26 28 40 Q16 26 28 6Z" fill="${c}"/><rect x="14" y="44" width="28" height="26" rx="6" fill="none" stroke="${c}" stroke-width="4"/><path d="M10 74 H46" stroke="${c}" stroke-width="4"/></svg>`;
const PAW=(c,s=46)=>`<svg width="${s}" height="${s}" viewBox="0 0 46 46"><ellipse cx="23" cy="30" rx="11" ry="9" fill="${c}"/><circle cx="10" cy="17" r="5" fill="${c}"/><circle cx="19" cy="9" r="5" fill="${c}"/><circle cx="29" cy="9" r="5" fill="${c}"/><circle cx="37" cy="17" r="5" fill="${c}"/></svg>`;
const KAABA=(c)=>`<svg width="120" height="120" viewBox="0 0 120 120"><path d="M20 40 L60 22 L100 40 L100 98 L60 114 L20 98Z" fill="#000" stroke="${c}" stroke-width="6"/><path d="M20 40 L60 58 L100 40 M60 58 V114" stroke="${c}" stroke-width="5" fill="none"/><path d="M20 56 L60 74 L100 56" stroke="${YL}" stroke-width="5" fill="none"/></svg>`;
// ---------- 70.000 malaikat mengiringi (cahaya mengitari mushaf)
function escortBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 const N=90;live(b.t+.3,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${Array.from({length:N},()=>`<circle r="5" fill="${YL}"/>`).join('')}<rect x="880" y="520" width="160" height="200" rx="10" fill="#000" stroke="#fff" stroke-width="5"/><path d="M960 530 V710" stroke="#fff" stroke-width="3"/></svg>`,(n,lt)=>{n.querySelectorAll('circle').forEach((c,i)=>{const a=i*2.399+lt*.5,r=150+(i%9)*30,k=clamp((lt-i*.02)/.6);c.setAttribute('cx',960+Math.cos(a)*r*1.5);c.setAttribute('cy',620+Math.sin(a)*r*.6-k*0);c.setAttribute('opacity',k*(.35+.65*((i%3)/2)));});});
 live(b.cntAt,b.z,'left:1260px;top:430px;width:500px;text-align:center',`<div class="v" style="font:900 96px Inter;color:${YL}"></div><div style="font:800 30px Inter;color:#fff">MALAIKAT MENGIRINGI</div>`,(n,lt)=>{n.querySelector('.v').textContent=Math.round(70000*eo(clamp(lt/1.4))).toLocaleString('id-ID');});sfx(b.cntAt,'tick',.5);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}
// ---------- kalender Jumaat ke Jumaat (+3 hari)
const DAYS=['JUM','SAB','AHD','SEN','SEL','RAB','KAM','JUM','SAB','AHD','SEN'];
function weekBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 DAYS.forEach((d,i)=>{const x=170+i*145,fri=d==='JUM';live(b.t+.3+i*.04,b.z,`left:${x}px;top:470px;width:125px;height:150px;border:3px solid ${fri?YL:'#fff'};border-radius:14px;background:#000;text-align:center`,`<div style="font:700 18px 'DejaVu Sans Mono';color:${fri?YL:'#fff'};margin-top:20px">${i<7?'MINGGU 1':'MINGGU 2'}</div><div style="font:900 38px Inter;margin-top:18px">${d}</div>`,(n,lt,t)=>{const span=t>=b.spanAt&&i<=Math.min(7,Math.floor((t-b.spanAt)/.12)),plus=b.plusAt&&t>=b.plusAt&&i>7&&i<=7+Math.min(3,Math.floor((t-b.plusAt)/.3)+1);n.style.background=plus?GR:span?(fri?YL:'#3a3d12'):'#000';n.style.color=plus||(span&&fri)?'#000':'#fff';});});
 sfx(b.spanAt,'draw',.5);chip('DIAMPUNI SAMPAI JUMAAT BERIKUTNYA',b.spanAt+.6,'left:300px;top:680px',b.z,YL);
 if(b.plusAt){chip('+ 3 HARI',b.plusAt,'left:1380px;top:680px',b.z,GR);sfx(b.plusAt,'impact',.5);}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}
// ---------- pancaran cahaya (ke langit / ke Makkah)
function lightBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 if(b.kind==='sky'){live(b.t+.3,b.z,'left:880px;top:420px;width:160px;height:560px',`<svg width="160" height="560"><rect x="60" y="0" width="40" height="560" fill="${YL}" class="bm"/><rect x="20" y="500" width="120" height="50" rx="8" fill="#000" stroke="#fff" stroke-width="5"/></svg>`,(n,lt)=>{const k=eio(clamp(lt/1.6));const r=n.querySelector('.bm');r.setAttribute('y',500-500*k);r.setAttribute('height',500*k);r.setAttribute('opacity',.85);});sfx(b.t+.3,'whoosh',.5);
  lineAt('SAMPAI KE ATAS LANGIT',b.t+1.6,b.z,'left:1080px;top:470px;width:600px',{fs:40,color:YL,align:'left'});
  if(b.shieldAt){live(b.shieldAt,b.z,'left:1080px;top:600px;width:640px',`<div style="display:flex;align-items:center;gap:20px"><svg width="90" height="100"><path d="M45 5 L85 20 V50 Q85 82 45 96 Q5 82 5 50 V20Z" fill="none" stroke="${GR}" stroke-width="6"/><path d="M28 50 L41 63 L64 36" stroke="${GR}" stroke-width="7" fill="none"/></svg><div style="font:900 34px Inter;color:#fff;line-height:1.15">TERPELIHARA DARI<br><span style="color:${GR}">FITNAH DAJJAL</span></div></div>`);sfx(b.shieldAt,'impact',.6);}
 }else{live(b.t+.3,b.z,'left:260px;top:560px;width:220px;text-align:center',`<svg width="140" height="100"><rect x="10" y="20" width="120" height="70" rx="8" fill="#000" stroke="#fff" stroke-width="5"/><path d="M70 22 V88" stroke="#fff" stroke-width="3"/></svg><div style="font:800 26px Inter;color:#fff;margin-top:8px">TEMPAT MEMBACA</div>`);
  live(b.mkAt,b.z,'left:1440px;top:520px;width:220px;text-align:center',`${KAABA('#fff')}<div style="font:900 30px Inter;color:#fff;margin-top:8px">MAKKAH</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(lt/.4)})`;});sfx(b.mkAt,'impact',.6);
  live(b.t+.6,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><rect class="bm" x="430" y="600" height="26" rx="13" fill="${YL}"/></svg>`,(n,lt,t)=>{const k=eio(clamp((t-b.t-.6)/(b.mkAt-b.t-.6)));n.querySelector('.bm').setAttribute('width',Math.max(1,1050*k));});sfx(b.t+.6,'draw',.5);
  if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}}
// ---------- wirid: harian, malam, mingguan
const WIRD=[['YASIN','يس','TIAP HARI',BL],['AL-MULK','تَبَارَكَ','TIAP MALAM','#fff'],['AS-SAJDAH','الم السَّجْدَة','TIAP MALAM','#fff'],['AL-WAQI‘AH','الْوَاقِعَة','TIAP HARI',BL],['AL-KAHFI','الْكَهْف','TIAP JUMAAT',YL]];
function wirdBeat(b){frame(b.head,b.t,b.z);
 WIRD.forEach((w,i)=>{const x=150+i*330,at=b.at[i],last=i===4;live(at,b.z,`left:${x}px;top:${last?380:420}px;width:300px;height:${last?380:300}px;border:${last?5:3}px solid ${w[3]};border-radius:16px;background:${last?YL:'#000'};text-align:center`,`<div class="ar" style="font-size:44px;line-height:1.6;margin-top:30px;color:${last?'#000':'#fff'}">${w[1]}</div><div style="font:900 34px Inter;color:${last?'#000':'#fff'}">${w[0]}</div><div style="font:700 22px 'DejaVu Sans Mono';color:${last?'#000':w[3]};margin-top:16px">${w[2]}</div>${last?`<div style="font:900 30px Inter;color:#000;margin-top:24px">MINGGUAN</div>`:''}`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*30}px)`;});sfx(at,last?'impact':'click',last?.7:.45);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}
// ---------- gua (dengan pelita masuk)
function caveBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 quiet(()=>sv(b.t+.3,b.z,`<g transform="translate(700 470)">${CAVE(YL).replace(/<\/?svg[^>]*>/g,'')}</g>`,fullW,1920,1080,1.4));sfx(b.t+.3,'draw',.5);
 if(b.lamps){for(let i=0;i<7;i++)live(b.lampAt,b.z,'left:0;top:0;width:56px;height:80px',LAMP(i%2?YL:'#fff'),(n,lt)=>{const k=eio(clamp((lt-i*.12)/1.6)),x0=220+i*70,x1=880+(i%4)*46,y1=690+Math.floor(i/4)*0;n.style.transform=`translate(${x0+(x1-x0)*k}px,${700}px) scale(${1-.45*k})`;});sfx(b.lampAt,'whoosh',.5);}
 if(b.lbl)live(b.lblAt||b.t+1,b.z,'left:1260px;top:480px;width:520px',`<div class="ar" style="font-size:66px;color:${YL};line-height:1.8">${b.ar||''}</div><div style="font:900 44px Inter;color:#fff;line-height:1.1;margin-top:16px">${esc(b.lbl)}</div>${b.lsub?`<div style="font:700 28px Inter;color:${YL};margin-top:12px">${esc(b.lsub)}</div>`:''}`);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:900px;width:1320px',{fs:34,color:YL});}
// ---------- 309 tahun tertidur
function sleepBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>sv(b.t+.2,b.z,`<g transform="translate(230 500) scale(.8)">${CAVE('#fff').replace(/<\/?svg[^>]*>/g,'')}</g>`,fullW,1920,1080,1));
 live(b.t+.6,b.z,'left:420px;top:560px;width:200px;text-align:center',`<div style="font:900 44px Inter;color:${BL}">z<span style="font-size:34px">z</span><span style="font-size:26px">z</span></div>`,(n,lt)=>{n.style.transform=`translateY(${-10*Math.sin(lt*2)}px)`;});
 live(b.t+.4,b.z,'left:900px;top:420px;width:760px;text-align:left',`<div class="v" style="font:900 170px Inter;color:${YL};line-height:1.2"></div><div style="font:900 40px Inter;color:#fff;margin-top:14px">TAHUN TERTIDUR</div>`,(n,lt)=>{n.querySelector('.v').textContent=Math.round(309*eo(clamp(lt/b.cnt)));});sfx(b.t+.4,'tick',.6);
 if(b.splitAt)live(b.splitAt,b.z,'left:900px;top:700px;width:760px',`<div style="display:flex;gap:16px"><span class="chip" style="border-color:${YL};color:${YL}">300 TAHUN</span><span class="chip" style="border-color:${GR};color:${GR}">+ 9</span></div>`);
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:300px;top:820px;width:1320px;text-align:center;font-size:48px;color:#fff'),b.arAt||b.t+1.2,2.2,{t1:b.z}));
 if(b.ref)chip(b.ref,b.t+1.4,'left:825px;top:930px',b.z,'#b8913f');}
// ---------- raja zalim (mahkota)
function kingBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 quiet(()=>sv(b.t+.3,b.z,`<path d="M560 720 L520 470 L640 580 L720 420 L800 580 L920 470 L880 720 Z" fill="none" stroke="${OR}" stroke-width="8" data-d="1500"/><path d="M560 760 H880" stroke="${OR}" stroke-width="10" data-d="320"/>`,fullW,1920,1080,1.2));sfx(b.t+.3,'draw',.5);
 lineAt(b.name,b.t+.6,b.z,'left:1000px;top:470px;width:700px',{fs:90,color:'#fff',align:'left'});
 (b.tags||[]).forEach(([s,at],i)=>{chip(s,at,`left:${1000+i*250}px;top:620px`,b.z,OR);sfx(at,'stamp',.55);});}
// ---------- simpang ancaman: sembah berhala atau…
function forkBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:660px;top:340px;width:600px;height:140px;border:4px solid #fff;border-radius:18px;background:#000;text-align:center',`<div style="font:700 20px 'DejaVu Sans Mono';color:${YL};margin-top:18px">PERINTAH RAJA</div><div style="font:900 46px Inter;color:#fff">SEMBAH BERHALA!</div>`);
 quiet(()=>sv(b.t+.6,b.z,`<path d="M960 480 V560 M960 560 L600 660 M960 560 L1320 660" fill="none" stroke="#fff" stroke-width="5" data-d="900"/>`,fullW,1920,1080,.8));
 b.out.forEach(([s,at],i)=>{live(at,b.z,`left:${i?1130:410}px;top:680px;width:380px;height:130px;border:4px solid ${OR};border-radius:18px;background:#2a120a;text-align:center`,`<div style="font:900 46px Inter;color:${OR};line-height:124px">${s}</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.3)})`;});sfx(at,'impact',.6);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:900px;width:1320px',{fs:34,color:YL});}
// ---------- Tarsus & tujuh pelita
function sevenBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:250px;top:400px;width:300px;text-align:center',`<svg width="120" height="160"><path d="M60 150 Q10 80 10 55 A50 50 0 0 1 110 55 Q110 80 60 150Z" fill="none" stroke="${OR}" stroke-width="7"/><circle cx="60" cy="55" r="18" fill="${OR}"/></svg><div style="font:900 44px Inter;color:#fff;margin-top:6px">TARSUS</div><div style="font:700 22px 'DejaVu Sans Mono';color:${OR}">NEGERI RAJA</div>`);sfx(b.t+.2,'mark',.5);
 for(let i=0;i<7;i++){const at=b.lampAt+i*.22;live(at,b.z,`left:${680+i*140}px;top:430px;width:80px;height:120px`,LAMP(YL),(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*-30}px)`;});sfx(at,'tick',.35);}
 lineAt('7 PEMUDA',b.lampAt+1.6,b.z,'left:680px;top:580px;width:960px',{fs:50,color:YL,align:'center'});
 (b.tags||[]).forEach(([s,at],i)=>{chip(s,at,`left:${700+i*470}px;top:700px`,b.z,GR);sfx(at,'mark',.5);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}
// ---------- jejak anjing: diusir, datang lagi
function dogBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 quiet(()=>sv(b.t+.2,b.z,`<g transform="translate(1340 470) scale(.6)">${CAVE('#fff').replace(/<\/?svg[^>]*>/g,'')}</g>`,fullW,1920,1080,.8));
 for(let i=0;i<9;i++)live(b.t+.4+i*.18,b.z,`left:${300+i*110}px;top:${640+(i%2?-30:20)}px;width:46px;height:46px`,PAW(YL),(n,lt,t)=>{const back=b.shoo.some(([a])=>t>=a&&t<a+.5);n.style.transform=`rotate(90deg) translateX(${back?-10:0}px)`;n.style.opacity*=back?.35:1;});
 b.shoo.forEach(([a,s],i)=>{lineAt(s,a,i<b.shoo.length-1?b.shoo[i+1][0]:b.nameAt,'left:300px;top:780px;width:1000px',{fs:44,color:i%2?GR:OR,align:'left'});sfx(a,i%2?'whoosh':'mark',.5);});
 live(b.nameAt,b.z,'left:1290px;top:760px;width:440px;text-align:center',`<div class="ar" style="font-size:66px;color:${YL};line-height:1.3">قِطْمِيرٌ</div><div style="font:900 50px Inter;color:#fff">QITHMIR</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.35)})`;});sfx(b.nameAt,'impact',.6);}
// ---------- tujuh nama (hanya yang jelas)
function namesSevenBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 for(let i=0;i<7;i++){const nm=b.names[i],at=nm?nm[1]:b.t+.4+i*.08;live(at,b.z,`left:${180+i*225}px;top:450px;width:205px;height:250px;border:3px solid ${nm?YL:'#fff'};border-radius:16px;background:#000;text-align:center`,`<div style="margin-top:20px">${LAMP(nm?YL:'#fff')}</div><div style="font:700 18px 'DejaVu Sans Mono';color:${YL};margin-top:10px">0${i+1}</div><div style="font:900 ${nm?28:34}px Inter;color:#fff;margin-top:8px">${nm?nm[0]:'…'}</div>`,(n,lt)=>{n.style.opacity*=nm?1:.45;});if(nm)sfx(at,'click',.5);}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:800px;width:1320px',{fs:32,color:YL});}
// ---------- hijrah menyelamatkan akidah
function exitBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:34,color:'#fff'});
 b.rows.forEach(([s,at],i)=>{live(at,b.z,`left:230px;top:${410+i*105}px;width:860px;height:86px;border:3px solid ${OR};border-radius:14px;background:#000`,`<div style="display:flex;align-items:center;gap:22px;height:80px;padding-left:22px"><span style="font:900 40px Inter;color:${OR}">✕</span><span style="font:800 32px Inter;color:#fff">${esc(s)}</span></div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.35))*-40}px)`;});sfx(at,'mark',.5);});
 live(b.goAt,b.z,'left:1150px;top:430px;width:560px;height:400px;border:5px solid '+GR+';border-radius:20px;background:#000;text-align:center',`<div style="font:900 90px Inter;color:${GR};margin-top:40px">➜</div><div style="font:900 50px Inter;color:#fff;line-height:1.1">SEGERALAH<br>BERPINDAH</div><div style="font:700 26px Inter;color:${GR};margin-top:18px">selamatkan akidah · kerana Allah</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.35)})`;});sfx(b.goAt,'impact',.7);}
// ---------- tidak bisa diandalkan
function relyBeat(b){frame(b.head,b.t,b.z);
 b.items.forEach(([s,at],i)=>{live(at,b.z,`left:${240+i*490}px;top:400px;width:450px;height:180px;border:3px solid #fff;border-radius:16px;background:#000;text-align:center`,`<div style="font:900 40px Inter;color:#fff;line-height:176px">${s}</div><svg width="450" height="180" style="position:absolute;left:0;top:0"><path class="x" d="M30 150 L420 30" stroke="${OR}" stroke-width="10" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/></svg>`,(n,lt)=>{n.querySelector('.x').setAttribute('stroke-dashoffset',420*(1-eo(clamp((lt-.5)/.4))));n.style.opacity*=lt>.9?.7:1;});sfx(at+.5,'mark',.55);});
 lineAt('TIDAK BISA DIANDALKAN',b.items[0][1]+.8,b.z,'left:300px;top:610px;width:1320px',{fs:32,color:OR});
 live(b.amAt,b.z,'left:560px;top:700px;width:800px;height:150px;border:5px solid '+YL+';border-radius:20px;background:'+YL+';text-align:center',`<div class="ar" style="font-size:44px;color:#000;line-height:1.5;margin-top:6px">فَلْيَعْمَلْ عَمَلًا صَالِحًا</div><div style="font:900 40px Inter;color:#000">AMAL SOLEH SENDIRI</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.35)})`;});sfx(b.amAt,'impact',.7);}
// ---------- dua kunci hati nyaman
function twoKeyBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 b.keys.forEach(([s,ar,at],i)=>{live(at,b.z,`left:${220+i*520}px;top:430px;width:440px;height:260px;border:4px solid ${i?GR:YL};border-radius:18px;background:#000;text-align:center`,`<div style="font:700 22px 'DejaVu Sans Mono';color:${i?GR:YL};margin-top:22px">SYARAT 0${i+1}</div><div class="ar" style="font-size:40px;line-height:1.5;margin-top:22px;color:${i?GR:YL}">${ar}</div><div style="font:900 40px Inter;color:#fff">${s}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*30}px)`;});sfx(at,'impact',.55);});
 live(b.keys[1][2]+.2,b.z,'left:670px;top:520px;width:80px;text-align:center',`<div style="font:900 70px Inter;color:#fff">+</div>`);
 live(b.keys[1][2]+.5,b.z,'left:1190px;top:520px;width:80px;text-align:center',`<div style="font:900 70px Inter;color:#fff">=</div>`);
 live(b.keys[1][2]+.7,b.z,'left:1290px;top:430px;width:420px;height:260px;border:5px solid '+YL+';border-radius:18px;background:'+YL+';text-align:center',`<div style="font:900 46px Inter;color:#000;margin-top:70px;line-height:1.1">HATI<br>NYAMAN</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.35)})`;});sfx(b.keys[1][2]+.7,'stamp',.6);}
// ---------- tingkat syirik (besar → kecil)
const SY=[['SYIRIK AKBAR','الشِّرْكُ الْأَكْبَرُ','menyekutukan Allah dalam ketuhanan',OR,1320],['SYIRIK MUTAWASSITH','الشِّرْكُ الْمُتَوَسِّطُ','meyakini ada selain Allah yang berbuat',YL,1040],['SYIRIK KECIL · RIYA’','الرِّيَاءُ','beramal supaya dilihat orang',BL,760]];
function rankBeat(b){frame(b.head,b.t,b.z);
 SY.forEach(([s,ar,sub,c,w],i)=>{const at=b.at[i];live(at,b.z,`left:${960-w/2}px;top:${350+i*170}px;width:${w}px;height:150px;border:4px solid ${c};border-radius:16px;background:#000;text-align:center`,`<div style="display:flex;align-items:center;justify-content:center;gap:26px;height:90px;margin-top:6px"><span class="ar" style="font-size:40px;color:${c}">${ar}</span><span style="font:900 38px Inter;color:#fff">${s}</span></div><div style="font:700 24px Inter;color:#fff;opacity:.85">${esc(sub)}</div>`,(n,lt,t)=>{const cur=t>=at&&(i===2||t<b.at[i+1]);n.style.background=cur?c:'#000';n.querySelectorAll('span,div').forEach(e=>{if(e.style)e.style.color=cur?'#000':'';});n.style.transform=`scaleX(${.7+.3*eo(lt/.4)})`;});sfx(at,'impact',.6);});
 (b.notes||[]).forEach(([s,at,end])=>lineAt(s,at,end||b.z,'left:300px;top:880px;width:1320px',{fs:32,color:YL}));}
// ---------- lintasan amal: tiga macam riya’ (Sahl at-Tustari)
const RY=[[['BUKAN KERANA ALLAH',OR],['MENIPU ORANG',OR],['SUPAYA DISANGKA IKHLAS',OR]],[['KERANA ALLAH',GR],['DILIHAT → SEMANGAT',OR],['SEPI → MALAS',OR]],[['IKHLAS',GR],['SELESAI IKHLAS',GR],['DIPUJI → LUPA ALLAH',OR]]];
function riyaBeat(b){frame(b.head,b.t,b.z);
 ['NIAT AWAL','SAAT BERAMAL','SESUDAHNYA'].forEach((s,j)=>live(b.t+.2,b.z,`left:${420+j*440}px;top:340px;width:420px;text-align:center`,`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.1em;color:#fff">${s}</div>`));
 RY.forEach((row,i)=>{const at=b.at[i];live(b.t+.3,b.z,`left:200px;top:${400+i*150}px;width:200px;height:120px;text-align:left`,`<div style="font:700 20px 'DejaVu Sans Mono';color:${YL}">MACAM</div><div style="font:900 64px Inter;color:#fff;line-height:1">0${i+1}</div>`,(n,lt,t)=>{n.style.opacity*=at!=null&&t>=at?1:.3;});
  row.forEach(([s,c],j)=>live(b.t+.3,b.z,`left:${420+j*440}px;top:${400+i*150}px;width:420px;height:120px;border:3px solid #fff;border-radius:14px;background:#000;text-align:center`,`<div class="tx" style="font:900 28px Inter;line-height:114px;color:#fff"></div>`,(n,lt,t)=>{const on=at!=null&&t>=at+j*b.gap[i];n.querySelector('.tx').textContent=on?s:'';n.style.borderColor=on?c:'rgba(255,255,255,.35)';n.style.background=on?(c===OR?'#2a120a':'#0d2416'):'#000';}));
  if(at!=null&&at>b.t+.3)[0,1,2].forEach(j=>sfx(at+j*b.gap[i],j===2?'mark':'click',.45));});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:32,color:YL});}
// ---------- tiga sebab riya’ (al-Ghazali)
const CS=[['HUBBUL MADH','حُبُّ الْمَدْحِ','suka dipuji orang',YL],['KHAUFUL MADZAMMAH','خَوْفُ الْمَذَمَّةِ','takut dicela orang',OR],['THAMA‘','الطَّمَعُ فِيمَا فِي أَيْدِي النَّاسِ','ingin dimuliakan & dihargai',BL]];
function causeBeat(b){frame(b.head,b.t,b.z);
 CS.forEach(([s,ar,sub,c],i)=>{const at=b.at[i];live(at,b.z,`left:${200+i*520}px;top:380px;width:480px;height:360px;border:4px solid ${c};border-radius:18px;background:#000;text-align:center`,`<div style="font:900 70px Inter;color:${c};margin-top:20px">0${i+1}</div><div class="ar" style="font-size:${i===2?34:44}px;color:${c};line-height:1.6">${ar}</div><div style="font:900 34px Inter;color:#fff">${s}</div><div style="font:700 26px Inter;color:#fff;opacity:.85;margin-top:12px">${esc(sub)}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*30}px)`;});sfx(at,'impact',.55);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:860px;width:1320px',{fs:32,color:YL});}
// ---------- override sumber Ep49
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'سورة الكهف يوم الجمعة · شيعها سبعون ألف ملك · ما بين الجمعتين',count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Fadha’il al-Qur’an','ابن الضريس'],['al-Mustadrak · al-Baihaqi','الحاكم'],['Sunan ad-Darimi','الدارمي'],['az-Ziyadat ‘ala al-Maudhu‘at','السيوطي'],['Tafsir al-Qurthubi','القرطبي']],results:[
 {title:'Ibnu adh-Dhurais · ad-Dailami (‘A’isyah)',tag:'LEMAH',ar:'أَلَا أُخْبِرُكُمْ بِسُورَةٍ … شَيَّعَهَا سَبْعُونَ أَلْفَ مَلَكٍ',sub:'Surah dengan iringan 70.000 malaikat; riwayat mursal.'},
 {title:'al-Hakim & al-Baihaqi · Abu Sa‘id al-Khudri',tag:'SHAHIH',ar:'أَضَاءَ لَهُ مِنَ النُّورِ مَا بَيْنَ الْجُمُعَتَيْنِ',sub:'Membaca Al-Kahfi pada hari Jumaat: disinari cahaya di antara dua Jumaat.'},
 {title:'Sunan ad-Darimi · Abu Sa‘id (mauquf)',tag:'SHAHIH',ar:'لَيْلَةَ الْجُمُعَةِ … فِيمَا بَيْنَهُ وَبَيْنَ الْبَيْتِ الْعَتِيقِ',sub:'Malam Jumaat: cahaya antara dia dan Ka‘bah.'},
 {title:'as-Suyuthi · az-Ziyadat ‘ala al-Maudhu‘at',tag:'PALSU',ar:'وَصَلَّى عَلَيْهِ سَبْعُونَ أَلْفَ مَلَكٍ … وَعُوفِيَ مِنَ الدَّاءِ',sub:'Tambahan 70.000 malaikat & selamat dari penyakit.'}
 ],det:{title:'RINCIAN SUMBER',ar:'سُورَةُ الْكَهْفِ · يَوْمُ الْجُمُعَةِ',rows:[
 ['01 · 70.000 MALAIKAT','Riwayat iringan malaikat: lemah (mursal).'],
 ['02 · CAHAYA','Cahaya di antara dua Jumaat: shahih (al-Hakim, al-Baihaqi).'],
 ['03 · KE MAKKAH','Cahaya sampai Ka‘bah (malam Jumaat): ad-Darimi, shahih.'],
 ['04 · PENYAKIT','Tambahan malaikat & penyakit: dinilai palsu.'],
 ['05 · DAJJAL','Terjaga dari Dajjal: hafal 10 ayat awal Al-Kahfi (Muslim).']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
