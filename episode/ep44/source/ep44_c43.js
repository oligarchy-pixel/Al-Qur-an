// ===== EP43 · komponen baru: batu terbelah & unta, shaihah, langkah yang ditanya, tetangga masjid =====
const CAMEL2=(c,w=300)=>`<svg width="${w}" height="${w*.8}" viewBox="0 0 300 240"><path d="M40 70 Q30 40 52 34 Q66 32 70 46 L74 70 Q80 96 96 110 Q110 70 140 70 Q160 40 180 70 Q196 50 214 76 Q240 100 238 132 Q236 150 222 156 L222 226 M206 158 L206 226 M118 160 L118 226 M102 156 L102 226 M222 156 Q170 170 110 160 Q92 156 90 130 Q84 112 74 100 Q60 84 58 70" fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="44" r="4" fill="${c}"/></svg>`;
// batu terbelah, unta dan anaknya keluar (tanpa figur manusia)
function rockBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:38,color:'#fff'});
 quiet(()=>sv(b.t+.1,b.z,`<path d="M160 930 L520 590 L700 690 L960 480 L1220 690 L1400 590 L1760 930" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" data-d="2600"/>`+lineSvg(160,930,1760,930,'#fff',3,.3),fullW,1920,1080,1.0));
 const ROCK=`<svg width="460" height="300" viewBox="0 0 460 300"><path class="l" d="M20 290 L40 120 L120 40 L240 18 L360 50 L440 150 L430 290Z" fill="#000" stroke="${OR}" stroke-width="7" stroke-linejoin="round"/></svg>`;
 live(b.t+.4,b.z,'left:730px;top:560px;width:460px;height:300px',ROCK,(n,lt,t)=>{const d=t-b.crackAt;n.style.transform=d<0?`translateX(${t>b.okAt?Math.sin(t*40)*4:0}px) scale(${.8+.2*eo(lt/.4)})`:`scale(${1+d*.25})`;n.style.opacity=d<0?1:clamp(1-d/.7);});
 live(b.crackAt-.05,b.crackAt+.8,'left:730px;top:560px;width:460px;height:300px',`<svg width="460" height="300"><path d="M240 18 L210 90 L262 150 L220 220 L250 290" fill="none" stroke="${YL}" stroke-width="8"/></svg>`);
 if(b.okAt){chip('DOA DIKABULKAN',b.okAt,'left:230px;top:480px',b.z,'#b8913f');sfx(b.okAt,'beep',.5);}
 sfx(b.crackAt,'impact',1);flash(b.crackAt,.45);punch(b.crackAt,b.crackAt+1.2,960,640,1.06);
 live(b.camelAt,b.z,'left:600px;top:600px;width:340px;height:272px',CAMEL2(YL,340),(n,lt)=>{n.style.transform=`scale(${.4+.6*eo(lt/.6)})`;n.style.transformOrigin='50% 100%';});sfx(b.camelAt,'whoosh',.7);
 live(b.calfAt,b.z,'left:990px;top:600px;width:340px;height:272px',CAMEL2(GR,340),(n,lt)=>{n.style.transform=`scale(${.4+.6*eo(lt/.6)}) scaleX(-1)`;n.style.transformOrigin='50% 100%';});sfx(b.calfAt,'impact',.6);
 lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:400px;width:1320px',{fs:32,color:YL,weight:700});
 stamp(b.stamp,'left:1330px;top:470px;z-index:4',b.sameAt,b.z,GR);sfx(b.sameAt,'stamp',.7);}
