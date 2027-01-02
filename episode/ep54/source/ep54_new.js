// ===== EP41 · komponen baru: silsilah, Ahqaf, tinggi bangsa ‘Ad, angin, rumah runtuh, 5 dosa, 4 rukun, kolom pelacak, meter riya’, piramida ikhlas =====
const WR='display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;text-align:center';
function chainBeat(b){frame(b.head,b.t,b.z);const n=b.steps.length,GAP=70,w=(1530-(n-1)*GAP)/n,G=w+GAP,X=195,top=b.top||430,h=b.h||190;
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:260px;top:330px;width:1400px;text-align:center;font-size:46px;color:#fff'),b.arAt,b.arDur||2,{t1:b.z}));
 b.steps.forEach((s,i)=>{const hi=i===n-1;const nn=node(`<div style="${WR};padding:10px;font:900 ${b.fs||36}px Inter;color:${hi?'#000':'#fff'};line-height:1.15">${esc(s[0])}${s[2]?`<div class="ar" style="font-size:38px;margin-top:6px;color:${hi?'#000':YL}">${s[2]}</div>`:''}</div>`,`left:${X+i*G}px;top:${top}px;width:${w}px;height:${h}px;border:3px solid ${YL};border-radius:14px;background:${hi?YL:'#000'}`,'dimmable');show(nn,s[1],'up',b.z,.4);sfx(s[1],'impact',.4);
  if(i<n-1){const a=node('▶',`left:${X+i*G+w+4}px;top:${top+h/2-28}px;width:${GAP-8}px;font:900 38px Inter;color:${YL};text-align:center`,'dimmable');show(a,s[1]+.4,'fade',b.z,.3);}});
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||3),b.z,`left:300px;top:${top+h+70}px;width:1320px`,{fs:36,color:YL,weight:700});}
// ---------- Ahqaf, Yaman (bukit pasir melengkung + pin)
function placeBeat(b){frame(b.head,b.t,b.z);
 lineAt(b.top,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:46,color:W});
 quiet(()=>sv(b.t+.3,b.z,[0,1,2].map(i=>`<path d="M${260+i*120} ${860-i*40} Q${560+i*120} ${700-i*40} ${860+i*120} ${860-i*40} T${1460+i*120} ${860-i*40}" fill="none" stroke="${i%2?'#fff':YL}" stroke-width="4" data-d="1500" data-del="${.2+i*.3}"/>`).join(''),fullW,1920,1080,1.2));
 live(b.pinAt,b.z,'left:620px;top:470px;width:120px;height:170px',`<svg width="120" height="170"><path d="M60 165 C20 105 10 80 10 58 A50 50 0 1 1 110 58 C110 80 100 105 60 165Z" fill="${OR}"/><circle cx="60" cy="58" r="20" fill="#000"/></svg>`,(n,lt)=>{const k=eo(lt/.45);n.style.transform=`translateY(${(1-k)*-160}px)`;});
 sfx(b.pinAt+.3,'impact',.6);punch(b.pinAt+.2,b.pinAt+1.6,700,560,1.08);
 live(b.pinAt+.4,b.z,'left:800px;top:450px;width:800px',`<div class="ar" style="font-size:90px;color:${YL};text-align:left;direction:rtl;line-height:1.6">الْأَحْقَاف</div><div style="font:800 40px Inter;color:#fff;margin-top:22px">AL-AHQAF · NEGERI YAMAN</div>`);}
