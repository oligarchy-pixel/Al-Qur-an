// ===== EP44 · komponen baru: sarang lebah, terbang, madu, sengat, botol, sendok, kunci-obat, daun gugur, sarang 5 sifat, timbangan adil, 6 perkara, beras fitrah, kerabat — tanpa figur manusia =====
const HONEY=['#f2c14e','#d98a1e','#a8571a'];
const BEE=(c=YL,w=220)=>`<svg width="${w}" height="${w*.7}" viewBox="0 0 220 154"><ellipse cx="92" cy="40" rx="34" ry="24" fill="none" stroke="#fff" stroke-width="5" transform="rotate(-20 92 40)"/><ellipse cx="128" cy="38" rx="30" ry="21" fill="none" stroke="#fff" stroke-width="5" transform="rotate(18 128 38)"/><ellipse cx="110" cy="96" rx="62" ry="40" fill="#000" stroke="${c}" stroke-width="6"/><path d="M92 58 Q84 96 92 134 M118 57 Q110 96 118 135 M144 64 Q138 96 144 128" fill="none" stroke="${c}" stroke-width="9"/><circle cx="46" cy="90" r="18" fill="#000" stroke="${c}" stroke-width="6"/><path d="M172 96 L198 96" stroke="${c}" stroke-width="6" stroke-linecap="round"/><path d="M38 74 Q30 54 20 50 M50 72 Q50 52 42 44" fill="none" stroke="${c}" stroke-width="4" stroke-linecap="round"/></svg>`;
const hexPts=(cx,cy,r)=>Array.from({length:6},(_,i)=>{const a=Math.PI/180*(60*i-30);return `${(cx+r*Math.cos(a)).toFixed(1)},${(cy+r*Math.sin(a)).toFixed(1)}`;}).join(' ');
const bob=(n,lt,amp=6)=>{n.style.transform=`translateY(${Math.sin(lt*6)*amp}px)`;};
// ---------- sarang di tiga tempat
function hiveBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:44,color:YL});
 quiet(()=>sv(b.t+.2,b.z,[[0,0],[1,0],[2,0],[.5,1],[1.5,1]].map(([i,j],k)=>`<polygon points="${hexPts(860+i*100,440+j*86,52)}" fill="none" stroke="${YL}" stroke-width="4" data-d="330" data-del="${k*.12}"/>`).join(''),fullW,1920,1080,.7));
 const C=[['GUNUNG','مِنَ الْجِبَالِ',`<path d="M20 150 L90 40 L130 100 L160 70 L220 150Z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>`],['POHON','وَمِنَ الشَّجَرِ',`<circle cx="120" cy="66" r="50" fill="none" stroke="${GR}" stroke-width="6"/><path d="M120 116 V150 M90 150 H150" stroke="#fff" stroke-width="6"/>`],['BUATAN MANUSIA','وَمِمَّا يَعْرِشُونَ',`<rect x="62" y="44" width="116" height="100" rx="8" fill="none" stroke="${BL}" stroke-width="6"/><path d="M62 78 H178 M62 110 H178" stroke="${BL}" stroke-width="4"/><path d="M110 144 h20" stroke="#fff" stroke-width="8"/>`]];
 C.forEach((c,i)=>{const x=290+i*460,at=b.at[i];live(at,b.z,`left:${x}px;top:600px;width:420px;height:330px;border:3px solid ${i===0?'#fff':i===1?GR:BL};border-radius:16px;background:#000;text-align:center`,`<svg width="240" height="160" style="margin-top:14px">${c[2]}</svg><div class="ar" style="font-size:38px;color:${YL};line-height:1.3">${c[1]}</div><div style="font:900 32px Inter;color:#fff;margin-top:4px">${c[0]}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.4))*30}px)`;});sfx(at,'impact',.45);});}
