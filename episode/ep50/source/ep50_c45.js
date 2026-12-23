// ===== EP50 · komponen baru: rute Isra’, tangga tanda kebesaran, fokus syafaat, gunting berulang, masyarakat terpecah, tarawih 8/20, urutan jemaah, ziarah, timbal-balik anak & orang tua, kewajiban orang tua, kisah & pelajaran — tanpa figur manusia =====
const MOSQ=(c,w=170)=>`<svg width="${w}" height="${w*.82}" viewBox="0 0 170 140"><path d="M30 136 V80 Q85 10 140 80 V136Z" fill="#000" stroke="${c}" stroke-width="6"/><path d="M85 24 V4" stroke="${c}" stroke-width="5"/><path d="M8 136 V50 M162 136 V50" stroke="${c}" stroke-width="7"/><rect x="68" y="96" width="34" height="40" fill="none" stroke="${c}" stroke-width="5"/><path d="M0 136 H170" stroke="${c}" stroke-width="5"/></svg>`;
// ---------- rute Isra’: Masjidil Haram → Masjidil Aqsa
function journeyBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:260px;top:560px;width:300px;text-align:center',`${MOSQ(YL,170)}<div style="font:900 32px Inter;color:#fff;margin-top:10px">MASJIDIL HARAM</div><div style="font:700 24px Inter;color:${YL}">Makkah al-Mukarramah</div>`);
 live(b.aqsaAt,b.z,'left:1360px;top:560px;width:300px;text-align:center',`${MOSQ(GR,170)}<div style="font:900 32px Inter;color:#fff;margin-top:10px">MASJIDIL AQSA</div><div style="font:700 24px Inter;color:${GR}">Palestina</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(lt/.4)})`;});sfx(b.aqsaAt,'impact',.6);
 quiet(()=>sv(b.t+.4,b.z,`<path d="M500 600 Q960 250 1420 600" fill="none" stroke="${YL}" stroke-width="5" stroke-dasharray="16 14" data-d="1300"/>`,fullW,1920,1080,2.2));
 live(b.t+.4,b.z,'left:0;top:0;width:60px;height:60px',`<div style="width:26px;height:26px;border-radius:50%;background:${YL};margin:17px"></div>`,(n,lt)=>{const u=eio(lt/2.6),x=(1-u)*(1-u)*500+2*(1-u)*u*960+u*u*1420,y=(1-u)*(1-u)*600+2*(1-u)*u*250+u*u*600;n.style.transform=`translate(${x-30}px,${y-30}px)`;});sfx(b.t+.4,'whoosh',.6);
 chip('لَيْلًا · DI MALAM HARI',b.t+.9,'left:790px;top:330px',b.z,YL);
 b.lines.forEach(([s,at,col])=>lineAt(s,at,b.z,`left:300px;top:${col?900:840}px;width:1320px`,{fs:col?32:38,color:col||'#fff'}));}
// ---------- tanda-tanda yang diperlihatkan (bintang menyala ke atas)
function sightsBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:40,color:'#fff'});
 const P=[[420,860],[700,760],[980,660],[1260,560],[1540,460]];
 quiet(()=>sv(b.t+.3,b.z,`<path d="${P.map((p,i)=>(i?'L':'M')+p[0]+' '+p[1]).join(' ')}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="8 10" opacity=".6"/>`,fullW,1920,1080,1.4));
 b.items.forEach((it,i)=>{const [x,y]=P[i],at=it[2];live(at,b.z,`left:${x-150}px;top:${y-70}px;width:300px;height:180px;text-align:center`,`<svg width="70" height="70"><polygon points="35,2 43,26 68,26 48,42 56,67 35,52 14,67 22,42 2,26 27,26" fill="${it[3]||YL}"/></svg><div class="ar" style="font-size:30px;color:${it[3]||YL};line-height:1.3">${it[1]}</div><div style="font:900 28px Inter;color:#fff">${it[0]}</div>`,(n,lt)=>{n.style.transform=`scale(${.5+.5*eo(lt/.35)})`;});sfx(at,'beep',.45);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:960px;width:1320px',{fs:30,color:YL});}
// ---------- fokus pada hari kiamat
function focusBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:38,color:'#fff'});
 ['SURGA','NERAKA','TANDA LAINNYA'].forEach((s,i)=>{live(b.t+.4+i*.15,b.z,`left:${300+i*300}px;top:${i%2?520:440}px;width:260px;height:80px;border:3px solid #fff;border-radius:40px;text-align:center`,`<div style="font:800 30px Inter;color:#fff;line-height:74px">${s}</div>`,(n,lt,t)=>{const d=t-b.dimAt;n.style.opacity*=d>0?Math.max(.22,1-d/.8):1;});});
 lineAt('SUDAH DILIHAT',b.t+.9,b.dimAt+.6,'left:300px;top:640px;width:900px',{fs:28,color:'#fff',align:'center'});
 live(b.focusAt,b.z,'left:1180px;top:420px;width:460px;height:460px',`<svg width="460" height="460">${[200,150,100].map((r,i)=>`<circle cx="230" cy="230" r="${r}" fill="none" stroke="${i===2?YL:'#fff'}" stroke-width="${i===2?7:3}"/>`).join('')}</svg><div style="position:absolute;left:0;top:190px;width:460px;text-align:center;font:900 40px Inter;color:${YL}">UMATKU</div>`,(n,lt)=>{n.style.transform=`scale(${1.3-.3*eo(lt/.5)})`;});sfx(b.focusAt,'impact',.65);
 lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:900px;width:1320px',{fs:38,color:YL});}