// ---------- tinggi bangsa ‘Ad (batang abstrak, tanpa figur)
function heightBeat(b){frame(b.head,b.t,b.z);const BASE=880,MAX=380;
 lineAt('BANGSA PALING BESAR, TINGGI & KUAT',b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:46,color:W});
 quiet(()=>sv(b.t+.2,b.z,lineSvg(420,BASE,1500,BASE,'#fff',4,.1),fullW,1920,1080,.6));
 live(b.t+.4,b.z,`left:560px;top:${BASE-34}px;width:120px;height:34px;background:#fff;border-radius:6px 6px 0 0`,'');
 live(b.t+.4,b.z,`left:470px;top:${BASE+14}px;width:300px;text-align:center`,`<div style="font:800 26px Inter;color:#fff">MANUSIA BIASA</div>`);
 live(b.t+.4,b.z,`left:900px;top:${BASE+14}px;width:300px;text-align:center`,`<div style="font:800 26px Inter;color:${YL}">BANGSA ‘AD</div>`);
 const g=live(b.t+.5,b.z,`left:970px;top:${BASE-MAX-90}px;width:160px;height:${MAX+90}px`,`<div class="dm" style="position:absolute;left:0;width:160px;height:80px;border:5px solid ${YL};border-bottom:none;border-radius:80px 80px 0 0;opacity:0"></div><div class="fl" style="position:absolute;left:0;bottom:0;width:160px;height:0;background:${YL};border-radius:4px 4px 0 0"></div>`,(n,lt,t)=>{const k=.7*eo((t-b.t-.8)/1.6)+.3*eo((t-b.grow)/2.2);const h=MAX*k;n.querySelector('.fl').style.height=h+'px';const d=n.querySelector('.dm');d.style.bottom=h+'px';d.style.opacity=clamp((t-b.dome)/.4);});
 sfx(b.t+.8,'whoosh',.4);sfx(b.dome,'mark',.5);
 live(b.dome+.1,b.z,'left:1180px;top:430px;width:460px',`<div style="font:800 30px Inter;color:${YL}">KEPALA SEPERTI KUBAH</div>`);
 const T0=b.grow,D=2.2;for(let i=0;i<8;i++)sfx(T0+i*D/8,'tick',.4);sfx(T0+D,'beep',.6);
 live(T0,b.z,'left:1180px;top:520px;width:560px',`<div class="cv" style="font:900 96px Inter;color:${YL};line-height:1"></div><div style="font:800 30px Inter;color:#fff;margin-top:8px">HASTA</div>`,(n,lt,t)=>{n.querySelector('.cv').textContent='70–'+Math.round(70+30*eo((t-T0)/D));});
 live(b.m50,b.z,'left:1180px;top:700px;width:560px',`<div style="font:900 54px Inter;color:#fff">≈ 50 METER</div>`);sfx(b.m50,'impact',.5);
 stamp('RAKSASA','left:430px;top:500px;z-index:4',b.giant,b.z,OR);sfx(b.giant,'impact',.8);punch(b.giant,b.giant+1,1050,600,1.06);}
// ---------- garis angin bergerak
function streaks(t0,t1,n=16,op=.55){let h='';for(let i=0;i<n;i++){const y=380+((i*97)%460),w=180+(i*53)%260;h+=`<div class="sk" data-o="${(i*331)%2400}" data-s="${1300+(i*137)%900}" style="position:absolute;left:0;top:${y}px;width:${w}px;height:${3+(i%3)*2}px;border-radius:3px;background:${i%3?'#fff':BL};opacity:${op}"></div>`;}
 return live(t0,t1,'left:0;top:0;width:1920px;height:1080px',h,(n,lt,t)=>{n.querySelectorAll('.sk').forEach(e=>{const x=((t*+e.dataset.s+ +e.dataset.o)%2400)-300;e.style.transform=`translateX(${x}px)`;});},'');}
function windBeat(b){frame(b.head,b.t,b.z);streaks(b.t+.1,b.z);sfx(b.t+.2,'whoosh',.8);sfx(b.t+2.5,'whoosh',.6);
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:260px;top:420px;width:1400px;text-align:center;font-size:110px;color:'+YL),b.arAt,b.arDur||1.6,{t1:b.z}));
 (b.lines||[]).forEach(l=>{lineAt(l[0],l[1],b.z,`left:260px;top:${l[2]}px;width:1400px`,{fs:l[3]||48,color:l[4]||W});sfx(l[1],'mark',.4);});
 if(b.fly){const f=b.fly;const n=node('🐪',"left:0;top:600px;font-size:130px;line-height:1;font-family:'Noto Color Emoji'",'');item(f,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);const x=-200+lt*700,y=-Math.sin(lt*1.7)*70;n.style.transform=`translate(${x}px,${y}px) rotate(${lt*40}deg)`;});sfx(f,'whoosh',.8);}
 punch(b.t+.4,b.t+1.6,960,520,1.05);}