// ---------- lebah terbang dari buah ke buah
function flyBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:44,color:'#fff'});
 const F=[[420,700],[760,560],[1100,720],[1460,580]];
 quiet(()=>sv(b.t+.3,b.z,`<path d="M300 760 C420 560 620 520 760 600 S1000 800 1100 740 S1380 520 1520 600" fill="none" stroke="${YL}" stroke-width="4" stroke-dasharray="14 14" opacity=".7"/>`+F.map(([x,y],i)=>`<circle cx="${x}" cy="${y+90}" r="34" fill="none" stroke="${[OR,GR,BL,OR][i]}" stroke-width="6" data-d="214" data-del="${.2+i*.25}"/><path d="M${x} ${y+56} q10 -22 26 -26" fill="none" stroke="${GR}" stroke-width="5" data-d="40" data-del="${.4+i*.25}"/>`).join(''),fullW,1920,1080,.6));
 const P=[[300,760],[760,600],[1100,740],[1520,600]];
 live(b.t+.4,b.z,'left:0;top:0;width:170px;height:119px',BEE(YL,170),(n,lt)=>{const u=clamp(lt/(b.z-b.t-1.2))*3,i=Math.min(2,Math.floor(u)),f=eio(u-i),a=P[i],c=P[i+1];const x=a[0]+(c[0]-a[0])*f-85,y=a[1]+(c[1]-a[1])*f-180+Math.sin(lt*9)*10;n.style.transform=`translate(${x}px,${y}px) rotate(${Math.sin(lt*5)*6}deg)`;});
 sfx(b.t+.4,'whoosh',.45);lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:900px;width:1320px',{fs:36,color:YL});chip('ذُلُلًا · DENGAN MUDAH',b.l2[1]+.4,'left:1360px;top:410px',b.z,GR);sfx(b.l2[1],'mark',.4);}
// ---------- madu bermacam warna dalam toples
function honeyBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>arw(node(esc(b.ar),'left:230px;top:325px;width:1460px;text-align:center;font-size:54px;color:#fff'),b.arAt,b.arDur,{t1:b.z}));sfx(b.arAt,'mark',.45);
 const bands=HONEY.map((c,i)=>`<rect class="hb" data-i="${i}" x="14" y="300" width="232" height="0" fill="${c}"/>`).join('');
 live(b.t+.3,b.z,'left:830px;top:470px;width:260px;height:330px',`<svg width="260" height="330"><defs><clipPath id="jar44"><path d="M40 40 H220 V70 Q248 90 248 130 V300 Q248 324 224 324 H36 Q12 324 12 300 V130 Q12 90 40 70Z"/></clipPath></defs><g clip-path="url(#jar44)">${bands}</g><path d="M40 40 H220 V70 Q248 90 248 130 V300 Q248 324 224 324 H36 Q12 324 12 300 V130 Q12 90 40 70Z" fill="none" stroke="#fff" stroke-width="6"/><rect x="30" y="14" width="200" height="30" rx="6" fill="none" stroke="${YL}" stroke-width="6"/></svg>`,(n,lt)=>{n.querySelectorAll('.hb').forEach(r=>{const i=+r.dataset.i,k=eo((lt-.3-i*.7)/1.1),h=k*80;r.setAttribute('height',h);r.setAttribute('y',324-80*i-h);});});
 b.fill.forEach((t,i)=>sfx(t,'draw',.35));
 HONEY.forEach((c,i)=>live(b.fill[i],b.z,`left:${i<2?400:1180}px;top:${i===1?720:520+(i?0:60)}px;width:340px`,`<div style="display:flex;align-items:center;gap:16px;${i<2?'justify-content:flex-end':''}"><span style="width:38px;height:38px;border-radius:50%;background:${c};order:${i<2?2:0}"></span><span style="font:800 28px Inter;color:#fff">${['KUNING','KEEMASAN','COKLAT'][i]}</span></div>`));
 lineAt(b.l1[0],b.l1[1],b.z,'left:300px;top:420px;width:1320px',{fs:36,color:YL});
 lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:860px;width:1320px',{fs:44,color:GR});chip('فِيهِ شِفَاءٌ لِلنَّاسِ',b.l2[1]+.3,'left:820px;top:930px',b.z,GR);sfx(b.l2[1],'impact',.6);}
