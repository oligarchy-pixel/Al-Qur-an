// ===== EP54 · komponen baru: lembah semut, gelombang suara 3 mil, Sungai Furat, lima tiang pemimpin, pintu rahmat, pilih kasih, anggaran 2 miliar, qisas — tanpa figur manusia =====
const antSvg=(c,s=1)=>`<svg width="${46*s}" height="${30*s}" viewBox="0 0 46 30"><g stroke="${c}" stroke-width="2.2" stroke-linecap="round" fill="none"><path d="M14 10 L8 2 M14 20 L8 28 M23 10 L23 1 M23 20 L23 29 M31 10 L37 2 M31 20 L37 28"/></g><ellipse cx="10" cy="15" rx="7" ry="6" fill="${c}"/><ellipse cx="23" cy="15" rx="5" ry="4.5" fill="${c}"/><ellipse cx="36" cy="15" rx="8" ry="6.5" fill="${c}"/><path d="M4 12 L-1 6 M4 18 L-1 24" stroke="${c}" stroke-width="2" transform="translate(44 30) rotate(180)"/></svg>`;
// ---------- lembah semut: semut masuk sarang, pasukan berhenti
function antBeat(b){frame(b.head,b.t,b.z);const gy=820;
 live(b.t+.1,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path d="M160 ${gy} H1760" stroke="#fff" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>${[760,960,1160].map(x=>`<ellipse cx="${x}" cy="${gy}" rx="62" ry="18" fill="#000" stroke="${YL}" stroke-width="5"/>`).join('')}</svg>`,(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
 lineAt('وَادِ النَّمْلِ',b.t+.3,b.z,'left:760px;top:850px;width:400px',{fs:40,color:YL,align:'center'});
 const H=[760,960,1160];
 for(let i=0;i<18;i++){const sx=640+((i*137)%640),sy=640+((i*71)%150),h=H[i%3],st=(b.inAt??1e9)+(i%6)*.22+Math.floor(i/6)*.12;
  live(b.t+.2+i*.03,b.z,`left:0;top:0;width:46px;height:30px`,antSvg(i===4?YL:'#fff'),(n,lt,t)=>{const k=eio(clamp((t-st)/1.3));const x=sx+(h-sx)*k,y=sy+(gy-8-sy)*k+Math.sin((t+i)*9)*2*(1-k);n.style.transform=`translate(${x-23}px,${y-15}px) scale(${1-.55*clamp((k-.8)/.2)})`;n.style.opacity=k>=.99?0:1;});}
 if(b.ar){live(b.ar[1],b.z,'left:560px;top:380px;width:800px;height:150px;border:4px solid '+YL+';border-radius:24px;background:#000;text-align:center',`<div class="ar" style="font-size:46px;color:${YL};line-height:1.5;margin-top:22px">${b.ar[0]}</div>`,(n,lt)=>{n.style.transform=`scale(${.85+.15*eo(clamp(lt/.3))})`;});sfx(b.ar[1],'mark',.5);}
 if(b.armyAt!=null){for(let j=0;j<5;j++)live(b.armyAt,b.z,'left:0;top:0;width:80px;height:80px',`<svg width="80" height="80"><path d="M40 6 L72 24 V50 Q72 70 40 76 Q8 70 8 50 V24Z" fill="#000" stroke="${OR}" stroke-width="5"/><path d="M26 40 L36 50 L56 30" stroke="${OR}" stroke-width="6" fill="none" stroke-linecap="round"/></svg>`,(n,lt,t)=>{const stop=b.haltAt;const tt=Math.min(t,stop);const x=-120+(tt-b.armyAt)*150-j*96;n.style.transform=`translate(${Math.min(x,420-j*96)}px,${gy-90}px)`;});sfx(b.armyAt,'whoosh',.45);}
 if(b.haltAt!=null){live(b.haltAt,b.z,'left:150px;top:600px;width:420px;text-align:center',`<div style="display:inline-block;font:900 40px Inter;color:#000;background:${OR};padding:8px 28px;border-radius:12px">BERHENTI</div><div style="font:700 24px Inter;color:#fff;margin-top:10px">tunggu semut masuk sarang</div>`,(n,lt)=>{n.style.transform=`scale(${1.25-.25*eo(clamp(lt/.3))})`;});sfx(b.haltAt,'stamp',.65);}
 if(b.safe){stamp(b.safe[0],'left:1340px;top:560px;z-index:4',b.safe[1],b.z,GR);sfx(b.safe[1],'stamp',.6);}}
// ---------- gelombang suara: mendengar dari jarak 3 mil
function hearBeat(b){frame(b.head,b.t,b.z);const y=620,xa=1560,xs=360;
 live(b.t+.1,b.z,`left:${xa-40}px;top:${y-24}px;width:92px;height:60px`,antSvg(YL,2),(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
 live(b.t+.1,b.z,`left:${xs-80}px;top:${y-80}px;width:160px;height:160px;border:5px solid #fff;border-radius:50%;text-align:center`,`<svg width="90" height="70" style="margin-top:36px"><path d="M8 60 L14 18 L32 40 L45 10 L58 40 L76 18 L82 60Z" fill="${YL}"/></svg>`,(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
 lineAt('NABI SULAIMAN ‘ALAIHISSALAM',b.t+.3,b.z,`left:${xs-220}px;top:${y+100}px;width:440px`,{fs:24,color:'#fff',align:'center',weight:900});
 lineAt('SEEKOR SEMUT',b.t+.3,b.z,`left:${xa-200}px;top:${y+100}px;width:400px`,{fs:24,color:YL,align:'center',weight:900});
 for(let r=0;r<6;r++)live(b.at,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="w" d="" fill="none" stroke="${YL}" stroke-width="4"/></svg>`,(n,lt,t)=>{const ph=((t-b.at)*.55+r/6)%1;const x=xa-ph*(xa-xs-90),R=40+ph*30;n.querySelector('.w').setAttribute('d',`M${x} ${y-R} Q${x-R*.7} ${y} ${x} ${y+R}`);n.style.opacity=(1-ph)*.9;});
 live(b.at+.2,b.z,'left:560px;top:420px;width:800px;text-align:center','<div class="v" style="font:900 96px Inter;color:#fff"></div>',(n,lt)=>{const k=eo(clamp(lt/1.4));n.querySelector('.v').innerHTML=`${(3*k).toFixed(0)} MIL <span style="color:${YL}">≈ ${(6*k).toFixed(0)} KM</span>`;});
 sfx(b.at,'whoosh',.5);sfx(b.at+1.6,'impact',.55);
 if(b.ar)lineAt(b.ar[0],b.ar[1],b.z,'left:460px;top:780px;width:1000px',{fs:40,color:YL,align:'center'});}
// ---------- Sungai Furat: seekor anak kambing, pertanyaan di akhirat
function riverBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.1,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="rv" d="M1180 340 C1320 440 1120 560 1300 660 S1260 860 1420 960" stroke="${BL}" stroke-width="26" fill="none" stroke-linecap="round" opacity=".9"/><path d="M420 640 H1060" stroke="#fff" stroke-width="4" stroke-dasharray="10 12"/></svg>`,(n,lt)=>{const p=n.querySelector('.rv');p.setAttribute('stroke-dasharray','900');p.setAttribute('stroke-dashoffset',900*(1-eo(clamp(lt/.9))));});
 live(b.t+.3,b.z,'left:260px;top:560px;width:320px;height:160px;border:5px solid #fff;border-radius:18px;background:#000;text-align:center',`<div style="font:900 40px Inter;color:#fff;margin-top:26px">MADINAH</div><div style="font:700 22px Inter;color:${YL};margin-top:8px">tempat sang khalifah</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*20}px)`;});
 lineAt('SUNGAI FURAT · IRAQ',b.t+.6,b.z,'left:1400px;top:380px;width:420px',{fs:30,color:BL,align:'left',weight:900});
 live(b.lambAt,b.z,'left:1090px;top:600px;width:120px;height:90px',`<svg width="120" height="90"><ellipse cx="58" cy="44" rx="34" ry="22" fill="#fff"/><circle cx="96" cy="32" r="14" fill="#fff"/><path d="M38 62 V84 M52 64 V86 M68 64 V86 M80 62 V84" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="101" cy="29" r="3" fill="#000"/></svg>`,(n,lt)=>{n.style.transform=`scale(${.6+.4*eo(clamp(lt/.35))})`;});sfx(b.lambAt,'mark',.5);
 if(b.qAt){['KELAPARAN?','TERSESAT?','SIAPA BERTANGGUNG JAWAB?'].forEach((q,i)=>lineAt(q,b.qAt+i*.5,b.z,`left:260px;top:${380+i*58}px;width:640px`,{fs:i===2?30:34,color:i===2?YL:OR,align:'left',weight:900}));sfx(b.qAt,'beep',.4);}
 if(b.stamp){stamp(b.stamp[0],'left:560px;top:820px;z-index:4',b.stamp[1],b.z,YL);sfx(b.stamp[1],'stamp',.65);}}
