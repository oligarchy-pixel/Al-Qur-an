// ===== EP53 · komponen baru: lampu An-Nur, pagar larangan mendekati, label berderet, tangga tingkatan dosa, perisai diri–isteri–anak, percabangan nikah/puasa, titian shirath — tanpa figur manusia =====
// ---------- An-Nur: lampu bercahaya (garis, tanpa glow)
const NLAMP=(c)=>`<svg width="220" height="260" viewBox="0 0 220 260"><path d="M110 20 V48" stroke="${c}" stroke-width="5"/><path d="M70 48 H150 L136 70 H84Z" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/><path d="M84 70 Q40 120 70 190 H150 Q180 120 136 70" fill="none" stroke="${c}" stroke-width="6" stroke-linejoin="round"/><path d="M110 110 Q92 140 110 165 Q128 140 110 110Z" fill="${c}"/><path d="M60 190 H160 L150 214 H70Z" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/></svg>`;
function nurBeat(b){frame(b.head,b.t,b.z);const cx=960,cy=630;
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${Array.from({length:16},(_,k)=>{const a=k/16*Math.PI*2;return `<path class="ry" d="M${cx+Math.cos(a)*155} ${cy+Math.sin(a)*155} L${cx+Math.cos(a)*215} ${cy+Math.sin(a)*215}" stroke="${YL}" stroke-width="5" stroke-linecap="round"/>`;}).join('')}</svg>`,(n,lt)=>{n.querySelectorAll('.ry').forEach((p,k)=>{const s=.4+.6*eo(clamp((lt-.3-k*.03)/.5));p.setAttribute('opacity',s*(.55+.45*Math.sin(lt*3+k)));});});
 live(b.t+.2,b.z,`left:${cx-110}px;top:${cy-140}px;width:220px;height:260px`,NLAMP(YL),(n,lt)=>{n.style.transform=`scale(${.7+.3*eo(clamp(lt/.4))})`;});sfx(b.t+.2,'draw',.55);
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:260px;top:330px;width:1400px;text-align:center;font-size:62px;color:#fff;line-height:1.4'),b.ar[1],1.2,{t1:b.z}));
 if(b.lbl){live(b.lbl[1],b.z,'left:560px;top:860px;width:800px;text-align:center',`<div style="display:inline-block;font:900 48px Inter;color:#000;background:${YL};padding:6px 30px;border-radius:10px">${esc(b.lbl[0])}</div>`,(n,lt)=>{n.style.transform=`scale(${1.3-.3*eo(clamp(lt/.3))})`;});sfx(b.lbl[1],'stamp',.65);}}
// ---------- pagar larangan: jangan mendekati
function fenceBeat(b){frame(b.head,b.t,b.z);const cx=1100,cy=630;
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><circle class="o" cx="${cx}" cy="${cy}" r="230" fill="none" stroke="${YL}" stroke-width="5" stroke-dasharray="18 14"/><circle cx="${cx}" cy="${cy}" r="110" fill="${OR}" fill-opacity=".14" stroke="${OR}" stroke-width="6"/><circle class="dt" cx="300" cy="${cy}" r="18" fill="#fff"/><path class="ln" d="M300 ${cy} H300" stroke="#fff" stroke-width="3" stroke-dasharray="6 10"/></svg>`,(n,lt,t)=>{const stop=b.stopAt||b.t+3;const k=eio(clamp((t-b.t-.6)/(stop-b.t-.6)));const x=300+(cx-230-36-300)*k;const d=n.querySelector('.dt');d.setAttribute('cx',x+(t>stop?Math.sin((t-stop)*30)*Math.max(0,3-(t-stop)*6):0));n.querySelector('.ln').setAttribute('d',`M300 ${cy} H${x}`);n.querySelector('.o').setAttribute('stroke-dashoffset',-lt*20);});
 lineAt('ZINA',b.t+.4,b.z,`left:${cx-110}px;top:${cy-26}px;width:220px`,{fs:46,color:OR,align:'center',weight:900});
 lineAt('JANGAN MENDEKATI',b.t+.8,b.z,`left:${cx-200}px;top:${cy-300}px;width:400px`,{fs:30,color:YL,align:'center',weight:900});
 sfx(b.t+.2,'draw',.5);if(b.stopAt)sfx(b.stopAt,'impact',.6);
 if(b.foot)live(b.foot[1],b.z,'left:220px;top:780px;width:560px;text-align:center',`<div style="display:inline-block;font:900 34px Inter;color:#000;background:${YL};padding:6px 22px;border-radius:10px;line-height:1.2">${esc(b.foot[0])}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*24}px)`;});
 if(b.foot)sfx(b.foot[1],'stamp',.6);}
