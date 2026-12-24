// ===== EP51 · komponen baru: gelombang bacaan (audio asli), tiang kemuliaan, kartu nama/makna, buaian & perisai, arah timur, tabir, titian shirath, kait neraka, doa "sallim", kecepatan melintas, masjid sebagai rumah, tujuh pos pertanyaan — tanpa figur manusia =====
// ---------- gelombang bacaan (dari amplitudo rekaman asli)
function tilawahBeat(b){frame(b.head,b.t,b.z);
 const NB=72;live(b.t+.15,b.z,`left:260px;top:${b.ar?360:430}px;width:1400px;height:200px`,`<svg width="1400" height="200">${Array.from({length:NB},(_,i)=>`<rect x="${i*19.4+4}" width="11" rx="5" fill="${i===NB/2?YL:'#fff'}"/>`).join('')}</svg>`,(n,lt,t)=>{n.querySelectorAll('rect').forEach((r,i)=>{const k=Math.floor((t+(i-NB/2)*.1)*10),v=(i<=NB/2?(WAVE[k]||0):(WAVE[k]||0)*.35);const h=8+170*v;r.setAttribute('y',100-h/2);r.setAttribute('height',h);r.setAttribute('opacity',i<=NB/2?1:.45);});});
 live(b.t+.3,b.z,`left:260px;top:${b.ar?300:370}px;width:1400px;text-align:center`,`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.16em;color:${YL}">● ${esc(b.lbl||'BACAAN')}</div>`);
 if(b.ar)quiet(()=>arw(node(esc(b.ar),`left:260px;top:600px;width:1400px;text-align:center;font-size:${b.fs||46}px;line-height:1.6;color:#fff`),b.t+(b.arAt||.8),b.arDur||3,{t1:b.z}));
 if(b.tr)lineAt(b.tr,b.t+(b.trAt||2),b.z,`left:300px;top:${b.ar?820:680}px;width:1320px`,{fs:32,color:YL,weight:700});
 if(b.ref)chip(b.ref,b.t+1,`left:${960-b.ref.length*7}px;top:${b.ar?900:780}px`,b.z,'#b8913f');sfx(b.t+.15,'paper',.4);}
// ---------- tiang kemuliaan
function pillarsBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 b.cols.forEach(([s,at,h],i)=>{live(at,b.z,`left:${430+i*380}px;top:${800-h}px;width:300px;height:${h}px;border:4px solid ${YL};border-bottom:none;border-radius:16px 16px 0 0;background:${i===b.cols.length-1?YL:'#000'};text-align:center`,`<div style="font:900 36px Inter;color:${i===b.cols.length-1?'#000':'#fff'};margin-top:24px;line-height:1.1">${s}</div>`,(n,lt)=>{const k=eo(clamp(lt/.5));n.style.clipPath=`inset(${(1-k)*100}% 0 0 0)`;});sfx(at,'impact',.5);});
 quiet(()=>sv(b.t+.2,b.z,`<path d="M360 800 H1560" stroke="#fff" stroke-width="5" data-d="1200"/>`,fullW,1920,1080,.6));
 (b.tags||[]).forEach(([s,at],i)=>{chip(s,at,`left:${560+i*480}px;top:840px`,b.z,i?BL:GR);sfx(at,'mark',.5);});}
// ---------- kartu nama / makna (dengan mahkota opsional)
const CROWN=(c)=>`<svg width="90" height="60" viewBox="0 0 90 60"><path d="M8 52 L4 12 L26 32 L45 6 L64 32 L86 12 L82 52Z" fill="none" stroke="${c}" stroke-width="5"/></svg>`;
function cardsBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 const n=b.cards.length,w=n>2?460:560,gap=n>2?40:80,x0=960-(n*w+(n-1)*gap)/2;
 b.cards.forEach((c,i)=>{const [lab,ar,at,col,sub]=c,dim=!!c[5];live(at,b.z,`left:${x0+i*(w+gap)}px;top:410px;width:${w}px;height:330px;border:4px solid ${col||YL};border-radius:18px;background:#000;text-align:center`,`<div style="margin-top:24px">${b.crown?CROWN(col||YL):''}</div><div class="ar" style="font-size:${ar.length>18?34:44}px;line-height:1.6;color:${col||YL}">${ar}</div><div style="font:900 34px Inter;color:#fff;line-height:1.1;padding:0 14px">${lab}</div>${sub?`<div style="font:700 24px Inter;color:#fff;opacity:.8;margin-top:10px;padding:0 14px">${esc(sub)}</div>`:''}`,(nd,lt)=>{nd.style.transform=`translateY(${(1-eo(lt/.35))*30}px)`;nd.style.opacity*=dim?.45:1;});sfx(at,dim?'click':'impact',.5);});
 if(b.stamp){stamp(b.stamp[0],'left:760px;top:780px;z-index:4',b.stamp[1],b.z,b.stampCol||GR);sfx(b.stamp[1],'stamp',.7);}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:'+(b.stamp?880:800)+'px;width:1320px',{fs:34,color:YL});}
