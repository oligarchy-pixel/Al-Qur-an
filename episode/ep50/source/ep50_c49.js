// ===== EP50 · komponen baru: syarat nabi, wahyu → nabi/rasul, lingkaran nabi ⊃ rasul, 25 nama rasul, rantai kenabian & cap penutup, ragam ujian, mahkamah hujah, khazanah ilmu, empat yang berpahala, adab bertanya & menjawab — tanpa figur manusia =====
// ---------- syarat seorang nabi (5 slot, satu aktif)
const CRIT=[['INSAN','إِنْسَانٌ','MANUSIA','bukan jin, bukan malaikat'],['DZAKAR','ذَكَرٌ','LAKI-LAKI','menurut majoriti ulama'],['HURR','حُرٌّ','MERDEKA','bukan hamba sahaya'],['SALIM','سَلِيمٌ','SELAMAT','daripada tabiat yang buruk'],['NASAB','نَسَبٌ','ORANG TUA BAIK','selamat daripada kehinaan']];
function criteriaBeat(b){frame(b.head,b.t,b.z);const cur=b.n-1;
 CRIT.forEach((c,i)=>{const done=i<cur,on=i===cur,y=350+i*104;live(b.t+.1+i*.04,b.z,`left:220px;top:${y}px;width:520px;height:86px;border:${on?4:3}px solid ${on?YL:done?GR:'rgba(255,255,255,.3)'};border-radius:14px;background:${on?YL:'#000'}`,`<div style="position:absolute;left:22px;top:24px;font:700 20px 'DejaVu Sans Mono';color:${on?'#000':done?GR:'#fff'}">0${i+1}${done?' ✓':''}</div><div style="position:absolute;left:90px;top:18px;font:900 34px Inter;color:${on?'#000':'#fff'}">${c[2]}</div><div class="ar" style="position:absolute;right:22px;top:6px;font-size:40px;color:${on?'#000':YL}">${c[1]}</div>`,(n,lt)=>{n.style.opacity*=on||done?1:.45;if(on)n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*-24}px)`;});});
 const c=CRIT[cur];quiet(()=>arw(node(c[1],`left:860px;top:380px;width:840px;text-align:center;font-size:150px;line-height:1.4;color:${YL}`),b.t+.4,.8,{t1:b.z}));sfx(b.t+.4,'impact',.55);
 lineAt(c[2],b.t+.9,b.z,'left:860px;top:640px;width:840px',{fs:64,color:'#fff'});lineAt(b.sub||c[3],b.t+1.3,b.z,'left:860px;top:730px;width:840px',{fs:32,color:GR,weight:700});
 (b.notes||[]).forEach(([s,at,col])=>lineAt(s,at,b.z,'left:860px;top:800px;width:840px',{fs:30,color:col||YL}));}
// ---------- wahyu turun → nabi; diperintah menyampaikan → nabi & rasul
function missionBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="bm" d="M560 330 L560 560" stroke="${YL}" stroke-width="10" stroke-dasharray="6 14" stroke-linecap="round"/><text x="560" y="350" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="${YL}" class="wl">WAHYU · SYARIAT</text></svg>`,(n,lt)=>{const k=eo(clamp(lt/.8));n.querySelector('.bm').setAttribute('d',`M560 380 L560 ${380+180*k}`);n.querySelector('.bm').setAttribute('stroke-dashoffset',-lt*40);});sfx(b.t+.2,'whoosh',.5);
 live(b.t+.6,b.z,'left:440px;top:560px;width:240px;height:240px;border-radius:50%;border:6px solid #fff;background:#000;text-align:center',`<div style="font:900 52px Inter;color:#fff;margin-top:82px">NABI</div>`,(n,lt,t)=>{n.style.borderColor=t>=b.rasulAt?YL:'#fff';n.style.transform=`scale(${.8+.2*eo(lt/.35)})`;});sfx(b.t+.6,'impact',.55);
 lineAt('Diamalkan untuk dirinya',b.selfAt,b.z,'left:330px;top:830px;width:460px',{fs:30,color:'#fff',align:'center'});
 if(b.notAt)live(b.notAt,b.z,'left:820px;top:600px;width:900px',`<div style="font:900 40px Inter;color:${OR}">✕ BELUM DIPERINTAH MENYAMPAIKAN</div>`,(n,lt,t)=>{n.style.opacity*=t>=b.cmdAt?0:1;});
 if(b.cmdAt){quiet(()=>sv(b.cmdAt,b.z,`<path d="M690 680 H1180" stroke="${GR}" stroke-width="8" data-d="490"/><path d="M1160 660 L1190 680 L1160 700" fill="none" stroke="${GR}" stroke-width="8"/>`,fullW,1920,1080,.6));sfx(b.cmdAt,'draw',.55);lineAt('DIPERINTAH MENYAMPAIKAN',b.cmdAt+.2,b.z,'left:690px;top:600px;width:520px',{fs:30,color:GR,align:'center'});
  live(b.cmdAt+.5,b.z,'left:1220px;top:560px;width:460px;height:240px',`<svg width="460" height="240">${Array.from({length:24},(_,i)=>`<circle cx="${40+(i%8)*55}" cy="${50+Math.floor(i/8)*70}" r="16" fill="#fff" opacity=".85"/>`).join('')}</svg>`,(n,lt)=>{n.querySelectorAll('circle').forEach((c,i)=>c.setAttribute('opacity',clamp((lt-i*.04)/.3)*.9));});lineAt('UMAT MANUSIA',b.cmdAt+.8,b.z,'left:1220px;top:820px;width:460px',{fs:30,color:'#fff',align:'center'});}
 if(b.rasulAt){live(b.rasulAt,b.z,'left:330px;top:880px;width:1260px;text-align:center',`<div style="display:inline-block;font:900 46px Inter;color:#000;background:${YL};padding:6px 26px">NABI SEKALIGUS RASUL</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.3)})`;});sfx(b.rasulAt,'stamp',.7);}}