// ---------- serangga bersengat (abstrak) & pengecualian lebah
function stingBeat(b){frame(b.head,b.t,b.z);
 const BUG=`<svg width="135" height="105" viewBox="0 0 90 70"><ellipse cx="40" cy="38" rx="26" ry="16" fill="none" stroke="${OR}" stroke-width="5"/><path d="M66 38 L84 38" stroke="${OR}" stroke-width="5" stroke-linecap="round"/><ellipse cx="34" cy="14" rx="14" ry="9" fill="none" stroke="#fff" stroke-width="3"/><ellipse cx="50" cy="14" rx="12" ry="8" fill="none" stroke="#fff" stroke-width="3"/></svg>`;
 for(let i=0;i<10;i++){const x=310+(i%5)*270,y=380+Math.floor(i/5)*140,t0=b.t+.2+i*.12;live(t0,b.z,`left:${x}px;top:${y}px;width:135px;height:105px`,BUG,(n,lt)=>bob(n,lt+i,4));}
 sfx(b.t+.3,'whoosh',.4);
 lineAt('✗  '+b.no[0],b.no[1],b.z,'left:300px;top:690px;width:1320px',{fs:44,color:OR});sfx(b.no[1],'mark',.45);
 lineAt('✓  '+b.yes[0],b.yes[1],b.z,'left:300px;top:780px;width:1320px',{fs:44,color:YL});sfx(b.yes[1],'impact',.55);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:900px;width:1320px',{fs:30,color:'#fff',weight:700});}
// ---------- lewat mana madu keluar?
function beeQBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>arw(node(esc(b.ar),'left:230px;top:325px;width:1460px;text-align:center;font-size:56px;color:#fff'),b.arAt,b.arDur,{t1:b.z}));sfx(b.arAt,'mark',.45);
 live(b.t+.3,b.z,'left:600px;top:500px;width:360px;height:252px',BEE(YL,360),(n,lt)=>bob(n,lt));
 live(b.qAt,b.ansAt+.2,'left:1100px;top:500px;width:300px;height:220px;text-align:center',`<div style="font:900 130px Inter;color:${YL};line-height:1.15">?</div><div style="font:900 34px Inter;color:#fff;margin-top:14px">LEWAT MANA?</div>`,(n,lt)=>{n.style.transform=`scale(${.6+.4*eo(lt/.3)})`;});sfx(b.qAt,'beep',.5);
 live(b.ansAt,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path d="M640 640 Q560 700 600 790" fill="none" stroke="${YL}" stroke-width="5" stroke-dasharray="10 10"/><path d="M600 800 q-26 40 0 56 q26 -16 0 -56Z" fill="${HONEY[0]}"/></svg>`);
 live(b.ansAt,b.z,'left:1060px;top:520px;width:640px',`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${GR}">MENURUT KITAB TAFSIR</div><div style="font:900 54px Inter;color:#fff;line-height:1.1;margin-top:12px">DARI <span style="color:${YL}">MULUT</span> LEBAH</div><div style="font:700 28px Inter;color:#fff;opacity:.85;margin-top:16px">diproses di perutnya, lalu dikeluarkan lewat mulut</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(lt/.4))*40}px)`;});sfx(b.ansAt,'impact',.6);}
// ---------- botol madu diminum sekaligus
function bottleBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:46,color:'#fff'});
 live(b.t+.3,b.z,'left:820px;top:440px;width:280px;height:420px',`<svg width="280" height="420"><defs><clipPath id="bt44"><path d="M105 20 H175 V110 Q240 140 240 210 V380 Q240 404 216 404 H64 Q40 404 40 380 V210 Q40 140 105 110Z"/></clipPath></defs><rect class="lv" x="0" y="150" width="280" height="260" fill="${HONEY[1]}" clip-path="url(#bt44)"/><path d="M105 20 H175 V110 Q240 140 240 210 V380 Q240 404 216 404 H64 Q40 404 40 380 V210 Q40 140 105 110Z" fill="none" stroke="#fff" stroke-width="6"/><text x="140" y="300" text-anchor="middle" font-family="Inter" font-weight="900" font-size="40" fill="#000">MADU</text></svg>`,(n,lt,t)=>{const k=eio((t-b.drinkAt)/2.2),y=150+k*254;const r=n.querySelector('.lv');r.setAttribute('y',y);});
 sfx(b.drinkAt,'whoosh',.5);sfx(b.drinkAt+1,'whoosh',.4);
 chip('SEBOTOL SEKALIGUS',b.drinkAt+.2,'left:1160px;top:520px',b.z,YL);
 lineAt(b.q[0],b.q[1],b.z,'left:300px;top:900px;width:1320px',{fs:40,color:'#fff'});
 stamp(b.stamp,'left:1180px;top:700px;z-index:4',b.stampAt,b.z,OR);sfx(b.stampAt,'stamp',.7);}