// ---------- lima tiang pemimpin yang diredai Allah
const PILLARS=[['BUKA PINTU','فَتْحُ الْأَبْوَابِ'],['MUDAH DITEMUI','سَهْلُ الْحِجَابِ'],['MEMBELA YANG TERANIAYA','انْتِصَارُ الْمَظْلُومِ'],['MEMBAGI DENGAN ADIL','بِالْعَدْلِ وَالْحَقِّ'],['KASIH SAYANG & NASIHAT','الشَّفَقَةُ وَالنَّصِيحَةُ']];
function pillarBeat(b){frame(b.head,b.t,b.z);const act=b.act??-1,all=act==='all',W=268,G=22,x0=960-(5*W+4*G)/2,top=470,Hh=380;
 live(b.t+.1,b.z,`left:${x0-30}px;top:360px;width:${5*W+4*G+60}px;height:86px;border:5px solid ${YL};border-radius:14px;background:${all?YL:'#000'};text-align:center`,`<div style="font:900 34px Inter;color:${all?'#000':YL};line-height:76px">PEMIMPIN YANG DIREDAI ALLAH</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*-20}px)`;});
 PILLARS.forEach(([s,ar],i)=>{const x=x0+i*(W+G),cur=i===act,done=all||(typeof act==='number'&&i<act),c=cur?YL:done?GR:'#555',at=b.t+.2+i*.08;
  live(at,b.z,`left:${x}px;top:${top}px;width:${W}px;height:${Hh}px;border:${cur?6:4}px solid ${c};border-radius:14px;background:${cur?YL:'#000'};text-align:center`,`<div style="font:900 56px Inter;color:${cur?'#000':c};margin-top:22px">${i+1}</div><div class="ar" style="font-size:34px;line-height:1.5;color:${cur?'#000':done?GR:'#888'};margin:14px 10px 0">${ar}</div><div style="position:absolute;left:14px;right:14px;bottom:26px;font:900 26px Inter;line-height:1.2;color:${cur?'#000':done?'#fff':'#999'}">${esc(s)}</div>`,(n,lt)=>{n.style.transform=cur?`translateY(${(1-eo(clamp((lt-.2)/.35)))*-40}px)`:`scaleY(${.2+.8*eo(clamp(lt/.35))})`;n.style.transformOrigin='50% 100%';});});
 live(b.t+.1,b.z,`left:${x0-30}px;top:${top+Hh+10}px;width:${5*W+4*G+60}px;height:14px;background:#fff;border-radius:7px`,'',(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
 if(typeof act==='number'&&act>=0)sfx(b.t+.45,'impact',.55);else sfx(b.t+.3,'click',.4);
 if(b.stamp){stamp(b.stamp[0],'left:760px;top:900px;z-index:4',b.stamp[1],b.z,YL);sfx(b.stamp[1],'stamp',.7);}}
// ---------- pintu: dibuka untuk rakyat / pintu rahmat ditutup
function pintuBeat(b){frame(b.head,b.t,b.z);const x=760,y=360,W=400,H=500,open=b.open,ac=b.at,c=open?YL:OR;
 live(b.t+.1,b.z,`left:${x-16}px;top:${y-16}px;width:${W+32}px;height:${H+24}px;border:8px solid #fff;border-bottom:none;border-radius:14px 14px 0 0;background:${open?'#000':'#000'}`,`<div class="lt" style="position:absolute;inset:8px;background:${YL};opacity:0"></div>`,(n,lt,t)=>{const k=eo(clamp((t-ac)/.7));n.querySelector('.lt').style.opacity=open?k*.9:(1-k)*.9;});
 live(b.t+.1,b.z,`left:${x}px;top:${y}px;width:${W}px;height:${H}px;border:6px solid ${c};border-radius:8px;background:#000`,`<div style="position:absolute;right:34px;top:${H/2-14}px;width:22px;height:22px;border-radius:50%;background:${c}"></div><div style="position:absolute;left:40px;right:40px;top:50px;height:150px;border:4px solid ${c};border-radius:6px;opacity:.6"></div><div style="position:absolute;left:40px;right:40px;top:260px;height:170px;border:4px solid ${c};border-radius:6px;opacity:.6"></div>`,(n,lt,t)=>{const k=eo(clamp((t-ac)/.7));const s=open?1-.88*k:.12+.88*k;n.style.transformOrigin='0 50%';n.style.transform=`perspective(1200px) rotateY(${-(1-s)*80}deg)`;});
 sfx(ac,open?'whoosh':'impact',open?.5:.75);
 if(b.lbl)live(ac+.5,b.z,`left:1240px;top:480px;width:560px`,`<div style="display:inline-block;font:900 40px Inter;color:#000;background:${c};padding:6px 22px;border-radius:12px">${esc(b.lbl)}</div>${b.sub?`<div style="font:700 28px Inter;color:#fff;margin-top:16px;line-height:1.3">${esc(b.sub)}</div>`:''}`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*30}px)`;});
 if(b.ar)lineAt(b.ar[0],b.ar[1],b.z,'left:120px;top:520px;width:560px',{fs:44,color:c,align:'center'});
 if(b.rows)b.rows.forEach(([s,at],i)=>{live(at,b.z,`left:120px;top:${620+i*64}px;width:600px`,`<div style="font:800 30px Inter;color:#fff;text-align:right">${esc(s)} <span style="color:${OR}">✕</span></div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.3)))*-24}px)`;});sfx(at,'mark',.4);});}
// ---------- pilih kasih (muhabat): keluarga diangkat, yang layak ditinggalkan
function nepoBeat(b){frame(b.head,b.t,b.z);const cx=960,cy=600;
 live(b.t+.1,b.z,`left:${cx-160}px;top:${cy-80}px;width:320px;height:160px;border:5px solid ${YL};border-radius:18px;background:#000;text-align:center`,`<div style="font:900 40px Inter;color:${YL};margin-top:30px">JABATAN</div><div style="font:700 22px Inter;color:#fff;margin-top:6px">amanah daripada Allah</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(clamp(lt/.35))})`;});
 ['KELUARGA','TETANGGA','GOLONGANNYA'].forEach((s,i)=>{const y=cy-200+i*150;live(b.t+.4+i*.2,b.z,`left:200px;top:${y-40}px;width:340px;height:80px;border:4px solid ${OR};border-radius:40px;background:#000;text-align:center`,`<div style="font:900 30px Inter;color:${OR};line-height:72px">${s}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.3)))*-30}px)`;});
  live(b.pickAt+i*.15,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="a" d="M540 ${y} C640 ${y} 700 ${cy} ${cx-165} ${cy}" stroke="${OR}" stroke-width="5" fill="none"/></svg>`,(n,lt)=>{const p=n.querySelector('.a');p.setAttribute('stroke-dasharray','520');p.setAttribute('stroke-dashoffset',520*(1-eo(clamp(lt/.5))));});});
 sfx(b.pickAt,'draw',.5);
 live(b.t+.8,b.z,`left:1380px;top:${cy-90}px;width:340px;height:180px;border:5px solid ${GR};border-radius:18px;background:#000;text-align:center`,`<div style="font:900 34px Inter;color:${GR};margin-top:30px">YANG LEBIH LAYAK</div><div style="font:700 22px Inter;color:#fff;margin-top:8px">lebih pantas, lebih diredai Allah</div>`,(n,lt,t)=>{n.style.opacity*=t>b.pickAt+.6?.45:1;});
 live(b.pickAt+.6,b.z,`left:${cx+170}px;top:${cy-40}px;width:200px;height:80px;text-align:center`,`<div style="font:900 60px Inter;color:${OR}">✕</div>`,(n,lt)=>{n.style.transform=`scale(${1.4-.4*eo(clamp(lt/.3))})`;});
 if(b.stamp){stamp(b.stamp[0],'left:780px;top:820px;z-index:4',b.stamp[1],b.z,OR);sfx(b.stamp[1],'stamp',.7);}}
// ---------- anggaran 2 miliar: sah di dunia, tapi di sisi Allah?
function budgetBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:260px;top:380px;width:700px;text-align:center',`<div style="font:700 26px 'DejaVu Sans Mono';color:#fff;letter-spacing:3px">ANGGARAN RUMAH DINAS</div><div class="v" style="font:900 84px Inter;color:${YL};margin-top:10px"></div>`,(n,lt)=>{const v=Math.round(2000*eo(clamp(lt/1.3)));n.querySelector('.v').textContent=`Rp ${v>=1000?Math.floor(v/1000)+'.'+String(v%1000).padStart(3,'0'):v}.000.000`;});
 for(let i=0;i<8;i++)sfx(b.t+.2+i*.15,'tick',.3);
 live(b.sahAt,b.z,'left:400px;top:600px;width:420px;text-align:center',`<div style="display:inline-block;font:900 40px Inter;color:#000;background:${GR};padding:6px 24px;border-radius:12px">SAH ✓</div><div style="font:700 24px Inter;color:#fff;margin-top:10px">menurut undang-undang dunia</div>`,(n,lt)=>{n.style.transform=`scale(${1.25-.25*eo(clamp(lt/.3))})`;});sfx(b.sahAt,'stamp',.6);
 live(b.qAt,b.z,'left:1060px;top:380px;width:640px;height:520px;border:5px solid '+OR+';border-radius:20px;background:#000','',(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
 lineAt('DI SISI ALLAH?',b.qAt+.1,b.z,'left:1100px;top:404px;width:560px',{fs:46,color:OR,align:'left',weight:900});
 b.rows.forEach(([s,at],i)=>{live(at,b.z,`left:1100px;top:${500+i*84}px;width:580px`,`<div style="font:800 30px Inter;color:#fff;line-height:1.2"><span style="color:${OR}">▸</span> ${esc(s)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.3)))*24}px)`;});sfx(at,'mark',.4);});
 sfx(b.qAt,'impact',.55);}
// ---------- qisas sebelum wafat: kehormatan, tubuh, harta
function qisasBeat(b){frame(b.head,b.t,b.z);const W=420,G=40,x0=960-(3*W+2*G)/2,y=470;
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:260px;top:372px;width:1400px',{fs:34,color:'#fff',align:'center'});
 b.items.forEach(([s,ar,at,sub],i)=>{const x=x0+i*(W+G);live(at,b.z,`left:${x}px;top:${y}px;width:${W}px;height:300px;border:5px solid ${YL};border-radius:20px;background:#000;text-align:center`,`<div class="ar" style="font-size:68px;color:${YL};line-height:1.4;margin-top:30px">${ar}</div><div style="font:900 40px Inter;color:#fff;margin-top:6px">${esc(s)}</div><div style="font:700 24px Inter;color:${YL};margin-top:12px">${esc(sub||'')}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*26}px)`;});sfx(at,'mark',.5);});
 if(b.stamp){stamp(b.stamp[0],'left:740px;top:840px;z-index:4',b.stamp[1],b.z,YL);sfx(b.stamp[1],'stamp',.7);}}
