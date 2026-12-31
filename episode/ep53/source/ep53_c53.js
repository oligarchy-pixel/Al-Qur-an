// ===== EP53 · komponen baru: orbit nama Al-Qur’an, pemisah haq–batil, menara al-ghurfah, papan sembilan sifat ‘Ibadurrahman, enam perusak bumi, dosa → kebaikan, timbangan qawama — tanpa figur manusia =====
// ---------- orbit nama-nama Al-Qur’an
function qnamesBeat(b){frame(b.head,b.t,b.z);const cx=960,cy=630;
 live(b.t+.1,b.z,`left:${cx-130}px;top:${cy-130}px;width:260px;height:260px;border:5px solid ${YL};border-radius:50%;background:#000;text-align:center`,`<div class="ar" style="font-size:58px;color:${YL};line-height:1.2;margin-top:58px">الْقُرْآنُ</div><div style="font:900 26px Inter;color:#fff;margin-top:6px">40+ NAMA</div>`,(n,lt)=>{n.style.transform=`scale(${.7+.3*eo(clamp(lt/.35))})`;});sfx(b.t+.1,'impact',.5);
 const P=[[-470,-170],[470,-170],[-500,120],[500,120],[0,250]];
 b.items.forEach(([s,ar,at],i)=>{const [dx,dy]=P[i],last=i===b.items.length-1,c=last?YL:'#fff';
  live(at,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path d="M${cx+dx/Math.hypot(dx,dy)*140} ${cy+dy/Math.hypot(dx,dy)*140} L${cx+dx*.62} ${cy+dy*.62}" stroke="${c}" stroke-width="3" stroke-dasharray="8 8"/></svg>`,(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
  live(at,b.z,`left:${cx+dx-190}px;top:${cy+dy-56}px;width:380px;height:112px;border:4px solid ${c};border-radius:16px;background:${last?YL:'#000'};text-align:center`,`<div class="ar" style="font-size:36px;line-height:1.3;margin-top:8px;color:${last?'#000':YL}">${ar}</div><div style="font:900 22px Inter;color:${last?'#000':'#fff'}">${esc(s)}</div>`,(n,lt)=>{n.style.transform=`scale(${(last?1.25:1.1)-(last?.25:.1)*eo(clamp(lt/.3))})`;});sfx(at,last?'stamp':'mark',last?.7:.45);});}
// ---------- pemisah haq dan batil
function divideBeat(b){frame(b.head,b.t,b.z);
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:260px;top:332px;width:1400px;text-align:center;font-size:60px;color:#fff;line-height:1.4'),b.ar[1],b.ar[2]||2.4,{t1:b.z}));
 const s=b.splitAt;
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="ln" d="M960 470 V900" stroke="${YL}" stroke-width="8" stroke-linecap="round"/></svg>`,(n,lt,t)=>{const k=eo(clamp((t-s)/.6));const p=n.querySelector('.ln');p.setAttribute('stroke-dasharray','430');p.setAttribute('stroke-dashoffset',430*(1-k));});
 [[b.L,GR,-1],[b.R,OR,1]].forEach(([d,c,sg])=>{live(s+.2,b.z,`left:${sg<0?360:1040}px;top:520px;width:520px;height:330px;border:5px solid ${c};border-radius:20px;background:#000;text-align:center`,`<div class="ar" style="font-size:72px;color:${c};line-height:1.3;margin-top:36px">${d.ar}</div><div style="font:900 44px Inter;color:#fff;margin-top:10px">${esc(d.k)}</div><div style="font:700 28px Inter;color:${c};margin-top:10px">${esc(d.v)}</div>`,(n,lt)=>{n.style.transform=`translateX(${sg*(1-eo(clamp(lt/.45)))*-120}px)`;});});
 sfx(s,'whoosh',.6);sfx(s+.3,'impact',.6);}
// ---------- menara al-ghurfah: tingkat syurga, puncak menyala
function towerBeat(b){frame(b.head,b.t,b.z);const N=6,x0=760,w=400,top=380,h=78;
 for(let i=0;i<N;i++){const y=top+i*(h+8),k=N-1-i,at=b.t+.2+k*.18,peak=i===0;
  live(at,b.z,`left:${x0+(peak?40:0)-i*0}px;top:${y}px;width:${w-(peak?80:0)+i*28}px;height:${h}px;margin-left:${-i*14}px;border:4px solid ${peak?YL:'#fff'};border-radius:12px;background:${peak?YL:'#000'};text-align:center`,peak?`<div style="font:900 34px Inter;color:#000;line-height:${h-8}px">${esc(b.lbl?b.lbl[0]:'AL-GHURFAH')}</div>`:`<div style="font:700 20px 'DejaVu Sans Mono';color:#fff;opacity:.6;line-height:${h-8}px">TINGKAT ${N-i}</div>`,(n,lt,t)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*30}px)`;if(peak&&b.lbl&&t<b.lbl[1]){n.style.background='#000';n.firstChild.style.color=YL;}});sfx(at,'click',.3);}
 if(b.lbl)sfx(b.lbl[1],'stamp',.7);
 if(b.ar)live(b.ar[1],b.z,'left:1260px;top:420px;width:520px;text-align:center',`<div class="ar" style="font-size:52px;color:${YL};line-height:1.4">${b.ar[0]}</div>`,(n,lt)=>{n.style.transform=`scale(${1.2-.2*eo(clamp(lt/.3))})`;});
 if(b.sub)lineAt(b.sub[0],b.sub[1],b.z,'left:1220px;top:560px;width:600px',{fs:30,color:'#fff',align:'center'});}
// ---------- papan sembilan sifat ‘Ibadurrahman (3×3)
const NINE=[['BERJALAN DENGAN TENANG','هَوْنًا'],['MENJAWAB DENGAN SALAM','سَلَامًا'],['BANGUN MALAM','سُجَّدًا وَقِيَامًا'],['MOHON DIJAUHKAN JAHANNAM','اصْرِفْ عَنَّا'],['TIDAK BOROS, TIDAK KIKIR','قَوَامًا'],['TIDAK SYIRIK','لَا يَدْعُونَ'],['TIDAK BERSAKSI PALSU','لَا يَشْهَدُونَ الزُّورَ'],['TAAT BILA DIPERINGATI','إِذَا ذُكِّرُوا'],['DOA KELUARGA BERTAKWA','قُرَّةَ أَعْيُنٍ']];
function nineBeat(b){frame(b.head,b.t,b.z);const act=b.act??-1,all=act==='all',W=440,H=150,G=24,x0=960-(3*W+2*G)/2,y0=372;
 NINE.forEach(([s,ar],i)=>{const x=x0+(i%3)*(W+G),y=y0+Math.floor(i/3)*(H+G),done=all||(typeof act==='number'&&i<act),cur=i===act,c=cur?YL:done?GR:'#555';
  const at=b.t+.15+i*.06;
  live(at,b.z,`left:${x}px;top:${y}px;width:${W}px;height:${H}px;border:${cur?6:4}px solid ${c};border-radius:16px;background:${cur?YL:'#000'}`,`<div style="position:absolute;left:18px;top:14px;font:900 30px Inter;color:${cur?'#000':c}">${i+1}</div><div class="ar" style="position:absolute;right:18px;top:6px;font-size:36px;color:${cur?'#000':done?GR:'#888'};line-height:1.4">${ar}</div><div style="position:absolute;left:18px;bottom:16px;width:${W-36}px;font:900 28px Inter;color:${cur?'#000':done?'#fff':'#999'};line-height:1.15">${esc(s)}</div>${done&&!cur?`<div style="position:absolute;left:52px;top:14px;font:900 28px Inter;color:${GR}">✓</div>`:''}`,(n,lt)=>{n.style.transform=cur?`scale(${1.12-.12*eo(clamp((lt-.25)/.35))})`:`translateY(${(1-eo(clamp(lt/.3)))*16}px)`;});});
 if(typeof act==='number'&&act>=0)sfx(b.t+.4,'impact',.55);else sfx(b.t+.2,'click',.4);
 if(b.stamp){stamp(b.stamp[0],'left:720px;top:880px;z-index:4',b.stamp[1],b.z,YL);sfx(b.stamp[1],'stamp',.7);}}
// ---------- enam golongan perusak bumi
const SPOIL=[['PEMERINTAH ZALIM','الْأُمَرَاءُ'],['ULAMA TAK BERAMAL','الْعُلَمَاءُ'],['KAYA LAGI KIKIR','الْأَغْنِيَاءُ'],['HAKIM TAK ADIL','الْحُكَّامُ'],['PEKERJA TAK JUJUR','الْوُزَرَاءُ'],['BERTABARRUJ','الْمُتَبَرِّجَاتُ']];
function spoilBeat(b){frame(b.head,b.t,b.z);const act=b.act??-1;
 SPOIL.forEach(([s,ar],i)=>{const y=360+i*92,cur=i===act,done=act<0||i<act,c=cur?OR:done?'#fff':'#444';
  live(b.t+.1+i*.05,b.z,`left:200px;top:${y}px;width:520px;height:78px;border:${cur?5:3}px solid ${c};border-radius:12px;background:${cur?OR:'#000'}`,`<div style="position:absolute;left:16px;top:20px;font:900 28px Inter;color:${cur?'#000':c}">${i+1}</div><div style="position:absolute;left:58px;top:21px;font:900 26px Inter;color:${cur?'#000':c}">${s}</div><div class="ar" style="position:absolute;right:16px;top:4px;font-size:34px;line-height:1.5;color:${cur?'#000':c}">${ar}</div>`,(n,lt)=>{if(cur)n.style.transform=`translateX(${(1-eo(clamp((lt-.2)/.35)))*30}px)`;});});
 if(act>=0){const [s,ar]=SPOIL[act];
  live(b.t+.3,b.z,'left:800px;top:360px;width:920px;height:540px;border:4px solid '+OR+';border-radius:20px;background:#000','',(n,lt)=>{n.style.opacity*=clamp(lt/.3);});
  live(b.t+.4,b.z,'left:840px;top:380px;width:840px',`<div class="ar" style="font-size:54px;color:${OR};line-height:1.4">${b.ar||ar}</div><div style="font:900 46px Inter;color:#fff;margin-top:4px">${esc(b.title)}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*20}px)`;});
  (b.pts||[]).forEach(([p,at],j)=>{live(at,b.z,`left:840px;top:${560+j*78}px;width:840px`,`<div style="font:800 32px Inter;color:#fff"><span style="color:${OR}">▸</span> ${esc(p)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.3)))*24}px)`;});sfx(at,'mark',.4);});
  sfx(b.t+.3,'impact',.55);}
 if(b.stamp){stamp(b.stamp[0],'left:960px;top:560px;z-index:4',b.stamp[1],b.z,OR);sfx(b.stamp[1],'stamp',.7);}}
// ---------- dosa diganti kebaikan (kartu berbalik)
function flipBeat(b){frame(b.head,b.t,b.z);const N=5,W=230,G=34,x0=960-(N*W+(N-1)*G)/2,y=520;
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:360px;width:1320px',{fs:34,color:'#fff',align:'center'});
 for(let i=0;i<N;i++){const x=x0+i*(W+G),ft=b.flipAt+i*.55;
  live(b.t+.2+i*.08,b.z,`left:${x}px;top:${y}px;width:${W}px;height:260px`,`<div class="cd" style="position:absolute;inset:0;border:5px solid ${OR};border-radius:18px;background:#000;text-align:center"><div class="sy" style="font:900 110px Inter;color:${OR};line-height:170px">−</div><div class="tx" style="font:900 26px Inter;color:#fff">SAYYI’AH</div></div>`,(n,lt,t)=>{const k=clamp((t-ft)/.45),cd=n.firstChild;const sx=Math.abs(Math.cos(k*Math.PI));cd.style.transform=`scaleX(${Math.max(.02,sx)})`;if(k>=.5){cd.style.borderColor=GR;cd.querySelector('.sy').textContent='+';cd.querySelector('.sy').style.color=GR;cd.querySelector('.tx').textContent='HASANAH';}});
  sfx(ft+.2,'click',.45);}
 if(b.foot){lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:830px;width:1320px',{fs:34,color:YL,align:'center'});sfx(b.foot[1],'mark',.5);}}
// ---------- timbangan qawama: boros vs kikir, seimbang di tengah
function qawamBeat(b){frame(b.head,b.t,b.z);const cx=960,cy=560;
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path d="M${cx} ${cy} V${cy+300} M${cx-120} ${cy+300} H${cx+120}" stroke="#fff" stroke-width="6" stroke-linecap="round"/><g class="bm"><path d="M${cx-440} ${cy} H${cx+440}" stroke="${YL}" stroke-width="8" stroke-linecap="round"/><path d="M${cx-440} ${cy} L${cx-520} ${cy+150} H${cx-360}Z M${cx+440} ${cy} L${cx+360} ${cy+150} H${cx+520}Z" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g><circle cx="${cx}" cy="${cy}" r="14" fill="${YL}"/></svg>`,(n,lt,t)=>{const s=b.balAt;let a;if(t<s){const ph=lt*2.2;a=Math.sin(ph)*12*(1-clamp(lt/(s-b.t))*.3);}else a=Math.sin((t-s)*9)*6*Math.max(0,1-(t-s)*1.4);n.querySelector('.bm').setAttribute('transform',`rotate(${a} ${cx} ${cy})`);});
 lineAt('BOROS',b.t+.5,b.z,`left:${cx-560}px;top:${cy+170}px;width:240px`,{fs:34,color:OR,align:'center',weight:900});
 lineAt('KIKIR',b.t+.7,b.z,`left:${cx+320}px;top:${cy+170}px;width:240px`,{fs:34,color:OR,align:'center',weight:900});
 lineAt('لَمْ يُسْرِفُوا',b.t+.5,b.z,`left:${cx-560}px;top:${cy+226}px;width:240px`,{fs:30,color:'#fff',align:'center'});
 lineAt('لَمْ يَقْتُرُوا',b.t+.7,b.z,`left:${cx+320}px;top:${cy+226}px;width:240px`,{fs:30,color:'#fff',align:'center'});
 live(b.balAt,b.z,`left:${cx-200}px;top:${cy-150}px;width:400px;text-align:center`,`<div style="display:inline-block;font:900 44px Inter;color:#000;background:${YL};padding:6px 26px;border-radius:12px">QAWAMA</div><div style="font:700 26px Inter;color:#fff;margin-top:10px">pertengahan yang seimbang</div>`,(n,lt)=>{n.style.transform=`scale(${1.25-.25*eo(clamp(lt/.3))})`;});
 sfx(b.t+.2,'draw',.5);sfx(b.balAt,'stamp',.7);}
