// ===== EP41 · komponen baru (laut/ikan abstrak, kisah, hitung mundur taubat, matahari barat, cincin 40x, dsb.) — tanpa figur manusia =====
function live(t0,t1,css,html,fn,cls='dimmable'){const n=node(html,css,cls);item(t0,t1,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.25)*clamp((it.t1-t)/.25);if(fn)fn(n,lt,t,it);});return n;}
const FISH=`<path d="M700 610 Q830 490 1010 540 Q1110 570 1180 610 L1270 535 L1252 610 L1270 685 L1180 610 Q1110 650 1010 680 Q830 730 700 610Z" fill="none" stroke="${YL}" stroke-width="5" data-d="1900"/><path d="M850 560 Q885 610 850 660" fill="none" stroke="#fff" stroke-width="4" data-d="140" data-del=".6"/>`+`<circle cx="775" cy="592" r="11" fill="${YL}" data-f=".8"/><path d="M960 548 L1000 500 L1040 552" fill="none" stroke="#fff" stroke-width="4" data-d="160" data-del=".9"/>`;
const wavePath=(y,amp,col,del)=>`<path d="M120 ${y} q60 ${-amp} 120 0 ${'t120 0 '.repeat(13)}" fill="none" stroke="${col}" stroke-width="4" data-d="1800" data-del="${del}"/>`;
const WAVES=(y0)=>wavePath(y0,26,BL,.1)+wavePath(y0+46,22,'#fff',.3)+wavePath(y0+92,18,BL,.5);
// ---------- laut: close (laut bersatu), ship (kapal→ikan), fish (zikir dalam gelap), fish2 (selamat)
function seaBeat(b){frame(b.head,b.t,b.z);
 if(b.kind==='close'){
  quiet(()=>sv(b.t+.1,b.z,wavePath(840,20,BL,.1)+wavePath(880,16,'#fff',.3),fullW,1920,1080,.8));
  const mk=(x,col)=>live(b.t+.2,b.z,`left:${x}px;top:410px;width:380px;height:380px;border:4px solid ${col};background:rgba(127,214,255,.16);border-radius:12px`,'',null);
  const L=mk(210,BL),R=mk(1330,BL);
  const f=(n,s)=>item(b.t+.2,b.z,n,(lt,t,it)=>{const k=eo((t-(b.t+1.0))/1.9);n.style.opacity=clamp(lt/.25)*clamp((it.t1-t)/.25);n.style.transform=`translateX(${s*k*370}px)`;});
  f(L,1);f(R,-1);
  // pasukan = barisan titik di celah, lalu tertutup (abstrak)
  quiet(()=>sv(b.t+.3,b.z,Array.from({length:9},(_,i)=>dot(700+i*65,700-(i%2)*24,11,i%2?YL:'#fff',.4+i*.07)).join(''),fullW,1920,1080,.8));
  lineAt('LAUT KEMBALI BERSATU',b.t+1.0,b.z,'left:300px;top:345px;width:1320px',{fs:56,color:BL});
  lineAt('FIR‘AUN & PASUKANNYA TENGGELAM',b.t+3.0,b.z,'left:300px;top:920px;width:1320px',{fs:40,color:OR,weight:800});sfx(b.t+2.9,'impact',.7);punch(b.t+2.9,b.t+4,960,620,1.08);return;}
 if(b.kind==='ship'){
  quiet(()=>sv(b.t+.1,b.z,WAVES(700)+`<path d="M600 640 L1000 640 L940 720 L660 720Z" fill="none" stroke="${YL}" stroke-width="5" data-d="1000" data-del=".2"/>`+lineSvg(800,640,800,500,'#fff',4,.6)+`<path d="M800 505 L930 620 L800 620Z" fill="none" stroke="#fff" stroke-width="4" data-d="400" data-del=".8"/>`,fullW,1920,1080,.9));
  lineAt('MENUMPANG KAPAL',b.t+.5,b.z,'left:960px;top:400px;width:900px',{fs:50,color:W,align:'left'});
  const fs=node(`<svg width="1920" height="1080" style="overflow:visible"><g transform="translate(560 190) scale(.78)">${FISH}</g></svg>`,fullW);
  item(b.t+3.2,b.z,fs,(lt,t,it)=>{fs.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);fs.querySelectorAll('[data-d]').forEach(p=>{const L=+p.dataset.d,del=+(p.dataset.del||0),k=eio((lt-del)/.9);p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-k);});fs.querySelectorAll('[data-f]').forEach(p=>p.style.opacity=eo((lt-+p.dataset.f)/.35));});sfx(b.t+3.3,'whoosh',.6);
  lineAt('DIMAKAN IKAN BESAR',b.t+3.5,b.z,'left:300px;top:850px;width:1320px',{fs:54,color:YL});sfx(b.t+3.6,'impact',.55);return;}
 if(b.kind==='fish'){
  quiet(()=>sv(b.t+.1,b.z,FISH.replace(/<\/?svg>/g,''),fullW,1920,1080,.9));
  lineAt(b.title||'HANYA BERZIKIR',b.t+.3,b.z,'left:300px;top:345px;width:1320px',{fs:54,color:YL});
  if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:300px;top:760px;width:1320px;text-align:center;font-size:56px;color:#fff;line-height:1.5'),b.arAt,b.arDur||3,{t1:b.z}));
  if(b.dark)['ظُلُمَات'].forEach(()=>{});
  if(b.dark)quiet(()=>sv(b.t+.6,b.z,[0,1,2,3,4,5,6].map(i=>dot(560+i*130,820+(i%2)*14,5,'#fff',1+i*.12)).join(''),fullW,1920,1080,.8));
  if(b.stamp){stamp(b.stamp,'left:1380px;top:430px;z-index:4',b.t+b.stampAt,b.z);sfx(b.t+b.stampAt,'impact',.7);}
  if(b.sub)lineAt(b.sub,b.t+(b.subAt||1.2),b.z,'left:300px;top:850px;width:1320px',{fs:34,color:W,weight:700});}
}
// ---------- 500 titik (Bani Israil) & terpilih
function sel500Beat(b){frame(b.head,b.t,b.z);
 lineAt('500 ORANG · BANI ISRAIL',b.t+.2,b.z,'left:300px;top:322px;width:1320px',{fs:76,color:YL});
 lineAt('بَنُو إِسْرَائِيلَ',b.t+.6,b.z,'left:300px;top:418px;width:1320px',{fs:34,color:W,weight:650});
 const pts=[];for(let r=0;r<10;r++)for(let c=0;c<50;c++)pts.push([360+c*24.2,505+r*24]);const HL=237;
 quiet(()=>sv(b.t+.4,b.z,pts.map((p,i)=>`<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${i===HL?'none':'#fff'}" data-f="${.3+(i*37%500)/500*3.4}"/>`).join(''),fullW,1920,1080,.8));
 for(let i=0;i<6;i++)sfx(b.t+.6+i*.55,'tick',.35);
 const Q=[['TERBAIK?',b.qAt[0],'left:430px;top:770px'],['PALING TAAT?',b.qAt[1],'left:760px;top:770px'],['PALING TAKWA?',b.qAt[2],'left:1190px;top:770px']];
 Q.forEach(([t,a,c])=>{chip(t,a,c,b.z);sfx(a,'mark',.45);});
 const hl=node(`<svg width="1920" height="1080" style="overflow:visible"><circle cx="${pts[HL][0]}" cy="${pts[HL][1]}" r="9" fill="${YL}"/><circle cx="${pts[HL][0]}" cy="${pts[HL][1]}" r="26" fill="none" stroke="${YL}" stroke-width="4"/></svg>`,fullW);
 item(b.hlAt,b.z,hl,(lt,t,it)=>{const k=eo(lt/.4);hl.style.opacity=k*clamp((it.t1-t)/.25);hl.style.transformOrigin=`${pts[HL][0]}px ${pts[HL][1]}px`;hl.style.transform=`scale(${1+.35*Math.sin(Math.min(1,lt/.5)*Math.PI)*(1-k*.3)+.7*k*0})`;});
 sfx(b.hlAt,'impact',.7);punch(b.hlAt,b.hlAt+1.6,pts[HL][0],pts[HL][1],1.18);
 quiet(()=>arw(node('يُونُسُ بْنُ مَتَّى','left:300px;top:850px;width:1320px;text-align:center;font-size:62px;color:#fff'),b.hlAt+.8,1.3,{t1:b.z}));
 lineAt('YUNUS BIN MATTA',b.hlAt+1.2,b.z,'left:300px;top:975px;width:1320px',{fs:40,color:YL});}