// ---------- lingkaran: semua rasul adalah nabi
function vennBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>sv(b.t+.2,b.z,`<circle cx="760" cy="620" r="250" fill="none" stroke="#fff" stroke-width="6" data-d="1580"/>`,fullW,1920,1080,.9));
 lineAt('NABI',b.t+.5,b.z,'left:560px;top:420px;width:400px',{fs:48,color:'#fff',align:'center'});
 live(b.innerAt,b.z,'left:640px;top:560px;width:240px;height:240px;border-radius:50%;background:'+YL+';text-align:center',`<div style="font:900 44px Inter;color:#000;margin-top:90px">RASUL</div>`,(n,lt)=>{n.style.transform=`scale(${.3+.7*eo(clamp(lt/.5))})`;});sfx(b.innerAt,'impact',.6);
 lineAt('Setiap Rasul pasti nabi',b.innerAt+.4,b.z,'left:1080px;top:520px;width:640px',{fs:40,color:YL,align:'left'});
 if(b.notAt)lineAt('Tidak setiap nabi menjadi Rasul',b.notAt,b.z,'left:1080px;top:640px;width:640px',{fs:40,color:'#fff',align:'left'});}
// ---------- 25 nama rasul yang wajib diketahui
const R25=['ADAM','IDRIS','NUH','HUD','SHALIH','IBRAHIM','LUTH','ISMA‘IL','ISHAQ','YA‘QUB','YUSUF','AYYUB','SYU‘AIB','MUSA','HARUN','DZULKIFLI','DAWUD','SULAIMAN','ILYAS','ILYASA‘','YUNUS','ZAKARIYA','YAHYA','‘ISA','MUHAMMAD ﷺ'];
function grid25Beat(b){frame(b.head,b.t,b.z);
 R25.forEach((s,i)=>{const col=i%5,row=Math.floor(i/5),at=b.at+i*(b.step||.16),last=i===24;live(at,b.z,`left:${250+col*290}px;top:${340+row*92}px;width:270px;height:76px;border:3px solid ${last?YL:'rgba(255,255,255,.5)'};border-radius:12px;background:${last?YL:'#000'};text-align:center`,`<div style="font:700 15px 'DejaVu Sans Mono';color:${last?'#000':GR};margin-top:6px">${String(i+1).padStart(2,'0')}</div><div style="font:900 ${s.length>9?22:26}px Inter;color:${last?'#000':'#fff'};margin-top:2px">${s}</div>`,(n,lt)=>{n.style.transform=`scale(${.7+.3*eo(clamp(lt/.25))})`;});});
 sfx(b.at,'tick',.4);sfx(b.at+24*(b.step||.16),'impact',.55);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:820px;width:1320px',{fs:36,color:YL});}
// ---------- rantai kenabian & cap penutup
function khatamBeat(b){frame(b.head,b.t,b.z);
 const N=11;for(let i=0;i<N;i++){live(b.t+.3+i*.12,b.z,`left:${200+i*112}px;top:560px;width:80px;height:80px`,`<div style="width:64px;height:64px;margin:8px;border-radius:50%;border:5px solid #fff"></div>`);}
 quiet(()=>sv(b.t+.3,b.z,`<path d="M240 600 H1450" stroke="#fff" stroke-width="3" opacity=".4" data-d="1210"/>`,fullW,1920,1080,1.4));sfx(b.t+.3,'tick',.4);
 lineAt('NABI ADAM AS',b.t+.6,b.z,'left:130px;top:670px;width:220px',{fs:24,color:'#fff',align:'center'});
 live(b.sealAt,b.z,'left:1440px;top:470px;width:260px;height:260px;border-radius:50%;border:8px solid '+YL+';background:#000;text-align:center',`<div class="ar" style="font-size:56px;color:${YL};margin-top:46px;line-height:1.3">خَاتَمُ<br>النَّبِيِّينَ</div>`,(n,lt)=>{const k=clamp(lt/.35);n.style.transform=`scale(${1.6-.6*eo(k)}) rotate(${(1-k)*-12}deg)`;});sfx(b.sealAt,'stamp',.8);
 lineAt('BAGINDA MUHAMMAD ﷺ',b.sealAt+.4,b.z,'left:1370px;top:750px;width:400px',{fs:30,color:YL,align:'center'});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:860px;width:1320px',{fs:36,color:'#fff'});}
// ---------- ragam ujian para nabi
const TRI={poor:c=>`<svg width="120" height="110" viewBox="0 0 120 110"><path d="M20 40 Q60 20 100 40 L92 100 H28 Z" fill="none" stroke="${c}" stroke-width="5"/><path d="M40 60 H80" stroke="${c}" stroke-width="4" stroke-dasharray="6 8"/></svg>`,
 rich:c=>ICO.gem(c),king:c=>`<div style="padding-top:20px">${CROWN(c).replace('width="90" height="60"','width="135" height="90"')}</div>`,home:c=>ICO.house(c)};
function trialsBeat(b){frame(b.head,b.t,b.z);
 b.items.forEach(([s,at,ic,sub],i)=>{const x=210+i*385;live(at,b.z,`left:${x}px;top:420px;width:350px;height:380px;border:4px solid ${[YL,GR,BL,OR][i]};border-radius:20px;background:#000;text-align:center`,`<div style="height:180px;display:flex;align-items:flex-end;justify-content:center">${TRI[ic]([YL,GR,BL,OR][i])}</div><div style="font:900 34px Inter;color:#fff;margin-top:24px;line-height:1.1;padding:0 10px">${esc(s)}</div><div style="font:700 22px Inter;color:#fff;opacity:.75;margin-top:10px">${esc(sub||'')}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*30}px)`;});sfx(at,'impact',.5);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:850px;width:1320px',{fs:34,color:YL});}
// ---------- mahkamah hujah di akhirat (alasan ↔ hujah)
function courtBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:860px;top:400px;width:200px;height:200px;text-align:center',`<svg width="200" height="180" viewBox="0 0 200 180"><path d="M100 20 V160 M60 165 H140 M30 50 H170" stroke="#fff" stroke-width="6"/><path class="pl" d="M30 50 L10 100 H50 Z" fill="none" stroke="${OR}" stroke-width="5"/><path class="pr" d="M170 50 L150 100 H190 Z" fill="none" stroke="${GR}" stroke-width="5"/></svg>`,(n,lt,t)=>{const tilt=t>=b.replyAt?eio(clamp((t-b.replyAt)/.6)):0;n.firstChild.style.transform=`rotate(${-8*tilt}deg)`;});
 if(b.q)lineAt(b.q[0],b.q[1],b.z,'left:300px;top:340px;width:1320px',{fs:32,color:'#fff',weight:700});
 live(b.excAt,b.z,'left:200px;top:640px;width:700px;min-height:160px;border:4px solid '+OR+';border-radius:18px;background:#000;padding:20px 26px;box-sizing:border-box',`<div style="font:700 20px 'DejaVu Sans Mono';color:${OR};letter-spacing:.12em">ALASAN HAMBA</div><div style="font:800 34px Inter;color:#fff;margin-top:10px;line-height:1.2">${esc(b.exc)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.35))*-30}px)`;});sfx(b.excAt,'click',.5);
 live(b.replyAt,b.z,'left:1020px;top:640px;width:700px;min-height:160px;border:4px solid '+GR+';border-radius:18px;background:#000;padding:20px 26px;box-sizing:border-box',`<div style="font:700 20px 'DejaVu Sans Mono';color:${GR};letter-spacing:.12em">HUJAH · ${esc(b.who)}</div><div style="font:800 34px Inter;color:#fff;margin-top:10px;line-height:1.2">${esc(b.reply)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.35))*30}px)`;});sfx(b.replyAt,'impact',.55);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:850px;width:1320px',{fs:32,color:YL});}
// ---------- khazanah ilmu & kuncinya
function vaultBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:330px;top:400px;width:520px;height:440px',`<svg width="520" height="440" viewBox="0 0 520 440"><rect x="20" y="20" width="480" height="400" rx="20" fill="none" stroke="${YL}" stroke-width="8"/><g class="dr"><rect x="60" y="60" width="400" height="320" rx="14" fill="#000" stroke="#fff" stroke-width="6"/><circle cx="260" cy="220" r="70" fill="none" stroke="#fff" stroke-width="6"/><path d="M260 150 V290 M190 220 H330 M210 170 L310 270 M310 170 L210 270" stroke="#fff" stroke-width="4"/></g><g class="bk" opacity="0">${[0,1,2,3,4].map(i=>`<rect x="${110+i*62}" y="${150+(i%2)*14}" width="46" height="${170-(i%2)*14}" rx="5" fill="none" stroke="${GR}" stroke-width="5"/>`).join('')}</g></svg>`,(n,lt,t)=>{const o=clamp((t-b.openAt)/.7);const d=n.querySelector('.dr');d.style.transformOrigin='60px 220px';d.style.transform=`perspective(800px) rotateY(${-80*eio(o)}deg)`;n.querySelector('.bk').setAttribute('opacity',o);});
 lineAt('KHAZANAH ILMU',b.t+.6,b.z,'left:330px;top:860px;width:520px',{fs:34,color:'#fff',align:'center'});
 live(b.keyAt,b.z,'left:980px;top:520px;width:620px;height:200px',`<svg width="620" height="200"><circle cx="90" cy="100" r="60" fill="none" stroke="${YL}" stroke-width="10"/><path d="M150 100 H560 M480 100 V150 M540 100 V140" stroke="${YL}" stroke-width="10"/></svg>`,(n,lt,t)=>{const k=eo(clamp(lt/.6));n.style.transform=`translateX(${(1-k)*120}px)`;});sfx(b.keyAt,'whoosh',.5);
 lineAt('KUNCINYA: BERTANYA',b.keyAt+.3,b.z,'left:980px;top:740px;width:620px',{fs:46,color:YL,align:'center'});sfx(b.openAt,'impact',.6);
 if(b.ar)quiet(()=>arw(node(esc(b.ar[0]),'left:900px;top:400px;width:800px;text-align:center;font-size:46px;color:#fff;line-height:1.5'),b.ar[1],1.6,{t1:b.z}));}
// ---------- empat golongan yang mendapat pahala
function fourBeat(b){frame(b.head,b.t,b.z);
 b.items.forEach(([lab,ar,at,sub],i)=>{const x=210+i*385;live(at,b.z,`left:${x}px;top:420px;width:350px;height:330px;border:4px solid ${[YL,GR,BL,OR][i]};border-radius:20px;background:#000;text-align:center`,`<div style="font:700 20px 'DejaVu Sans Mono';color:${[YL,GR,BL,OR][i]};margin-top:22px">0${i+1}</div><div class="ar" style="font-size:52px;color:${[YL,GR,BL,OR][i]};line-height:1.6;margin-top:6px">${ar}</div><div style="font:900 32px Inter;color:#fff;line-height:1.1;padding:0 12px">${esc(lab)}</div><div style="font:700 22px Inter;color:#fff;opacity:.75;margin-top:8px;padding:0 12px">${esc(sub)}</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.3)})`;});sfx(at,'mark',.5);});
 if(b.foot){live(b.foot[1],b.z,'left:660px;top:800px;width:600px;height:76px;background:'+YL+';border-radius:12px;text-align:center',`<div style="font:900 36px Inter;color:#000;line-height:76px">${esc(b.foot[0])}</div>`);sfx(b.foot[1],'stamp',.6);}}