// ---------- label berderet (pil) dengan Arab opsional
function tagsBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:34,color:'#fff',align:'center'});
 const its=b.items,col=b.col||OR,top0=b.l1?420:380,H=its.length>4?84:100;
 its.forEach(([s,ar,at],i)=>{const y=top0+i*H;live(at,b.z,`left:360px;top:${y}px;width:1200px;height:${H-16}px;border:4px solid ${col};border-radius:14px;background:#000`,`<div style="position:absolute;left:0;top:0;width:${H-16}px;height:100%;background:${col};font:900 30px Inter;color:#000;text-align:center;line-height:${H-24}px">${i+1}</div><div style="position:absolute;left:${H+8}px;top:${(H-16)/2-21}px;font:900 34px Inter;color:#fff">${esc(s)}</div>${ar?`<div class="ar" style="position:absolute;right:24px;top:${(H-16)/2-36}px;font-size:44px;color:${col};line-height:1.5">${ar}</div>`:''}`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*40}px)`;});sfx(at,'mark',.5);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,`left:300px;top:${top0+its.length*H+14}px;width:1320px`,{fs:32,color:YL,align:'center'});
 if(b.stamp){stamp(b.stamp[0],`left:760px;top:${top0+its.length*H+6}px;z-index:4`,b.stamp[1],b.z,b.stampCol||OR);sfx(b.stamp[1],'stamp',.7);}}
// ---------- tangga tingkatan dosa
function sinLadderBeat(b){frame(b.head,b.t,b.z);const its=b.items,n=its.length,w=300,gap=30,x0=960-(n*w+(n-1)*gap)/2,base=880;
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:32,color:'#fff',align:'center'});
 quiet(()=>sv(b.t+.2,b.z,`<path d="M${x0-30} ${base} H${x0+n*w+(n-1)*gap+30}" stroke="#fff" stroke-width="4" data-d="1400"/>`,fullW,1920,1080,.6));
 its.forEach(([s,lv,at],i)=>{const h=150+i*80,x=x0+i*(w+gap),c=[YL,OR,OR,OR][Math.min(i,3)];
  live(at,b.z,`left:${x}px;top:${base-h}px;width:${w}px;height:${h}px;border:4px solid ${c};border-bottom:none;border-radius:14px 14px 0 0;background:#000;text-align:center`,`<div style="font:900 30px Inter;color:#fff;margin-top:18px;line-height:1.12;padding:0 12px">${esc(s)}</div>${lv?`<div style="display:inline-block;margin-top:12px;font:900 24px Inter;color:#000;background:${c};padding:4px 14px;border-radius:8px">${esc(lv)}</div>`:''}`,(nd,lt)=>{const k=eo(clamp(lt/.5));nd.style.clipPath=`inset(${(1-k)*100}% 0 0 0)`;});sfx(at,'impact',.55);});
 (b.ar||[]).forEach(([txt,at],j)=>{const t1=b.ar[j+1]?b.ar[j+1][1]:b.z;live(at,t1,'left:1380px;top:392px;width:420px;text-align:center',`<div class="ar" style="display:inline-block;font-size:44px;color:${OR};line-height:1.4">${txt}</div>`,(nd,lt)=>{nd.style.transform=`scale(${1.2-.2*eo(clamp(lt/.3))})`;});sfx(at,'mark',.4);});}
