// ===== EP37 v2 · lapisan gaya Ep9 (teks ucapan berstabilo, langit malam, aksen warna, emoji, perisai, gunung es, timbangan) =====
const OR='#ff8a5c', BL='#7fd6ff', GR='#7fe0a0';
const NIGHT='background:radial-gradient(1.5px 1.5px at 12% 18%,#fff,transparent),radial-gradient(1.5px 1.5px at 32% 8%,#fff,transparent),radial-gradient(2px 2px at 58% 22%,#fff,transparent),radial-gradient(1.5px 1.5px at 76% 12%,#fff,transparent),radial-gradient(1.5px 1.5px at 88% 30%,#fff,transparent),radial-gradient(1.5px 1.5px at 22% 40%,#fff,transparent),radial-gradient(1.5px 1.5px at 66% 46%,#fff,transparent),linear-gradient(#050b2a,#0c1c4f 60%,#1b2f6b)';
// label kecil di atas teks ucapan
frame=(title,t0,t1)=>{if(!title)return;const n=node(esc(title),'left:160px;top:214px;font:600 20px "DejaVu Sans Mono";letter-spacing:.12em;color:#fff');show(n,t0+.04,'fade',t1);return n;};
// latar malam (dibuat paling awal agar berada di belakang)
[[52.0,65.8],[161.3,172.0],[251.0,261.0],[545.0,TOTAL40]].forEach(([a,b])=>{const n=node('','left:-160px;top:-120px;width:2240px;height:1320px;'+NIGHT);item(a,b,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.5)*clamp((it.t1-t)/.5);});});
// teks ucapan penyampai, kata per kata, stabilo kata kunci (gaya Ep9)
const NOCAP=[[0,6.5],[172.0,185.9]];
function capTrack(){CAP40.forEach((c,i)=>{const [a,b,txt]=c;if(NOCAP.some(([x,y])=>a>=x&&a<y))return;const next=CAP40[i+1]?CAP40[i+1][0]:TOTAL40;const t1=Math.min(next,b+.9,...NOCAP.filter(([x])=>x>a).map(([x])=>x-.05));
 const plain=txt.replace(/[\[\]]/g,''),iv=Math.min(.045,Math.max(.012,(b-a)*.8/plain.length));const mi=txt.indexOf('[');const marks=mi>=0?[a+mi*iv+.25]:[];
 const n=node('','left:160px;top:250px;width:1600px;font:800 34px Inter;color:#fff;line-height:1.25;white-space:nowrap;z-index:5');const k=SFX.length;kin(n,txt,a,{iv,marks,t1});SFX.length=k;});}
capTrack();
// emoji ilustrasi dengan pantulan
function emoPop(b){const [ch,x,y,sz]=b.emo;const n=node(ch,`left:${x}px;top:${y}px;font-size:${sz||120}px;line-height:1;font-family:'Noto Color Emoji'`,'dimmable');const t0=b.t+(b.emoAt||.5);
 item(t0,b.z,n,(lt,t,it)=>{const k=clamp(lt/.35),bo=1+.25*Math.sin(k*Math.PI)*(1-k*.4);n.style.opacity=clamp(lt/.15)*clamp((it.t1-t)/.25);n.style.transform=`scale(${k<1?.4+.6*k:1}) scale(${bo}) translateY(${Math.sin(lt*2.2)*6}px)`;});sfx(t0,'stamp',.45);}
// pembuka gaya Ep9
introBeat=function(b){quiet(()=>arw(node('الْحَمْدُ لِلَّهِ','left:140px;top:120px;width:1000px;font-size:62px;color:#fff;text-align:left'),b.t+.1,1.0,{t1:b.z}));
 label('FILE 37 · LANJUTAN KAJIAN · AT-TAUBAH',b.t+1.0,'left:140px;top:255px',b.z);
 quiet(()=>seg('Jujur Itu Ada<br>[6 Perkara]',b.t+1.2,'left:140px;top:305px;width:1060px',{size:104,iv:.045,marks:[b.t+2.6],t1:b.z}));sfx(b.t+2.6,'mark',.6);
 quiet(()=>mePol('left:1300px;top:150px',b.t+.4,b.z,4,400));
 const tag=node(`<div style="width:430px;background:#141414;border:2px solid ${Y};padding:18px 22px"><div class="mono" style="font-size:16px;color:${Y}">● PENYAMPAI KAJIAN</div><div style="font:800 34px Inter;margin-top:6px">@alurziyadahku</div><div class="mono" style="font-size:15px;color:#eee;margin-top:8px">TOPIK: <span class="ar" style="font-size:24px;color:#fff">صِدْق · الصِّدِّيق</span></div></div>`,'left:1270px;top:720px');show(tag,b.t+1.4,'left',b.z);sfx(b.t+1.4,'beep',.5);
 cards(['QS 9:104','QS 9:119','IMAM AL-GHAZALI'],b.t+2.2,b.z,{top:640,left:140,width:1000,height:116});};