// ---------- gunting dari neraka, terus berulang
function scissorsBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:40,color:'#fff'});
 live(b.t+.3,b.z,'left:660px;top:440px;width:300px;height:300px',`<svg width="300" height="300" viewBox="0 0 300 300"><g class="a"><path d="M150 150 L280 90" stroke="${OR}" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="200" r="40" fill="none" stroke="${OR}" stroke-width="10"/><path d="M98 172 L150 150" stroke="${OR}" stroke-width="10"/></g><g class="b"><path d="M150 150 L280 210" stroke="${OR}" stroke-width="12" stroke-linecap="round"/><circle cx="70" cy="100" r="40" fill="none" stroke="${OR}" stroke-width="10"/><path d="M98 128 L150 150" stroke="${OR}" stroke-width="10"/></g><circle cx="150" cy="150" r="8" fill="#fff"/></svg>`,(n,lt)=>{const k=Math.abs(Math.sin(lt*2.6))*16;n.querySelector('.a').setAttribute('transform',`rotate(${k} 150 150)`);n.querySelector('.b').setAttribute('transform',`rotate(${-k} 150 150)`);});
 live(b.t+.5,b.z,'left:1040px;top:470px;width:560px',`<div style="font:900 40px Inter;color:#fff">LIDAH &amp; BIBIR</div><div class="cy" style="font:900 56px Inter;margin-top:16px"></div><div class="ct" style="font:700 26px 'DejaVu Sans Mono';color:${YL};margin-top:10px"></div>`,(n,lt,t)=>{const k=b.cuts.filter(x=>t>=x).length;const ph=k?((t-b.cuts[k-1])<.9?0:1):0;const cy=n.querySelector('.cy');cy.textContent=k?(ph?'↺ KEMBALI':'✂ DIGUNTING'):'✂ DIGUNTING';cy.style.color=k&&ph?GR:OR;n.querySelector('.ct').textContent=k?`× ${k} … TERUS BERULANG`:'';});
 b.cuts.forEach(x=>{sfx(x,'mark',.5);sfx(x+.9,'whoosh',.35);});
 lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:880px;width:1320px',{fs:34,color:OR});if(b.ref)chip(b.ref,b.t+1,'left:300px;top:950px',b.z,'#b8913f');}
