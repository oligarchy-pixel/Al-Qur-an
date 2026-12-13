// ===== EP37 · komponen motion baru (tanpa figur; nama sahabat hanya teks) =====
const STAMPC='#e9f23a';
const PERK=[['صِدْقُ اللِّسَانِ','LISAN'],['صِدْقُ النِّيَّةِ','NIAT'],['صِدْقُ الْعَزْمِ','CITA-CITA'],['صِدْقُ الْوَفَاءِ بِالْعَزْمِ','MENEPATI'],['صِدْقُ الْعَمَلِ','PERBUATAN'],['صِدْقُ الْمَقَامِ','MAQAM']];
function quiet(fn){const k=SFX.length;const r=fn();SFX.length=k;return r;}
// huruf kinetik besar + punch kamera
function kineticBeat(b){frame(b.head,b.t,b.z);const marks=(b.text.match(/\[/g)||[]).map((_,i)=>b.t+.9+i*.55);
 quiet(()=>seg(b.text,b.t+.18,`left:170px;top:${b.sub?380:420}px;width:1580px;text-align:center${b.neg?';--y:#ff8a5c':''}`,{size:b.size||96,marks,t1:b.z,iv:Math.min(.045,1.4/b.text.length)}));
 if(b.sub)lineAt(b.sub,b.t+.75,b.z,'left:300px;top:560px;width:1320px',{fs:34,color:W,weight:650});
 if(b.ar)quiet(()=>arw(node(esc(b.ar),'left:300px;top:640px;width:1320px;text-align:center;font-size:58px;color:'+YL),b.t+.9,1.2,{t1:b.z}));
 diagram(b.t+.2,b.z,b.shape||'rays',[1640,860,.32]);
 if(b.punch!==false)punch(b.t+.6,Math.min(b.z-.5,b.t+2.4),960,520,1.12);sfx(b.t+.18,'whoosh',.35);}
// dua panel nama Allah / dua sisi
function namesBeat(b){frame(b.head,b.t,b.z);b.panels.forEach((p,i)=>{const x=i?990:250;const n=node(`<div class="ar" style="font-size:92px;color:${i?YL:W};text-align:center;line-height:1.3">${p[0]}</div><div style="font:800 34px Inter;color:#fff;text-align:center;margin-top:14px">${esc(p[1])}</div>`,`left:${x}px;top:380px;width:680px;height:360px;border:3px solid ${i?YL:W};border-radius:14px;padding:46px 20px;background:#000`,'dimmable');show(n,b.t+.25+i*.9,'scale',b.z,.45);sfx(b.t+.25+i*.9,'impact',.35);});
 if(b.sub)lineAt(b.sub,b.t+2,b.z,'left:300px;top:800px;width:1320px',{fs:30,color:YL,weight:650});}
// pelacak 6 perkara besar
function trackerBeat(b){frame('PERKARA '+b.n+' DARI 6 · IMAM AL-GHAZALI',b.t,b.z);const i0=b.n-1;
 const n=node(`<div style="display:flex;gap:14px">${PERK.map((p,i)=>`<div class="tk" data-i="${i}" style="width:236px;height:112px;border:3px solid ${W};border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#000"><span style="font:900 40px Inter">${i<i0?'✓':i+1}</span><span style="font:700 18px 'DejaVu Sans Mono';letter-spacing:.06em;margin-top:4px">${p[1]}</span></div>`).join('')}</div>`,'left:183px;top:340px','dimmable');
 item(b.t+.15,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.25)*clamp((it.t1-t)/.25);n.querySelectorAll('.tk').forEach(e=>{const i=+e.dataset.i,on=i===i0&&lt>.6,done=i<i0;e.style.background=on?YL:'#000';e.style.color=on?'#000':done?YL:'#fff';e.style.borderColor=on||done?YL:'#fff';e.style.transform=on?`scale(${1+.08*Math.sin(Math.min(1,(lt-.6)/.3)*Math.PI)})`:'';});});
 sfx(b.t+.75,'impact',.45);
 quiet(()=>arw(node(esc(PERK[i0][0]),`left:210px;top:500px;width:1500px;text-align:center;font-size:${b.fs||104}px;color:${YL}`),b.t+.9,1.1,{t1:b.z}));
 lineAt(b.id,b.t+1.5,b.z,'left:310px;top:690px;width:1300px',{fs:46,color:W});
 if(b.sub)lineAt(b.sub,b.t+2.1,b.z,'left:360px;top:770px;width:1200px',{fs:28,color:YL,weight:650});
 stamp('0'+b.n+' / 06','left:1560px;top:490px',b.t+1.1,b.z);punch(b.t+.9,b.t+2.4,960,560,1.08);}