// ---------- jarak Baghdad–Ninawa
function distBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>sv(b.t+.1,b.z,LN([[470,520],[1450,520]],{s:'#fff',sw:4,dash:true,del:.4})+circ(400,520,56,W,.1,5)+circ(1520,520,56,YL,.9,5)+dot(400,520,10,W,.4)+dot(1520,520,10,YL,1.2),fullW,1920,1080,.9));
 live(b.t+.3,b.z,'left:210px;top:600px;width:380px;text-align:center',`<div class="ar" style="font-size:64px;color:#fff">بَغْدَاد</div><div style="font:800 34px Inter;color:#fff">BAGHDAD</div>`);
 live(b.t+1.0,b.z,'left:1330px;top:600px;width:380px;text-align:center',`<div class="ar" style="font-size:64px;color:${YL}">نِينَوَى</div><div style="font:800 34px Inter;color:${YL}">NINAWA</div>`);
 lineAt('WILAYAH IRAQ · العراق',b.t+.5,b.z,'left:300px;top:345px;width:1320px',{fs:40,color:W,weight:700});
 const t0=b.t+3.4,dur=3.2;for(let i=0;i<8;i++)sfx(t0+i*dur/8,'tick',.45);sfx(t0+dur,'beep',.6);
 live(b.t+3.0,b.z,'left:560px;top:420px;width:800px;text-align:center',`<div class="cv" style="font:900 150px Inter;color:${YL};line-height:.95"></div><div style="font:700 28px 'DejaVu Sans Mono';letter-spacing:.12em;color:#fff;margin-top:8px">KM DARI BAGHDAD</div>`,(n,lt,t)=>{n.querySelector('.cv').textContent=Math.round(600*eo((t-t0)/dur))+' km';});
 punch(t0+dur-.2,t0+dur+1,960,520,1.08);lineAt('Allah mengutus beliau ke sana',b.t+7.0,b.z,'left:300px;top:800px;width:1320px',{fs:38,color:YL,weight:700});}
