// ===== EP51 · komponen baru: tujuh sifat orang beruntung, enam rukun iman, stasiun akhirat, tiga martabat iman di hati, meter iman naik-turun, pintu Masjid Nabawi, baju iman terlepas, tingkatan Firdaus, lima belas perkara — tanpa figur manusia =====
const SV7=['IMAN','KHUSYUK','JAUHI SIA-SIA','ZAKAT','JAGA KEMALUAN','AMANAH & JANJI',''];
// ---------- pelacak tujuh sifat (ar-Razi)
function sevenBeat(b){frame(b.head,b.t,b.z);const act=b.act??-1;
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:340px;width:1320px',{fs:36,color:'#fff',align:'center'});
 if(b.big)lineAt(b.big,b.t+.35,b.z,'left:300px;top:'+(b.l1?400:372)+'px;width:1320px',{fs:58,color:YL,align:'center',weight:900});
 quiet(()=>sv(b.t+.2,b.z,`<path d="M360 600 H1560" stroke="#fff" stroke-width="3" opacity=".45" data-d="1200"/>`,fullW,1920,1080,.6));
 SV7.forEach((s,i)=>{const x=360+i*200,at=b.on?b.on[i]:b.t+.3+i*.12,done=i<act,cur=i===act,col=cur?YL:done?GR:'#fff';
  live(at,b.z,`left:${x-58}px;top:542px;width:116px;height:116px;border-radius:50%;border:5px solid ${col};background:${cur?YL:'#000'};text-align:center;opacity:${!cur&&!done&&act>=0?.5:1}`,`<div style="font:900 52px Inter;line-height:106px;color:${cur?'#000':col}">${done?'✓':i+1}</div>`,(n,lt)=>{n.style.transform=`scale(${(.6+.4*eo(clamp(lt/.35)))*(cur?1+.06*Math.sin(lt*4):1)})`;if(!cur&&!done&&act>=0)n.style.opacity*=.5;});
  const show_=act>=0&&i<=act&&s;if(show_)lineAt(s,at+.25,b.z,`left:${x-95}px;top:684px;width:190px`,{fs:24,color:cur?YL:GR,align:'center',weight:900,lh:1.15});
  else lineAt(act<0?'?':'',at+.25,b.z,`left:${x-95}px;top:684px;width:190px`,{fs:30,color:'#fff',align:'center',weight:900});
  sfx(at,cur?'impact':'click',cur?.55:.25);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:820px;width:1320px',{fs:32,color:YL,align:'center'});}
// ---------- enam rukun iman
const RK_ICO={
 allah:c=>`<svg width="84" height="84" viewBox="0 0 84 84"><circle cx="42" cy="42" r="36" fill="none" stroke="${c}" stroke-width="5"/><text x="42" y="54" text-anchor="middle" font-family="Amiri" font-size="34" font-weight="700" fill="${c}">الله</text></svg>`,
 malaikat:c=>`<svg width="84" height="84" viewBox="0 0 84 84">${Array.from({length:8},(_,k)=>{const a=k*Math.PI/4;return `<path d="M${42+Math.cos(a)*14} ${42+Math.sin(a)*14} L${42+Math.cos(a)*36} ${42+Math.sin(a)*36}" stroke="${c}" stroke-width="5" stroke-linecap="round"/>`;}).join('')}<circle cx="42" cy="42" r="9" fill="${c}"/></svg>`,
 kitab:c=>`<svg width="84" height="84" viewBox="0 0 84 84"><path d="M42 20 Q26 12 8 16 V68 Q26 64 42 72 Q58 64 76 68 V16 Q58 12 42 20Z M42 20 V72" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/></svg>`,
 rasul:c=>`<svg width="84" height="84" viewBox="0 0 84 84"><rect x="8" y="20" width="68" height="46" rx="6" fill="none" stroke="${c}" stroke-width="5"/><path d="M10 24 L42 48 L74 24" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/></svg>`,
 akhir:c=>`<svg width="84" height="84" viewBox="0 0 84 84"><path d="M20 8 H64 M20 76 H64 M24 8 Q24 34 42 42 Q60 34 60 8 M24 76 Q24 50 42 42 Q60 50 60 76" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round"/><path d="M32 70 Q42 58 52 70Z" fill="${c}"/></svg>`,
 qadar:c=>`<svg width="84" height="84" viewBox="0 0 84 84"><path d="M58 10 L74 26 L32 68 L12 72 L16 52Z M50 18 L66 34" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/></svg>`};
const RK=[['ALLAH','allah'],['MALAIKAT','malaikat'],['KITAB-KITAB','kitab'],['RASUL-RASUL','rasul'],['HARI AKHIR','akhir'],['QADAR','qadar']];
function rukunBeat(b){frame(b.head,b.t,b.z);const act=b.act??0;
 if(b.ar)quiet(()=>arw(node(b.ar[0],`left:260px;top:332px;width:1400px;text-align:center;font-size:${b.ar[0].length>40?40:52}px;color:#fff;line-height:1.5`),b.ar[1],b.ar[2]||1.4,{t1:b.z}));
 RK.forEach(([s,ic],i)=>{const x=300+(i%3)*460,y=450+Math.floor(i/3)*190,all=act>=6,cur=i===act,done=i<act||all,col=cur?YL:done?GR:'#fff',at=b.t+.25+i*.1;
  live(at,b.z,`left:${x}px;top:${y}px;width:400px;height:160px;border:4px solid ${col};border-radius:18px;background:${cur?YL:'#000'}`,`<div style="position:absolute;left:22px;top:36px">${RK_ICO[ic](cur?'#000':col)}</div><div style="position:absolute;left:124px;top:26px;font:700 20px 'DejaVu Sans Mono';color:${cur?'#000':col}">RUKUN ${i+1}</div><div style="position:absolute;left:124px;top:62px;width:260px;font:900 36px Inter;color:${cur?'#000':'#fff'}">${s}</div>${done&&!cur?`<div style="position:absolute;right:-16px;top:-16px;width:46px;height:46px;border-radius:50%;background:${GR};color:#000;font:900 30px Inter;line-height:46px;text-align:center">✓</div>`:''}`,(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*24}px)${cur?` scale(${1+.03*Math.sin(lt*4)})`:''}`;if(!cur&&!done)n.style.opacity*=.45;});});
 sfx(b.t+.3,'impact',.5);
 if(b.stamp){stamp(b.stamp[0],'left:760px;top:845px;z-index:4',b.stamp[1],b.z,YL);sfx(b.stamp[1],'stamp',.7);}}
// ---------- stasiun akhirat (garis perjalanan)
function stationsBeat(b){frame(b.head,b.t,b.z);const n=b.items.length,x0=330,dx=(1590-x0)/(n-1);
 if(b.l1)lineAt(b.l1,b.t+.2,b.z,'left:300px;top:345px;width:1320px',{fs:36,color:'#fff',align:'center'});
 quiet(()=>sv(b.t+.2,b.z,`<path d="M${x0} 600 H1590" stroke="#fff" stroke-width="5" data-d="1260"/>`,fullW,1920,1080,.8));sfx(b.t+.2,'draw',.5);
 live(b.t+.2,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080"><path class="pg" d="M${x0} 600 H${x0}" stroke="${YL}" stroke-width="9" stroke-linecap="round"/></svg>`,(nd,lt,t)=>{let k=0;b.items.forEach(([,at],i)=>{if(t>=at)k=i+Math.min(1,(t-at)/.4)*0;});const last=b.items.reduce((a,[,at],i)=>t>=at?i:a,-1);const px=last<0?x0:x0+dx*last;nd.querySelector('.pg').setAttribute('d',`M${x0} 600 H${px}`);});
 b.items.forEach(([s,at],i)=>{const x=x0+dx*i,col=[BL,GR,OR,YL,BL,GR][i%6];
  live(at,b.z,`left:${x-34}px;top:566px;width:68px;height:68px;border-radius:50%;border:5px solid ${col};background:#000;text-align:center`,`<div style="font:900 30px Inter;color:${col};line-height:58px">${i+1}</div>`,(nd,lt)=>{nd.style.transform=`scale(${.5+.5*eo(clamp(lt/.3))})`;});
  lineAt(s,at+.1,b.z,`left:${x-110}px;top:${i%2?470:668}px;width:220px`,{fs:30,color:col,align:'center',weight:900});sfx(at,'mark',.45);});
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:820px;width:1320px',{fs:32,color:'#fff',align:'center'});}
// ---------- tiga martabat iman di dalam hati
const HEART=(cx,cy,s)=>`M${cx} ${cy+s*.92} C${cx-s*1.35} ${cy+s*.05} ${cx-s*.85} ${cy-s*.95} ${cx} ${cy-s*.38} C${cx+s*.85} ${cy-s*.95} ${cx+s*1.35} ${cy+s*.05} ${cx} ${cy+s*.92}Z`;
const LV=[['DI LUAR HATI','بِظَاهِرِ الْقَلْبِ',OR],['DI PERTENGAHAN HATI','فِي وَسَطِ الْقَلْبِ',BL],['DI LUBUK HATI','فِي دَاخِلِ الْقَلْبِ',GR]];
function heartBeat(b){frame(b.head,b.t,b.z);const cx=640,cy=640,lv=b.lv;
 live(b.t+.15,b.z,'left:0;top:0;width:1920px;height:1080px',`<svg width="1920" height="1080">${[250,170,90].map((s,i)=>`<path class="hr" d="${HEART(cx,cy,s)}" fill="${i===lv?LV[i][2]:'none'}" fill-opacity="${i===lv?.16:0}" stroke="${i===lv?LV[i][2]:'#fff'}" stroke-width="${i===lv?7:3}" opacity="${i===lv?1:.4}" stroke-dasharray="2200" stroke-dashoffset="2200"/>`).join('')}<circle class="dt" cx="${cx}" cy="${cy}" r="16" fill="${YL}"/></svg>`,(n,lt,t)=>{n.querySelectorAll('.hr').forEach((p,i)=>p.setAttribute('stroke-dashoffset',2200*(1-eo(clamp((lt-i*.15)/.8)))));const tg=[[cx,cy-250*.38-40],[cx,cy-170*.38-20],[cx,cy+10]][lv],k=eio(clamp((lt-.9)/.9));const d=n.querySelector('.dt');d.setAttribute('cx',cx+(tg[0]-cx)*k-(1-k)*420);d.setAttribute('cy',cy+(tg[1]-cy)*k);d.setAttribute('opacity',clamp((lt-.8)/.2));});
 sfx(b.t+.2,'draw',.5);sfx(b.t+1.8,'mark',.5);
 lineAt('MARTABAT '+(lv+1)+' DARI 3',b.t+.3,b.z,'left:1060px;top:360px;width:640px',{fs:24,color:LV[lv][2],weight:800,align:'left'});
 lineAt(LV[lv][0],b.t+.5,b.z,'left:1060px;top:400px;width:640px',{fs:50,color:'#fff',weight:900,align:'left'});
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:1060px;top:480px;width:640px;text-align:left;font-size:50px;color:'+LV[lv][2]+';line-height:1.5'),b.ar[1],b.ar[2]||1.6,{t1:b.z}));
 if(b.tag){live(b.tag[1],b.z,'left:1060px;top:610px;width:640px',`<div style="display:inline-block;font:900 36px Inter;color:#000;background:${LV[lv][2]};padding:8px 22px;border-radius:10px">${esc(b.tag[0])}</div>`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*40}px)`;});sfx(b.tag[1],'impact',.55);}
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:1060px;top:720px;width:640px',{fs:32,color:'#fff',weight:700,align:'left'});}
// ---------- meter iman: naik dengan taat, turun dengan maksiat
function meterBeat(b){frame(b.head,b.t,b.z);const X=330,Y0=380,H=440;
 const lvl=t=>{let v=.45;b.ev.forEach(([,d,at])=>{if(t>=at)v+=(d>0?.32:-.1)*eo(clamp((t-at)/.5));});if(b.lost&&t>=b.lost[1])v=v*(1-eo(clamp((t-b.lost[1])/.8)))+.04*eo(clamp((t-b.lost[1])/.8));return clamp(v);};
 live(b.t+.2,b.z,`left:${X}px;top:${Y0}px;width:150px;height:${H}px;border:5px solid #fff;border-radius:22px;overflow:hidden;background:#000`,`<div class="lq" style="position:absolute;left:0;bottom:0;width:100%;height:0;background:${GR}"></div>${[.25,.5,.75].map(k=>`<div style="position:absolute;left:0;top:${H*(1-k)}px;width:30px;height:3px;background:#fff;opacity:.5"></div>`).join('')}`,(n,lt,t)=>{const v=lvl(t),q=n.querySelector('.lq');q.style.height=(v*100)+'%';q.style.background=v<.3?OR:v<.6?YL:GR;});
 lineAt('IMAN',b.t+.3,b.z,`left:${X-25}px;top:${Y0+H+18}px;width:200px`,{fs:34,color:YL,weight:900,align:'center'});sfx(b.t+.2,'draw',.5);
 b.ev.forEach(([s,d,at,ar],i)=>{const y=360+i*74,col=d>0?GR:OR;live(at,b.z,`left:640px;top:${y}px;width:980px;height:62px;border:3px solid ${col};border-radius:12px;background:#000`,`<div style="position:absolute;left:0;top:0;width:62px;height:100%;background:${col};font:900 30px Inter;color:#000;text-align:center;line-height:58px">${d>0?'▲':'▼'}</div><div style="position:absolute;left:84px;top:11px;font:900 30px Inter;color:#fff">${esc(s)}</div>${ar?`<div class="ar" style="position:absolute;right:20px;top:-6px;font-size:40px;color:${col};line-height:1.5">${ar}</div>`:''}`,(n,lt)=>{n.style.transform=`translateX(${(1-eo(clamp(lt/.35)))*40}px)`;});sfx(at,d>0?'mark':'click',.5);});
 if(b.lost){live(b.lost[1],b.z,'left:640px;top:'+(360+b.ev.length*74+18)+'px;width:980px;text-align:center',`<div style="display:inline-block;font:900 40px Inter;color:#000;background:${OR};padding:6px 26px;border-radius:10px">${esc(b.lost[0])}</div>`,(n,lt)=>{n.style.transform=`scale(${1.3-.3*eo(clamp(lt/.3))})`;});sfx(b.lost[1],'impact',.65);}}
// ---------- pintu Masjid Nabawi (tanpa figur)
function doorBeat(b){frame(b.head,b.t,b.z);const cx=960,top=470,w=300,h=380;
 live(b.t+.2,b.z,`left:${cx-w/2}px;top:${top}px;width:${w}px;height:${h}px;overflow:hidden;border-radius:${w/2}px ${w/2}px 0 0`,`<div class="lt" style="position:absolute;inset:0;background:${YL};opacity:0"></div><div class="nm" style="position:absolute;left:0;top:${h*.46}px;width:100%;text-align:center;font:900 30px Inter;color:#000;line-height:1.15;opacity:0"></div><div class="lf" style="position:absolute;left:0;top:0;width:50%;height:100%;background:#000;border-right:3px solid #fff;transform-origin:left center"></div><div class="rf" style="position:absolute;right:0;top:0;width:50%;height:100%;background:#000;border-left:3px solid #fff;transform-origin:right center"></div>`,(n,lt,t)=>{const k=b.openAt&&t>=b.openAt?eio(clamp((t-b.openAt)/.9)):0;n.querySelector('.lf').style.transform=`scaleX(${1-k*.86})`;n.querySelector('.rf').style.transform=`scaleX(${1-k*.86})`;n.querySelector('.lt').style.opacity=k;const nm=n.querySelector('.nm');if(b.name&&t>=b.name[1]){nm.textContent=b.name[0];nm.style.opacity=clamp((t-b.name[1])/.3);}});
 quiet(()=>sv(b.t+.2,b.z,`<path d="M${cx-w/2-14} ${top+h} V${top+w/2} A${w/2+14} ${w/2+14} 0 0 1 ${cx+w/2+14} ${top+w/2} V${top+h}" fill="none" stroke="${YL}" stroke-width="7" data-d="1400"/><path d="M${cx-330} ${top+h+4} H${cx+330}" stroke="#fff" stroke-width="4" data-d="660"/>`,fullW,1920,1080,.9));sfx(b.t+.2,'draw',.55);
 if(b.openAt)sfx(b.openAt,'whoosh',.6);if(b.name)sfx(b.name[1],'impact',.6);
 if(b.ar)quiet(()=>arw(node(b.ar[0],'left:260px;top:334px;width:1400px;text-align:center;font-size:44px;color:#fff;line-height:1.5'),b.ar[1],b.ar[2]||3,{t1:b.z}));
 if(b.l1)lineAt(b.l1[0],b.l1[1],b.z,'left:260px;top:350px;width:1400px',{fs:34,color:'#fff',align:'center',weight:700});
 (b.tags||[]).forEach(([s,at],i)=>{lineAt(s,at,b.z,`left:${i?1200:300}px;top:600px;width:420px`,{fs:34,color:i?GR:BL,align:'center',weight:900});sfx(at,'mark',.45);});
 if(b.tr)lineAt(b.tr[0],b.tr[1],b.z,'left:300px;top:880px;width:1320px',{fs:30,color:YL,align:'center',weight:700});}
// ---------- baju iman terlepas
const SHIRT=c=>`<svg width="300" height="270" viewBox="0 0 300 270"><path d="M100 14 L40 44 L8 104 L58 126 L72 100 V256 H228 V100 L242 126 L292 104 L260 44 L200 14 Q150 54 100 14Z" fill="none" stroke="${c}" stroke-width="7" stroke-linejoin="round"/></svg>`;
function shirtBeat(b){frame(b.head,b.t,b.z);
 live(b.t+.2,b.z,'left:810px;top:500px;width:300px;height:270px;opacity:.35',`<div style="opacity:.5">${SHIRT('#fff').replace('stroke-width="7"','stroke-width="3" stroke-dasharray="10 12"')}</div>`,(n,lt,t)=>{n.style.opacity=t>=b.liftAt?.6:0;});
 live(b.t+.2,b.z,'left:810px;top:500px;width:300px;height:270px',`${SHIRT(GR)}<div style="position:absolute;left:0;top:136px;width:100%;text-align:center;font:900 46px Inter;color:${GR}">IMAN</div>`,(n,lt,t)=>{const k=t>=b.liftAt?eio(clamp((t-b.liftAt)/1.1)):0;n.style.transform=`translateY(${-150*k}px) scale(${1-.25*k})`;n.style.opacity*=1-.75*k;});sfx(b.t+.2,'draw',.5);
 (b.items||[]).forEach(([s,at],i)=>{live(at,b.z,`left:${i?1210:290}px;top:600px;width:420px;text-align:center`,`<div style="display:inline-block;font:900 38px Inter;color:#000;background:${OR};padding:8px 24px;border-radius:10px">${esc(s)}</div>`,(n,lt)=>{n.style.transform=`scale(${.8+.2*eo(clamp(lt/.3))})`;});sfx(at,'impact',.55);});
 sfx(b.liftAt,'whoosh',.6);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:840px;width:1320px',{fs:36,color:OR,align:'center',weight:900});}
// ---------- tingkatan syurga, Firdaus paling tinggi
function firdausBeat(b){frame(b.head,b.t,b.z);const N=5;
 for(let i=0;i<N;i++){const w=420+i*220,y=380+i*86,top=i===0,at=b.t+.2+(N-1-i)*.18;
  live(at,b.z,`left:${960-w/2}px;top:${y}px;width:${w}px;height:70px;border:4px solid ${top?YL:'#fff'};border-radius:14px;background:#000;text-align:center`,`<div class="lb" style="font:900 ${top?36:24}px Inter;color:${top?YL:'#fff'};line-height:62px;opacity:${top?0:.5}">${top?'AL-FIRDAUS':'TINGKATAN SYURGA'}</div>`,(n,lt,t)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.35)))*20}px)`;if(top){const on=t>=b.topAt;n.style.background=on?YL:'#000';const lb=n.querySelector('.lb');lb.style.color=on?'#000':YL;lb.style.opacity=on?1:0;}else n.style.opacity*=.55;});}
 sfx(b.t+.3,'draw',.4);sfx(b.topAt,'stamp',.7);
 if(b.foot)lineAt(b.foot[0],b.foot[1],b.z,'left:300px;top:850px;width:1320px',{fs:34,color:YL,align:'center'});}
// ---------- lima belas perkara: grid kecil + kartu fokus
function khishalBeat(b){frame(b.head,b.t,b.z);const its=b.items,first=its[0][0];
 const litAt=k=>{const it=its.find(x=>x[0]===k);return it?it[2]:(k<first?-1e9:1e9);};
 for(let k=1;k<=15;k++){const c=(k-1)%3,r=Math.floor((k-1)/3),x=250+c*76,y=350+r*76;
  live(b.t+.15+k*.02,b.z,`left:${x}px;top:${y}px;width:62px;height:62px;border:3px solid #fff;border-radius:10px;background:#000;text-align:center`,`<div class="nb" style="font:900 26px Inter;line-height:56px;color:#fff">${k}</div>`,(n,lt,t)=>{const on=t>=litAt(k),cur=its.some(x=>x[0]===k)&&on;n.style.background=on?(cur?YL:OR):'#000';n.style.borderColor=on?(cur?YL:OR):'#fff';n.querySelector('.nb').style.color=on?'#000':'#fff';if(!on)n.style.opacity*=.4;});}
 live(b.t+.2,b.z,'left:230px;top:742px;width:260px;text-align:center','<div class="ct" style="font:900 40px Inter;color:#fff"></div><div style="font:700 18px \'DejaVu Sans Mono\';color:'+OR+';margin-top:4px">DARIPADA 15 PERKARA</div>',(n,lt,t)=>{let m=first-1;its.forEach(x=>{if(t>=x[2])m=x[0];});n.querySelector('.ct').textContent='KE-'+Math.max(1,m);});
 its.forEach(([k,ar,arAt,lab,labAt,sub,subAt],j)=>{const t1=its[j+1]?its[j+1][2]:b.z;
  live(arAt,t1,'left:600px;top:350px;width:1080px;height:470px;border:4px solid '+OR+';border-radius:20px;background:#000','',(n,lt)=>{n.style.transform=`translateY(${(1-eo(clamp(lt/.3)))*20}px)`;});
  lineAt('PERKARA KE-'+k,arAt+.05,t1,'left:640px;top:378px;width:1000px',{fs:24,color:OR,weight:800,align:'center'});
  quiet(()=>arw(node(ar,'left:640px;top:420px;width:1000px;text-align:center;font-size:'+(ar.length>30?44:52)+'px;color:#fff;line-height:1.5'),arAt+.1,Math.min(2,t1-arAt-.2),{t1}));
  lineAt(lab,labAt,t1,'left:640px;top:560px;width:1000px',{fs:lab.length>30?42:50,color:YL,weight:900,align:'center',lh:1.12});
  if(sub)lineAt(sub,subAt,t1,'left:640px;top:720px;width:1000px',{fs:30,color:'#fff',weight:700,align:'center'});
  sfx(arAt,'impact',.5);sfx(labAt,'mark',.45);});}
// ---------- sumber
sourceBeat=function(b){
 const T={type:.8,scan:2.2,res:3.8,click:5.4,det:6.6};
 quiet(()=>searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'لصفات سبع · الإيمان يزيد وينقص · جددوا إيمانكم · أول من يدخل من هذا الباب',count:4,pick:1,shelfPick:1,scroll:0,times:T,shelf:[['Mafatih al-Ghaib','الرازي'],['Risalah Ahl ats-Tsaghr','الأشعري'],['al-Jami‘ ash-Shaghir','السيوطي'],['Ihya’ ‘Ulumiddin','الغزالي'],['Sunan at-Tirmidzi','الترمذي']],results:[
 {title:'Mafatih al-Ghaib · ar-Razi (23/258)',tag:'TUJUH SIFAT',ar:'اعْلَمْ أَنَّهُ سُبْحَانَهُ حَكَمَ بِحُصُولِ الْفَلَاحِ لِمَنْ كَانَ مُسْتَجْمِعًا لِصِفَاتٍ سَبْعٍ',sub:'Teks tafsir: «bi-hushulil falah».'},
 {title:'Risalah ila Ahl ats-Tsaghr · al-Asy‘ari (h. 155)',tag:'IJMA‘',ar:'وَأَجْمَعُوا عَلَى أَنَّ الْإِيمَانَ يَزِيدُ بِالطَّاعَةِ وَيَنْقُصُ بِالْمَعْصِيَةِ',sub:'Masyhur juga daripada asy-Syafi‘i: iman bertambah dan berkurang.'},
 {title:'al-Jami‘ ash-Shaghir 6372 · Ahmad & al-Hakim',tag:'SANAD LEMAH',ar:'جَدِّدُوا إِيمَانَكُمْ، أَكْثِرُوا مِنْ قَوْلِ لَا إِلَٰهَ إِلَّا اللَّهُ',sub:'Daripada Abu Hurairah; al-Albani menilainya dha‘if.'},
 {title:'Ihya’ ‘Ulumiddin · al-Ghazali (3/113)',tag:'MURSAL',ar:'إِنَّ أَوَّلَ مَنْ يَدْخُلُ مِنْ هَذَا الْبَابِ رَجُلٌ مِنْ أَهْلِ الْجَنَّةِ',sub:'Daripada Muhammad bin Ka‘b; versi Anas (Ahmad): seorang Anshar.'}
 ],det:{title:'RINCIAN SUMBER',ar:'قَدْ أَفْلَحَ الْمُؤْمِنُونَ',rows:[
 ['01 · AR-RAZI','Mafatih al-Ghaib 23/258: tujuh sifat orang beruntung.'],
 ['02 · IMAN','Bertambah dengan taat, berkurang dengan maksiat.'],
 ['03 · PINTU','Kisah ‘Abdullah bin Salam: riwayat mursal (al-Ihya’).'],
 ['04 · ZINA','HR. al-Hakim daripada Abu Hurairah; dinilai berbeza.'],
 ['05 · 15 PERKARA','HR. at-Tirmidzi daripada ‘Ali; sanadnya lemah.']
 ],quote:'◆ pustaka kitab'}}));
 camTour(b.t,b.z,T);sfx(b.t+.2,'click',.7);sfx(b.t+2.2,'draw',.6);sfx(b.t+3.8,'beep',.35);sfx(b.t+5.4,'click',.9);sfx(b.t+6.6,'paper',.6);
};