// ---------- percakapan tanpa figur: hanya gelembung teks
function chatBeat(b){frame(b.head,b.t,b.z);b.lines.forEach((l,i)=>{const right=!!l[3],y=340+i*190,x=right?760:230,col=right?'#fff':YL;
 const n=node(`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${col}">${esc(l[0])}</div><div style="font:800 40px Inter;color:${col};line-height:1.18;margin-top:10px">${esc(l[1])}</div>`,`left:${x}px;top:${y}px;width:930px;min-height:150px;padding:20px 26px;box-sizing:border-box;border:3px solid ${col};border-radius:${right?'22px 22px 4px 22px':'22px 22px 22px 4px'};background:#000`,'dimmable');show(n,l[2],right?'left':'up',b.z,.4);sfx(l[2],'click',.45);});}
// ---------- percobaan minum madu (KE-1 … KE-4)
function triesBeat(b){frame(b.head,b.t,b.z);
 for(let i=0;i<4;i++){const x=300+i*340,m=b.marks[i];
  live(b.t+.15+i*.12,b.z,`left:${x}px;top:420px;width:300px;height:330px;border:3px solid ${'#fff'};border-radius:16px;background:#000;text-align:center`,`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${YL};margin-top:18px">KE-${i+1}</div><svg width="140" height="150" style="margin-top:10px"><path d="M30 30 H110 L100 140 H40Z" fill="none" stroke="#fff" stroke-width="6"/><path d="M36 70 H104 L100 140 H40Z" fill="${HONEY[0]}"/></svg><div class="mk" style="font:900 30px Inter;margin-top:8px"></div>`,(n,lt,t)=>{const mk=n.querySelector('.mk');if(m&&t>=m[0]){mk.textContent=(m[1]?'✓ ':'✗ ')+m[2];mk.style.color=m[1]?GR:OR;n.style.borderColor=m[1]?GR:OR;}else{mk.textContent='';n.style.borderColor='#fff';}});
  if(m&&m[0]>b.t+.2)sfx(m[0],m[1]?'impact':'mark',m[1]?.7:.5);}
 if(b.line)lineAt(b.line[0],b.line[1],b.z,'left:300px;top:340px;width:1320px',{fs:40,color:'#fff'});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:820px;width:1320px',{fs:44,color:b.footCol||YL});}
// ---------- kadar: sesendok vs empat sendok
function spoonBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:46,color:'#fff'});
 const SP=c=>`<svg width="120" height="260"><ellipse cx="60" cy="58" rx="40" ry="52" fill="none" stroke="${c}" stroke-width="6"/><ellipse cx="60" cy="62" rx="26" ry="34" fill="${HONEY[0]}"/><path d="M60 110 V250" stroke="${c}" stroke-width="10" stroke-linecap="round"/></svg>`;
 for(let i=0;i<4;i++){const at=i?b.fourAt+(i-1)*.35:b.oneAt;live(at,b.z,`left:${560+i*220}px;top:470px;width:120px;height:260px`,SP(i?GR:YL),(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*-40}px)`;});sfx(at,'tick',.5);}
 lineAt('SESENDOK?',b.oneAt+.1,b.z,'left:330px;top:560px;width:220px',{fs:34,color:YL,align:'right'});
 lineAt('MESTINYA EMPAT SENDOK',b.fourAt+.4,b.z,'left:300px;top:780px;width:1320px',{fs:44,color:GR});
 stamp(b.stamp,'left:1380px;top:520px;z-index:4',b.stampAt,b.z,GR);sfx(b.stampAt,'stamp',.7);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:880px;width:1320px',{fs:32,color:'#fff',weight:700});}
// ---------- setiap penyakit ada obatnya (gembok & kunci)
function cureBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:44,color:YL});
 const LK=`<svg width="120" height="140"><path d="M30 60 V40 Q30 10 60 10 Q90 10 90 40 V60" fill="none" stroke="currentColor" stroke-width="8" class="sh"/><rect x="16" y="60" width="88" height="72" rx="10" fill="none" stroke="currentColor" stroke-width="8"/><circle cx="60" cy="94" r="9" fill="currentColor"/></svg>`;
 for(let i=0;i<5;i++){const x=300+i*270,old=b.old&&i===4,at=b.at[i];
  live(b.t+.3+i*.1,b.z,`left:${x}px;top:450px;width:240px;height:340px;text-align:center;color:#fff`,`<div class="lk">${LK}</div><div class="lb" style="font:800 26px Inter;margin-top:10px">${old?'TUA · الْهَرَم':'PENYAKIT'}</div><div class="ky" style="font:900 30px Inter;margin-top:14px"></div>`,(n,lt,t)=>{const on=t>=at;const c=old?(on?OR:'#fff'):(on?GR:'#fff');n.style.color=c;n.querySelector('.ky').textContent=on?(old?'✗ TAK ADA OBAT':'🔑 ADA OBATNYA'):'';const sh=n.querySelector('.sh');sh.style.transform=on&&!old?'translateY(-14px)':'';});
  if(at<b.z)sfx(at,old?'mark':'click',.45);}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:860px;width:1320px',{fs:38,color:b.old?OR:'#fff'});}