// kartu definisi Arab (hitam, garis kuning)
function defBeat(b){frame(b.head||'MAKNANYA',b.t,b.z);const n=node('',`left:210px;top:345px;width:1500px;height:${b.lines.length>1?440:360}px;border:3px solid ${YL};border-radius:14px;background:#000`,'dimmable');show(n,b.t+.1,'scale',b.z,.4);
 b.lines.forEach((l,i)=>{const at=b.t+(l.at??(.4+i*2.2));quiet(()=>arw(node(esc(l.ar),`left:250px;top:${385+i*110}px;width:1420px;text-align:center;font-size:${l.fs||62}px;color:${i%2?YL:W}`),at,l.dur||1.6,{t1:b.z}));sfx(at,'mark',.4);});
 const ty=b.lines.length>1?620:560;quiet(()=>kin(node('',`left:300px;top:${ty}px;width:1320px;text-align:center;font:800 40px Inter;color:${YL}`),b.tr,b.t+(b.trAt||1.8),{iv:.026,t1:b.z}));
 if(b.ref)chip(b.ref,b.t+1,'left:815px;top:'+(ty+150)+'px',b.z,'#b8913f');}
// layar banding dua sisi
function versusBeat(b){frame(b.head,b.t,b.z);[b.L,b.R].forEach((s,i)=>{const x=i?985:215;const n=node(`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${i?(b.neg?OR:'#000'):YL}">${esc(s.k)}</div><div ${s.ar?'class="ar"':''} style="font:${s.ar?'700 64px Amiri':'900 50px Inter'};margin-top:14px;line-height:1.15">${esc(s.v)}</div>${(s.list||[]).map(x=>`<div style="font:650 26px Inter;margin-top:12px">• ${esc(x)}</div>`).join('')}`,`left:${x}px;top:350px;width:720px;height:430px;padding:36px 40px;border-radius:14px;border:3px solid ${YL};background:${i?(b.neg?'#2a120a':YL):'#000'};color:${i&&!b.neg?'#000':'#fff'};border-color:${i&&b.neg?OR:YL}`,'dimmable');show(n,b.t+.2+i*(b.gap||1.2),i?'left':'up',b.z,.45);sfx(b.t+.2+i*(b.gap||1.2),'whoosh',.4);});
 const vs=node('<div style="width:96px;height:96px;border-radius:50%;background:#000;border:4px solid #e9f23a;font:900 34px Inter;color:#e9f23a;display:flex;align-items:center;justify-content:center">VS</div>','left:912px;top:520px;z-index:3');show(vs,b.t+.6,'scale',b.z,.3);
 if(b.stamp){stamp(b.stamp,'left:'+(b.stampX||1080)+'px;top:690px;z-index:4',b.t+b.stampAt,b.z,b.neg?OR:null);sfx(b.t+b.stampAt,'impact',.8);punch(b.t+b.stampAt,b.t+b.stampAt+1.2,1100,620,1.05);}
 if(b.foot)lineAt(b.foot,b.t+(b.footAt||2.4),b.z,'left:300px;top:830px;width:1320px',{fs:30,color:YL,weight:650});}