// ---------- dua penghitung (30 / 33)
function twoBeat(b){frame(b.head,b.t,b.z);const C=[['USIA',30,b.t+.4],['BERDAKWAH',33,b.t+3.0]];
 C.forEach((c,i)=>{live(c[2]-.2,b.z,`left:${i?1010:230}px;top:380px;width:680px;height:380px;border:3px solid ${i?YL:'#fff'};border-radius:14px;background:#000;padding:36px;text-align:center`,`<div style="font:700 24px 'DejaVu Sans Mono';letter-spacing:.14em;color:${i?YL:'#fff'}">${c[0]}</div><div class="cv" style="font:900 160px Inter;color:${i?YL:'#fff'};line-height:1.1;margin-top:20px;margin-bottom:18px"></div><div style="font:800 38px Inter;color:#fff">TAHUN</div>`,(n,lt,t)=>{n.querySelector('.cv').textContent=Math.round(c[1]*eo((t-c[2])/1.2));});
  for(let k=0;k<7;k++)sfx(c[2]+k*.17,'tick',.4);sfx(c[2]+1.25,'beep',.55);punch(c[2]+1.0,c[2]+2.2,i?1350:570,570,1.08);});}
// ---------- 33 tahun, hanya 2 beriman
function faithBeat(b){frame(b.head,b.t,b.z);
 lineAt('33 TAHUN BERDAKWAH',b.t+.2,b.z,'left:300px;top:345px;width:1320px',{fs:54,color:W});
 const F=b.fills;let s='';for(let r=0;r<3;r++)for(let c=0;c<11;c++){const i=r*11+c,on=F.includes(i);s+=`<circle cx="${570+c*78}" cy="${500+r*78}" r="${on?27:23}" fill="${on?YL:'none'}" stroke="${on?YL:'#fff'}" stroke-width="4" data-f="${.15+i*.04}"/>`;}
 const n=node(`<svg width="1920" height="1080" style="overflow:visible">${s}</svg>`,fullW);
 item(b.t+.2,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.querySelectorAll('circle').forEach((c,i)=>{const on=F.includes(i);let k=eo((lt-.15-i*.04)/.35);if(on){const a=b.fillAt[F.indexOf(i)]-b.t-.2;k=lt>=a?1:0.0;c.setAttribute('fill-opacity',lt>=a?1:0);c.setAttribute('stroke',lt>=a?YL:'#fff');}c.style.opacity=k;});});
 b.fillAt.forEach(a=>sfx(a,'mark',.7));
 lineAt('HANYA 2 ORANG YANG BERIMAN',b.t+(b.lblAt||2.2),b.z,'left:300px;top:790px;width:1320px',{fs:52,color:YL});punch(b.fillAt[0],b.fillAt[0]+1.4,960,540,1.06);}