// ---------- daun gugur: sakit menggugurkan dosa
function leafBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:44,color:'#fff'});
 quiet(()=>sv(b.t+.3,b.z,`<path d="M960 960 V620 M960 760 L820 660 M960 700 L1100 600 M960 640 L880 560" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" data-d="900"/>`+lineSvg(700,960,1220,960,'#fff',3,.2),fullW,1920,1080,.9));
 const L=[[820,650],[880,550],[1100,590],[1020,560],[760,640],[1140,620],[930,520]];
 L.forEach(([x,y],i)=>{const fall=b.fallAt+i*.45;live(b.t+.8+i*.1,b.z,`left:${x-30}px;top:${y-30}px;width:120px;height:60px`,`<svg width="60" height="60"><path d="M6 30 Q30 0 54 30 Q30 60 6 30Z" fill="${GR}"/></svg><span style="position:absolute;left:58px;top:16px;font:800 18px Inter;color:#fff;opacity:0" class="tg">DOSA</span>`,(n,lt,t)=>{const d=t-fall;n.querySelector('.tg').style.opacity=d>0?clamp(1-(d-1.5)):0;n.style.transform=d>0?`translate(${Math.sin(d*3+i)*40}px,${Math.min(d*150,330+i*10)}px) rotate(${d*80}deg)`:'';});if(i<4)sfx(fall,'tick',.35);});
 lineAt(b.l2[0],b.l2[1],b.z,'left:300px;top:420px;width:1320px',{fs:36,color:GR});if(b.ref)chip(b.ref,b.t+1.2,'left:1240px;top:880px',b.z,'#b8913f');}
// ---------- daftar yang tidak perlu (dicoret)
function nopeBeat(b){frame(b.head,b.t,b.z);lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:46,color:YL});
 b.rows.forEach((r,i)=>{const y=450+i*130;live(r[1],b.z,`left:420px;top:${y}px;width:1080px;height:100px;border:3px solid #fff;border-radius:14px;background:#000`,`<div style="display:flex;align-items:center;height:100%;padding-left:34px;font:900 44px Inter;color:#fff">${esc(r[0])}</div><div class="st" style="position:absolute;left:24px;top:48px;height:6px;width:0;background:${OR}"></div>`,(n,lt)=>{const k=eo((lt-.6)/.4);n.querySelector('.st').style.width=k*(1080-48)+'px';n.style.borderColor=k>0?OR:'#fff';});sfx(r[1],'click',.4);sfx(r[1]+.6,'mark',.5);});
 if(b.stamp){stamp(b.stamp,'left:1240px;top:840px;z-index:4',b.stampAt,b.z,GR);sfx(b.stampAt,'stamp',.6);}}
