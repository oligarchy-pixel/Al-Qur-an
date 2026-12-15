// ===== EP40 · komponen baru: mimpi bintang-matahari-bulan, ayat berbagi baris, 6 bulan, 3 kartu, 1:100, ruh naik ke Arasy, rak kitab, jalan ujian, dialog, persamaan sabar+takwa =====
const starPath=(r)=>{let d='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.45:r;d+=(i?'L':'M')+(r+rr*Math.cos(a)).toFixed(1)+' '+(r+rr*Math.sin(a)).toFixed(1);}return d+'Z';};
// ---------- mimpi Nabi Yusuf: 11 bintang, matahari, bulan (benda langit saja)
function dreamBeat(b){frame(b.head,b.t,b.z);const S=b.starAt,D=b.starDur||2.2,sj=b.sujud;
 for(let i=0;i<11;i++){const x=430+i*106,y=420+Math.abs(i-5)*12,ti=S+i*D/11;
  live(ti,b.z,`left:${x-22}px;top:${y-22}px;width:44px;height:44px`,`<svg width="44" height="44"><path d="${starPath(22)}" fill="${YL}"/></svg>`,(n,lt,t)=>{const k=eo(lt/.35),s=eo((t-sj-i*.05)/.6);n.style.transform=`translateY(${(1-k)*-40+s*70}px) scale(${(.3+.7*k)*(1-.25*s)}) rotate(${s*-20}deg)`;});sfx(ti,'tick',.4);}
 live(S,b.z,'left:760px;top:520px;width:400px;text-align:center',`<div class="cv" style="font:900 120px Inter;color:${YL};line-height:1"></div><div style="font:800 28px Inter;color:#fff;margin-top:6px">BINTANG</div>`,(n,lt,t)=>{n.querySelector('.cv').textContent=Math.min(11,Math.floor((t-S)/(D/11))+1);});
 sfx(S+D,'beep',.6);
 live(b.sunAt,b.z,'left:250px;top:540px;width:200px;text-align:center',`<svg width="140" height="140"><circle cx="70" cy="70" r="42" fill="${YL}"/>${[...Array(12)].map((_,i)=>{const a=i*Math.PI/6;return `<line x1="${70+52*Math.cos(a)}" y1="${70+52*Math.sin(a)}" x2="${70+66*Math.cos(a)}" y2="${70+66*Math.sin(a)}" stroke="${YL}" stroke-width="5" stroke-linecap="round"/>`}).join('')}</svg><div style="font:800 28px Inter;color:#fff">MATAHARI</div>`,(n,lt,t)=>{const k=eo(lt/.4),s=eo((t-sj)/.6);n.style.transform=`translateY(${(1-k)*40+s*60}px) scale(${1-.2*s})`;});sfx(b.sunAt,'impact',.5);
 live(b.moonAt,b.z,'left:1470px;top:540px;width:200px;text-align:center',`<svg width="140" height="140"><circle cx="70" cy="70" r="48" fill="#fff"/><circle cx="92" cy="56" r="44" fill="#0a1640"/></svg><div style="font:800 28px Inter;color:#fff">BULAN</div>`,(n,lt,t)=>{const k=eo(lt/.4),s=eo((t-sj)/.6);n.style.transform=`translateY(${(1-k)*40+s*60}px) scale(${1-.2*s})`;});sfx(b.moonAt,'impact',.5);
 quiet(()=>arw(node('رَأَيْتُهُمْ لِي سَاجِدِينَ',`left:460px;top:800px;width:1000px;text-align:center;font-size:58px;color:${YL}`),sj,1.2,{t1:b.z}));
 lineAt('SEMUANYA SUJUD KEPADAKU',sj+.6,b.z,'left:460px;top:900px;width:1000px',{fs:36,color:'#fff'});sfx(sj,'whoosh',.6);sfx(sj+.6,'impact',.6);punch(sj,sj+1.4,960,560,1.05);}
// ---------- ayat dibaca berbagi (Arab lalu artinya)
function partsBeat(b){frame(b.head,b.t,b.z);const n=b.rows.length,H=n>2?165:200,G=n>2?20:30;
 chip(b.ref,b.t+.2,'left:820px;top:342px',b.z,YL);
 b.rows.forEach((r,i)=>{const y=400+i*(H+G);live(r[1]-.15,b.z,`left:260px;top:${y}px;width:1400px;height:${H}px;border:3px solid ${i%2?YL:'#fff'};border-radius:14px;background:#000`,'');
  quiet(()=>arw(node(esc(r[0]),`left:290px;top:${y+16}px;width:1340px;text-align:center;font-size:${b.fs||52}px;color:${i%2?YL:'#fff'};line-height:1.45`),r[1],r[2],{t1:b.z}));sfx(r[1],'mark',.4);
  lineAt(r[3],r[4],b.z,`left:300px;top:${y+H-58}px;width:1320px`,{fs:30,color:i%2?'#fff':YL,weight:700});sfx(r[4],'click',.35);});}
// ---------- enam bulan mimpi sebelum diutus
function moonsBeat(b){frame(b.head,b.t,b.z);lineAt(b.top,b.t+.2,b.z,'left:300px;top:350px;width:1320px',{fs:42,color:'#fff'});
 for(let i=0;i<6;i++){const ti=b.at+i*(b.step||.45),x=300+i*230;live(ti,b.z,`left:${x}px;top:470px;width:170px;text-align:center`,`<svg width="130" height="130"><circle cx="65" cy="65" r="52" fill="${YL}"/><circle cx="${110-i*9}" cy="58" r="50" fill="#0a1640"/></svg><div style="font:800 26px Inter;color:#fff">BULAN ${i+1}</div>`,(n,lt)=>{const k=eo(lt/.35);n.style.transform=`translateY(${(1-k)*30}px) scale(${.6+.4*k})`;});sfx(ti,'tick',.45);}
 live(b.at+6*(b.step||.45)+.2,b.z,'left:460px;top:690px;width:1000px;text-align:center',`<div style="font:900 110px Inter;color:${YL};line-height:1">6 BULAN</div><div style="font:800 32px Inter;color:#fff;margin-top:10px">${esc(b.sub)}</div>`,(n,lt)=>{const k=eo(lt/.4);n.style.transform=`scale(${.8+.2*k})`;});sfx(b.at+6*(b.step||.45)+.2,'impact',.7);}
// ---------- tiga kartu (macam mimpi / kepada siapa diceritakan)
function triBeat(b){frame(b.head,b.t,b.z);if(b.ar)quiet(()=>arw(node(esc(b.ar),`left:260px;top:335px;width:1400px;text-align:center;font-size:54px;color:#fff`),b.arAt,b.arDur||1.6,{t1:b.z}));
 const top=b.ar?440:380;b.cards.forEach((c,i)=>{const x=230+i*505,col=c[4]||YL;
  const n=node(`<div style="${WR};padding:18px"><div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${col}">${esc(c[5]||('0'+(i+1)))}</div>${c[0]?`<div class="ar" style="font-size:52px;color:${col};line-height:1.5;margin-top:6px">${c[0]}</div>`:''}<div style="font:900 38px Inter;color:#fff;line-height:1.12;margin-top:6px">${esc(c[1])}</div><div class="sb" style="font:700 26px Inter;color:#fff;opacity:.85;margin-top:14px;line-height:1.25">${esc(c[2]||'')}</div></div>`,`left:${x}px;top:${top}px;width:450px;height:${b.h||400}px;border:3px solid ${col};border-radius:16px;background:#000`,'dimmable');show(n,c[3],'up',b.z,.45);sfx(c[3],'impact',.5);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,`left:300px;top:${top+(b.h||400)+30}px;width:1320px`,{fs:32,color:YL,weight:700});}
// ---------- seratus banding satu
function oddsBeat(b){frame(b.head,b.t,b.z);(b.chips||[]).forEach((c,i)=>{chip(c[0],c[1],`left:${300+i*470}px;top:350px`,b.z,OR);sfx(c[1],'click',.45);});
 let h='';for(let i=0;i<100;i++){const x=(i%20)*44,y=Math.floor(i/20)*44;h+=`<div class="d" style="position:absolute;left:${x}px;top:${y}px;width:30px;height:30px;border-radius:50%;background:#fff;opacity:0"></div>`;}
 live(b.gridAt,b.z,'left:525px;top:450px;width:880px;height:220px',h,(n,lt,t)=>{n.querySelectorAll('.d').forEach((d,i)=>{d.style.opacity=clamp((lt-i*.012)/.15)*(i===57?1:.35);if(i===57){const on=t>=b.hitAt;d.style.background=on?YL:'#fff';d.style.transform=on?`scale(${1.3+.15*Math.sin(t*6)})`:'';}});});sfx(b.gridAt,'whoosh',.5);
 live(b.hitAt,b.z,'left:460px;top:700px;width:1000px;text-align:center',`<div style="font:900 96px Inter;color:${YL};line-height:1">1 : 100</div><div style="font:800 30px Inter;color:#fff;margin-top:12px">bisa saja benar, tetapi seratus banding satu</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.4)})`;});sfx(b.hitAt,'impact',.7);}
// ---------- ruh naik ke Arasy (titik cahaya abstrak, tanpa figur)
function riseBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>sv(b.t+.1,b.z,`<path d="M560 470 Q960 330 1360 470" fill="none" stroke="${YL}" stroke-width="5" data-d="900"/>`+lineSvg(560,880,1360,880,'#fff',4,.2),fullW,1920,1080,.9));
 live(b.t+.3,b.z,'left:760px;top:300px;width:400px;text-align:center',`<div class="ar" style="font-size:64px;color:${YL}">الْعَرْشُ</div>`);
 live(b.t+.3,b.z,'left:660px;top:895px;width:600px;text-align:center',`<div style="font:800 26px Inter;color:#fff">TIDUR DALAM KEADAAN SUCI</div>`);
 live(b.t+.5,b.z,'left:930px;top:830px;width:60px;height:60px',`<div style="width:60px;height:60px;border-radius:50%;background:${YL}"></div>`,(n,lt,t)=>{const k=eo((t-b.t-.8)/2.2);n.style.transform=`translateY(${-k*380}px) scale(${1-.3*k})`;});
 live(b.t+.8,b.z,'left:955px;top:470px;width:10px;height:400px',`<div class="tr" style="position:absolute;left:3px;bottom:0;width:4px;background:${YL};opacity:.5"></div>`,(n,lt,t)=>{n.querySelector('.tr').style.height=(380*eo((t-b.t-.8)/2.2))+'px';});
 sfx(b.t+.8,'whoosh',.6);sfx(b.t+3.0,'beep',.6);
 lineAt(b.l1,b.l1At,b.z,'left:1260px;top:600px;width:520px',{fs:34,color:'#fff',align:'left'});sfx(b.l1At,'mark',.4);
 live(b.l1At+.2,b.z,'left:1260px;top:660px;width:520px;text-align:left',`<div class="ar" style="font-size:56px;color:${YL};text-align:left">صَادِقَةٌ</div>`);
 lineAt(b.l2,b.l2At,b.z,'left:140px;top:600px;width:520px',{fs:34,color:YL,align:'left'});sfx(b.l2At,'mark',.4);}