// ---------- rantai sebab-akibat
function chainBeat(b){frame(b.head,b.t,b.z);const X=195,G=400;
 b.steps.forEach((s,i)=>{const hi=i===b.steps.length-1;const n=node(`<div style="display:flex;align-items:center;justify-content:center;height:100%;text-align:center;padding:14px;font:900 36px Inter;color:${hi?'#000':'#fff'};line-height:1.15">${esc(s[0])}</div>`,`left:${X+i*G}px;top:430px;width:330px;height:190px;border:3px solid ${YL};border-radius:14px;background:${hi?YL:'#000'}`,'dimmable');show(n,s[1],'up',b.z,.4);sfx(s[1],'impact',.4);
  if(i<b.steps.length-1){const a=node('▶',`left:${X+i*G+338}px;top:495px;width:56px;font:900 40px Inter;color:${YL};text-align:center`,'dimmable');show(a,s[1]+.5,'fade',b.z,.3);}});
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||3),b.z,'left:300px;top:720px;width:1320px',{fs:38,color:YL,weight:700});}
// ---------- matahari terbit dari barat
function sunBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,lineSvg(260,780,1660,780,'#fff',4,.1)+lineSvg(960,730,960,780,'#fff',3,.4),fullW,1920,1080,.8));
 live(b.t+.3,b.z,'left:1250px;top:800px;width:340px;text-align:center',`<div style="font:800 34px Inter;color:#fff">TIMUR</div>`);
 live(b.t+.3,b.z,'left:330px;top:800px;width:340px;text-align:center',`<div style="font:800 34px Inter;color:${OR}">BARAT</div>`);
 const sun=(x,col)=>`<div style="width:170px;height:170px;border-radius:50%;background:${col}"></div>`;
 live(b.t+.6,b.z,'left:1330px;top:560px;width:170px',sun(0,YL),(n,lt,t)=>{const k=eo(lt/.6);n.style.transform=`translateY(${(1-k)*210}px)`;const f=clamp((t-b.west)/.5);n.style.opacity*=1-.6*f;});
 sfx(b.t+.7,'whoosh',.4);lineAt('IMAN & TAUBAT TIDAK DITERIMA LAGI',b.t+.8,b.z,'left:300px;top:345px;width:1320px',{fs:52,color:W});
 live(b.west,b.z,'left:420px;top:560px;width:170px',sun(0,OR),(n,lt,t)=>{const k=eo(lt/.7);n.style.transform=`translateY(${(1-k)*210}px)`;});
 sfx(b.west,'impact',.7);punch(b.west,b.west+1.6,505,640,1.12);
 lineAt('MATAHARI TERBIT DARI BARAT',b.west+.6,b.z,'left:300px;top:890px;width:1320px',{fs:52,color:OR});stamp('TERTUTUP','left:1200px;top:430px;z-index:4',b.west+1.6,b.z,OR);sfx(b.west+1.6,'impact',.8);}
// ---------- ruh sampai tenggorokan (tabung pengukur)
function gaugeBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.1,b.z,'left:890px;top:370px;width:140px;height:440px;border:4px solid #fff;border-radius:70px;overflow:hidden;background:#000',`<div class="fl" style="position:absolute;left:0;bottom:0;width:100%;height:0;background:${YL}"></div>`,(n,lt,t)=>{const k=eo((t-b.t-.6)/3.0);const f=n.querySelector('.fl');f.style.height=(k*100)+'%';f.style.background=k>.96?OR:YL;});
 for(let i=0;i<8;i++)sfx(b.t+.7+i*.38,'tick',.4);
 live(b.t+.3,b.z,'left:500px;top:690px;width:330px;text-align:right',`<div style="font:800 40px Inter;color:#fff">DADA</div>`);
 live(b.t+.3,b.z,'left:1090px;top:395px;width:600px;text-align:left',`<div style="font:900 44px Inter;color:${OR}">TENGGOROKAN</div>`);
 live(b.t+.5,b.z,'left:480px;top:520px;width:350px;text-align:right',`<div class="ar" style="font-size:78px;color:${YL}">الرُّوحُ</div><div style="font:800 32px Inter;color:#fff">RUH</div>`);
 quiet(()=>sv(b.t+.2,b.z,lineSvg(1040,415,1080,415,OR,5,.8),fullW,1920,1080,.6));
 stamp('BATAS','left:1200px;top:560px;z-index:4',b.t+3.9,b.z,OR);sfx(b.t+3.9,'impact',.8);punch(b.t+3.8,b.t+5,960,420,1.1);
 lineAt('TAUBAT & IMAN TIDAK DITERIMA LAGI',b.t+4.2,b.z,'left:300px;top:860px;width:1320px',{fs:44,color:OR});}