// ---------- rumah dihantam angin
function houseBeat(b){frame(b.head,b.t,b.z);lineAt('MEREKA MASUK KE RUMAH',b.t+.3,b.z,'left:300px;top:340px;width:1320px',{fs:48,color:W});
 quiet(()=>sv(b.t+.1,b.z,lineSvg(260,800,1660,800,'#fff',4,.1),fullW,1920,1080,.6));
 [0,1,2,3,4].forEach(i=>{const x=330+i*260;live(b.t+.3+i*.15,b.z,`left:${x}px;top:560px;width:220px;height:240px;transform-origin:50% 100%`,`<svg width="220" height="240"><path d="M20 110 L110 20 L200 110" fill="none" stroke="${YL}" stroke-width="5"/><rect x="40" y="110" width="140" height="125" fill="none" stroke="#fff" stroke-width="5"/><rect x="92" y="170" width="36" height="65" fill="none" stroke="${YL}" stroke-width="4"/></svg>`,(n,lt,t)=>{const sh=clamp((t-b.hit)/.3),fall=eo((t-b.fall-i*.18)/.7);n.style.transform=`translateX(${Math.sin(t*38+i)*9*sh*(1-fall)}px) rotate(${fall*(i%2?78:-78)}deg)`;n.style.opacity*=1-.55*fall;});sfx(b.t+.3+i*.15,'click',.3);});
 streaks(b.hit,b.z,14,.6);sfx(b.hit,'whoosh',.9);lineAt('ANGIN MENGHANTAM RUMAH & MEREKA',b.hit+.2,b.z,'left:300px;top:905px;width:1320px',{fs:42,color:OR});
 for(let i=0;i<5;i++)sfx(b.fall+i*.18+.5,'impact',.45);stamp('BINASA SEMUANYA','left:620px;top:440px;z-index:4',b.dead,b.z,OR);sfx(b.dead,'impact',.9);punch(b.dead,b.dead+1.2,960,620,1.08);}
// ---------- 5 sebab (hadis angin)
function sinsBeat(b){frame(b.head,b.t,b.z);quiet(()=>arw(node(esc(b.ar),'left:260px;top:322px;width:1400px;text-align:center;font-size:48px;color:#fff'),b.arAt,b.arDur,{t1:b.z}));
 b.rows.forEach((r,i)=>{const y=420+i*92;live(r[2],b.z,`left:260px;top:${y}px;width:1400px;height:80px;border:3px solid ${OR};border-radius:12px;background:#000`,`<div style="position:absolute;left:22px;top:18px;font:900 34px Inter;color:${OR}">${i+1}</div><div class="id" style="position:absolute;left:80px;top:18px;font:800 34px Inter;color:#fff;opacity:0">${esc(r[1])}</div><div class="ar" style="position:absolute;right:26px;top:6px;font-size:44px;color:${YL};direction:rtl">${r[0]}</div>`,(n,lt,t)=>{n.querySelector('.id').style.opacity=clamp((t-r[3])/.3);n.style.borderColor=t>=r[3]?OR:'#fff';});sfx(r[2],'mark',.45);sfx(r[3],'click',.5);});
 if(b.warn)lineAt(b.warn[0],b.warn[1],b.z,'left:300px;top:895px;width:1320px',{fs:32,color:OR,weight:800});}
// ---------- 4 rukun (grid 2×2)
function grid4Beat(b){frame(b.head,b.t,b.z);b.cells.forEach((c,i)=>{const x=i%2?985:255,y=i<2?350:610;
 const n=node(`<div style="${WR}"><div style="font:700 22px 'DejaVu Sans Mono';color:${i%2?YL:'#fff'};letter-spacing:.12em;margin-bottom:22px">RUKUN ${i+1}</div><div class="ar" style="font-size:54px;color:${YL};line-height:1.5;margin-bottom:6px">${c[0]}</div><div style="font:800 30px Inter;color:#fff">${esc(c[1])}</div></div>`,`left:${x}px;top:${y}px;width:680px;height:225px;border:3px solid ${i%2?YL:'#fff'};border-radius:14px;background:#000`,'dimmable');show(n,c[2],'scale',b.z,.4);sfx(c[2],'impact',.45);});}