// ---------- sumber Ep53
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:SRC53.q,count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:SRC53.shelf,results:SRC53.results,det:{title:'RINCIAN SUMBER',ar:'وَعِبَادُ الرَّحْمَٰنِ',rows:SRC53.rows,quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
const SRC53={q:'الفرقان الفارق · ليدرك بالحلم · بات لله ساجدا وقائما · ركعتان في جوف الليل',
 shelf:[['at-Tafsir al-Basith','الواحدي'],['al-Jami‘ li Ahkam al-Qur’an','القرطبي'],['al-Hilm','ابن أبي الدنيا'],['az-Zuhd','ابن المبارك'],['at-Tafsir al-Munir','الزحيلي']],
 results:[
 {title:'at-Tafsir al-Basith · al-Wahidi (16/401)',tag:'AL-FURQAN',ar:'قُرْآنًا فَرَقْتُ فِيهِ بَيْنَ الْحَقِّ وَالْبَاطِلِ',sub:'Tafsir Sayyidina ‘Abdullah bin ‘Abbas tentang «nazzalal Furqan».'},
 {title:'al-Hilm · Ibnu Abi ad-Dunya (h. 24)',tag:'SANAD LEMAH',ar:'إِنَّ الرَّجُلَ الْمُسْلِمَ لَيُدْرِكُ بِالْحِلْمِ دَرَجَةَ الصَّائِمِ الْقَائِمِ',sub:'Daripada Sayyidina ‘Ali; al-‘Iraqi: sanadnya lemah.'},
 {title:'Tafsir al-Qurthubi (13/72)',tag:'IBNU ‘ABBAS',ar:'مَنْ صَلَّى رَكْعَتَيْنِ أَوْ أَكْثَرَ بَعْدَ الْعِشَاءِ فَقَدْ بَاتَ لِلَّهِ سَاجِدًا وَقَائِمًا',sub:'Juga dalam al-Wahidi dan az-Zuhaili.'},
 {title:'az-Zuhd · Ibnu al-Mubarak (h. 456)',tag:'MURSAL',ar:'رَكْعَتَانِ يَرْكَعُهُمَا الْعَبْدُ فِي جَوْفِ اللَّيْلِ خَيْرٌ لَهُ مِنَ الدُّنْيَا وَمَا فِيهَا',sub:'Hassan bin ‘Athiyyah: «balaghana»; dinilai lemah.'}
 ],
 rows:[
 ['01 · AL-FURQAN','Pemisah antara haq dan batil (Ibnu ‘Abbas, al-Wahidi).'],
 ['02 · SIFAT','‘Ibadurrahman: tawadhu‘, hilm, qiyam, qawam (az-Zuhaili 19/105).'],
 ['03 · HILM','Hadis darjat orang yang hilm: sanadnya lemah.'],
 ['04 · QIYAM','Dua rakaat sesudah ‘Isya’ (Ibnu ‘Abbas, al-Qurthubi 13/72).'],
 ['05 · DUA RAKAAT','«Khairun lahu minad dunya»: mursal, lemah.']
 ]};