// shaihah: rumah pahatan gunung + gelombang suara
function shoutBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>arw(node(esc(b.ar1),'left:230px;top:330px;width:1460px;text-align:center;font-size:58px;color:#fff'),b.ar1At,b.ar1Dur,{t1:b.z}));sfx(b.ar1At,'mark',.5);
 quiet(()=>arw(node(esc(b.ar2),'left:230px;top:430px;width:1460px;text-align:center;font-size:50px;color:'+OR),b.ar2At,b.ar2Dur,{t1:b.z}));sfx(b.ar2At,'mark',.5);
 let f='';for(let i=0;i<4;i++){const x=40+i*300;f+=`<path d="M${x} 250 V110 L${x+100} 50 L${x+200} 110 V250" fill="none" stroke="#fff" stroke-width="5"/><rect x="${x+70}" y="150" width="60" height="100" fill="none" stroke="#fff" stroke-width="4"/>`;}
 live(b.t+.2,b.z,'left:360px;top:600px;width:1240px;height:270px',`<svg width="1240" height="270">${f}<path d="M0 260 H1240" stroke="#fff" stroke-width="4"/></svg>`,(n,lt,t)=>{const d=t-b.shoutAt;n.style.transform=d>0&&d<2.5?`translate(${Math.sin(t*45)*9*(1-d/2.5)}px,${Math.cos(t*38)*5*(1-d/2.5)}px)`:'';n.style.opacity*=d>1.5?Math.max(.25,1-(d-1.5)/1.5):1;});
 live(b.shoutAt,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${[0,1,2,3,4].map(i=>`<circle class="r" cx="960" cy="740" r="10" fill="none" stroke="${YL}" stroke-width="5"/>`).join('')}</svg>`,(n,lt)=>{n.querySelectorAll('.r').forEach((c,i)=>{const u=((lt-i*.35)%1.8+1.8)%1.8/1.8;c.setAttribute('r',20+u*900);c.style.opacity=(lt>i*.35?(1-u)*.8:0)*clamp(1-(lt-6)/1);});});
 sfx(b.shoutAt,'impact',1);sfx(b.shoutAt+.35,'whoosh',.8);flash(b.shoutAt,.5);chip('PAGI HARI · مُصْبِحِينَ',b.shoutAt+.4,'left:800px;top:900px',b.z,'#b8913f');
 stamp(b.stamp,'left:1320px;top:560px;z-index:4',b.stampAt,b.z,OR);sfx(b.stampAt,'stamp',.7);}
// setiap langkah ditanya
function stepsBeat(b){frame(b.head,b.t,b.z);quiet(()=>arw(node(esc(b.ar),'left:230px;top:330px;width:1460px;text-align:center;font-size:50px;color:#fff;line-height:1.5'),b.arAt,b.arDur,{t1:b.z}));sfx(b.arAt,'mark',.5);
 b.steps.forEach((s,i)=>{const x=300+i*230,y=i%2?650:690;live(s,b.z,`left:${x}px;top:${y}px;width:120px;height:150px`,`<svg width="120" height="150"><ellipse cx="60" cy="88" rx="26" ry="44" fill="none" stroke="${i===b.steps.length-1?YL:'#fff'}" stroke-width="5"/></svg><div style="position:absolute;left:0;top:-58px;width:120px;text-align:center;font:900 48px Inter;color:${YL}">?</div>`,(n,lt)=>{n.style.transform=`scale(${.5+.5*eo(lt/.3)})`;});sfx(s,'tick',.55);});
 lineAt(b.tr,b.trAt,b.z,'left:300px;top:870px;width:1320px',{fs:38,color:YL});if(b.ref)chip(b.ref,b.t+.5,'left:790px;top:560px',b.z,'#b8913f');}
// tetangga masjid: 40 rumah ke empat arah
function nbrBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:860px;top:560px;width:200px;height:180px',`<svg width="200" height="180"><path d="M40 170 V90 Q100 20 160 90 V170Z" fill="none" stroke="${YL}" stroke-width="7"/><path d="M100 30 V8" stroke="${YL}" stroke-width="5"/><rect x="80" y="120" width="40" height="50" fill="none" stroke="${YL}" stroke-width="5"/></svg>`,(n,lt)=>{n.style.transform=`scale(${.6+.4*eo(lt/.4)})`;});sfx(b.t+.2,'impact',.5);
 lineAt('MASJID',b.t+.3,b.z,'left:810px;top:750px;width:300px',{fs:26,color:YL,weight:800});
 const D=[['DEPAN',960,400,0],['BELAKANG',960,880,180],['KIRI',520,650,270],['KANAN',1400,650,90]];
 D.forEach((d,i)=>{const at=b.at[i];live(at,b.z,`left:${d[1]-150}px;top:${d[2]-55}px;width:300px;height:110px;text-align:center`,`<div style="font:900 52px Inter;color:#fff;line-height:1">40</div><div style="font:800 22px Inter;color:${YL};margin-top:6px">RUMAH · ${d[0]}</div>`,(n,lt)=>{n.style.transform=`scale(${.6+.4*eo(lt/.3)})`;});sfx(at,'click',.5);});
 quiet(()=>sv(b.at[0]-.1,b.z,[[960,555,960,470],[960,745,960,820],[855,650,690,650],[1065,650,1230,650]].map(([a,c,d,e])=>lineSvg(a,c,d,e,'#fff',4,0)).join(''),fullW,1920,1080,.5));
 if(b.sub)lineAt(b.sub,b.subAt,b.z,'left:300px;top:960px;width:1320px',{fs:30,color:'#fff',weight:700});}
// ---------- override sumber Ep44
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'لا تدخلوا مساكن الذين ظلموا · أول ما يحاسب · يخطو خطوة',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Shahih al-Bukhari','البخاري'],['Sunan at-Tirmidzi','الترمذي'],['al-Muwaththa’','مالك'],['Dha‘if al-Jami‘','الألباني'],['al-Kaba’ir','الذهبي']],results:[
 {title:'Shahih al-Bukhari & Muslim · Ibnu ‘Umar',tag:'SHAHIH',ar:'لَا تَدْخُلُوا مَسَاكِنَ الَّذِينَ ظَلَمُوا أَنْفُسَهُمْ إِلَّا أَنْ تَكُونُوا بَاكِينَ',sub:'Diucapkan Nabi ﷺ ketika melewati al-Hijr.'},
 {title:'Sunan at-Tirmidzi & an-Nasa’i',tag:'SHAHIH',ar:'إِنَّ أَوَّلَ مَا يُحَاسَبُ بِهِ الْعَبْدُ يَوْمَ الْقِيَامَةِ مِنْ عَمَلِهِ صَلَاتُهُ',sub:'Ucapan Yahya bin Sa‘id: al-Muwaththa’ (balaghat).'},
 {title:'Dha‘if al-Jami‘ 5203 · Abu Nu‘aim',tag:'LEMAH',ar:'مَا مِنْ عَبْدٍ يَخْطُو خَطْوَةً إِلَّا سُئِلَ عَنْهَا مَا أَرَادَ بِهَا',sub:'Dari Ibnu Mas‘ud; dinilai lemah oleh al-Albani.'},
 {title:'Shahih al-Bukhari · Abu Hurairah',tag:'SHAHIH',ar:'مَنْ كَانَتْ عِنْدَهُ مَظْلِمَةٌ لِأَخِيهِ فَلْيَتَحَلَّلْهُ مِنْهُ الْيَوْمَ',sub:'“…sebelum tidak ada lagi dinar dan dirham.”'}
 ],det:{title:'RINCIAN SUMBER',ar:'الْحِجْرُ · الصَّلَاةُ',rows:[
 ['01 · AL-HIJR','“Jangan masuki tempat orang zalim kecuali menangis”: shahih.'],
 ['02 · LANGKAH','“Setiap langkah ditanya”: Abu Nu‘aim, lemah.'],
 ['03 · JAMAAH','“La shalata li-jar al-masjid”: ucapan ‘Ali; versi marfu‘ lemah.'],
 ['04 · 5 BALASAN','Lima balasan salat: adz-Dzahabi, as-Samarqandi, tanpa sanad.'],
 ['05 · MAZHLIMAH','“Minta halal hari ini”: al-Bukhari, shahih.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