// ---------- buaian: sentuhan syaitan & dua yang dilindungi
const CRADLE=(c)=>`<svg width="120" height="90" viewBox="0 0 120 90"><path d="M10 30 Q60 90 110 30" fill="none" stroke="${c}" stroke-width="6"/><path d="M10 30 H110" stroke="${c}" stroke-width="5"/><path d="M30 80 Q60 96 90 80" fill="none" stroke="${c}" stroke-width="5"/></svg>`;
function cradleBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 for(let i=0;i<7;i++){const safe=i===5||i===6;live(b.t+.2+i*.06,b.z,`left:${260+i*200}px;top:470px;width:160px;height:200px;text-align:center`,`<div class="sp" style="font:900 44px Inter;color:${OR};height:56px"></div>${CRADLE('#fff')}`,(n,lt,t)=>{const hit=t>=b.hitAt&&!safe,sh=t>=b.safeAt&&safe;n.querySelector('.sp').textContent=hit?'⚡':'';n.querySelector('svg path').setAttribute('stroke',sh?GR:hit?OR:'#fff');n.style.transform=hit?`translateX(${Math.sin(t*40)*(t-b.hitAt<.6?4:0)}px)`:'';});}
 sfx(b.hitAt,'impact',.6);lineAt('DISENTUH SYAITAN · MENANGIS',b.hitAt+.2,b.z,'left:260px;top:700px;width:960px',{fs:30,color:OR,align:'left'});
 live(b.safeAt,b.z,'left:1250px;top:690px;width:420px;text-align:center',`<div style="font:900 30px Inter;color:${GR};line-height:1.2">🛡 MARYAM &amp;<br>NABI ‘ISA AS</div>`);sfx(b.safeAt,'stamp',.6);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:YL});}