// ---------- hitung mundur taubat (setahun → ... → sebelum ruh di tenggorokan)
const DT=['SETAHUN','SEMINGGU','SEHARI','SEBELUM RUH DI TENGGOROKAN'];
function deadBeat(b){frame(b.head,b.t,b.z);const n0=b.n;
 const X=[360,700,1040,1380];
 quiet(()=>sv(b.t+.1,b.z,lineSvg(330,500,1650,500,'#fff',4,.1)+lineSvg(1510,500,1650,500,OR,6,.5),fullW,1920,1080,.8));
 DT.forEach((s,i)=>{live(b.t+.1,b.z,`left:${X[i]-150}px;top:388px;width:300px;text-align:center`,`<div style="font:800 ${i===3?20:26}px Inter;color:#fff;line-height:1.1">${esc(s)}</div>`,(n,lt,t)=>{n.firstChild.style.color=i===n0-1?YL:(i<n0-1?GR:'#fff');});
  live(b.t+.1,b.z,`left:${X[i]-27}px;top:473px;width:54px;height:54px`,`<div class="dd" style="width:54px;height:54px;border-radius:50%;border:4px solid #fff;background:#000;display:flex;align-items:center;justify-content:center;font:900 28px Inter;color:#000"></div>`,(n,lt,t)=>{const d=n.firstChild,on=i===n0-1&&lt>.5,done=i<n0-1;d.style.background=on?YL:done?GR:'#000';d.style.borderColor=on?YL:done?GR:'#fff';d.textContent=done?'✓':'';d.style.transform=on?`scale(${1.3+.15*Math.sin(lt*6)})`:'';});});
 live(b.t+.1,b.z,'left:1560px;top:380px;width:200px;text-align:center',`<div style="font:900 30px Inter;color:${OR}">WAFAT</div>`);
 quiet(()=>arw(node(esc(b.ar),`left:210px;top:600px;width:1500px;text-align:center;font-size:${b.fs||60}px;color:#fff;line-height:1.5`),b.arAt,b.arDur,{t1:b.z}));
 lineAt(b.lbl,b.t+(b.lblAt||4.2),b.z,'left:260px;top:770px;width:1400px',{fs:46,color:YL});sfx(b.t+(b.lblAt||4.2),'mark',.5);
 if(b.kathir){live(b.kathir,b.z,'left:560px;top:850px;width:800px;text-align:center',`<div class="ar" style="font-size:50px;color:${YL}">أَلَا وَإِنَّ ذَلِكَ لَكَثِيرٌ</div>`);sfx(b.kathir,'stamp',.6);}
 stamp(b.stampTxt||'DITERIMA ✓','left:1420px;top:895px;z-index:4',b.t+(b.stampAt||5),b.z,GR);sfx(b.t+(b.stampAt||5),'impact',.6);}
// ---------- cincin 40 kali
function ringBeat(b){frame(b.head,b.t,b.z);const cx=960,cy=660,R=180;let s='';
 for(let i=0;i<40;i++){const a=i/40*Math.PI*2-Math.PI/2;s+=`<line class="tk" x1="${cx+Math.cos(a)*(R-26)}" y1="${cy+Math.sin(a)*(R-26)}" x2="${cx+Math.cos(a)*(R+26)}" y2="${cy+Math.sin(a)*(R+26)}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>`;}
 const n=node(`<svg width="1920" height="1080" style="overflow:visible">${s}</svg>`,fullW);
 const T0=b.t+.6,DUR=b.dur||4.8;for(let i=1;i<=8;i++)sfx(T0+i*DUR/8,'tick',.45);sfx(T0+DUR,'beep',.7);
 item(b.t+.1,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.25)*clamp((it.t1-t)/.25);const c=Math.floor(40*clamp((t-T0)/DUR));n.querySelectorAll('.tk').forEach((l,i)=>{const on=i<c;l.setAttribute('stroke',on?YL:'#fff');l.setAttribute('stroke-width',on?7:2);});});
 live(b.t+.2,b.z,`left:${cx-230}px;top:${cy-95}px;width:460px;text-align:center`,`<div class="cv" style="font:900 130px Inter;color:${YL};line-height:1.1;margin-bottom:16px"></div><div style="font:700 26px 'DejaVu Sans Mono';letter-spacing:.14em;color:#fff">× KALI</div>`,(n,lt,t)=>{n.querySelector('.cv').textContent=Math.round(40*clamp((t-T0)/DUR));});
 quiet(()=>arw(node('لَا إِلَهَ إِلَّا أَنْتَ سُبْحَانَكَ','left:300px;top:322px;width:1320px;text-align:center;font-size:50px;color:#fff'),b.t+.4,1.6,{t1:b.z}));
 lineAt('TASBIH YUNUS · 40 KALI',b.t+1.0,b.z,'left:300px;top:925px;width:1320px',{fs:44,color:YL});}