// ---------- masyarakat terpecah belah
function splitBeat(b){frame(b.head,b.t,b.z);
 const pts=[];for(let i=0;i<36;i++){const a=i*2.399,r=24*Math.sqrt(i+1);pts.push([960+Math.cos(a)*r*1.4,560+Math.sin(a)*r]);}
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${pts.map(()=>`<circle r="11" fill="#fff"/>`).join('')}</svg>`,(n,lt,t)=>{const k=eio((t-b.rows[0][1])/1.2);n.querySelectorAll('circle').forEach((c,i)=>{const [x,y]=pts[i],side=x<960?-1:1,doubt=t>=b.rows[1][1],enemy=t>=b.rows[2][1];c.setAttribute('cx',x+side*k*260+(doubt?Math.sin(t*7+i)*6:0));c.setAttribute('cy',y);c.setAttribute('fill',enemy?OR:doubt?BL:'#fff');});});
 b.rows.forEach(([s,at],i)=>{chip((i+1)+' · '+s,at,`left:${300+i*460}px;top:880px`,b.z,[YL,BL,OR][i]);sfx(at,'impact',.5);});
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:38,color:'#fff'});}
// ---------- tarawih: blok rakaat
function rakBlocks(n,col,x,y,w=40,gap=8,per=10){let s='';for(let i=0;i<n;i++){s+=`<rect x="${x+(i%per)*(w+gap)}" y="${y+Math.floor(i/per)*(w+gap)}" width="${w}" height="${w}" rx="6" fill="${col}" data-f="${(i*.06).toFixed(2)}"/>`;}return s;}
function tarawihBeat(b){frame(b.head,b.t,b.z);
 if(b.kind==='a'){lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:40,color:'#fff'});
  quiet(()=>sv(b.t+.4,b.z,rakBlocks(20,YL,480,470,52,10),fullW,1920,1080,1));lineAt('20 RAKAAT TARAWIH',b.t+.6,b.z,'left:470px;top:600px;width:640px',{fs:40,color:YL,align:'left'});sfx(b.t+.4,'tick',.5);
  quiet(()=>sv(b.witAt,b.z,rakBlocks(2,GR,1200,470,52,10)+rakBlocks(1,GR,1340,470,52,10),fullW,1920,1080,.6));lineAt('+ WITIR 2 + 1',b.witAt+.2,b.z,'left:1190px;top:600px;width:400px',{fs:40,color:GR,align:'left'});sfx(b.witAt,'click',.5);
  lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:800px;width:1320px',{fs:36,color:'#fff'});return;}
 [[8,BL,'8 RAKAAT',360],[20,YL,'20 RAKAAT',1000]].forEach(([n,col,lab,x],i)=>{live(b.t+.2+i*.3,b.z,`left:${x}px;top:420px;width:560px;height:330px;border:3px solid ${col};border-radius:16px;background:#000;text-align:center`,`<svg width="520" height="120" style="margin-top:30px">${rakBlocks(n,col,(520-Math.min(n,10)*44)/2,0,36,8,10).replace(/data-f="[^"]*"/g,'')}</svg><div style="font:900 48px Inter;color:#fff">${lab}</div><div style="font:900 34px Inter;color:${GR};margin-top:12px">✓ BAIK</div>`,(n2,lt)=>{n2.style.transform=`translateY(${(1-eo(lt/.4))*30}px)`;});sfx(b.t+.2+i*.3,'impact',.5);});
 live(b.t+.4,b.z,'left:930px;top:540px;width:60px;text-align:center',`<div style="font:900 50px Inter;color:#fff">≈</div>`);
 lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:40,color:'#fff'});
 stamp(b.stamp,'left:700px;top:800px;z-index:4',b.stampAt,b.z,GR);sfx(b.stampAt,'stamp',.7);}
// ---------- urutan amalan berjemaah (dan yang disalahkan)
const RT=[['NIAT DI HATI','نِيَّةٌ'],['+ LAFAZ USHALLI','أُصَلِّي'],['ASTAGHFIRULLAHAL ‘AZHIM','أَسْتَغْفِرُ اللَّهَ'],['ZIKIR BERSAMA IMAM','ذِكْرٌ'],['DOA','دُعَاءٌ'],['SALAMAN & SELAWAT','صَلَوَاتٌ']];
function routineBeat(b){frame(b.head,b.t,b.z);
 RT.forEach((r,i)=>{const x=240+(i%3)*490,y=400+Math.floor(i/3)*230,at=b.on[i],cl=b.claim?b.claim[i]:null;
  live(b.t+.15+i*.06,b.z,`left:${x}px;top:${y}px;width:450px;height:190px;border:3px solid #fff;border-radius:16px;background:#000;text-align:center`,`<div class="ar" style="font-size:40px;line-height:1.5;margin-top:16px">${r[1]}</div><div class="tx" style="font:900 30px Inter;line-height:1.1;padding:0 12px">${r[0]}</div><div class="cl" style="position:absolute;left:0;bottom:-2px;width:100%;font:800 22px Inter;color:#000;background:${OR};border-radius:0 0 12px 12px;padding:6px 0;display:none"></div>`,(n,lt,t)=>{const on=at!=null&&t>=at;n.style.borderColor=on?(cl!=null&&t>=cl[0]?OR:YL):'#fff';n.style.opacity*=on?1:.35;n.querySelector('.ar').style.color=on?YL:'#fff';const c=n.querySelector('.cl');if(cl!=null&&t>=cl[0]){c.style.display='block';c.textContent='✗ '+cl[1];}else c.style.display='none';});
  if(at!=null&&at>b.t+.3)sfx(at,'click',.5);if(cl&&cl[0]<b.z)sfx(cl[0],'mark',.55);});
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:36,color:b.claim?OR:'#fff'});
 if(b.quote)b.quote.forEach(([s,at,end])=>lineAt(s,at,end||b.z,'left:300px;top:880px;width:1320px',{fs:38,color:OR}));}