// ayat: kertas krem + stabilo lafaz + terjemah di dalam kertas
verseBeat=function(b){frame(b.head,b.t,b.z);
 const p=node(`<div style="font:700 19px 'DejaVu Sans Mono';letter-spacing:.13em;color:#111">QS. ${b.ref}</div><div class="verse34 ar" style="margin-top:20px;font-size:${b.fs||56}px;line-height:1.75;text-align:center;color:#111;width:100%"></div>`,`left:210px;top:330px;width:1500px;height:480px;padding:28px 44px;background:${CREAM};color:#111;border-radius:6px;box-shadow:0 26px 70px rgba(0,0,0,.62)`,'paper dimmable');
 show(p,b.t+.12,'up',b.z,.5);quiet(()=>arw(p.querySelector('.verse34'),b.ar,b.arAt||b.t+.46,b.arDur||3.4,{t1:b.z,marks:b.am||[]}));
 if(b.tr){const tn=node('',`left:280px;top:${b.trTop||655}px;width:1360px;text-align:center;font:700 34px Inter;color:#222;line-height:1.3`);quiet(()=>kin(tn,b.tr,b.trAt,{iv:.024,marks:b.tm||[],t1:b.z}));}
 chip(b.ref,b.t+.35,'left:825px;top:836px',b.z,'#b8913f');sfx(b.t+.12,'paper',.55);(b.am||[]).forEach(t=>sfx(t,'mark',.5));};
// perisai gelar (gaya Ep9 "AHLI QIYAMUL LAIL")
function shieldBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,`<path d="M960 330 L1170 405 V600 Q1160 760 960 850 Q760 760 750 600 V405Z" fill="rgba(233,242,58,.12)" stroke="${YL}" stroke-width="6" data-d="1500"/>`,fullW,1920,1080,.9));
 const n=node(`<div class="ar" style="font-size:110px;color:${YL};text-align:center;line-height:1.1">${b.ar}</div><div style="font:900 30px Inter;color:#fff;text-align:center;margin-top:34px">${esc(b.in)}</div>`,'left:760px;top:420px;width:400px','dimmable');show(n,b.t+.8,'scale',b.z,.45);
 sfx(b.t+.8,'impact',.7);punch(b.t+.8,b.t+2.4,960,590,1.1);
 if(b.l)chip(b.l,b.t+1.6,'left:300px;top:520px',b.z,'#fff');if(b.r)chip(b.r+' ✓',b.t+2.2,'left:1260px;top:520px',b.z,YL);
 if(b.lbl)lineAt(b.lbl,b.t+1.4,b.z,'left:300px;top:890px;width:1320px',{fs:40,color:W});}
// gunung es berwarna: zahir di atas, batin di bawah
function iceBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,`<path d="M860 600 L930 520 L975 560 L1010 505 L1080 600Z" fill="rgba(233,242,58,.25)" stroke="${YL}" stroke-width="4" data-d="700"/>`+lineSvg(600,600,1320,600,BL,3,.4)+`<path d="M860 600 L700 700 L790 880 L1130 900 L1240 720 L1080 600Z" fill="rgba(127,224,160,.22)" stroke="${GR}" stroke-width="4" data-d="1400" data-del=".6"/>`+T(960,480,'ZAHIR · yang tampak',{fs:30,fw:800,c:YL,f:.8})+T(960,760,'BATIN · HATI',{fs:44,fw:900,c:GR,f:1.4})+T(960,812,'lebih baik daripada zahir',{fs:28,fw:700,c:'#fff',f:1.8}),fullW,1920,1080,.9));sfx(b.t+1.4,'mark',.5);
 if(b.sub)lineAt(b.sub,b.t+.4,b.z,'left:300px;top:345px;width:1320px',{fs:30,color:W,weight:650});}
// timbangan: batin lebih berat (lebih saleh)
function scaleBeat(b){frame(b.head,b.t,b.z);quiet(()=>sv(b.t+.1,b.z,lineSvg(960,420,960,800,W,5,0)+lineSvg(880,800,1040,800,W,5,.2)+`<g data-f=".5"><line x1="700" y1="470" x2="1220" y2="390" stroke="#fff" stroke-width="5"/><path d="M700 470 L640 590 H760Z" fill="rgba(127,224,160,.3)" stroke="${GR}" stroke-width="4"/><path d="M1220 390 L1160 510 H1280Z" fill="rgba(233,242,58,.25)" stroke="${YL}" stroke-width="4"/></g>`+T(700,640,'BATIN',{fs:40,fw:900,c:GR,f:.9})+T(1220,560,'ZAHIR',{fs:40,fw:900,c:YL,f:1.1}),fullW,1920,1080,.7));sfx(b.t+.5,'impact',.5);
 if(b.sub)lineAt(b.sub,b.t+.8,b.z,'left:300px;top:860px;width:1320px',{fs:32,color:YL,weight:700});}
// bulan sabit gaya Ep9 di doa penutup malam
quiet(()=>{const n=sv(545.2,TOTAL40,`<g data-f=".3"><circle cx="1720" cy="190" r="62" fill="${YL}"/><circle cx="1748" cy="172" r="56" fill="#0a1640"/></g>`,'left:0;top:0',1920,1080,.6);return n;});