// ---------- kolom pelacak 3 (yang diriyakan / tujuan riya’)
function colsBeat(b){frame(b.head,b.t,b.z);const X=[230,735,1240];
 b.cols.forEach((c,i)=>{live(b.t+.1,b.z,`left:${X[i]}px;top:345px;width:450px;height:150px;border:3px solid ${i===b.act?YL:(i<b.act?GR:'#fff')};border-radius:14px`,`<div class="bx" style="${WR}"><div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em">${i+1} / 3</div><div style="font:900 40px Inter;line-height:1.1">${esc(c[0])}</div>${c[1]?`<div class="ar" style="font-size:34px">${c[1]}</div>`:''}</div>`,(n,lt)=>{const on=i===b.act&&lt>.3,done=i<b.act;n.style.background=on?(b.neg?OR:YL):'#000';n.querySelector('.bx').style.color=on?'#000':done?GR:'#fff';n.style.transform=on?`scale(${1+.05*Math.sin(Math.min(1,(lt-.3)/.3)*Math.PI)})`:'';});});
 sfx(b.t+.4,'impact',.5);
 b.ex.forEach((e,j)=>{const n=node(`<div style="font:800 ${e[0].length>34?28:34}px Inter;color:#fff;line-height:1.2">${esc(e[0])}</div>`,`left:${X[b.act]}px;top:${530+j*(b.exH||88)}px;width:450px;padding:12px 16px;border-left:6px solid ${b.neg?OR:YL};background:#000`,'dimmable');show(n,e[1],'up',b.z,.35);sfx(e[1],'click',.45);});}
// ---------- meter riya’: ALLAH vs MANUSIA
function ratioBeat(b){frame(b.head,b.t,b.z);const X=[420,760,1100,1440],n0=b.n;
 quiet(()=>sv(b.t+.1,b.z,lineSvg(380,420,1480,420,'#fff',3,.1),fullW,1920,1080,.6));
 X.forEach((x,i)=>{live(b.t+.1,b.z,`left:${x-26}px;top:394px;width:52px;height:52px`,`<div style="width:52px;height:52px;border-radius:50%;border:4px solid #fff;background:#000;font:900 26px Inter;display:flex;align-items:center;justify-content:center"></div>`,(n,lt)=>{const d=n.firstChild,on=i===n0-1,done=i<n0-1;d.style.background=on?YL:done?GR:'#000';d.style.borderColor=on?YL:done?GR:'#fff';d.style.color='#000';d.textContent=i+1;d.style.transform=on?`scale(${1.15+.1*Math.sin(lt*5)})`:'';});});
 live(b.t+.1,b.z,'left:300px;top:340px;width:1320px;text-align:center',`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.14em;color:#fff">DARJAT ${n0} DARI 4</div>`);
 const P0=b.from??b.pct;live(b.t+.2,b.z,'left:260px;top:490px;width:1400px;height:76px;border:3px solid #fff;border-radius:12px;overflow:hidden;background:'+OR,`<div class="al" style="position:absolute;left:0;top:0;height:100%;background:${YL}"></div>`,(n,lt,t)=>{const p=P0+(b.pct-P0)*eo((t-b.t-.6)/.9);n.querySelector('.al').style.width=p+'%';});
 live(b.t+.3,b.z,'left:260px;top:585px;width:1400px',`<div style="display:flex;justify-content:space-between"><span class="a" style="font:900 34px Inter;color:${YL}"></span><span class="m" style="font:900 34px Inter;color:${OR}"></span></div>`,(n,lt,t)=>{const p=Math.round(P0+(b.pct-P0)*eo((t-b.t-.6)/.9));n.querySelector('.a').textContent='KARENA ALLAH · '+p+'%';n.querySelector('.m').textContent='KARENA MANUSIA · '+(100-p)+'%';});
 sfx(b.t+.6,'whoosh',.5);sfx(b.t+1.5,'impact',.5);
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:260px;top:660px;width:1400px;text-align:center;font-size:52px;color:#fff'),b.arAt,b.arDur,{t1:b.z}));
 (b.lbls||[]).forEach(l=>{lineAt(l[0],b.t+l[1],b.z,`left:260px;top:${l[2]||790}px;width:1400px`,{fs:40,color:l[3]||YL});sfx(b.t+l[1],'mark',.45);});}