// ---------- sarang madu: 5 keistimewaan lebah
function hexBeat(b){frame(b.head,b.t,b.z);
 const C=[[560,560],[760,445],[960,560],[1160,445],[1360,560]];
 b.items.forEach((it,i)=>{const [cx,cy]=C[i],at=b.on[i];
  live(b.t+.2+i*.08,b.z,`left:${cx-110}px;top:${cy-110}px;width:220px;height:220px`,`<svg width="220" height="220" style="position:absolute;left:0;top:0"><polygon class="hx" points="${hexPts(110,110,104)}" fill="#000" stroke="#fff" stroke-width="5"/></svg><div class="tx" style="position:absolute;left:0;top:0;width:220px;height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"></div>`,(n,lt,t)=>{const on=at!=null&&t>=at,cur=on&&(i===b.items.length-1||b.on[i+1]==null||t<b.on[i+1]);const hx=n.querySelector('.hx');hx.setAttribute('fill',cur?YL:'#000');hx.setAttribute('stroke',on?YL:'#fff');n.querySelector('.tx').innerHTML=on?`<div style="font:700 18px 'DejaVu Sans Mono';color:${cur?'#000':YL}">0${i+1}</div><div style="font:900 28px Inter;color:${cur?'#000':'#fff'};line-height:1.1;margin-top:6px">${it[0]}</div>`:`<div style="font:900 64px Inter;color:#fff;opacity:.6">?</div>`;});
  if(at!=null&&at>b.t+.3){sfx(at,'impact',.55);
   const nx=b.on.slice(i+1).find(x=>x!=null)??b.z;
   if(it[1])quiet(()=>arw(node(esc(it[1]),'left:300px;top:700px;width:1320px;text-align:center;font-size:56px;color:'+YL),at+.1,.9,{t1:nx}));
   lineAt(it[2],at+.35,nx,'left:300px;top:'+(it[1]?800:740)+'px;width:1320px',{fs:38,color:'#fff'});}});
 if(b.l1)lineAt(b.l1,b.t+.2,b.on.find(x=>x!=null&&x>b.t+.3)??b.z,'left:300px;top:740px;width:1320px',{fs:38,color:'#fff'});}