// penghitung angka besar
function counterBeat(b){frame(b.head,b.t,b.z);const k=SFX.length;
 const n=node(`<div style="text-align:center"><div style="font:700 24px 'DejaVu Sans Mono';letter-spacing:.14em;color:#fff">${esc(b.lbl)}</div><div class="cv" style="font:900 190px Inter;color:${YL};letter-spacing:-.03em;line-height:.9;margin-top:40px"></div></div>`,'left:260px;top:360px;width:1400px','dimmable');
 const dur=b.dur||1.6,t0=b.t+.3,tStrike=b.to!=null?b.t+(b.toAt||3):1e9;
 for(let i=0;i<10;i++)sfx(t0+i*dur/10,'tick',.45);sfx(t0+dur,'beep',.6);if(b.to!=null){for(let i=0;i<8;i++)sfx(tStrike+i*.1,'tick',.45);sfx(tStrike+.9,'impact',.6);}
 const fmt=v=>(b.pre||'')+Math.round(v).toLocaleString('id-ID')+(b.suf||'');
 item(b.t,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);let v=b.val*eo((t-t0)/dur);if(t>tStrike)v=b.val+(b.to-b.val)*eo((t-tStrike)/.9);n.querySelector('.cv').textContent=fmt(v);n.querySelector('.cv').style.color=t>tStrike+.9?OR:YL;});
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||1.2),b.z,'left:300px;top:640px;width:1320px',{fs:36,color:W,weight:700});
 if(b.quote)lineAt(b.quote,b.t+(b.qAt||2.6),b.z,'left:300px;top:720px;width:1320px',{fs:30,color:YL,weight:650});
 punch(t0+dur-.2,t0+dur+1,960,520,1.1);}
// gelembung ucapan (pikiran dalam hati)
function bubbleBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,`<path d="M360 360 H1560 Q1600 360 1600 400 V660 Q1600 700 1560 700 H760 L660 790 L690 700 H360 Q320 700 320 660 V400 Q320 360 360 360Z" fill="none" stroke="${YL}" stroke-width="5" data-d="3400"/>`+[0,1,2].map(i=>`<circle cx="${560-i*60}" cy="${820+i*40}" r="${16-i*4}" fill="none" stroke="#fff" stroke-width="3" data-d="100" data-del="${.6+i*.15}"/>`).join(''),fullW,1920,1080,.7));
 quiet(()=>kin(node('',`left:400px;top:${b.q.length>60?405:440}px;width:1120px;text-align:center;font:italic 800 ${b.q.length>60?44:54}px Inter;color:#fff;line-height:1.2`),b.q,b.t+.7,{iv:Math.min(.04,(b.z-b.t-1.6)/b.q.length),marks:b.marks||[],t1:b.z}));
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||2),b.z,'left:300px;top:850px;width:1320px',{fs:30,color:YL,weight:650});sfx(b.t+.1,'paper',.5);}
// pie ½ & ⅓
function pieBeat(b){frame(b.head,b.t,b.z);const P=(cx,cy,r,f,col,del)=>{const a=f*2*Math.PI-Math.PI/2,x=cx+r*Math.cos(a),y=cy+r*Math.sin(a);return `<path d="M${cx} ${cy} L${cx} ${cy-r} A${r} ${r} 0 ${f>.5?1:0} 1 ${x} ${y}Z" fill="${col}" data-f="${del}"/>`};
 quiet(()=>sv(b.t+.1,b.z,circ(640,610,170,W,.1,4)+P(640,610,166,.5,YL,1.2)+circ(1280,610,170,W,.3,4)+P(1280,610,166,1/3,YL,2.4)+T(640,850,'SEPARUH · ½',{fs:40,fw:900,c:'#fff',f:1.4})+T(1280,850,'SEPERTIGA · ⅓',{fs:40,fw:900,c:'#fff',f:2.6}),fullW,1920,1080,.8));
 sfx(b.t+1.2,'impact',.4);sfx(b.t+2.4,'impact',.4);if(b.q)lineAt(b.q,b.t+.4,b.z,'left:260px;top:345px;width:1400px',{fs:30,color:YL,weight:700});}