// ---------- perisai: diri · isteri · anak
const GDN=[['DIRI','menjaga diri sendiri',GR],['ISTERI','menjaga isteri',BL],['ANAK','menjaga anak',YL]];
function guardBeat(b){frame(b.head,b.t,b.z);const act=b.act??-1;
 GDN.forEach(([s,sub,c],i)=>{const x=300+i*460,at=b.on?b.on[i]:b.t+.25+i*.15,cur=i===act,dim=act>=0&&!cur;
  live(at,b.z,`left:${x}px;top:420px;width:400px;height:400px`,`<svg width="400" height="400" viewBox="0 0 400 400"><path d="M200 30 L340 80 V190 Q340 300 200 370 Q60 300 60 190 V80Z" fill="${cur?c:'#000'}" fill-opacity="${cur?.2:1}" stroke="${c}" stroke-width="${cur?9:5}" stroke-linejoin="round"/></svg><div style="position:absolute;left:0;top:150px;width:100%;text-align:center;font:900 52px Inter;color:#fff">${s}</div><div style="position:absolute;left:0;top:220px;width:100%;text-align:center;font:700 24px Inter;color:${c}">${sub}</div>`,(n,lt)=>{n.style.transform=`scale(${(.7+.3*eo(clamp(lt/.35)))*(cur?1+.03*Math.sin(lt*4):1)})`;if(dim)n.style.opacity*=.4;});sfx(at,cur?'impact':'click',cur?.6:.35);});
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:345px;width:1320px',{fs:34,color:'#fff',align:'center'});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:850px;width:1320px',{fs:32,color:YL,align:'center'});}
// ---------- percabangan: belum mempan → nikah; belum mampu → puasa
const NMOON=c=>`<svg width="120" height="120" viewBox="0 0 120 120"><path d="M78 14 A48 48 0 1 0 106 82 A38 38 0 1 1 78 14Z" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round"/></svg>`;
function branchBeat(b){frame(b.head,b.t,b.z);
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:260px;top:332px;width:1400px;text-align:center;font-size:50px;color:#fff;line-height:1.4'),b.ar[1],1,{t1:b.z}));
 b.steps.forEach(([q,a,ic,at],i)=>{const y=440+i*200,c=i?BL:GR;
  live(at,b.z,`left:330px;top:${y}px;width:440px;height:150px;border:4px solid #fff;border-radius:18px;background:#000;text-align:center`,`<div style="font:900 38px Inter;color:#fff;line-height:142px">${esc(q)}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*-40}px)`;});
  live(at+.3,b.z,`left:790px;top:${y+55}px;width:220px;height:40px`,`<svg width="220" height="40"><path d="M0 20 H190 M170 4 L196 20 L170 36" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,(n,lt)=>{n.style.clipPath=`inset(0 ${(1-eo(clamp(lt/.4)))*100}% 0 0)`;});
  live(at+.6,b.z,`left:1030px;top:${y}px;width:560px;height:150px;border:4px solid ${c};border-radius:18px;background:${c}`,`<div style="position:absolute;left:24px;top:15px">${ic==='rings'?RINGS('#000'):NMOON('#000')}</div><div style="position:absolute;left:190px;top:0;width:350px;font:900 40px Inter;color:#000;line-height:146px">${esc(a)}</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(clamp(lt/.3))})`;});
  sfx(at,'click',.4);sfx(at+.6,'impact',.55);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:860px;width:1320px',{fs:32,color:YL,align:'center'});}
// ---------- titian shirath: titik-titik menyeberang, sebahagian tergelincir
function siratBeat(b){frame(b.head,b.t,b.z);const y=700,x0=280,x1=1640,N=16;
 quiet(()=>sv(b.t+.2,b.z,`<path d="M${x0} ${y} H${x1}" stroke="#fff" stroke-width="3" data-d="1360"/><path d="M${x0-40} ${y} V${y+150} M${x1+40} ${y} V${y+150}" stroke="#fff" stroke-width="5" data-d="300"/>`,fullW,1920,1080,.8));sfx(b.t+.2,'draw',.5);
 live(b.t+.6,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${Array.from({length:N},(_,i)=>`<circle class="pp" r="10" fill="${[GR,BL,YL][i%3]}"/>`).join('')}</svg>`,(n,lt,t)=>{n.querySelectorAll('.pp').forEach((c,i)=>{const k=((lt*.09+i/N)%1),x=x0+(x1-x0)*k;const fall=t>=b.fallAt&&(i%3===1||i%5===0)&&k>.35;let yy=y-14;if(fall){const f=clamp((k-.35)/.2);yy=y-14+f*f*260;c.setAttribute('fill',OR);}else c.setAttribute('fill',[GR,BL,YL][i%3]);c.setAttribute('cx',x);c.setAttribute('cy',yy);c.setAttribute('opacity',clamp(lt/.4)*(yy>y+200?0:1));});});
 lineAt('ASH-SHIRATH',b.t+.5,b.z,`left:${960-200}px;top:${y-74}px;width:400px`,{fs:26,color:'#fff',align:'center',weight:800});
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:260px;top:332px;width:1400px;text-align:center;font-size:44px;color:#fff;line-height:1.55'),b.ar[1],b.ar[2]||4,{t1:b.z}));
 if(b.lbl){live(b.lbl[1],b.z,'left:300px;top:870px;width:1320px;text-align:center',`<div style="display:inline-block;font:900 36px Inter;color:#000;background:${OR};padding:6px 24px;border-radius:10px">${esc(b.lbl[0])}</div>`,(n,lt)=>{n.style.transform=`scale(${1.2-.2*eo(clamp(lt/.3))})`;});sfx(b.lbl[1],'impact',.6);}
 if(b.fallAt)sfx(b.fallAt,'whoosh',.5);}