// ---------- tiga kata (melihat / memperhatikan / memperdulikan)
function tripleBeat(b){frame(b.head,b.t,b.z);const C=[BL,YL,GR];
 lineAt(b.top,b.t+.3,b.z,'left:300px;top:335px;width:1320px',{fs:34,color:W,weight:650});
 b.rows.forEach((r,i)=>{const n=node(`<span style="font:700 26px 'DejaVu Sans Mono';color:${C[i]};letter-spacing:.1em">ALLAH ﷻ MASIH</span><div style="font:900 64px Inter;color:#fff;line-height:1.1">${esc(r[0])}</div>`,`left:330px;top:${420+i*165}px;width:1260px;height:140px;border:3px solid ${C[i]};border-radius:14px;background:#000;padding:16px 36px`,'dimmable');show(n,r[1],'left',b.z,.45);sfx(r[1],'impact',.45);
  const e=node(`<div style="font:900 78px Inter;color:${C[i]}">${r[2]}</div>`,`left:1470px;top:${440+i*165}px;width:110px;text-align:center`,'dimmable');show(e,r[1]+.3,'scale',b.z,.35);});}
// ---------- tumpukan salam
function stackBeat(b){frame(b.head,b.t,b.z);b.lines.forEach((l,i)=>{live(l[1]-.1,b.z,`left:260px;top:${340+i*135}px;width:1400px;height:112px;border:3px solid ${i%2?YL:'#fff'};border-radius:12px;background:#000`,'');
  quiet(()=>arw(node(esc(l[0]),`left:290px;top:${352+i*135}px;width:1340px;text-align:center;font-size:56px;color:${i%2?YL:'#fff'};line-height:1.35`),l[1],l[2],{t1:b.z}));sfx(l[1],'mark',.4);});}
// ---------- munajat: nama-nama dalam grid
function asmaBeat(b){frame(b.head,b.t,b.z);
 b.names.forEach((nm,i)=>{const c=i%5,r=Math.floor(i/5),x=210+c*300,y=345+r*165,hi=b.hot===i;
  const n=node(`<div class="ar" style="display:flex;align-items:center;justify-content:center;height:100%;text-align:center;font-size:${nm[0].length>14?38:54}px;color:${r%2?YL:'#fff'};line-height:1.35">${nm[0]}</div>`,`left:${x}px;top:${y}px;width:280px;height:140px;border:3px solid ${r%2?YL:'#fff'};border-radius:12px;background:#000`,'dimmable');show(n,nm[1],'scale',b.z,.3);sfx(nm[1],'click',.35);});}
// ---------- alur: A → B berurutan
function flowBeat(b){frame(b.head,b.t,b.z);b.rows.forEach((r,i)=>{const y=365+i*210;
 const L=node(`<div style="display:flex;align-items:center;justify-content:center;height:100%;text-align:center;font:900 52px Inter;color:#fff">${esc(r[0])}</div>`,`left:230px;top:${y}px;width:560px;height:150px;border:3px solid ${OR};border-radius:14px;background:#000`,'dimmable');show(L,r[2],'left',b.z,.4);
 const A=node('▶',`left:812px;top:${y+40}px;width:90px;font:900 56px Inter;color:${YL};text-align:center`,'dimmable');show(A,r[2]+.7,'fade',b.z,.3);
 const R=node(`<div style="display:flex;align-items:center;justify-content:center;height:100%;text-align:center;font:900 52px Inter;color:#000">${esc(r[1])}</div>`,`left:930px;top:${y}px;width:760px;height:150px;border:3px solid ${r[3]?OR:YL};border-radius:14px;background:${r[3]?OR:YL}`,'dimmable');show(R,r[2]+.9,'scale',b.z,.4);sfx(r[2],'whoosh',.4);sfx(r[2]+.9,'impact',.5);});}