// ---------- arah timur: Baitul Maqdis
function eastBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 quiet(()=>sv(b.t+.2,b.z,`<circle cx="700" cy="620" r="170" fill="none" stroke="#fff" stroke-width="4" data-d="1070"/>${['U','T','S','B'].map((s,i)=>{const a=-Math.PI/2+i*Math.PI/2;return `<text x="${700+Math.cos(a)*215}" y="${632+Math.sin(a)*215}" fill="${s==='T'?YL:'#fff'}" font-family="Inter" font-weight="900" font-size="34" text-anchor="middle">${s}</text>`;}).join('')}`,fullW,1920,1080,.8));
 live(b.t+.5,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="nd" d="M700 620 L700 480" stroke="${YL}" stroke-width="10" stroke-linecap="round"/><circle cx="700" cy="620" r="14" fill="${YL}"/></svg>`,(n,lt)=>{const a=-90+90*eio(clamp(lt/1.2)),r=a*Math.PI/180;n.querySelector('.nd').setAttribute('d',`M700 620 L${700+Math.cos(r)*140} ${620+Math.sin(r)*140}`);});sfx(b.t+.5,'whoosh',.5);
 live(b.lblAt,b.z,'left:1040px;top:500px;width:640px',`<div style="font:700 22px 'DejaVu Sans Mono';color:${YL};letter-spacing:.12em">مَكَانًا شَرْقِيًّا · SEBELAH TIMUR</div><div style="font:900 64px Inter;color:#fff;margin-top:14px">BAITUL MAQDIS</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.4))*40}px)`;});sfx(b.lblAt,'impact',.5);}
// ---------- tabir/dinding
function veilBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 live(b.t+.2,b.z,'left:360px;top:470px;width:320px;text-align:center',`<svg width="200" height="170"><path d="M20 80 L100 20 L180 80 V160 H20Z" fill="none" stroke="#fff" stroke-width="6"/><rect x="80" y="105" width="40" height="55" fill="none" stroke="#fff" stroke-width="5"/></svg><div style="font:900 32px Inter;color:#fff">KELUARGA</div>`);
 live(b.t+.4,b.z,'left:1240px;top:470px;width:320px;text-align:center',`<svg width="200" height="170"><path d="M40 160 V70 Q100 0 160 70 V160" fill="none" stroke="${GR}" stroke-width="6"/><path d="M70 160 V95 Q100 60 130 95 V160" fill="none" stroke="${GR}" stroke-width="4"/></svg><div style="font:900 32px Inter;color:#fff">TEMPAT IBADAH</div><div style="font:700 24px Inter;color:${GR}">Sayyidah Maryam</div>`);
 live(b.wallAt,b.z,'left:935px;top:420px;width:50px;height:360px',`<div style="width:50px;height:360px;background:${YL};border-radius:8px"></div>`,(n,lt)=>{n.style.clipPath=`inset(${(1-eo(clamp(lt/.6)))*100}% 0 0 0)`;});sfx(b.wallAt,'draw',.6);
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:300px;top:820px;width:1320px;text-align:center;font-size:50px;color:'+YL),b.wallAt+.6,1.6,{t1:b.z}));
 if(b.ref)chip(b.ref,b.wallAt+1,'left:840px;top:920px',b.z,'#b8913f');}
// ---------- titian shirath di atas Jahannam
function bridgeBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:'#fff'});
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${Array.from({length:12},(_,i)=>`<path class="fl" data-i="${i}" fill="none" stroke="${OR}" stroke-width="5"/>`).join('')}</svg>`,(n,lt,t)=>{n.querySelectorAll('.fl').forEach((p,i)=>{const y=820+i%3*50,ph=t*2+i;let d=`M200 ${y}`;for(let x=200;x<=1720;x+=40)d+=` L${x} ${y+Math.sin(x/60+ph)*12}`;p.setAttribute('d',d);p.setAttribute('opacity',.25+.2*(i%3));});});
 quiet(()=>sv(b.t+.3,b.z,`<path d="M200 600 H1720" stroke="#fff" stroke-width="5" data-d="1520"/><path d="M200 560 V640 M1720 560 V640" stroke="${GR}" stroke-width="8"/>`,fullW,1920,1080,1.2));
 lineAt('JAHANNAM',b.t+.8,b.z,'left:860px;top:940px;width:200px',{fs:28,color:OR,align:'center'});
 if(b.fallAt){live(b.t+.6,b.z,'left:0;top:0;width:40px;height:40px',`<div style="width:30px;height:30px;border-radius:50%;background:${YL};margin:5px"></div>`,(n,lt,t)=>{const u=clamp((t-b.t-.6)/(b.fallAt-b.t-.6)),x=200+u*700,f=Math.max(0,t-b.fallAt);n.style.transform=`translate(${x-20}px,${565+f*f*500}px)`;n.style.opacity*=f>1.2?0:1;});sfx(b.fallAt,'whoosh',.6);lineAt('TERGELINCIR → GUGUR',b.fallAt+.3,b.z,'left:1000px;top:660px;width:600px',{fs:36,color:OR,align:'left'});}
 if(b.hooksAt){live(b.hooksAt,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${Array.from({length:14},(_,i)=>{const x=290+i*105;return `<path d="M${x} 600 V650 Q${x} 680 ${x+22} 672" fill="none" stroke="${OR}" stroke-width="5"/><path d="M${x} 600 l-10 -22 M${x} 600 l10 -22" stroke="${OR}" stroke-width="4"/>`;}).join('')}</svg>`,(n,lt)=>{n.style.clipPath=`inset(0 ${(1-eo(clamp(lt/.8)))*100}% 0 0)`;});sfx(b.hooksAt,'draw',.6);lineAt('DURI-DURI & KAIT-KAIT',b.hooksAt+.4,b.z,'left:300px;top:470px;width:1320px',{fs:40,color:OR});}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:470px;width:1320px',{fs:36,color:YL});}
// ---------- "Allahumma sallim" ×3
function pleaBeat(b){frame(b.head,b.t,b.z);
 b.ar.forEach((at,i)=>{quiet(()=>arw(node('اللَّهُمَّ سَلِّمْ',`left:${280+i*460}px;top:400px;width:440px;text-align:center;font-size:66px;color:${YL}`),at,.7,{t1:b.z}));sfx(at,'mark',.45);});
 b.tr.forEach((at,i)=>{lineAt('Ya Allah, selamatkanlah',at,b.z,`left:${280+i*460}px;top:560px;width:440px`,{fs:34,color:'#fff',align:'center'});});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:720px;width:1320px',{fs:32,color:YL});}
// ---------- kecepatan melintas
function speedBeat(b){frame(b.head,b.t,b.z);
 b.rows.forEach(([s,at,sp,col],i)=>{const y=340+i*84;live(at,b.z,`left:220px;top:${y}px;width:1480px;height:70px`,`<div style="position:absolute;left:0;top:10px;width:380px;font:900 34px Inter;color:${col||'#fff'}">${s}</div><div style="position:absolute;left:400px;top:32px;width:1060px;height:4px;background:rgba(255,255,255,.3)"></div><div class="d" style="position:absolute;left:400px;top:16px;width:36px;height:36px;border-radius:50%;background:${col||'#fff'}"></div>`,(n,lt)=>{const u=(lt*sp)%1.25;n.querySelector('.d').style.left=(400+Math.min(1,u)*1024)+'px';n.querySelector('.d').style.opacity=u>1?0:1;});sfx(at,'whoosh',.35);});}
// ---------- masjid sebagai rumah
function homeBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:34,color:'#fff'});
 live(b.t+.3,b.z,'left:220px;top:430px;width:360px;text-align:center',`${MOSQ(YL,220)}<div style="font:900 34px Inter;color:#fff;margin-top:10px">MASJID = RUMAHNYA</div>`);sfx(b.t+.3,'impact',.5);
 b.acts.forEach(([s,at],i)=>{live(at,b.z,`left:660px;top:${420+i*110}px;width:520px;height:90px;border:3px solid ${GR};border-radius:14px;background:#000`,`<div style="font:800 30px Inter;color:#fff;line-height:84px;padding-left:24px"><span style="color:${GR}">✓</span> ${esc(s)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.35))*-30}px)`;});sfx(at,'mark',.45);});
 b.gifts.forEach(([s,at],i)=>{live(at,b.z,`left:1260px;top:${420+i*110}px;width:440px;height:90px;border:3px solid ${YL};border-radius:14px;background:${i===b.gifts.length-1?YL:'#000'};text-align:center`,`<div style="font:900 32px Inter;color:${i===b.gifts.length-1?'#000':'#fff'};line-height:84px">${esc(s)}</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(lt/.3)})`;});sfx(at,'impact',.5);});
 if(b.gifts.length)live(b.gifts[0][1]-.2,b.z,'left:1190px;top:520px;width:60px;text-align:center',`<div style="font:900 56px Inter;color:${YL}">▶</div>`);}