// kartu kisah (dosier teks; tanpa gambar orang)
function storyBeat(b){frame(b.head,b.t,b.z);const n=node(`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.14em;color:#111">BERKAS KISAH · ${esc(b.tag)}</div><div class="ar" style="font-size:96px;color:#111;text-align:center;margin-top:18px">${b.ar}</div><div style="font:900 46px Inter;color:#111;text-align:center">${esc(b.name)}</div>${b.rows.map(r=>`<div class="sr" style="display:flex;gap:20px;margin-top:14px;font:650 26px Inter;color:#111"><span style="font:700 18px 'DejaVu Sans Mono';background:#111;color:#e9f23a;padding:4px 10px;border-radius:4px;white-space:nowrap">${esc(r[0])}</span><span>${esc(r[1])}</span></div>`).join('')}`,'left:360px;top:330px;width:1200px;padding:34px 50px;background:#f7f2e7;border-radius:8px;box-shadow:0 30px 80px rgba(0,0,0,.6)','paper dimmable');
 item(b.t+.1,b.z,n,(lt,t,it)=>{const k=eo(lt/.5);n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.style.transform=`translateY(${(1-k)*60}px) rotate(${(1-k)*-3}deg)`;n.querySelectorAll('.sr').forEach((r,i)=>r.style.opacity=clamp((lt-1.2-i*(b.rowGap||1.4))/.3));});
 sfx(b.t+.1,'paper',.8);b.rows.forEach((_,i)=>sfx(b.t+1.2+i*(b.rowGap||1.4),'click',.4));if(b.stamp){stamp(b.stamp,'left:1440px;top:372px;z-index:4',b.t+(b.stampAt||1.5),b.z);sfx(b.t+(b.stampAt||1.5),'impact',.6);}}
// garis waktu Badar → Uhud
function timelineBeat(b){frame(b.head,b.t,b.z);const N=b.nodes,x0=360,dx=1200/(N.length-1);
 quiet(()=>sv(b.t+.1,b.z,lineSvg(x0,560,x0+1200,560,W,4,0)+N.map((p,i)=>`<circle cx="${x0+i*dx}" cy="560" r="${i===b.act?30:20}" fill="${i<=b.act?[BL,YL,OR,GR][i]:'#000'}" stroke="${[BL,YL,OR,GR][i]}" stroke-width="4" data-f="${.3+i*.25}"/>`).join(''),fullW,1920,1080,.8));
 N.forEach((p,i)=>{const n=node(`<div style="font:900 ${i===b.act?44:34}px Inter;color:${[BL,YL,OR,GR][i]}">${esc(p[0])}</div><div style="font:650 24px Inter;color:#fff;margin-top:6px">${esc(p[1])}</div>`,`left:${x0+i*dx-170}px;top:${i%2?610:410}px;width:340px;text-align:center`,'dimmable');show(n,b.t+.35+i*.25,'up',b.z,.35);});
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||1.4),b.z,'left:300px;top:790px;width:1320px',{fs:34,color:YL,weight:700});punch(b.t+.5,b.t+2,x0+b.act*dx,560,1.1);sfx(b.t+.35+b.act*.25,'impact',.4);}
// checklist berurutan (dengan waktu ucapan)
function checkBeat(b){frame(b.head,b.t,b.z);const rows=b.rows,h=rows.length>3?72:96;
 const n=node(rows.map((r,i)=>`<div class="cr" style="display:flex;align-items:center;gap:26px;height:${h}px;border-bottom:2px solid rgba(233,242,58,.35)"><span class="bx" style="width:52px;height:52px;border:4px solid #e9f23a;border-radius:8px;display:flex;align-items:center;justify-content:center;font:900 34px Inter;color:#000"></span><span class="ar" style="font-size:${rows.length>3?40:52}px;color:#fff;width:520px;text-align:right">${r[0]}</span><span style="font:800 ${rows.length>3?30:38}px Inter;color:#fff">${esc(r[1])}</span></div>`).join(''),`left:330px;top:${rows.length>3?335:380}px;width:1260px`,'dimmable');
 item(b.t,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.querySelectorAll('.cr').forEach((r,i)=>{const at=b.at[i];r.style.opacity=clamp((lt-.3-i*.22)/.25);const bx=r.querySelector('.bx'),on=t>=at;bx.style.background=on?'#e9f23a':'#000';bx.textContent=on?'✓':'';});});
 b.at.forEach(a=>sfx(a,'mark',.55));if(b.badge)stamp(b.badge,'left:1560px;top:470px',b.t+(b.badgeAt||1),b.z);}