// ---------- rak kitab tafsir mimpi
function shelfBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,lineSvg(300,870,1620,870,'#fff',5,0),fullW,1920,1080,.6));
 b.books.forEach((k,i)=>{const x=330+i*440;const n=node(`<div style="${WR};padding:20px"><div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:#000">KITAB ${i+1}</div><div class="ar" style="font-size:${k[3]||46}px;color:#000;line-height:1.45;margin-top:8px">${k[0]}</div><div style="font:900 30px Inter;color:#000;margin-top:10px;line-height:1.15">${esc(k[1])}</div></div>`,`left:${x}px;top:${450}px;width:380px;height:420px;background:${i%2?'#fff':YL};border-radius:10px 10px 4px 4px`,'dimmable');
  item(k[2],b.z,n,(lt,t,it)=>{const e=eo(lt/.45);n.style.opacity=clamp(lt/.15)*clamp((it.t1-t)/.25);n.style.transform=`translateY(${(1-e)*-120}px) rotate(${(1-e)*(i%2?4:-4)}deg)`;});sfx(k[2]+.35,'impact',.55);});
 if(b.extra)lineAt(b.extra[0],b.extra[1],b.z,'left:300px;top:360px;width:1320px',{fs:34,color:YL,weight:700});}
// ---------- jalan penuh ujian (stasiun bernomor, ular dua baris)
function pathBeat(b){frame(b.head,b.t,b.z);if(b.top)lineAt(b.top,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:36,color:'#fff'});
 const P=b.steps.map((s,i)=>{const r=i<5?0:1,c=r?9-i:i;return [250+c*290,r?760:500];});
 b.steps.forEach((s,i)=>{const [x,y]=P[i],last=s[2];if(i){const [px,py]=P[i-1];quiet(()=>sv(s[1]-.3,b.z,lineSvg(px+60,py+60,x+60,y+60,last?GR:OR,4,0),fullW,1920,1080,.35));}
  const n=node(`<div style="${WR}"><div style="font:900 30px Inter;color:#000">${i+1}</div></div>`,`left:${x+30}px;top:${y+30}px;width:60px;height:60px;border-radius:50%;background:${last?GR:OR};z-index:2`,'dimmable');show(n,s[1],'scale',b.z,.3);
  const l=node(`<div style="font:800 26px Inter;color:${last?GR:'#fff'};text-align:center;line-height:1.15">${esc(s[0])}</div>`,`left:${x-40}px;top:${y+(i<5?-50:105)}px;width:200px`,'dimmable');show(l,s[1]+.1,'up',b.z,.3);sfx(s[1],last?'impact':'click',last?.6:.45);});}