// ---------- spektrum adil: kurang · tengah · lebih
function balBeat(b){frame(b.head,b.t,b.z);if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:330px;width:1320px',{fs:44,color:'#fff'});
 quiet(()=>sv(b.t+.3,b.z,lineSvg(330,620,1590,620,'#fff',5)+[330,960,1590].map((x,i)=>`<circle cx="${x}" cy="620" r="14" fill="${i===1?YL:'#000'}" stroke="${i===1?YL:OR}" stroke-width="5" data-f="${.4+i*.2}"/>`).join(''),fullW,1920,1080,.8));
 const P=[[b.L,330,OR,b.at[0]],[b.R,1590,OR,b.at[1]],[b.C,960,YL,b.at[2]]];
 P.forEach(([s,x,col,at])=>{live(at,b.z,`left:${x-220}px;top:${s[2]?420:450}px;width:440px;text-align:center`,`${s[2]?`<div class="ar" style="font-size:40px;color:${col};line-height:1.4">${s[2]}</div>`:''}<div style="font:900 40px Inter;color:${col};line-height:1.1">${esc(s[0])}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.35))*24}px)`;});
  if(s[1])live(at+.3,b.z,`left:${x-230}px;top:670px;width:460px;text-align:center`,`<div style="font:700 28px Inter;color:#fff;line-height:1.25">${esc(s[1])}</div>`);sfx(at,col===YL?'impact':'click',.5);});
 live(b.at[0],b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path d="M0 0 L22 -34 L-22 -34Z" class="mk" fill="${YL}"/></svg>`,(n,lt,t)=>{const p=t<b.at[1]?330:t<b.at[2]?1590:330+(1590-330)*.5*1;const x=t<b.at[1]?330:t<b.at[2]?330+(1590-330)*eio((t-b.at[1])/.6):1590+(960-1590)*eio((t-b.at[2])/.6);n.querySelector('.mk').setAttribute('transform',`translate(${x} 598)`);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:860px;width:1320px',{fs:38,color:YL});}
// ---------- An-Nahl 16:90: 3 perintah & 3 larangan
const SIX=[['الْعَدْلُ','ADIL'],['الْإِحْسَانُ','IHSAN'],['ذِي الْقُرْبَىٰ','SILATURAHMI'],['الْفَحْشَاءُ','PERBUATAN KEJI'],['الْمُنْكَرُ','KEMUNGKARAN'],['الْبَغْيُ','PERMUSUHAN']];
function sixBeat(b){frame(b.head,b.t,b.z);
 ['ALLAH MEMERINTAHKAN','ALLAH MELARANG'].forEach((s,r)=>lineAt(s,b.t+.2+r*.3,b.z,`left:230px;top:${352+r*290}px;width:900px`,{fs:24,color:r?OR:GR,align:'left'}));
 SIX.forEach((c,i)=>{const r=Math.floor(i/3),x=230+(i%3)*500,y=395+r*290,col=r?OR:GR,at=b.at?b.at[i]:b.t+.3+i*.12,hl=b.hl!=null&&b.hl===i;
  live(at,b.z,`left:${x}px;top:${y}px;width:460px;height:210px;border:3px solid ${col};border-radius:16px;text-align:center;background:${hl?col:'#000'}`,`<div class="ar" style="font-size:48px;color:${hl?'#000':col};line-height:1.5;margin-top:22px">${c[0]}</div><div style="font:900 34px Inter;color:${hl?'#000':'#fff'};margin-top:4px">${c[1]}</div>`,(n,lt,t)=>{n.style.transform=`scale(${.9+.1*eo(lt/.3)})`;n.style.opacity*=b.hl!=null&&!hl?.4:1;});if(b.at)sfx(at,'impact',.45);});
 if(!b.at)sfx(b.t+.3,'whoosh',.5);if(b.hl!=null)sfx(b.t+.9,'impact',.6);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:930px;width:1320px',{fs:34,color:YL});}
// ---------- ihsan: fardu + qabliyah + ba'diyah
function plusBeat(b){frame(b.head,b.t,b.z);
 b.blocks.forEach((k,i)=>{const x=[230,800,1240][i],w=[480,360,360][i];live(k[2],b.z,`left:${x}px;top:440px;width:${w}px;height:230px;border:3px solid ${k[3]};border-radius:16px;background:${i?'#000':k[3]};text-align:center`,`<div style="font:700 22px 'DejaVu Sans Mono';letter-spacing:.12em;color:${i?k[3]:'#000'};margin-top:30px">${esc(k[1])}</div><div style="font:900 ${i?40:52}px Inter;color:${i?'#fff':'#000'};margin-top:24px;line-height:1.1">${esc(k[0])}</div>`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(lt/.4))*40}px)`;});sfx(k[2],'impact',.5);
  if(i)live(k[2]-.1,b.z,`left:${x-70}px;top:510px;width:60px;text-align:center`,`<div style="font:900 70px Inter;color:${YL};line-height:1">+</div>`);});
 live(b.eqAt,b.z,'left:560px;top:760px;width:800px;height:120px;border:4px solid '+YL+';border-radius:16px;background:#000;text-align:center',`<div style="font:900 56px Inter;color:${YL};line-height:112px">= IHSAN</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(lt/.3)})`;});sfx(b.eqAt,'stamp',.6);
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:40,color:'#fff'});}
// ---------- beras fitrah: Rp50.000 vs Rp70.000
function riceBeat(b){frame(b.head,b.t,b.z);
 const SACK=(c,lab,p)=>`<svg width="300" height="300"><path d="M70 60 Q60 30 90 30 H210 Q240 30 230 60 Q290 120 280 230 Q276 290 220 290 H80 Q24 290 20 230 Q10 120 70 60Z" fill="#000" stroke="${c}" stroke-width="7"/><path d="M80 62 H220" stroke="${c}" stroke-width="6"/><text x="150" y="175" text-anchor="middle" font-family="Inter" font-weight="900" font-size="46" fill="#fff">5 KG</text><text x="150" y="232" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="${c}">${p}</text></svg>`;
 live(b.at[0],b.z,'left:400px;top:430px;width:300px;height:300px',SACK('#fff','',`Rp50.000`),(n,lt)=>{n.style.transform=`scale(${.7+.3*eo(lt/.4)})`;});sfx(b.at[0],'impact',.5);
 lineAt('BERAS SEHARI-HARI',b.at[0]+.2,b.z,'left:330px;top:750px;width:440px',{fs:32,color:'#fff'});
 chip(b.rule,b.at[1],'left:620px;top:350px',b.z,YL);sfx(b.at[1],'mark',.45);
 live(b.at[2],b.z,'left:1220px;top:410px;width:300px;height:300px',SACK(GR,'',`Rp70.000`),(n,lt)=>{n.style.transform=`scale(${.7+.4*eo(lt/.4)})`;});sfx(b.at[2],'impact',.6);
 live(b.at[2]-.2,b.z,'left:780px;top:520px;width:360px;text-align:center',`<div style="font:900 90px Inter;color:${YL};line-height:1">➜</div><div style="font:800 26px Inter;color:${YL}">LEBIH BAIK</div>`);
 lineAt('BERAS UNTUK FITRAH',b.at[2]+.2,b.z,'left:1150px;top:750px;width:440px',{fs:32,color:GR});
 if(b.stamp){stamp(b.stamp,'left:820px;top:860px;z-index:4',b.stampAt,b.z,GR);sfx(b.stampAt,'stamp',.7);}}