// lencana gelar
function badgeBeat(b){frame(b.head,b.t,b.z);quiet(()=>diagram(b.t+.1,b.z,'badge',[960,580,1.55]));
 const n=node(`<div class="ar" style="font-size:120px;color:${YL};text-align:center;line-height:1.2">${b.ar}</div>`,'left:560px;top:440px;width:800px','dimmable');show(n,b.t+.8,'scale',b.z,.45);
 lineAt(b.lbl,b.t+1.3,b.z,'left:300px;top:850px;width:1320px',{fs:44,color:W});sfx(b.t+.8,'impact',.7);punch(b.t+.8,b.t+2.4,960,600,1.12);if(b.sub)lineAt(b.sub,b.t+2,b.z,'left:300px;top:905px;width:1320px',{fs:28,color:YL,weight:650});}
// gerbang Firdaus (lengkung)
function gateBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,`<path d="M620 860 V560 Q620 330 960 330 Q1300 330 1300 560 V860" fill="none" stroke="${YL}" stroke-width="6" data-d="1600"/><path d="M700 860 V575 Q700 410 960 410 Q1220 410 1220 575 V860" fill="none" stroke="#fff" stroke-width="3" data-d="1350" data-del=".4"/>`+lineSvg(540,860,1380,860,W,4,.8)+[0,1,2,3,4,5,6].map(i=>{const a=Math.PI+i*Math.PI/6;return lineSvg(960+Math.cos(a)*300,560+Math.sin(a)*300,960+Math.cos(a)*380,560+Math.sin(a)*380,i%2?W:YL,3,1+i*.08)}).join(''),fullW,1920,1080,1.1));
 quiet(()=>arw(node(esc(b.ar),`left:660px;top:560px;width:600px;text-align:center;font-size:54px;color:#fff;line-height:1.5`),b.t+.8,1.4,{t1:b.z}));lineAt(b.lbl,b.t+1.8,b.z,'left:300px;top:900px;width:1320px',{fs:40,color:YL});sfx(b.t+.8,'mark',.5);}
// tangga maqam
function ladderBeat(b){frame(b.head,b.t,b.z);b.steps.forEach((s,i)=>{const n=node(`<div class="ar" style="font-size:46px;color:${i===b.steps.length-1?'#000':'#fff'}">${s[0]}</div><div style="font:800 28px Inter;margin-top:6px;color:${i===b.steps.length-1?'#000':YL}">${esc(s[1])}</div>`,`left:${330+i*430}px;top:${700-i*130}px;width:400px;height:170px;border:3px solid ${YL};border-radius:12px;text-align:center;padding:24px 10px;background:${i===b.steps.length-1?YL:'#000'}`,'dimmable');show(n,b.t+.3+i*(b.gap||.9),'up',b.z,.4);sfx(b.t+.3+i*(b.gap||.9),'click',.6);});
 quiet(()=>sv(b.t+.2,b.z,LN([[530,700],[530,655],[760,655]],{s:YL,sw:3,del:.5})+LN([[960,570],[960,525],[1190,525]],{s:YL,sw:3,del:1.2}),fullW,1920,1080,.6));}
// doa Arab penutup
function doaBeat(b){frame(b.head||'DOA PENUTUP',b.t,b.z);const bx=node('',`left:250px;top:${b.ar.length>60?380:400}px;width:1420px;height:${b.ar.length>60?330:280}px;border:3px solid ${YL};border-radius:14px;background:#000`,'dimmable');show(bx,b.t+.05,'scale',b.z,.4);
 quiet(()=>arw(node(esc(b.ar),`left:300px;top:${b.ar.length>60?462:492}px;width:1320px;text-align:center;font-size:${b.ar.length>60?50:62}px;line-height:1.55;color:#fff`),b.t+(b.arAt??.25),b.arDur||Math.max(1.2,(b.z-b.t)*.6),{t1:b.z}));
 if(b.tr)lineAt(b.tr,b.t+1,b.z,'left:300px;top:760px;width:1320px',{fs:30,color:YL,weight:650});sfx(b.t+.25,'mark',.35);}