// ---------- dialog (gelembung teks, tanpa figur)
function dialogBeat(b){frame(b.head,b.t,b.z);b.lines.forEach((l,i)=>{const y=340+i*200,right=l[0]!=='YUSUF',x=right?760:230,col=right?'#fff':YL;
 live(l[2]-.15,b.z,`left:${x}px;top:${y}px;width:930px;height:178px;border:3px solid ${col};border-radius:${right?'22px 22px 4px 22px':'22px 22px 22px 4px'};background:#000`,`<div style="position:absolute;left:22px;top:12px;font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${col}">${esc(l[0])}</div>`);
 quiet(()=>arw(node(esc(l[1]),`left:${x+20}px;top:${y+26}px;width:890px;text-align:center;font-size:52px;color:${col};line-height:1.4`),l[2],l[3],{t1:b.z}));sfx(l[2],'mark',.45);
 lineAt(l[4],l[5],b.z,`left:${x+20}px;top:${y+122}px;width:890px`,{fs:28,color:'#fff',weight:700});sfx(l[5],'click',.35);});}
// ---------- persamaan: SABAR + TAKWA = ...
function eqBeat(b){frame(b.head,b.t,b.z);if(b.ar)quiet(()=>arw(node(esc(b.ar),`left:260px;top:350px;width:1400px;text-align:center;font-size:54px;color:#fff`),b.arAt,b.arDur||1.8,{t1:b.z}));
 const X=[230,700,1170],W3=[400,400,520];b.parts.forEach((p,i)=>{const res=i===2;const n=node(`<div style="${WR}"><div style="font:900 ${res?42:52}px Inter;color:${res?'#000':'#fff'};line-height:1.1">${esc(p[0])}</div>${p[2]?`<div class="ar" style="font-size:40px;color:${res?'#000':YL};margin-top:6px">${p[2]}</div>`:''}</div>`,`left:${X[i]}px;top:520px;width:${W3[i]}px;height:220px;border:3px solid ${YL};border-radius:16px;background:${res?YL:'#000'}`,'dimmable');show(n,p[1],res?'scale':'up',b.z,.4);sfx(p[1],res?'impact':'click',res?.7:.5);
  if(i<2){const o=node(i?'=':'+',`left:${X[i]+W3[i]}px;top:575px;width:70px;font:900 80px Inter;color:${YL};text-align:center`,'dimmable');show(o,b.parts[i+1][1]-.2,'fade',b.z,.25);}});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:800px;width:1320px',{fs:34,color:YL,weight:700});}
// ---------- override sumber Ep40
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'الكريم ابن الكريم · الرؤيا ثلاثة · المؤمن ليس بحقود',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Shahih al-Bukhari','البخاري'],['Shahih Muslim','مسلم'],['Sunan at-Tirmidzi','الترمذي'],['Ibnu Hajar','ابن حجر'],['Al-‘Iraqi','العراقي']],results:[
 {title:'Shahih al-Bukhari · Abu Hurairah',tag:'SHAHIH',ar:'الْكَرِيمُ ابْنُ الْكَرِيمِ ابْنِ الْكَرِيمِ ابْنِ الْكَرِيمِ',sub:'Yusuf bin Ya‘qub bin Ishaq bin Ibrahim.'},
 {title:'Shahih Muslim 4/1773',tag:'3 MACAM MIMPI',ar:'الرُّؤْيَا ثَلَاثَةٌ: فَرُؤْيَا الصَّالِحَةِ بُشْرَى مِنَ اللَّهِ',sub:'…dan dari setan, dan dari bisikan diri sendiri.'},
 {title:'Sunan at-Tirmidzi 2278',tag:'SHAHIH',ar:'وَلَا يُحَدِّثُ بِهَا إِلَّا لَبِيبًا أَوْ حَبِيبًا',sub:'Mimpi baik hanya diceritakan kepada orang berakal atau yang menyayangi.'},
 {title:'Takhrij al-Ihya’ · al-‘Iraqi',tag:'TIDAK DIKETAHUI ASALNYA',ar:'الْمُؤْمِنُ لَيْسَ بِحَقُودٍ',sub:'al-‘Iraqi: “Aku tidak menemukan asalnya.”'}
 ],det:{title:'RINCIAN SUMBER',ar:'الرُّؤْيَا · الْعَفْوُ',rows:[
 ['01 · NASAB','al-Bukhari: “al-Karim ibn al-Karim…” Yusuf bin Ya‘qub; shahih.'],
 ['02 · 6 BULAN','al-Baihaqi: masa mimpi benar sebelum wahyu enam bulan (Ibnu Hajar).'],
 ['03 · 3 MACAM','Muslim: mimpi baik dari Allah, dari setan, dari bisikan diri.'],
 ['04 · ARASY','Ruh naik ke Arasy saat tidur suci: atsar Abu ad-Darda’ (mauquf).'],
 ['05 · DENDAM','“Al-mu’min laisa bi-haqud”: al-‘Iraqi tidak menemukan asalnya.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