// ---------- ziarah: subuh tanpa qunut
function visitBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:38,color:'#fff'});
 live(b.t+.3,b.z,'left:560px;top:470px;width:300px;text-align:center',`${MOSQ('#fff',200)}<div style="font:900 30px Inter;color:#fff;margin-top:8px">MASJID</div>`);
 live(b.t+.6,b.z,'left:1060px;top:500px;width:300px;text-align:center',`<svg width="200" height="150"><path d="M60 140 V50 Q100 10 140 50 V140" fill="none" stroke="${GR}" stroke-width="7"/><path d="M20 140 H180" stroke="${GR}" stroke-width="6"/><path d="M100 60 V110 M80 80 H120" stroke="${GR}" stroke-width="5"/></svg><div style="font:900 30px Inter;color:#fff;margin-top:14px">MAKAM</div><div style="font:700 24px Inter;color:${GR}">Imam Abu Hanifah</div>`);sfx(b.t+.6,'click',.4);
 chip(b.chip,b.chipAt,'left:690px;top:830px',b.z,YL);sfx(b.chipAt,'mark',.5);}
// ---------- timbal balik: anak ⇄ orang tua
function mirrorBeat(b){frame(b.head,b.t,b.z);
 [['ANAK',330],['ORANG TUA',1290]].forEach(([s,x],i)=>live(b.t+.2,b.z,`left:${x}px;top:520px;width:300px;height:120px;border:4px solid ${i?GR:YL};border-radius:60px;background:#000;text-align:center`,`<div style="font:900 40px Inter;color:#fff;line-height:112px">${s}</div>`));
 b.rows.forEach((r,j)=>{const y=j?690:440;[0,1].forEach(d=>{const at=r[1+d];live(at,b.z,`left:660px;top:${y+(d?70:0)}px;width:600px;text-align:center`,`<div style="font:800 28px Inter;color:${d?GR:YL}">${d?'◀ ':''}${r[0]}${d?'':' ▶'}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.4))*(d?60:-60)}px)`;});sfx(at,'whoosh',.4);});});
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:38,color:'#fff'});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:900px;width:1320px',{fs:36,color:YL});}
// ---------- kewajiban orang tua kepada anak (6 kotak)
const DUTY=[['NAMA YANG BAIK','الِاسْمُ الْحَسَنُ'],['AQIQAH','الْعَقِيقَةُ'],['NAFKAH HALAL','النَّفَقَةُ الْحَلَالُ'],['AJARKAN AGAMA','التَّعْلِيمُ'],['SEKOLAH AGAMA','الْمَدْرَسَةُ'],['NIKAHKAN','التَّزْوِيجُ']];
function dutyBeat(b){frame(b.head,b.t,b.z);
 DUTY.forEach((d,i)=>{const x=240+(i%3)*490,y=360+Math.floor(i/3)*250,at=b.on[i];
  live(b.t+.15+i*.06,b.z,`left:${x}px;top:${y}px;width:450px;height:210px;border:3px solid #fff;border-radius:16px;background:#000;text-align:center`,`<div style="font:700 20px 'DejaVu Sans Mono';color:${YL};margin-top:16px">0${i+1}</div><div class="ar" style="font-size:36px;line-height:1.5">${d[1]}</div><div style="font:900 32px Inter;line-height:1.1">${d[0]}</div>`,(n,lt,t)=>{const on=at!=null&&t>=at,cur=on&&(b.on.slice(i+1).every(x=>x==null||t<x));n.style.borderColor=on?(cur?YL:GR):'#fff';n.style.background=cur?YL:'#000';n.style.color=cur?'#000':'#fff';n.style.opacity*=on?1:.3;n.querySelector('.ar').style.color=cur?'#000':on?GR:'#fff';});
  if(at!=null&&at>b.t+.3)sfx(at,'impact',.5);});
 if(b.notes)b.notes.forEach(([s,at,end])=>lineAt(s,at,end||b.z,'left:300px;top:900px;width:1320px',{fs:34,color:YL}));}