// ayat (opsi waktu mulai pembacaan)
function verseBeat(b){frame(b.head,b.t,b.z);
 const p=node(`<div style="font:700 19px 'DejaVu Sans Mono';letter-spacing:.13em;color:#111">AL-QUR’AN · ${b.ref}</div><div class="verse34 ar" style="margin-top:22px;font-size:${b.fs||56}px;line-height:1.75;text-align:center;color:#111;width:100%">${esc(b.ar)}</div>`,`left:210px;top:350px;width:1500px;height:430px;padding:30px 44px;background:${CREAM};color:#111;border-radius:6px;box-shadow:0 26px 70px rgba(0,0,0,.62)`,'paper dimmable');
 show(p,b.t+.12,'up',b.z,.5);const el=p.querySelector('.verse34');quiet(()=>arw(el,b.ar,b.arAt||b.t+.46,b.arDur||3.4,{t1:b.z}));chip(b.ref,b.t+.35,'left:825px;top:826px',b.z,'#b8913f');sfx(b.t+.12,'paper',.55);}
function introBeat(b){frame(b.head,b.t,b.z);quiet(()=>mePol('left:255px;top:360px',b.t+.15,b.z,-2,290));lineAt('SURAH AT-TAUBAH',b.t+.35,b.z,'left:650px;top:380px;width:1060px',{fs:76,color:YL,align:'left'});lineAt('6 PERKARA JUJUR · SHIDDIQ & SHADIQ',b.t+1,b.z,'left:654px;top:490px;width:1000px',{fs:32,color:W,weight:700,align:'left'});cards(['QS 9:104','QS 9:119','IMAM AL-GHAZALI'],b.t+1.4,b.z,{top:640,left:630,width:1080,height:120});sfx(b.t+.15,'paper',.6);}
function outroBeat(b){frame(b.head,b.t,b.z);quiet(()=>mePol('left:270px;top:385px',b.t+.12,TOTAL37,-2,220));lineAt('SALAM PENUTUP',b.t+.25,b.z,'left:610px;top:430px;width:1110px',{fs:43,color:YL,align:'left'});const ar=node('وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ','left:615px;top:510px;width:1080px;text-align:left;font:700 35px Amiri,serif;direction:rtl;unicode-bidi:isolate;color:#fff');show(ar,b.t+.55,'up',b.z,.38);lineAt('@alurziyadahku',b.t+.8,b.z,'left:615px;top:600px;width:1080px',{fs:24,color:W,weight:650,align:'left'});quiet(()=>sub2('left:770px;top:690px',b.t+1.2,TOTAL37));}
function sourceBeat(b){
 const T={type:.9,scan:2.4,res:4.2,click:6.0,det:6.9};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'اللهم اجعل سريرتي خيرا من علانيتي',count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Ihya’ ‘Ulum ad-Din','الإحياء'],['Jami‘ al-Ushul','جامع الأصول'],['Sahih al-Bukhari','البخاري'],['Tafsir Ibnu Katsir','ابن كثير'],['al-Mughni · al-‘Iraqi','المغني']],results:[
 {title:'Ihya’ ‘Ulum ad-Din · al-Ghazali 4/388',tag:'6 SHIDQ',ar:'الصِّدْقُ الْأَوَّلُ صِدْقُ اللِّسَانِ',sub:'Al-Ghazali merinci enam makna shidq.'},
 {title:'Jami‘ al-Ushul 4/339 · at-Tirmidzi',tag:'DOA',ar:'اللَّهُمَّ اجْعَلْ سَرِيرَتِي خَيْرًا مِنْ عَلَانِيَتِي',sub:'Dari ‘Umar: “Rasulullah ﷺ mengajariku…”'},
 {title:'Sahih al-Bukhari · 2805',tag:'ANAS BIN AN-NADR',ar:'بِضْعًا وَثَمَانِينَ ضَرْبَةً',sub:'Uhud; ayat Al-Ahzab 23 tentang beliau dan yang serupa.'},
 {title:'Tafsir Ibnu Katsir · At-Taubah 75',tag:'TSA‘LABAH',ar:'لَئِنْ آتَانَا مِنْ فَضْلِهِ',sub:'Sanad Mu‘an bin Rifa‘ah – ‘Ali bin Yazid.'}
 ],det:{title:'RINCIAN SUMBER',ar:'صِدْقٌ · الصِّدِّيقُ',rows:[
 ['01 · AL-GHAZALI','Ihya’ 4/388: enam makna jujur (lisan, niat, azam, menepati, amal, maqam).'],
 ['02 · DOA','At-Tirmidzi via Jami‘ al-Ushul 4/339; al-Albani: lemah.'],
 ['03 · ANAS','Bukhari 2805: “lebih dari delapan puluh” luka.'],
 ['04 · AYAT','QS Al-Ahzab 33:23 · QS At-Taubah 9:119.'],
 ['05 · TSA‘LABAH','Kisah ini sanadnya dinilai lemah oleh banyak ulama.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.4,'draw',.6);sfx(b.t+4.2,'beep',.35);sfx(b.t+6,'click',.9);sfx(b.t+6.9,'paper',.6);
}
// tambahan bentuk diagram
const _diag=diagram;
diagram=function(t0,t1,kind,mini){
 const X={thermo:`<rect x="925" y="560" width="70" height="250" rx="35" fill="none" stroke="#fff" stroke-width="4" data-d="700"/><circle cx="960" cy="840" r="58" fill="none" stroke="#e9f23a" stroke-width="5" data-d="370" data-del=".3"/><rect x="945" y="620" width="30" height="210" rx="15" fill="#e9f23a" data-f=".7"/>`+[0,1,2,3,4].map(i=>lineSvg(1010,600+i*45,1045,600+i*45,i%2?W:YL,3,.5+i*.1)).join(''),
  crown:`<path d="M700 820 L740 620 L850 720 L960 580 L1070 720 L1180 620 L1220 820Z" fill="none" stroke="#e9f23a" stroke-width="5" data-d="1500"/>`+lineSvg(700,860,1220,860,W,4,.6)+[740,960,1180].map((x,i)=>dot(x,[620,580,620][i],12,YL,.8+i*.1)).join('')};
 if(!X[kind])return _diag(t0,t1,kind,mini);let s=X[kind];if(mini){const [mx,my,ms]=mini;s=`<g transform="translate(${mx} ${my}) scale(${ms}) translate(-960 -720)">${s}</g>`;}return quiet(()=>sv(t0,t1,s,fullW,1920,1080,.85));};
// pelacak mini di HUD (bagian 6 perkara)
(()=>{const h=node(`<div style="display:flex;gap:10px;align-items:center"><span style="font:700 14px 'DejaVu Sans Mono';color:#e9f23a;margin-right:6px">6 PERKARA JUJUR</span>${PERK.map((p,i)=>`<span class="mt" style="font:700 14px 'DejaVu Sans Mono';padding:4px 10px;border:2px solid #e9f23a;border-radius:4px">${i+1} ${p[1]}</span>`).join('')}</div>`,'left:480px;bottom:30px;width:960px;display:flex;justify-content:center');document.getElementById('hud').appendChild(h);
 const R=[103.1,120.4,166.3,264.7,408.4,453.5,510.7];
 item(103.1,524.1,h,(lt,t)=>{h.style.opacity=clamp(lt/.4)*clamp((524.1-t)/.4);h.querySelectorAll('.mt').forEach((e,i)=>{const on=t>=R[i]&&t<R[i+1],done=t>=R[i+1];e.style.background=on?'#e9f23a':'#000';e.style.color=on?'#000':done?'#e9f23a':'#fff';});});})();