// ---------- sumber Ep53
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'علموا نساءكم سورة النور · البكر بالبكر · أعظم الزنا · الزالون على الصراط',count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Fadha’il al-Qur’an','أبو عبيد'],['Shahih Muslim','مسلم'],['al-Kaba’ir','الذهبي'],['at-Tadzkirah','القرطبي'],['al-Kasysyaf','الزمخشري']],results:[
 {title:'Fadha’il al-Qur’an · Abu ‘Ubaid (h. 250)',tag:'SURAT ‘UMAR',ar:'كَتَبَ إِلَيْنَا عُمَرُ بْنُ الْخَطَّابِ: أَنْ عَلِّمُوا نِسَاءَكُمْ سُورَةَ النُّورِ',sub:'Riwayat Abu ‘Athiyyah daripada surat Sayyidina ‘Umar.'},
 {title:'Shahih Muslim (3/1316) · ‘Ubadah bin ash-Shamit',tag:'RINCIAN HUKUM',ar:'الْبِكْرُ بِالْبِكْرِ جَلْدُ مِائَةٍ وَنَفْيُ سَنَةٍ، وَالثَّيِّبُ بِالثَّيِّبِ جَلْدُ مِائَةٍ وَالرَّجْمُ',sub:'Seratus cambukan dan diasingkan setahun bagi yang belum berkahwin.'},
 {title:'al-Kaba’ir · Imam adz-Dzahabi (h. 54)',tag:'TINGKATAN',ar:'وَأَعْظَمُ الزِّنَا الزِّنَا بِالْأُمِّ وَالْأُخْتِ وَامْرَأَةِ الْأَبِ وَبِالْمَحَارِمِ',sub:'Riwayat «separuh azab umat» pun dinukil di sini tanpa sanad.'},
 {title:'at-Tadzkirah · Imam al-Qurthubi (2/756)',tag:'TANPA SANAD',ar:'الزَّالُّونَ عَلَى الصِّرَاطِ كَثِيرٌ، وَأَكْثَرُ مَنْ يَزِلُّ عَنْهُ النِّسَاءُ',sub:'Dinukil daripada Ibnu al-Jauzi; tidak dijumpai sanadnya.'}
 ],det:{title:'RINCIAN SUMBER',ar:'سُورَةُ النُّورِ',rows:[
 ['01 · ‘UMAR','Surat Sayyidina ‘Umar: ajarkan Surah An-Nur kepada kaum wanita.'],
 ['02 · HUKUM','Hadis ‘Ubadah riwayat Muslim: rincian hukuman zina.'],
 ['03 · DOSA','«Ma min dzanbin ba‘dasy syirk»: riwayat Ibnu Abi ad-Dunya, lemah.'],
 ['04 · ‘IFFAH','«‘Iffu ta‘iffa nisa’ukum»: riwayat al-Hakim, dinilai lemah.'],
 ['05 · TAFSIR','az-Zamakhsyari: perempuan didahulukan dalam ayat zina (24:2).']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