// ---------- piramida ikhlas
function ikhlasBeat(b){frame(b.head,b.t,b.z);b.rows.forEach((r,i)=>{const w=[780,1000,1240][i],x=960-w/2,y=355+i*175,hi=i===0;
 const n=node(`<div style="display:flex;align-items:center;justify-content:space-between;height:100%;padding:0 34px"><span style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${hi?'#000':YL}">DARJAT ${i+1}</span><span style="font:900 44px Inter;color:${hi?'#000':'#fff'}">${esc(r[0])}</span><span class="ar" style="font-size:46px;color:${hi?'#000':YL}">${r[1]}</span></div>`,`left:${x}px;top:${y}px;width:${w}px;height:150px;border:3px solid ${YL};border-radius:14px;background:${hi?YL:'#000'}`,'dimmable');show(n,r[2],'up',b.z,.45);sfx(r[2],'impact',.5);});
 if(b.top)lineAt(b.top,b.t+.2,b.z,'left:300px;top:880px;width:1320px',{fs:32,color:W,weight:700});}
// ---------- override sumber Ep39
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'الريح العقيم · المنافقين · الرياء',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Dzamm al-Malahi','ذم الملاهي'],['Tuhfat al-Ahwadzi','تحفة الأحوذي'],['Tafsir ats-Tsa‘labi','الثعلبي'],['Syarh al-Misykat','الطيبي'],['Nadhratun Na‘im','نضرة النعيم']],results:[
 {title:'Dzamm al-Malahi · Ibnu Abi ad-Dunya, hlm. 25',tag:'AR-RIH AL-‘AQIM',ar:'الرِّيحَ الْعَقِيمَ الَّتِي أَهْلَكَتْ عَادًا',sub:'Dinilai lemah: al-Albani, Dha‘if at-Targhib 1/574.'},
 {title:'Tuhfat al-Ahwadzi 7/48',tag:'HUD 15-16',ar:'الْمُنَافِقِينَ الَّذِينَ كَانُوا يَطْلُبُونَ بِغَزْوِهِمُ الْغَنَائِمَ',sub:'Ayat tentang munafik pencari harta rampasan.'},
 {title:'Tafsir ats-Tsa‘labi 12/391 · Ibnu Ishaq',tag:'NASAB HUD',ar:'هُودُ بْنُ شَالَخَ بْنِ أَرْفَخْشَذَ بْنِ سَامِ بْنِ نُوحٍ',sub:'Riwayat Ibnu Ishaq tentang nasab Nabi Hud.'},
 {title:'Nadhratun Na‘im 10/4554',tag:'DERAJAT RIYA’',ar:'لِلرِّيَاءِ أَرْبَعُ دَرَجَاتٍ',sub:'Empat derajat riya’ menurut niat pelakunya.'}
 ],det:{title:'RINCIAN SUMBER',ar:'الرِّيَاءُ · الْإِخْلَاصُ',rows:[
 ['01 · ANGIN','Ibnu Abi ad-Dunya: khamar, riba, qainat, sutera, putus rahim; sanad lemah.'],
 ['02 · MUNAFIK','Hud 15-16 tentang munafik yang ikut perang demi ghanimah.'],
 ['03 · NASAB','Ibnu Ishaq: Hud bin Syalakh bin Arfakhsyadz bin Sam bin Nuh.'],
 ['04 · RIYA’','Al-Muhasibi: menghendaki manusia dengan ketaatan kepada Allah.'],
 ['05 · DERAJAT','Empat derajat riya’ menurut niat pelakunya (dari al-Ghazali).']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