// ---------- kisah yang dituturkan → pelajarannya
function lessonBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:230px;top:360px;width:680px;height:400px;border:3px solid '+OR+';border-radius:16px;background:#000;padding:30px;box-sizing:border-box',`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${OR}">DALAM KISAH ITU</div><div style="font:900 40px Inter;color:#fff;line-height:1.15;margin-top:18px">${esc(b.story)}</div><div style="font:700 28px Inter;color:#fff;opacity:.85;margin-top:18px;line-height:1.25">${esc(b.storySub||'')}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.4))*30}px)`;});sfx(b.t+.2,'paper',.5);
 live(b.lessonAt-.1,b.z,'left:930px;top:510px;width:60px;text-align:center',`<div style="font:900 60px Inter;color:${YL}">▶</div>`);
 live(b.lessonAt,b.z,'left:1010px;top:360px;width:680px;height:400px;border:3px solid '+YL+';border-radius:16px;background:#000;padding:30px;box-sizing:border-box',`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${YL}">PELAJARANNYA</div>${b.ar?`<div class="ar" style="font-size:44px;color:${YL};line-height:1.5;margin-top:10px">${b.ar}</div>`:''}<div style="font:900 40px Inter;color:#fff;line-height:1.15;margin-top:10px">${esc(b.lesson)}</div><div style="font:700 28px Inter;color:#fff;opacity:.85;margin-top:16px;line-height:1.25">${esc(b.lessonSub||'')}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.4))*40}px)`;});sfx(b.lessonAt,'impact',.6);}
// ---------- override sumber Ep50
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'تقرض شفاههم بمقاريض من نار · خطباء الفتنة · يمنعن أولادهن ألبانهن',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Musnad Ahmad','أحمد'],['Tafsir ath-Thabari','الطبري'],['Shahih Ibni Hibban','ابن حبان'],['al-Kaba’ir','الذهبي'],['Fatawa Ibni Baz','ابن باز']],results:[
 {title:'Musnad Ahmad · Anas bin Malik',tag:'HASAN',ar:'مَرَرْتُ لَيْلَةَ أُسْرِيَ بِي عَلَى قَوْمٍ تُقْرَضُ شِفَاهُهُمْ بِمَقَارِيضَ مِنْ نَارٍ',sub:'“Para khatib umatmu yang mengatakan apa yang tidak mereka kerjakan.”'},
 {title:'Tafsir ath-Thabari & Abu Ya‘la · riwayat panjang',tag:'LEMAH',ar:'كُلَّمَا قُرِضَتْ عَادَتْ … هَؤُلَاءِ خُطَبَاءُ الْفِتْنَةِ',sub:'Lafaz “khatib-khatib fitnah”.'},
 {title:'Shahih Ibni Hibban · Abu Umamah',tag:'SHAHIH',ar:'هَؤُلَاءِ اللَّاتِي يَمْنَعْنَ أَوْلَادَهُنَّ أَلْبَانَهُنَّ',sub:'Perempuan yang menahan air susunya dari anaknya.'},
 {title:'Fatawa Ibni Baz & al-Lajnah ad-Da’imah',tag:'PALSU',ar:'رَأَيْتُ امْرَأَةً مُعَلَّقَةً بِشَعْرِهَا يَغْلِي دِمَاغُهَا …',sub:'Kisah ‘Ali & Fatimah: “batil, tidak ada asalnya”.'}
 ],det:{title:'RINCIAN SUMBER',ar:'الْإِسْرَاءُ · الْمِعْرَاجُ',rows:[
 ['01 · GUNTING','Bibir digunting: Ahmad, hasan; “khatib fitnah”: lemah.'],
 ['02 · MENYUSUI','Lafaz “kelopak mata” tidak ditemukan; makna serupa shahih.'],
 ['03 · BAKTI ANAK','“Berbaktilah kepada anakmu”: lemah; “anakmu punya hak”: Muslim.'],
 ['04 · QUNUT','Kisah Imam asy-Syafi‘i: masyhur, tanpa sanad yang pasti.'],
 ['05 · FATIMAH','Kisah perempuan disiksa: dinilai palsu oleh ulama.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