// ---------- adab bertanya / adab menjawab (daftar bernomor, satu aktif)
const ADAB={ask:['KENALI DAHULU: ALIM ATAU TIDAK','HORMATI ORANG YANG DITANYA','PERBAGUS & PERJELAS PERTANYAAN','JANGAN KETIKA IA SIBUK / BERJALAN','JANGAN KETIKA IA BERDUKA','JANGAN MENGADU PENDAPAT ORANG'],
 ans:['FAHAMI DAHULU PERTANYAAN','JELASKAN SEJELAS-JELASNYA','SABAR MEMAHAMKAN','BERANI BERKATA “LA ADRI”','HANYA MUJTAHID BERIJTIHAD','SERTAKAN DALIL']};
function adabBeat(b){frame(b.head,b.t,b.z);const L=ADAB[b.side],cur=b.n-1,col=b.side==='ask'?YL:GR;
 live(b.t+.1,b.z,'left:220px;top:340px;width:600px',`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.14em;color:${col}">${b.side==='ask'?'◆ ADAB ORANG YANG BERTANYA':'◆ ADAB ORANG YANG DITANYA'}</div>`);
 L.forEach((s,i)=>{const done=i<cur,on=i===cur,y=390+i*78;live(b.t+.15+i*.04,b.z,`left:220px;top:${y}px;width:640px;height:64px;border-left:${on?10:5}px solid ${on?col:done?'#fff':'rgba(255,255,255,.25)'};padding-left:18px;box-sizing:border-box`,`<div style="font:${on?900:700} ${on?28:24}px Inter;color:${on?col:'#fff'};line-height:64px">${i+1}. ${esc(s)}</div>`,(n,lt)=>{n.style.opacity*=on?1:done?.8:.35;});});
 live(b.t+.4,b.z,'left:930px;top:400px;width:780px;height:420px;border:4px solid '+col+';border-radius:22px;background:#000;text-align:center',`<div style="font:900 120px Inter;color:${col};margin-top:30px;line-height:1">${b.n}</div><div style="font:900 44px Inter;color:#fff;margin-top:24px;line-height:1.15;padding:0 30px">${esc(L[cur])}</div>${b.ar?`<div class="ar" style="font-size:44px;color:${col};margin-top:18px">${b.ar}</div>`:''}`,(n,lt)=>{n.style.transform=`scale(${.9+.1*eo(lt/.3)})`;});sfx(b.t+.4,'impact',.55);
 (b.notes||[]).forEach(([s,at,c2])=>lineAt(s,at,b.z,'left:930px;top:850px;width:780px',{fs:30,color:c2||'#fff',align:'center'}));}