// ---------- "bukan karena … / tetapi karena …"
function whyBeat(b){frame(b.head,b.t,b.z);
 const L=node(`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${OR}">${b.Lh||'BUKAN KARENA…'}</div>`,'left:200px;top:350px;width:740px;height:480px;padding:36px 40px;border-radius:14px;border:3px solid '+OR+';background:#2a120a','dimmable');show(L,b.t+.2,'up',b.z,.45);
 const R=node(`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:#000">${b.Rh||'TETAPI KARENA ALLAH ﷻ…'}</div>`,'left:980px;top:350px;width:740px;height:480px;padding:36px 40px;border-radius:14px;border:3px solid '+YL+';background:'+YL,'dimmable');show(R,b.RAt-.3,'left',b.z,.45);
 b.L.forEach((s,i)=>{const n=node(`<span style="color:${OR};margin-right:12px">✗</span>${esc(s[0])}`,`left:240px;top:${430+i*110}px;width:660px;font:800 36px Inter;color:#fff;line-height:1.2`,'dimmable');show(n,s[1],'up',b.z,.35);sfx(s[1],'click',.5);});
 b.R.forEach((s,i)=>{const n=node(`<span style="margin-right:12px">✓</span>${esc(s[0])}`,`left:1020px;top:${430+i*110}px;width:660px;font:800 36px Inter;color:#000;line-height:1.2`,'dimmable');show(n,s[1],'up',b.z,.35);sfx(s[1],'mark',.5);});}
// ---------- dua kalimat dicoret (tidak meminta)
function struckBeat(b){frame(b.head,b.t,b.z);b.lines.forEach((l,i)=>{const y=380+i*190;
 live(l[1],b.z,`left:260px;top:${y}px;width:1400px;height:150px;border:3px solid ${OR};border-radius:14px;background:#2a120a;padding:40px 40px;text-align:center`,`<div class="tx" style="display:inline-block;position:relative;font:900 50px Inter;color:#fff">${esc(l[0])}<span class="sl" style="position:absolute;left:0;top:52%;height:6px;width:0;background:${OR}"></span></div>`,(n,lt,t)=>{n.querySelector('.sl').style.width=(100*clamp((t-l[2])/.35))+'%';});
 sfx(l[1],'paper',.4);sfx(l[2],'impact',.6);stamp('✗','left:1460px;top:'+(y+10)+'px;z-index:4',l[2]+.2,b.z,OR);});}
// ---------- override: ayat/hadis dengan label sumber
verseBeat=function(b){frame(b.head,b.t,b.z);
 const p=node(`<div style="font:700 19px 'DejaVu Sans Mono';letter-spacing:.13em;color:#111">${b.pre||'QS. '}${b.ref}</div><div class="verse34 ar" style="margin-top:20px;font-size:${b.fs||56}px;line-height:1.75;text-align:center;color:#111;width:100%"></div>`,`left:210px;top:330px;width:1500px;height:480px;padding:28px 44px;background:${CREAM};color:#111;border-radius:6px;box-shadow:0 26px 70px rgba(0,0,0,.62)`,'paper dimmable');
 show(p,b.t+.12,'up',b.z,.5);quiet(()=>arw(p.querySelector('.verse34'),b.ar,b.arAt||b.t+.46,b.arDur||3.4,{t1:b.z,marks:b.am||[]}));
 if(b.tr){const tn=node('',`left:280px;top:${b.trTop||655}px;width:1360px;text-align:center;font:700 34px Inter;color:#222;line-height:1.3`);quiet(()=>kin(tn,b.tr,b.trAt,{iv:.024,marks:b.tm||[],t1:b.z}));}
 chip(b.ref,b.t+.35,'left:765px;top:836px',b.z,'#b8913f');sfx(b.t+.12,'paper',.55);(b.am||[]).forEach(t=>sfx(t,'mark',.5));};
// ---------- override: pembuka / penutup / sumber
introBeat=function(b){quiet(()=>arw(node('الْحَمْدُ لِلَّهِ','left:140px;top:120px;width:1000px;font-size:62px;color:#fff;text-align:left'),b.t+.1,1.0,{t1:b.z}));
 label('FILE 51 · LANJUTAN KAJIAN · SURAH AL-MU’MINUN',b.t+1.0,'left:140px;top:255px',b.z);
 quiet(()=>seg('Tujuh Sifat &amp;<br>[Orang Beruntung]',b.t+1.2,'left:140px;top:305px;width:1060px',{size:104,iv:.045,marks:[b.t+2.6],t1:b.z}));sfx(b.t+2.6,'mark',.6);
 quiet(()=>mePol('left:1300px;top:150px',b.t+.4,b.z,4,400));
 const tag=node(`<div style="width:430px;background:#141414;border:2px solid ${Y};padding:18px 22px"><div class="mono" style="font-size:16px;color:${Y}">● PENYAMPAI KAJIAN</div><div style="font:800 34px Inter;margin-top:6px">@alurziyadahku</div><div class="mono" style="font-size:15px;color:#eee;margin-top:8px">TOPIK: <span class="ar" style="font-size:24px;color:#fff">الْمُؤْمِنُونَ · قَدْ أَفْلَحَ</span></div></div>`,'left:1270px;top:720px');show(tag,b.t+1.4,'left',b.z);sfx(b.t+1.4,'beep',.5);
 cards(['SURAH KE-23','MAKKIYYAH','118 AYAT'],b.t+2.2,b.z,{top:640,left:140,width:1000,height:116});};