// ---------- tujuh pos pertanyaan di atas titian
const GATES=[['IMAN','الْإِيمَانُ'],['SOLAT','الصَّلَاةُ'],['PUASA','الصِّيَامُ'],['ZAKAT','الزَّكَاةُ'],['HAJI & UMRAH','الْحَجُّ وَالْعُمْرَةُ'],['MANDI & WUDUK','الْغُسْلُ وَالْوُضُوءُ'],['KEZALIMAN','الْمَظَالِمُ']];
function gatesBeat(b){frame(b.head,b.t,b.z);const cur=b.n-1;
 quiet(()=>sv(b.t+.1,b.z,`<path d="M150 470 H1770" stroke="#fff" stroke-width="4" opacity=".6"/>`,fullW,1920,1080,.4));
 GATES.forEach((g,i)=>{const x=170+i*232,done=i<cur,on=i===cur;live(b.t+.15+i*.04,b.z,`left:${x}px;top:410px;width:200px;height:120px;border:${on?5:3}px solid ${done?GR:on?YL:'rgba(255,255,255,.4)'};border-radius:14px;background:${on?YL:'#000'};text-align:center`,`<div style="font:700 18px 'DejaVu Sans Mono';color:${on?'#000':done?GR:'#fff'};margin-top:14px">POS ${i+1}${done?' ✓':''}</div><div style="font:900 ${g[0].length>10?20:26}px Inter;color:${on?'#000':'#fff'};margin-top:12px;line-height:1.1">${g[0]}</div>`,(n,lt)=>{if(on)n.style.transform=`scale(${1+.06*Math.sin(clamp(lt/.4)*Math.PI)})`;n.style.opacity*=on||done?1:.5;});});
 quiet(()=>arw(node(GATES[cur][1],`left:300px;top:580px;width:1320px;text-align:center;font-size:76px;color:${YL}`),b.t+.5,.9,{t1:b.z}));
 lineAt('DITANYA TENTANG '+GATES[cur][0],b.t+.9,b.z,'left:300px;top:720px;width:1320px',{fs:44,color:'#fff'});sfx(b.t+.4,'impact',.55);
 (b.notes||[]).forEach(([s,at,end,col])=>lineAt(s,at,end||b.z,'left:300px;top:810px;width:1320px',{fs:34,color:col||YL}));
 if(b.pass){chip('✓ DIPERSILAKAN LEWAT',b.pass,'left:810px;top:900px',b.z,GR);sfx(b.pass,'mark',.5);}
 if(b.fall){chip('✕ BANYAK YANG GUGUR',b.fall,'left:810px;top:900px',b.z,OR);sfx(b.fall,'impact',.6);}}