// ---------- kerabat: jaringan silaturahmi
function kinBeat(b){frame(b.head,b.t,b.z);
 quiet(()=>arw(node(esc(b.ar),'left:230px;top:325px;width:1460px;text-align:center;font-size:56px;color:'+YL),b.arAt,b.arDur,{t1:b.z}));sfx(b.arAt,'mark',.45);
 const N=[['ORANG TUA',960,480],['SAUDARA',560,720],['KERABAT',1360,720]];
 quiet(()=>sv(b.t+.4,b.z,N.map(([,x,y],i)=>lineSvg(960,700,x,y,i?GR:YL,5,.2+i*.25)).join(''),fullW,1920,1080,.8));
 live(b.t+.3,b.z,'left:880px;top:650px;width:160px;height:100px;border:4px solid #fff;border-radius:50px;background:#000;text-align:center',`<div style="font:900 36px Inter;color:#fff;line-height:92px">KITA</div>`);
 N.forEach(([s,x,y],i)=>{live(b.t+.6+i*.3,b.z,`left:${x-130}px;top:${y-40}px;width:260px;height:80px;border:3px solid ${i?GR:YL};border-radius:40px;background:#000;text-align:center`,`<div style="font:900 30px Inter;color:#fff;line-height:74px">${s}</div>`);sfx(b.t+.6+i*.3,'click',.4);});
 b.rules.forEach((r,i)=>{chip('✗ '+r[0],r[1],`left:${300+i*460}px;top:880px`,b.z,OR);sfx(r[1],'mark',.45);});}
// ---------- override sumber Ep47
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.4};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'الذباب كله في النار إلا النحل · صدق الله وكذب بطن أخيك · تداووا',count:4,pick:0,shelfPick:0,scroll:0,times:T,shelf:[['Musnad Abi Ya‘la','أبو يعلى'],['al-Mu‘jam al-Kabir','الطبراني'],['Shahih al-Bukhari','البخاري'],['Sunan Abi Dawud','أبو داود'],['Tafsir ar-Razi','الرازي']],results:[
 {title:'Abu Ya‘la & ath-Thabarani · Ibnu ‘Umar',tag:'HASAN?',ar:'الذُّبَابُ كُلُّهُ فِي النَّارِ إِلَّا النَّحْلَ',sub:'Al-Bushiri: sanadnya hasan; Ibnu al-Jauzi: palsu.'},
 {title:'Shahih al-Bukhari & Muslim · Abu Sa‘id',tag:'SHAHIH',ar:'صَدَقَ اللَّهُ وَكَذَبَ بَطْنُ أَخِيكَ',sub:'Kisah lelaki yang saudaranya sakit perut.'},
 {title:'Sunan Abi Dawud · Usamah bin Syarik',tag:'SHAHIH',ar:'تَدَاوَوْا فَإِنَّ اللَّهَ لَمْ يَضَعْ دَاءً إِلَّا وَضَعَ لَهُ دَوَاءً غَيْرَ دَاءٍ وَاحِدٍ الْهَرَمُ',sub:'Shahih menurut al-Albani (Shahih al-Jami‘).'},
 {title:'Sunan Abi Dawud · Ibnu ‘Abbas',tag:'SHAHIH',ar:'نَهَى عَنْ قَتْلِ أَرْبَعٍ مِنَ الدَّوَابِّ: النَّمْلَةُ وَالنَّحْلَةُ…',sub:'Larangan membunuh lebah.'}
 ],det:{title:'RINCIAN SUMBER',ar:'النَّحْلُ · الْعَسَلُ',rows:[
 ['01 · SERANGGA','“Semua lalat/serangga di neraka kecuali lebah”: diperselisihkan.'],
 ['02 · MADU','“Allah Maha Benar, perut saudaramu yang keliru”: shahih.'],
 ['03 · BEROBAT','“Berobatlah… kecuali satu penyakit: tua”: shahih.'],
 ['04 · MULUT','Madu keluar dari mulut lebah: ar-Razi, al-Wahidi, az-Zajjaj.'],
 ['05 · MUKMIN','“Mukmin seperti lebah”: Ibnu Hibban & ath-Thabarani.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.4,'paper',.6);
};