outroBeat=function(b){frame(b.head,b.t,b.z);quiet(()=>mePol('left:270px;top:385px',b.t+.12,TOTAL51,-2,220));lineAt('SALAM PENUTUP',b.t+.25,b.z,'left:610px;top:430px;width:1110px',{fs:43,color:YL,align:'left'});const ar=node('وَالْعَفْوُ مِنْكُمْ · وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ','left:615px;top:510px;width:1080px;text-align:left;font:700 35px Amiri,serif;direction:rtl;unicode-bidi:isolate;color:#fff');show(ar,b.t+.55,'up',b.z,.38);lineAt('@alurziyadahku',b.t+.8,b.z,'left:615px;top:600px;width:1080px',{fs:24,color:W,weight:650,align:'left'});quiet(()=>sub2('left:770px;top:690px',b.t+1.2,TOTAL51));};
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'يغرغر · مائة مرة · أربعين مرة · بسنة',count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Jami‘ al-Ushul','جامع الأصول'],['Sahih Muslim','مسلم'],['Jami‘ al-Ahadits','جامع الأحاديث'],['Kanzul ‘Ummal','كنز العمال'],['Tafsir Ibnu Katsir','ابن كثير']],results:[
 {title:'Jami‘ al-Ushul 2/512 · at-Tirmidzi 985',tag:'GHARGHARAH',ar:'إِنَّ اللَّهَ يَقْبَلُ تَوْبَةَ الْعَبْدِ مَا لَمْ يُغَرْغِرْ',sub:'Dari Ibnu ‘Umar; riwayat at-Tirmidzi.'},
 {title:'Sahih Muslim · 2702',tag:'SERATUS KALI',ar:'تُوبُوا إِلَى اللَّهِ فَإِنِّي أَتُوبُ فِي الْيَوْمِ مِائَةَ مَرَّةٍ',sub:'Riwayat Muslim dari Ibnu ‘Umar.'},
 {title:'Jami‘ al-Ahadits 22/325 · al-Hakim 1865',tag:'TASBIH YUNUS ×40',ar:'فَأَيُّمَا مُسْلِمٍ دَعَا بِهَا فِي مَرَضِهِ أَرْبَعِينَ مَرَّةً',sub:'Dari Sa‘d bin Abi Waqqash; dimuat al-Hakim.'},
 {title:'Kanzul ‘Ummal 4/223 · riwayat ‘Ubadah',tag:'SETAHUN→SEHARI',ar:'مَنْ تَابَ قَبْلَ مَوْتِهِ بِسَنَةٍ تَابَ اللَّهُ عَلَيْهِ',sub:'Sanad: ‘Ubadah bin ash-Shamit; tidak ada di kutubus-sittah.'}
 ],det:{title:'RINCIAN SUMBER',ar:'التَّوْبَةُ · يُونُس',rows:[
 ['01 · GHARGHARAH','At-Tirmidzi (via Jami‘ al-Ushul 2/512): taubat diterima selama belum berghargharah.'],
 ['02 · SERATUS KALI','Muslim 2702: “bertaubatlah… aku bertaubat seratus kali sehari”.'],
 ['03 · TASBIH YUNUS','Al-Hakim 1865 dari Sa‘d: 40 kali ketika sakit; sanadnya diperselisihkan.'],
 ['04 · SETAHUN','Riwayat ‘Ubadah (al-Khathib) dalam Jam‘ul-Jawami‘ 8/773; tidak dalam kitab sahih.'],
 ['05 · AYAT','QS Yunus 10:98 · QS An-Nisa 4:18 · QS Al-Anbiya 21:87 · QS Ash-Shaffat 37:143-144.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
// pelacak bab di HUD tidak dipakai; bar bab ada di ref38.js