// ---------- override sumber Ep51
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'والملائكة يقولون اللهم سلم سلم · على الصراط سبع قناطر · المسجد بيت كل تقي',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Tafsir ath-Thabari','الطبري'],['Shahih Muslim','مسلم'],['at-Tadzkirah · al-Qurthubi','القرطبي'],['Mu‘jam ath-Thabarani','الطبراني'],['al-Mustadrak','الحاكم']],results:[
 {title:'Tafsir ath-Thabari 15/595 · Ibnu Mas‘ud',tag:'ATSAR',ar:'ثُمَّ يَمُرُّونَ وَالْمَلَائِكَةُ يَقُولُونَ: اللَّهُمَّ سَلِّمْ سَلِّمْ',sub:'Kilat, angin, kuda terbaik… malaikat berdoa.'},
 {title:'Shahih Muslim · Abu Sa‘id al-Khudri',tag:'SHAHIH',ar:'وَفِي حَافَتَيِ الصِّرَاطِ كَلَالِيبُ مُعَلَّقَةٌ',sub:'Kait-kait di kedua sisi shirath; doa para rasul “sallim sallim”.'},
 {title:'at-Tadzkirah · al-Qurthubi (az-Zarqani)',tag:'TANPA SANAD',ar:'لَنْ يَجُوزَ أَحَدٌ عَلَى الصِّرَاطِ حَتَّى يُسْأَلَ عَلَى سَبْعِ قَنَاطِرَ',sub:'Tujuh pos pertanyaan di atas shirath.'},
 {title:'ath-Thabarani & al-Bazzar · Abu ad-Darda’',tag:'DIPERSELISIHKAN',ar:'الْمَسْجِدُ بَيْتُ كُلِّ تَقِيٍّ … وَالْجَوَازِ عَلَى الصِّرَاطِ',sub:'Masjid rumah orang bertakwa; dijamin melintasi shirath.'}
 ],det:{title:'RINCIAN SUMBER',ar:'مَرْيَمُ · الصِّرَاطُ',rows:[
 ['01 · MALAIKAT','“Malaikat berdoa”: atsar Ibnu Mas‘ud; yang shahih: doa para rasul.'],
 ['02 · KECEPATAN','Kilat, angin, kuda, merangkak: HR. Muslim.'],
 ['03 · 7 POS','Disebut al-Qurthubi dalam at-Tadzkirah; bukan hadis shahih.'],
 ['04 · MASJID','Riwayat Abu ad-Darda’: derajatnya diperselisihkan.'],
 ['05 · FATIMAH','“Pemimpin wanita syurga, kecuali Maryam”: al-Hakim, shahih.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