// ---------- override sumber Ep50
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'النبي إنسان حر ذكر · مائة ألف وأربعة وعشرون ألفا · يحتج على الأغنياء بسليمان · العلم خزائن',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['al-Iqna‘ · asy-Syirbini','الإقناع'],['Musnad Ahmad','أحمد'],['al-Bidayah wan-Nihayah','ابن كثير'],['al-Mughni · al-‘Iraqi','العراقي'],['Shahih al-Bukhari','البخاري']],results:[
 {title:'al-Iqna‘ 1/10 · al-Khathib asy-Syirbini',tag:'DEFINISI',ar:'وَالنَّبِيُّ إِنْسَانٌ حُرٌّ ذَكَرٌ مِنْ بَنِي آدَمَ سَلِيمٌ عَنْ مُنَفِّرٍ طَبْعًا … أُوحِيَ إِلَيْهِ بِشَرْعٍ',sub:'Juga dalam Hasyiah al-Bujairimi 1/40.'},
 {title:'Musnad Ahmad · Abu Dzar al-Ghifari',tag:'DIPERSELISIHKAN',ar:'مِائَةُ أَلْفٍ وَأَرْبَعَةٌ وَعِشْرُونَ أَلْفًا، الرُّسُلُ مِنْ ذَلِكَ ثَلَاثُمِائَةٍ وَثَلَاثَةَ عَشَرَ',sub:'Ada riwayat “315”; banyak ulama memilih tidak memastikan bilangan.'},
 {title:'al-Bidayah wan-Nihayah · Ibnu Katsir (dari Mujahid)',tag:'ATSAR',ar:'إِنَّ اللَّهَ يَحْتَجُّ يَوْمَ الْقِيَامَةِ بِسُلَيْمَانَ عَلَى الْأَغْنِيَاءِ … وَبِأَيُّوبَ عَلَى أَهْلِ الْبَلَاءِ',sub:'Perkataan tabi‘in, bukan hadis marfu‘.'},
 {title:'al-Mughni ‘an Haml al-Asfar · al-‘Iraqi',tag:'SANAD LEMAH',ar:'الْعِلْمُ خَزَائِنُ مَفَاتِيحُهَا السُّؤَالُ … فَإِنَّهُ يُؤْجَرُ فِيهِ أَرْبَعَةٌ',sub:'HR. Abu Nu‘aim dari ‘Ali; sanadnya lemah.'}
 ],det:{title:'RINCIAN SUMBER',ar:'الْأَنْبِيَاءُ · أَدَبُ السُّؤَالِ',rows:[
 ['01 · DEFINISI','Syarat nabi: kitab fiqh Syafi‘i (asy-Syirbini, al-Bujairimi).'],
 ['02 · BILANGAN','124.000 nabi / 313 rasul: riwayat Abu Dzar, diperselisihkan.'],
 ['03 · 25 RASUL','Nama-nama yang disebut dalam Al-Qur’an wajib diketahui.'],
 ['04 · PENUTUP','QS 33:40 & “wa ana khatamun nabiyyin”: al-Bukhari & Muslim.'],
 ['05 · SESAT','“Fadhallu wa adhallu”: HR. al-Bukhari & Muslim, shahih.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