const SRC54={q:'قد سمعه من ثلاثة أميال · لو ماتت سخلة على شاطئ الفرات · إمام عادل · فعليه بهلة الله',
 shelf:[['Tafsir al-Jalalain','المحلي والسيوطي'],['Ansab al-Asyraf','البلاذري'],['Sunan at-Tirmidzi','الترمذي'],['Shahih Muslim','مسلم'],['Musnad Abi ‘Awanah','أبو عوانة']],
 results:[
 {title:'Tafsir al-Jalalain · an-Naml 27:19',tag:'TAFSIR',ar:'وَقَدْ سَمِعَهُ مِنْ ثَلَاثَةِ أَمْيَالٍ حَمَلَتْهُ إِلَيْهِ الرِّيحُ فَحَبَسَ جُنْدَهُ',sub:'Dinukil juga dalam Tafsir Ibnu ‘Utsaimin (an-Naml, h. 125).'},
 {title:'Ansab al-Asyraf · al-Baladzuri (10/354)',tag:'ATSAR',ar:'لَوْ مَاتَتْ سَخْلَةٌ عَلَى شَاطِئِ الْفُرَاتِ ضَيْعَةً لَخَشِيتُ أَنْ أُسْأَلَ عَنْهَا',sub:'Sayyidina ‘Umar bin al-Khaththab; juga Syu‘ab al-Iman al-Baihaqi no. 7415.'},
 {title:'Sunan at-Tirmidzi · Jami‘ al-Ushul (4/55)',tag:'DIPERSELISIHKAN',ar:'أَحَبُّ النَّاسِ إِلَى اللَّهِ يَوْمَ الْقِيَامَةِ وَأَدْنَاهُمْ مِنْهُ مَجْلِسًا إِمَامٌ عَادِلٌ',sub:'Daripada Sayyidina Abu Sa‘id al-Khudri radhiyallahu ‘anhu.'},
 {title:'Musnad Abi ‘Awanah (4/380)',tag:'LAFAZ LEMAH',ar:'وَمَنْ وَلِيَ مِنْهُمْ شَيْئًا فَشَقَّ عَلَيْهِمْ فَعَلَيْهِ بَهْلَةُ اللَّهِ',sub:'Makna serupa sahih dalam Shahih Muslim (Sayyidah ‘A’isyah).'}
 ],
 rows:[
 ['01 · SEMUT','Didengar dari 3 mil, dibawa angin (Tafsir al-Jalalain).'],
 ['02 · ‘UMAR','Atsar anak kambing di tepian Furat (al-Baladzuri, al-Baihaqi).'],
 ['03 · IMAM ADIL','at-Tirmidzi; sanadnya diperselisihkan.'],
 ['04 · BAHLATULLAH','Abu ‘Awanah; asal hadisnya dalam Shahih Muslim.'],
 ['05 · AMIR','«Tidak masuk syurga bersama mereka»: Shahih Muslim.']
 ]};
