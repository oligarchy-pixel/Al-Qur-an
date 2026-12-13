// EP37 · SURAH AT-TAUBAH 9:104 & 9:119 · ENAM PERKARA JUJUR (AL-GHAZALI)
// Audio pengguna utuh; narasi asli dan SFX sahaja. Semua ilustrasi abstrak 2D tanpa figur.
const W='#fff', YL=Y, CREAM='#f7f2e7', TOTAL37=592.404898;
const at=(m,s)=>m*60+s;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fullW='left:0;top:0';
const frame=(title,t0,t1)=>label(title,t0+.04,'left:160px;top:278px',t1);
function lineAt(text,t0,t1,css,opt={}){const n=node(esc(text),css+`;font:${opt.weight||800} ${opt.fs||40}px Inter;color:${opt.color||W};line-height:${opt.lh||1.16};text-align:${opt.align||'center'};white-space:normal`,'dimmable');return show(n,t0,opt.move||'up',t1,.38);}
const lineSvg=(x1,y1,x2,y2,col=YL,sw=5,del=0)=>`<path d="M${x1} ${y1} L${x2} ${y2}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" data-d="${Math.ceil(Math.hypot(x2-x1,y2-y1))}" data-del="${del}"/>`;
const circ=(cx,cy,r,col=YL,del=0,sw=4)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${col}" stroke-width="${sw}" data-d="${Math.ceil(2*Math.PI*r)}" data-del="${del}"/>`;
const dot=(cx,cy,r=8,col=YL,del=0)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" data-f="${del}"/>`;
const rect=(x,y,w,h,col=YL,del=0,sw=4)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="none" stroke="${col}" stroke-width="${sw}" data-d="${2*(w+h)}" data-del="${del}"/>`;
function diagram(t0,t1,kind,mini=null){
 let s='';
 switch(kind){
 case 'balance':
 case 'scales': s+=lineSvg(960,650,960,786,W,5)+lineSvg(650,660,1270,660,YL,6)+lineSvg(690,660,635,755,W,3)+lineSvg(690,660,745,755,W,3)+lineSvg(1230,660,1175,755,YL,3)+lineSvg(1230,660,1285,755,YL,3)+lineSvg(585,755,795,755,W,4)+lineSvg(1125,755,1335,755,YL,4)+lineSvg(860,786,1060,786,W,5)+lineSvg(900,818,1020,818,W,3)+dot(960,660,11,YL,.4);break;
 case 'bar': case 'measure': s+=lineSvg(490,748,1430,748,W,3)+Array.from({length:13},(_,i)=>lineSvg(520+i*72,748,520+i*72,748-(i%3===0?72:34),i%3===0?YL:W,3,.1+i*.08)).join('')+dot(990,748,12,YL,.7)+circ(990,705,46,YL,.4,3);break;
 case 'duel': s+=lineSvg(630,700,860,700,W,4,.1)+lineSvg(860,700,930,735,YL,4,.35)+lineSvg(1290,700,1060,700,W,4,.55)+lineSvg(1060,700,990,735,YL,4,.75)+lineSvg(936,715,984,763,YL,4,.95)+lineSvg(984,715,936,763,W,4,1.1)+circ(650,700,14,W,.2,3)+circ(1270,700,14,YL,.6,3);break;
 case 'division': s+=rect(825,600,270,72,YL,.1,3)+lineSvg(960,672,960,722,W,.25,3)+lineSvg(650,722,1270,722,W,.4,3)+[650,855,1065,1270].map((x,i)=>lineSvg(x,722,x,765,i%2?YL:W,.55+i*.08,3)+rect(x-55,765,110,62,i%2?YL:W,.75+i*.08,3)).join('');break;
 case 'tent': s+=`<path d="M620 820 L960 585 L1300 820 Z" fill="none" stroke="${YL}" stroke-width="5" data-d="1400"/><path d="M840 820 L960 680 L1080 820" fill="none" stroke="${W}" stroke-width="4" data-d="430"/>`+lineSvg(600,830,1320,830,W,3,.3)+lineSvg(960,585,960,680,YL,3,.5);break;
 case 'layers': s+=rect(750,600,420,86,YL,.1,4)+rect(690,690,540,86,W,.35,4)+rect(630,780,660,86,YL,.6,4)+lineSvg(810,642,1110,642,W,.75,3)+lineSvg(770,732,1150,732,YL,.9,3)+lineSvg(710,822,1210,822,W,1.05,3);break;
 case 'mosaic': s+=Array.from({length:6},(_,i)=>rect(610+(i%3)*240,635+Math.floor(i/3)*105,190,78,i%2?YL:W,.15+i*.12,3)).join('');break;
 case 'versus': s+=rect(585,655,320,170,W,.1,4)+rect(1015,655,320,170,YL,.35,4)+lineSvg(905,740,1015,740,YL,.6,5)+lineSvg(960,620,960,860,W,.85,2);break;
 case 'timeline': s+=lineSvg(550,735,1370,735,W,4,.1)+[600,790,960,1130,1320].map((x,i)=>circ(x,735,i===2?19:13,i%2?YL:W,.35+i*.13,3)+lineSvg(x,735,x,665+(i%2)*42,i%2?YL:W,.5+i*.1,2)).join('');break;
 case 'ladder': s+=lineSvg(810,600,810,850,W,5,.1)+lineSvg(1110,600,1110,850,YL,5,.3)+[0,1,2,3,4].map(i=>lineSvg(810,625+i*52,1110,625+i*52,i%2?W:YL,.5+i*.12,4)).join('');break;
 case 'badge': s+=circ(960,720,146,YL,.15,5)+circ(960,720,116,W,.35,3)+lineSvg(895,720,945,768,YL,.55,6)+lineSvg(945,768,1035,660,W,.75,6)+[0,1,2,3].map(i=>lineSvg(830+i*86,865,790+i*114,920,i%2?W:YL,.95+i*.1,3)).join('');break;
 case 'quote': s+=rect(655,630,610,185,W,.1,3)+circ(730,695,9,YL,.25,0)+circ(760,695,9,YL,.4,0)+lineSvg(805,680,1140,680,W,.55,3)+lineSvg(805,730,1080,730,YL,.7,3)+lineSvg(805,780,1160,780,W,.85,3);break;
 case 'flowchart': s+=rect(860,610,200,66,YL,.1,3)+lineSvg(960,676,960,720,W,.3,3)+lineSvg(700,720,1220,720,W,.45,3)+[700,960,1220].map((x,i)=>lineSvg(x,720,x,770,i%2?YL:W,.6+i*.1,3)+circ(x,800,27,i%2?YL:W,.8+i*.1,3)).join('');break;
 case 'tree': s+=lineSvg(960,820,960,685,YL,.1,5)+lineSvg(960,685,720,610,W,.35,4)+lineSvg(960,685,1200,610,W,.5,4)+lineSvg(960,685,960,580,YL,.65,4)+[720,960,1200].map((x,i)=>circ(x,i===1?580:610,24,i%2?YL:W,.8+i*.13,3)).join('')+circ(960,825,19,YL,1.1,3);break;
 case 'iceberg': s+=`<path d="M790 710 L960 580 L1130 710 L1300 760 L1180 840 L740 840 L620 760Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1600"/>`+lineSvg(600,735,1320,735,W,.3,4)+lineSvg(700,765,1220,765,W,.5,2);break;
 case 'night-sky': {const pts=[[690,680],[790,610],[870,760],[960,650],[1070,570],[1145,745],[1260,650]];s+=pts.slice(0,-1).map((p,i)=>lineSvg(p[0],p[1],pts[i+1][0],pts[i+1][1],i%2?YL:W,.1+i*.1,2)).join('')+pts.map((p,i)=>dot(p[0],p[1],i===3?11:7,i%2?YL:W,.8+i*.1)).join('');break;}
 case 'cards': s+=rect(740,610,390,210,YL,.1,4)+rect(780,650,390,210,W,.35,4)+rect(820,690,390,210,YL,.6,4)+lineSvg(870,745,1115,745,W,.8,3)+lineSvg(870,785,1060,785,W,.95,3);break;
 case 'soil': s+=lineSvg(690,812,1230,812,W,.15,3)+[0,1,2,3,4,5,6,7,8,9,10].map((i)=>{const x=750+i*42,y=780-42*Math.abs(Math.sin(i*.67));return dot(x,y,5+(i%3)*2,i%2?YL:W,.3+i*.06)}).join('')+lineSvg(830,842,1090,842,YL,.9,3);break;
 case 'scatter': s+=lineSvg(700,815,960,700,W,.1,3)+lineSvg(960,700,1220,815,YL,.25,3)+Array.from({length:15},(_,i)=>{const x=770+(i*73)%380,y=745+(i*47)%88;return dot(x,y,4+(i%3),i%2?YL:W,.45+i*.04)}).join('')+circ(960,700,12,YL,1.1,3);break;
 case 'clock': s+=circ(960,720,150,W,.1,4)+circ(960,720,8,YL,.2,0)+lineSvg(960,720,960,612,YL,.3,5)+lineSvg(960,720,1040,760,W,.55,5)+[0,1,2,3,4,5,6,7,8,9,10,11].map(i=>{const a=i*Math.PI/6;return dot(960+Math.cos(a)*125,720+Math.sin(a)*125,i%3===0?6:4,i%3===0?YL:W,.65+i*.025)}).join('');break;
 case 'garden': s+=rect(690,635,540,210,W,.1,4)+[0,1,2,3].map(i=>lineSvg(720,680+i*38,1200,680+i*38,i%2?W:YL,.35+i*.08,2)).join('')+[0,1,2,3,4,5].map(i=>lineSvg(740+i*88,655,740+i*88,825,i%2?YL:W,.6+i*.06,2)).join('')+lineSvg(650,850,1270,850,YL,.9,3);break;
 case 'fifty': s+=lineSvg(550,760,1370,760,W,.1,4)+Array.from({length:50},(_,i)=>circ(560+i*16.3,760, i%5===0?7:4, i<25?YL:W,.25+i*.012,2)).join('')+lineSvg(560,710,1360,710,YL,.8,2);break;
 case 'droplets': s+=Array.from({length:5},(_,i)=>{const x=720+i*120,y=690+(i%2)*55,r=16+(i%3)*6;return `<path d=\"M${x} ${y-r} Q${x-r} ${y+4} ${x} ${y+r} Q${x+r} ${y+4} ${x} ${y-r}Z\" fill=\"none\" stroke=\"${i%2?W:YL}\" stroke-width=\"4\" data-d=\"${4*r+40}\" data-del=\"${.1+i*.13}\"/>`;}).join('')+lineSvg(650,815,1270,815,W,.9,3);break;
 case 'five': s+=Array.from({length:5},(_,i)=>rect(540+i*170,670,135,160,i%2?W:YL,.12+i*.14,4)).join('')+[0,1,2,3,4].map(i=>dot(607+i*170,750,16,YL,.65+i*.1)).join('');break;
 case 'repair': s+=circ(710,720,58,W,.1,4)+circ(1210,720,58,YL,.3,4)+lineSvg(770,720,905,720,W,.5,4)+lineSvg(1015,720,1150,720,YL,.7,4)+lineSvg(905,720,945,685,YL,.9,4)+lineSvg(945,685,985,720,W,1.05,4)+lineSvg(985,720,1015,720,W,1.2,4);break;
 case 'mirror': s+=rect(820,585,280,300,YL,.1,5)+lineSvg(960,600,960,870,W,.3,3)+circ(700,735,12,W,.5,3)+circ(1220,735,12,YL,.7,3)+lineSvg(715,735,820,735,W,.9,3)+lineSvg(1100,735,1205,735,YL,1.05,3);break;
 case 'dua': s+=rect(700,610,520,220,CREAM,.1,4)+lineSvg(755,685,1165,685,YL,.4,3)+lineSvg(755,735,1125,735,W,.7,3)+lineSvg(755,785,1150,785,YL,1.0,3)+circ(960,565,14,YL,1.15,3);break;
 case 'tongue': s+=Array.from({length:7},(_,i)=>{const x=650+i*105,h=[45,86,120,75,148,96,52][i];return lineSvg(x,720-h/2,x,720+h/2,i%2?W:YL,8,.1+i*.1)}).join('')+lineSvg(620,820,1300,820,W,2,.5);break;
 case 'akhlaq': s+=circ(960,720,74,YL,.1,4)+circ(960,720,142,W,.3,3)+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return lineSvg(960+Math.cos(a)*160,720+Math.sin(a)*160,960+Math.cos(a)*255,720+Math.sin(a)*255,i%2?W:YL,3,.35+i*.07)}).join('')+dot(960,720,11,YL,.8);break;
 case 'book': s+=`<path d="M960 630 Q760 570 560 625 V800 Q760 750 960 815 Q1160 750 1360 800 V625 Q1160 570 960 630Z" fill="none" stroke="${YL}" stroke-width="4" data-d="1500"/>`+lineSvg(960,630,960,815,W,3,.25)+lineSvg(630,690,850,705,W,2,.5)+lineSvg(630,725,850,740,W,2,.6)+lineSvg(1070,705,1290,690,YL,2,.7)+lineSvg(1070,740,1290,725,YL,2,.8);break;
 case 'threshold': s+=rect(600,635,720,190,W,.1,4)+lineSvg(960,640,960,820,YL,4,.5)+dot(840,730,10,W,.6)+dot(1080,730,10,YL,.9)+lineSvg(785,840,1135,840,W,3,1);break;
 case 'decision': case 'branch': s+=lineSvg(960,810,960,700,W,4,.1)+lineSvg(960,700,700,610,YL,4,.35)+lineSvg(960,700,1220,610,W,4,.55)+lineSvg(960,700,960,590,YL,4,.75)+[700,960,1220].map((x,i)=>circ(x,i===1?590:610,28,i===1?YL:W,.8+i*.12,3)).join('');break;
 case 'dossier': case 'ledger': s+=rect(730,615,420,235,W,.1,4)+lineSvg(940,615,940,850,YL,.0?5:3,.3)+lineSvg(780,675,900,675,W,3,.5)+lineSvg(780,720,900,720,W,3,.7)+lineSvg(990,675,1100,675,YL,3,.9)+lineSvg(990,720,1100,720,YL,3,1.1)+[0,1,2].map(i=>circ(1235+i*44,755,22,YL,1.2+i*.12,3)).join('');break;
 case 'coins': s+=rect(785,700,350,150,YL,.3,4)+lineSvg(785,700,960,635,W,4,.1)+lineSvg(1135,700,960,635,W,4,.2)+[0,1,2,3].map(i=>circ(865+i*63,660-(i%2)*28,24,i%2?W:YL,.5+i*.17,3)).join('');break;
 case 'path': s+=lineSvg(460,780,700,780,W,3,.1)+lineSvg(700,780,860,680,YL,5,.3)+lineSvg(860,680,1080,680,W,3,.5)+lineSvg(1080,680,1250,590,YL,5,.7)+lineSvg(1250,590,1480,590,W,3,.9)+[460,860,1250,1480].map((x,i)=>dot(x,[780,680,590,590][i],i===3?12:8,i%2?YL:W,1+i*.15)).join('');break;
 case 'links': s+=circ(695,720,74,W,.1,4)+circ(875,720,74,YL,.3,4)+circ(1055,720,74,W,.5,4)+circ(1235,720,74,YL,.7,4)+lineSvg(760,720,810,720,YL,5,.8)+lineSvg(940,720,990,720,W,5,1)+lineSvg(1120,720,1170,720,YL,5,1.2);break;
 case 'callout': case 'speech': s+=lineSvg(600,660,860,660,W,7,.1)+lineSvg(600,710,760,710,YL,5,.25)+lineSvg(1060,660,1320,660,YL,7,.45)+lineSvg(1180,710,1320,710,W,5,.65)+lineSvg(900,635,1020,735,W,3,.85)+lineSvg(1020,635,900,735,YL,3,1.05);break;
 case 'door': s+=rect(790,590,340,260,W,.1,4)+lineSvg(960,600,960,840,YL,.0?6:4,.4)+circ(1060,720,9,YL,.8,3)+lineSvg(700,850,1220,850,W,3,1);break;
 case 'shield': s+=`<path d="M960 585 L1120 645 V735 Q1110 815 960 865 Q810 815 800 735 V645Z" fill="none" stroke="${YL}" stroke-width="4" data-d="920"/>`+lineSvg(890,735,945,780,W,5,.4)+lineSvg(945,780,1040,670,W,5,.7);break;
 case 'heart': case 'cards': case 'orbit': s+=circ(960,720,56,YL,.1,4)+circ(960,720,125,W,.3,3)+circ(960,720,205,YL,.5,2)+lineSvg(740,720,1180,720,W,2,.7)+dot(960,720,10,YL,.9);break;
 case 'rays': s+=lineSvg(960,610,960,835,YL,5,.1)+lineSvg(845,722,1075,722,W,5,.3)+[0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return lineSvg(960+Math.cos(a)*132,722+Math.sin(a)*132,960+Math.cos(a)*240,722+Math.sin(a)*240,i%2?W:YL,.0?5:3,.35+i*.08)}).join('');break;
 case 'check': case 'seal': s+=circ(960,720,120,YL,.2,4)+circ(960,720,82,W,.4,3)+lineSvg(910,720,950,760,YL,.6,5)+lineSvg(950,760,1020,675,W,.8,5);break;
 case 'split': case 'bracket': s+=lineSvg(670,640,670,820,W,4,.1)+lineSvg(670,640,820,640,W,4,.25)+lineSvg(670,820,820,820,W,4,.4)+lineSvg(1250,640,1250,820,YL,4,.55)+lineSvg(1100,640,1250,640,YL,4,.7)+lineSvg(1100,820,1250,820,YL,4,.85)+lineSvg(820,730,1100,730,YL,5,1);break;
 case 'wave': s+=Array.from({length:11},(_,i)=>{const x=610+i*70,h=38+88*Math.abs(Math.sin(i*1.3));return lineSvg(x,720-h/2,x,720+h/2,i%2?YL:W,6,.1+i*.1)}).join('');break;
 case 'question': s+=circ(960,720,132,W,.1,3)+circ(960,720,205,YL,.3,2)+lineSvg(960,515,960,555,YL,.45,4)+lineSvg(760,720,805,720,W,.6,3)+lineSvg(1115,720,1160,720,YL,.75,3)+dot(960,720,10,YL,.9)+[0,1,2,3,4,5].map(i=>{const a=i*Math.PI/3;return dot(960+Math.cos(a)*255,720+Math.sin(a)*255,6,i%2?W:YL,1+i*.08)}).join('');break;
 case 'lock': s+=`<path d="M835 700 V660 Q835 575 960 575 Q1085 575 1085 660 V700" fill="none" stroke="${YL}" stroke-width="5" data-d="420" data-del=".1"/>`+rect(790,690,340,180,W,.35,5)+circ(960,760,17,W,.65,4)+lineSvg(960,777,960,815,W,4,.8);break;
 default: s+=circ(960,720,95,YL,.1,4)+lineSvg(760,720,860,720,W,3,.35)+lineSvg(1060,720,1160,720,YL,3,.55)+dot(960,720,10,YL,.7);
 }
 if(mini){const [mx,my,ms]=mini;s=`<g transform="translate(${mx} ${my}) scale(${ms}) translate(-960 -720)">${s}</g>`;}const keep=SFX.length;const n=sv(t0,t1,s,fullW,1920,1080,.85);SFX.length=keep;return n;
}
function cards(items,t0,t1,opts={}){
 const gap=items.length>4?10:16, fs=items.some(x=>String(x).length>21)?22:(items.length>3?25:29), width=opts.width||1480, left=opts.left||220, top=opts.top||820, height=opts.height||128;
 const n=node(`<div style="display:flex;justify-content:center;align-items:stretch;gap:${gap}px;width:100%;height:100%">${items.map((x,i)=>`<div class="card34" data-i="${i}" dir="auto" style="flex:1;min-width:0;max-width:430px;border:2px solid ${i===0?YL:W};border-radius:8px;background:#000;padding:13px 12px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center"><span style="font:600 14px 'DejaVu Sans Mono';letter-spacing:.1em;color:${YL}">${String(i+1).padStart(2,'0')}</span><span style="font:800 ${fs}px Inter,Amiri;color:#fff;line-height:1.08;margin-top:7px">${esc(x)}</span></div>`).join('')}</div>`,`left:${left}px;top:${top}px;width:${width}px;height:${height}px`,'dimmable');
 const step=Math.min(2.0,Math.max(.72,(t1-t0)/(items.length+1)));
 item(t0,t1,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.querySelectorAll('.card34').forEach((e,i)=>{const k=clamp((lt-.12-i*step)/.28);e.style.opacity=k;e.style.transform=`translateY(${(1-eo(k))*18}px)`;e.style.borderColor=k>.7?YL:W;});});return n;
}
function contentBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:290px;top:383px;width:1340px;min-height:60px',{fs:b.fs||38,color:b.color||W});if(b.sub)lineAt(b.sub,b.t+.7,b.z,'left:360px;top:482px;width:1200px;min-height:48px',{fs:b.subFs||25,color:YL,weight:650});diagram(b.t+.1,b.z,b.shape||'orbit');(b.supportShapes||[]).slice(0,2).forEach((kind,i)=>{const at=b.t+.34+i*.18;diagram(at,b.z,kind,i===0?[405,710,.28]:[1515,710,.28]);sfx(at,'draw',.35);});if(b.items&&b.items.length)cards(b.items,b.t+.42,b.z,{top:825,height:124,width:1500,left:210});if(b.ref)chip(b.ref,b.t+.65,'left:815px;top:972px',b.z,'#7a5a12');}
function verseBeat(b){
 frame(b.head,b.t,b.z);
 const p=node(`<div style="font:700 19px 'DejaVu Sans Mono';letter-spacing:.13em;color:#111">AL-QUR’AN · ${b.ref}</div><div class="verse34 ar" style="margin-top:18px;font-size:${b.fs||39}px;line-height:1.72;text-align:center;color:#111;width:100%">${esc(b.ar)}</div>`,`left:210px;top:350px;width:1500px;height:460px;padding:28px 44px;background:${CREAM};color:#111;border-radius:6px;box-shadow:0 26px 70px rgba(0,0,0,.62)`,'paper dimmable');
 show(p,b.t+.12,'up',b.z,.5);const el=p.querySelector('.verse34'),keep=SFX.length;arw(el,b.ar,b.t+.46,b.arDur||3.4,{t1:b.z});SFX.length=keep;chip(b.ref,b.t+.35,'left:825px;top:856px',b.z,'#7a5a12');
}
function sourceBeat(b){
 const T={type:.9,scan:2.6,res:4.6,click:6.4,det:7.3};const keep=SFX.length;
 searchFind(b.t,b.z,{tabTitle:'◆ pustaka kitab',css:'left:210px;top:105px',q:'التوبة 104 · 118 · كعب بن مالك · مسلم 121',count:4,pick:2,shelfPick:1,scroll:0,times:T,shelf:[['Al-Qur’an · At-Taubah','القرآن'],['Tafsir ayat taubat','التفسير'],['Riwayat Ka‘b bin Malik','كعب بن مالك'],['Sahih al-Bukhari','البخاري'],['Sahih Muslim','مسلم']],results:[
 {title:'QS At-Taubah 9:104 · Tafsir al-Tabari 14/8030',tag:'AYAT',ar:'يَقْبَلُ التَّوْبَةَ · وَيَأْخُذُ الصَّدَقَاتِ',sub:'Penerimaan taubat dan sedekah; tafsir ayat 104.'},
 {title:'QS At-Taubah 9:118 · Tafsir al-Tabari 14/8114',tag:'KONTEKS',ar:'وَعَلَى الثَّلَاثَةِ الَّذِينَ خُلِّفُوا',sub:'Ayat tentang tiga orang yang ditangguhkan; konteks kisah Ka‘b.'},
 {title:'Sahih al-Bukhari · 4418',tag:'RIWAYAT',ar:'حَدِيثُ كَعْبِ بْنِ مَالِكٍ',sub:'Kisah Ka‘b berkenaan Tabuk dan masa penantian.'},
 {title:'Sahih Muslim · 121',tag:'HADIS',ar:'الإِسْلَامُ يَهْدِمُ مَا كَانَ قَبْلَهُ',sub:'Riwayat ‘Amr bin al-‘As tentang Islam dan dosa terdahulu.'}
 ],det:{title:'RINCIAN SUMBER',ar:'التَّوْبَةُ · الصَّدَقَةُ',rows:[
 ['01 · AYAT','QS 9:104 menyebut penerimaan taubat dan sedekah.'],
 ['02 · TAFSIR','Al-Tabari, Jāmi‘ al-Bayān, jil. 14, halaman digital 8030.'],
 ['03 · KONTEKS','QS 9:118 menyebut tiga orang yang ditangguhkan.'],
 ['04 · TAFSIR','Al-Tabari, jil. 14, halaman digital 8114, pada ayat 118.'],
 ['05 · KA‘B','Riwayat Bukhari 4418 mengaitkan kisah Ka‘b dengan Tabuk.'],
 ['06 · PENANTIAN','Riwayat menyebut lima puluh malam; Ka‘b menawarkan hartanya, lalu dinasihati untuk menahan sebahagian.'],
 ['07 · REDAKSI','Muslim 121 meriwayatkan kisah ‘Amr bin al-‘As dan Islam menghapuskan yang terdahulu.']
 ],quote:'◆ pustaka kitab'}});
 SFX.length=keep;camTour(b.t,b.z,T);
}
function introBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:255px;top:360px',b.t+.15,b.z,-2,290);SFX.length=keep;lineAt('SURAH AT-TAUBAH',b.t+.35,b.z,'left:650px;top:395px;width:1060px',{fs:72,color:YL,align:'left'});lineAt('TAUBAT · SEDEKAH · MUHASABAH',b.t+1,b.z,'left:654px;top:500px;width:1000px',{fs:30,color:W,weight:650,align:'left'});cards(['QS 9:104','5 JENIS TAUBAT','JANGAN TUNDA'],b.t+.8,b.z,{top:680,left:630,width:1080,height:120});}
function outroBeat(b){frame(b.head,b.t,b.z);const keep=SFX.length;mePol('left:270px;top:385px',b.t+.12,TOTAL37,-2,220);SFX.length=keep;lineAt('SALAM PENUTUP',b.t+.25,b.z,'left:610px;top:430px;width:1110px',{fs:43,color:YL,align:'left'});const ar=node('وَالسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ','left:615px;top:510px;width:1080px;text-align:left;font:700 35px Amiri,serif;direction:rtl;unicode-bidi:isolate;color:#fff');show(ar,b.t+.55,'up',b.z,.38);lineAt('@alurziyadahku',b.t+.8,b.z,'left:615px;top:600px;width:1080px',{fs:24,color:W,weight:650,align:'left'});const k=SFX.length;sub2('left:770px;top:690px',b.t+Math.max(1.1,(b.z-b.t)*.5),TOTAL37);SFX.length=k;}
function outroTextBeat(b){frame(b.head,b.t,b.z);if(b.copy)lineAt(b.copy,b.t+.24,b.z,'left:610px;top:430px;width:1100px',{fs:b.fs||42,color:YL,align:'left'});if(b.sub)lineAt(b.sub,b.t+.55,b.z,'left:615px;top:510px;width:1080px',{fs:b.subFs||26,color:W,weight:650,align:'left'});}
function outroSalamBeat(b){frame(b.head,b.t,b.z);lineAt('السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ',b.t+.2,b.z,'left:600px;top:450px;width:1120px',{fs:40,color:W,align:'center'});}


// ===== EP37 · komponen motion baru (tanpa figur; nama sahabat hanya teks) =====
const STAMPC='#e9f23a';
const PERK=[['صِدْقُ اللِّسَانِ','LISAN'],['صِدْقُ النِّيَّةِ','NIAT'],['صِدْقُ الْعَزْمِ','CITA-CITA'],['صِدْقُ الْوَفَاءِ بِالْعَزْمِ','MENEPATI'],['صِدْقُ الْعَمَلِ','PERBUATAN'],['صِدْقُ الْمَقَامِ','MAQAM']];
function quiet(fn){const k=SFX.length;const r=fn();SFX.length=k;return r;}
// huruf kinetik besar + punch kamera
function kineticBeat(b){frame(b.head,b.t,b.z);const marks=(b.text.match(/\[/g)||[]).map((_,i)=>b.t+.9+i*.55);
 quiet(()=>seg(b.text,b.t+.18,`left:170px;top:${b.sub?380:420}px;width:1580px;text-align:center`,{size:b.size||96,marks,t1:b.z,iv:Math.min(.045,1.4/b.text.length)}));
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
 stamp('0'+b.n+' / 06','left:1540px;top:250px',b.t+1.1,b.z);punch(b.t+.9,b.t+2.4,960,560,1.08);}
// kartu definisi Arab (hitam, garis kuning)
function defBeat(b){frame(b.head||'MAKNANYA',b.t,b.z);const n=node('',`left:210px;top:345px;width:1500px;height:${b.lines.length>1?440:360}px;border:3px solid ${YL};border-radius:14px;background:#000`,'dimmable');show(n,b.t+.1,'scale',b.z,.4);
 b.lines.forEach((l,i)=>{const at=b.t+(l.at??(.4+i*2.2));quiet(()=>arw(node(esc(l.ar),`left:250px;top:${385+i*110}px;width:1420px;text-align:center;font-size:${l.fs||62}px;color:${i%2?YL:W}`),at,l.dur||1.6,{t1:b.z}));sfx(at,'mark',.4);});
 const ty=b.lines.length>1?620:560;quiet(()=>kin(node('',`left:300px;top:${ty}px;width:1320px;text-align:center;font:800 40px Inter;color:${YL}`),b.tr,b.t+(b.trAt||1.8),{iv:.026,t1:b.z}));
 if(b.ref)chip(b.ref,b.t+1,'left:815px;top:'+(ty+150)+'px',b.z,'#b8913f');}
// layar banding dua sisi
function versusBeat(b){frame(b.head,b.t,b.z);[b.L,b.R].forEach((s,i)=>{const x=i?985:215;const n=node(`<div style="font:700 20px 'DejaVu Sans Mono';letter-spacing:.12em;color:${i?'#000':YL}">${esc(s.k)}</div><div ${s.ar?'class="ar"':''} style="font:${s.ar?'700 64px Amiri':'900 50px Inter'};margin-top:14px;line-height:1.15">${esc(s.v)}</div>${(s.list||[]).map(x=>`<div style="font:650 26px Inter;margin-top:12px">• ${esc(x)}</div>`).join('')}`,`left:${x}px;top:350px;width:720px;height:430px;padding:36px 40px;border-radius:14px;border:3px solid ${YL};background:${i?YL:'#000'};color:${i?'#000':'#fff'}`,'dimmable');show(n,b.t+.2+i*(b.gap||1.2),i?'left':'up',b.z,.45);sfx(b.t+.2+i*(b.gap||1.2),'whoosh',.4);});
 const vs=node('<div style="width:96px;height:96px;border-radius:50%;background:#000;border:4px solid #e9f23a;font:900 34px Inter;color:#e9f23a;display:flex;align-items:center;justify-content:center">VS</div>','left:912px;top:520px;z-index:3');show(vs,b.t+.6,'scale',b.z,.3);
 if(b.stamp){stamp(b.stamp,'left:'+(b.stampX||1080)+'px;top:690px;z-index:4',b.t+b.stampAt,b.z);sfx(b.t+b.stampAt,'impact',.8);punch(b.t+b.stampAt,b.t+b.stampAt+1.2,1100,620,1.05);}
 if(b.foot)lineAt(b.foot,b.t+(b.footAt||2.4),b.z,'left:300px;top:830px;width:1320px',{fs:30,color:YL,weight:650});}
// penghitung angka besar
function counterBeat(b){frame(b.head,b.t,b.z);const k=SFX.length;
 const n=node(`<div style="text-align:center"><div style="font:700 24px 'DejaVu Sans Mono';letter-spacing:.14em;color:#fff">${esc(b.lbl)}</div><div class="cv" style="font:900 190px Inter;color:${YL};letter-spacing:-.03em;line-height:.9;margin-top:40px"></div></div>`,'left:260px;top:360px;width:1400px','dimmable');
 const dur=b.dur||1.6,t0=b.t+.3,tStrike=b.to!=null?b.t+(b.toAt||3):1e9;
 for(let i=0;i<10;i++)sfx(t0+i*dur/10,'tick',.45);sfx(t0+dur,'beep',.6);if(b.to!=null){for(let i=0;i<8;i++)sfx(tStrike+i*.1,'tick',.45);sfx(tStrike+.9,'impact',.6);}
 const fmt=v=>(b.pre||'')+Math.round(v).toLocaleString('id-ID')+(b.suf||'');
 item(b.t,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);let v=b.val*eo((t-t0)/dur);if(t>tStrike)v=b.val+(b.to-b.val)*eo((t-tStrike)/.9);n.querySelector('.cv').textContent=fmt(v);n.querySelector('.cv').style.color=t>tStrike+.9?'#fff':YL;});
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
 sfx(b.t+.1,'paper',.8);b.rows.forEach((_,i)=>sfx(b.t+1.2+i*(b.rowGap||1.4),'click',.4));if(b.stamp){stamp(b.stamp,'left:1380px;top:300px;z-index:4',b.t+(b.stampAt||1.5),b.z);sfx(b.t+(b.stampAt||1.5),'impact',.6);}}
// garis waktu Badar → Uhud
function timelineBeat(b){frame(b.head,b.t,b.z);const N=b.nodes,x0=360,dx=1200/(N.length-1);
 quiet(()=>sv(b.t+.1,b.z,lineSvg(x0,560,x0+1200,560,W,4,0)+N.map((p,i)=>`<circle cx="${x0+i*dx}" cy="560" r="${i===b.act?30:20}" fill="${i<=b.act?YL:'#000'}" stroke="${YL}" stroke-width="4" data-f="${.3+i*.25}"/>`).join(''),fullW,1920,1080,.8));
 N.forEach((p,i)=>{const n=node(`<div style="font:900 ${i===b.act?44:34}px Inter;color:${i===b.act?YL:'#fff'}">${esc(p[0])}</div><div style="font:650 24px Inter;color:#fff;margin-top:6px">${esc(p[1])}</div>`,`left:${x0+i*dx-170}px;top:${i%2?610:410}px;width:340px;text-align:center`,'dimmable');show(n,b.t+.35+i*.25,'up',b.z,.35);});
 if(b.sub)lineAt(b.sub,b.t+(b.subAt||1.4),b.z,'left:300px;top:790px;width:1320px',{fs:34,color:YL,weight:700});punch(b.t+.5,b.t+2,x0+b.act*dx,560,1.1);sfx(b.t+.35+b.act*.25,'impact',.4);}
// checklist berurutan (dengan waktu ucapan)
function checkBeat(b){frame(b.head,b.t,b.z);const rows=b.rows,h=rows.length>3?72:96;
 const n=node(rows.map((r,i)=>`<div class="cr" style="display:flex;align-items:center;gap:26px;height:${h}px;border-bottom:2px solid rgba(233,242,58,.35)"><span class="bx" style="width:52px;height:52px;border:4px solid #e9f23a;border-radius:8px;display:flex;align-items:center;justify-content:center;font:900 34px Inter;color:#000"></span><span class="ar" style="font-size:${rows.length>3?40:52}px;color:#fff;width:520px;text-align:right">${r[0]}</span><span style="font:800 ${rows.length>3?30:38}px Inter;color:#fff">${esc(r[1])}</span></div>`).join(''),`left:330px;top:${rows.length>3?335:380}px;width:1260px`,'dimmable');
 item(b.t,b.z,n,(lt,t,it)=>{n.style.opacity=clamp(lt/.2)*clamp((it.t1-t)/.25);n.querySelectorAll('.cr').forEach((r,i)=>{const at=b.at[i];r.style.opacity=clamp((lt-.3-i*.22)/.25);const bx=r.querySelector('.bx'),on=t>=at;bx.style.background=on?'#e9f23a':'#000';bx.textContent=on?'✓':'';});});
 b.at.forEach(a=>sfx(a,'mark',.55));if(b.badge)stamp(b.badge,'left:1430px;top:250px',b.t+(b.badgeAt||1),b.z);}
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

// ===== EP37 storyboard: setiap beat mengikuti timestamp ucapan penyampai =====
const R=[
{t:.2,m:'intro',head:'MENGENAL AL-QUR’AN · EPISODE 37',codes:['/teaser','/polaroid','/kinetic-type']},
{t:5.1,m:'c',head:'KENAPA DINAMAKAN AT-TAUBAH?',copy:'Karena di dalam surah ini banyak menceritakan tentang taubat',items:['التَّوْبَةُ','= TAUBAT'],shape:'book',codes:['/question-hook','/explainer','/card-stack']},
{t:13.1,m:'verse',head:'ALLAH BERFIRMAN',ref:'AT-TAUBAH 9:104',ar:'أَلَمْ يَعْلَمُوا أَنَّ اللَّهَ هُوَ يَقْبَلُ التَّوْبَةَ عَنْ عِبَادِهِ وَيَأْخُذُ الصَّدَقَاتِ وَأَنَّ اللَّهَ هُوَ التَّوَّابُ الرَّحِيمُ',arAt:14.7,arDur:6.8,fs:50,codes:['/scripture','/word-reveal','/paper']},
{t:22.0,m:'c',head:'TERJEMAH · QS 9:104',copy:'Apakah mereka tidak tahu: Allah menerima taubat dari hamba-hamba-Nya',sub:'…dan menerima sedekah',items:['TAUBAT ✓','SEDEKAH ✓'],shape:'check',codes:['/translation','/checkmark','/card-stack']},
{t:28.6,m:'names',head:'وَأَنَّ اللَّهَ هُوَ التَّوَّابُ الرَّحِيمُ',panels:[['التَّوَّابُ','Maha Menerima Taubat'],['الرَّحِيمُ','Maha Penyayang']],codes:['/asmaul-husna','/split-panel','/impact']},
{t:35.0,m:'c',head:'ADA SALAH?',copy:'Salah kepada Allah · salah kepada sesama makhluk',sub:'segeralah bertaubat, segeralah meminta maaf',items:['KEPADA ALLAH','KEPADA MAKHLUK'],shape:'split',codes:['/bracket','/explainer','/card-stack']},
{t:41.9,m:'k',head:'LEBIH BAIK LAGI',text:'TAUBAT · MAAF · [SEDEKAH]',shape:'coins',codes:['/kinetic-type','/marker','/punch-zoom']},
{t:44.3,m:'c',head:'SEDEKAH WALAU SEDIKIT',copy:'Niatkan semata-mata hanya karena Allah',sub:'maka akan diberikan pahala yang besar oleh Allah',items:['SEDIKIT','KARENA ALLAH','PAHALA BESAR'],shape:'coins',codes:['/coins','/flow','/card-stack']},
{t:53.3,m:'c',head:'SEPERTI SURAH-SURAH LAINNYA',copy:'At-Taubah juga banyak memberi nasihat dan pesan',sub:'dari Allah kepada kita semua',items:['NASIHAT','PESAN'],shape:'quote',codes:['/quote-card','/explainer','/card-stack']},
{t:60.0,m:'k',head:'TERKHUSUS UNTUK',text:'HAMBA YANG [BERIMAN]',sub:'kepada Allah سُبْحَانَهُ وَتَعَالَى',shape:'heart',codes:['/kinetic-type','/marker','/orbit']},
{t:66.6,m:'verse',head:'DI ANTARANYA ALLAH BERFIRMAN',ref:'AT-TAUBAH 9:119',ar:'يَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَكُونُوا مَعَ الصَّادِقِينَ',arAt:70.0,arDur:3.4,fs:62,codes:['/scripture','/word-reveal','/paper']},
{t:73.8,m:'c',head:'TERJEMAH · QS 9:119',copy:'Hai orang beriman, bertakwalah kepada Allah',sub:'dan jadilah bersama orang-orang yang benar, yang jujur',items:['BERIMAN','BERTAKWA','BERSAMA ORANG JUJUR'],shape:'links',codes:['/translation','/chain-links','/card-stack']},
{t:80.5,m:'k',head:'QS 9:119',text:'INILAH [PESAN] DAN [NASIHAT] ALLAH',shape:'rays',codes:['/kinetic-type','/marker','/rays']},
{t:85.5,m:'counter',head:'IMAM AL-GHAZALI',lbl:'JUJUR ITU ADA',val:6,suf:' PERKARA',dur:1.2,sub:'Kitab Ihya’ ‘Ulum ad-Din',codes:['/counter','/big-number','/punch-zoom']},
{t:89.8,m:'vs',head:'ENAM PERKARA · DUA GELAR',L:{k:'SEMUA 6 PERKARA',v:'صِدِّيق',ar:1,list:['orang yang sangat jujur']},R:{k:'SEBAGIAN SAJA',v:'صَادِق',ar:1,list:['orang yang jujur']},gap:5.7,codes:['/versus','/split-screen','/arabic-title']},
{t:99.6,m:'k',head:'PERLU KITA BELAJAR',text:'APA [ENAM] PERKARA JUJUR ITU?',shape:'question',codes:['/question-hook','/kinetic-type','/marker']},
// 1 · LISAN
{t:103.1,m:'track',n:1,id:'JUJUR DALAM LISAN',sub:'jujur mulut',codes:['/progress-tracker','/arabic-title','/impact']},
{t:108.5,m:'def',lines:[{ar:'فَلَا يَتَكَلَّمُ بِالْكَذِبِ',at:.1,dur:1.6}],tr:'Dia tidak akan berkata dusta',trAt:2.1,codes:['/definition-card','/word-reveal','/typewriter']},
{t:112.3,m:'c',head:'CONTOH',copy:'Orang ini tidak mau berkata dusta',sub:'jujur saja orangnya',shape:'tongue',codes:['/waveform','/explainer','/callout']},
{t:115.2,m:'badge',head:'BERHAK MENDAPAT GELAR',ar:'صَادِق',lbl:'ORANG YANG JUJUR',codes:['/badge','/seal','/punch-zoom']},
// 2 · NIAT
{t:120.4,m:'track',n:2,id:'JUJUR DALAM NIAT',codes:['/progress-tracker','/arabic-title','/impact']},
{t:125.0,m:'def',lines:[{ar:'فَلَا يَعْمَلُ طَاعَةً إِلَّا لِلَّهِ تَعَالَى',at:.1,dur:2.6}],tr:'Tidak mengerjakan ketaatan kecuali semata-mata karena Allah',trAt:3.0,codes:['/definition-card','/word-reveal','/typewriter']},
{t:133.9,m:'k',head:'JUJUR DALAM NIAT',text:'TIDAK ADA [KARENA LAIN]',shape:'shield',codes:['/kinetic-type','/marker','/shield']},
{t:136.9,m:'verse',head:'SEBAGAIMANA FIRMAN ALLAH',ref:'AL-INSAN 76:9',ar:'إِنَّمَا نُطْعِمُكُمْ لِوَجْهِ اللَّهِ لَا نُرِيدُ مِنْكُمْ جَزَاءً وَلَا شُكُورًا',arAt:140.5,arDur:5.6,fs:58,codes:['/scripture','/word-reveal','/paper']},
{t:146.6,m:'c',head:'TERJEMAH · QS 76:9',copy:'Kami memberi makan semata-mata hanya karena Allah',sub:'tidak mengharap balasan, tidak pula ucapan terima kasih',items:['BALASAN ✗','TERIMA KASIH ✗','KARENA ALLAH ✓'],shape:'droplets',codes:['/translation','/checklist','/card-stack']},
{t:154.2,m:'k',head:'INI NAMANYA',text:'[IKHLAS]',size:150,sub:'beribadah semata karena Allah, tidak ada kepentingan lain',shape:'seal',codes:['/kinetic-type','/marker','/seal']},
{t:159.8,m:'check',head:'SUDAH DUA DAPAT KITA',rows:[['صِدْقُ اللِّسَانِ','JUJUR LISAN'],['صِدْقُ النِّيَّةِ','JUJUR NIAT']],at:[164.0,165.1],badge:'2 / 6',codes:['/checklist','/progress','/stamp']},
// 3 · AZAM
{t:166.3,m:'track',n:3,id:'JUJUR DALAM CITA-CITA',sub:'al-‘azm · tekad',codes:['/progress-tracker','/arabic-title','/impact']},
{t:171.4,m:'def',lines:[{ar:'فَلَا يَعْتَرِيهِ عَجْزٌ وَفُتُورٌ فِي عَزْمِهِ',at:.1,dur:2.4},{ar:'كَأَنْ يَعْزِمَ: إِنْ رَزَقَنِيَ اللَّهُ مَالًا تَصَدَّقْتُ بِثُلُثِهِ',at:3.2,dur:3,fs:52}],tr:'Tekadnya tidak dihinggapi lemah dan lesu',trAt:7,codes:['/definition-card','/word-reveal','/typewriter']},
{t:183.1,m:'c',head:'ARTINYA',copy:'Tidak datang kepadanya perihal lemahnya cita-cita',shape:'measure',codes:['/meter','/explainer','/kinetic-type']},
{t:188.6,m:'pie',head:'CONTOH · CITA-CITA DI HATI',q:'“Bila nanti aku dapat duit, hendak aku sedekahkan separuhnya atau sepertiganya”',codes:['/pie-chart','/fraction','/quote-card']},
{t:197.3,m:'k',head:'AZAM ITU',text:'HARUS [KUAT]',size:130,sub:'cita-cita itu harus kuat, jangan sampai ada lemahnya',shape:'ladder',codes:['/kinetic-type','/marker','/punch-zoom']},
{t:205.7,m:'bubble',head:'TIBA-TIBA TERPIKIR…',q:'“Aduh, banyak juga kalau kusedekahkan separuh…”',codes:['/thought-bubble','/typewriter','/inner-voice']},
{t:210.6,m:'vs',head:'TIDAK JUJUR DALAM CITA-CITA',L:{k:'SEBELUMNYA',v:'SEPARUH',list:['“aku hendak menyedekahkan separuh”']},R:{k:'SEKARANG',v:'TAKUT-TAKUT',list:['“banyak juga…”']},gap:3,stamp:'TIDAK JUJUR',stampAt:9.2,stampX:1180,codes:['/versus','/stamp','/split-screen']},
{t:222.4,m:'c',head:'CONTOH · DEMAM',copy:'Sudah berhari-hari demam, lalu berdoa',sub:'“Ya Allah, sembuhkanlah aku”',shape:'thermo',codes:['/thermometer','/explainer','/callout']},
{t:229.8,m:'counter',head:'BERCITA-CITA JIKA SEMBUH',lbl:'AKU HENDAK BERSEDEKAH',val:50000,pre:'Rp',dur:1.4,sub:'jika nanti Allah sembuhkan aku',codes:['/counter','/money','/big-number']},
{t:235.5,m:'counter',head:'SETELAH SEMBUH…',lbl:'“KU SEDEKAHKAN SAJALAH…”',val:50000,pre:'Rp',dur:.3,to:20000,toAt:5.2,quote:'“Aduh, banyak juga lima puluh ribu ini”',qAt:1.2,codes:['/countdown','/money','/strike']},
{t:244.5,m:'k',head:'NAH INI NAMANYA',text:'TIDAK JUJUR DALAM [CITA-CITA]',size:84,shape:'thermo',codes:['/kinetic-type','/marker','/warning']},
{t:246.9,m:'c',head:'CONTOH · KEKUASAAN',copy:'“Jika Allah beri aku kekuasaan, wilayah…',sub:'…aku akan bersikap adil kepada rakyatku”',shape:'crown',codes:['/crown','/explainer','/callout']},
{t:257.3,m:'vs',head:'TIBA-TIBA DIBERI WILAYAH',L:{k:'CITA-CITA',v:'ADIL',list:['kepada rakyatku']},R:{k:'KENYATAAN',v:'TIDAK ADIL',list:['setelah berkuasa']},gap:1.2,stamp:'TIDAK JUJUR',stampAt:5,stampX:1180,codes:['/versus','/stamp','/scales']},
// 4 · MENEPATI
{t:264.7,m:'track',n:4,id:'JUJUR MENEPATI CITA-CITA',sub:'jujur menepati janji diri',fs:90,codes:['/progress-tracker','/arabic-title','/impact']},
{t:271.0,m:'c',head:'MAKSUDNYA',copy:'Tidak membatalkan cita-citanya',sub:'sampai betul-betul berhasil semua yang dicita-citakan',shape:'path',items:['NIAT','JALANI','BERHASIL'],codes:['/path','/flow','/card-stack']},
{t:277.5,m:'story',head:'KISAH DI ZAMAN RASULULLAH ﷺ',tag:'01',ar:'ثَعْلَبَة',name:'TSA‘LABAH',rows:[['JANJI','berjanji kepada Allah'],['KATANYA','“Kalau aku kaya, aku akan…”']],rowGap:3,codes:['/case-file','/dossier','/typewriter']},
{t:288.4,m:'c',head:'KENYATAANNYA',copy:'Tsa‘labah tidak jujur dalam janjinya',sub:'begitu kaya, bahkan sempat murtad daripada Islam',shape:'decision',codes:['/branch','/explainer','/warning']},
{t:295.0,m:'counter',head:'KENAPA?',lbl:'KAMBING · RIBUAN',val:1000,suf:'+',dur:1.6,sub:'tidak sanggup membayar zakat yang terlalu banyak',subAt:1.8,quote:'“Nah itu berapa zakatnya?”',qAt:5.5,codes:['/counter','/big-number','/punch-zoom']},
{t:302.9,m:'c',head:'DULU · WAKTU FAKIR MISKIN',copy:'Padahal dahulu banyak cita-citanya',items:['BERSEDEKAH','MENOLONG ORANG','MEMBERI MAKAN FAKIR MISKIN','MEMBANTU'],shape:'garden',codes:['/before-after','/card-stack','/flow']},
{t:312.9,m:'k',head:'SETELAH DIBERI HARTA OLEH ALLAH',text:'JADI [LUPA]',size:150,shape:'coins',codes:['/kinetic-type','/marker','/punch-zoom']},
{t:316.7,m:'k',head:'CONTOH ORANG YANG',text:'TIDAK [MENEPATI] JANJI',size:96,shape:'split',codes:['/kinetic-type','/marker','/warning']},
{t:321.7,m:'doaline',head:'MUDAH-MUDAHAN',copy:'Kita semua ditolong Allah dan bisa menepati janji kita',shape:'dua',codes:['/doa-card','/glow','/kinetic-type']},
{t:326.8,m:'story',head:'ADA JUGA YANG JUJUR MENEPATI JANJI',tag:'02',ar:'أَنَسُ بْنُ النَّضْر',name:'ANAS BIN AN-NADR',rows:[['RIWAYAT','sahabat Baginda Rasulullah ﷺ'],['BADAR','beliau tidak ikut']],rowGap:4,stamp:'JUJUR',stampAt:2.6,codes:['/case-file','/dossier','/typewriter']},
{t:339.2,m:'tl',head:'SETELAH PERANG BADAR',act:0,nodes:[['BADAR','tidak ikut'],['SUMPAH','dalam hati'],['UHUD','berangkat'],['SYAHID','di Uhud']],sub:'“Lah, kenapa aku tidak ikut?”',subAt:6.5,codes:['/timeline','/node-map','/punch-zoom']},
{t:348.1,m:'bubble',head:'BERSUMPAH DI DALAM HATI',q:'“Andaikata sesudah Perang Badar ini nanti ada perang lagi, aku akan ikut.”',codes:['/thought-bubble','/typewriter','/oath']},
{t:356.0,m:'k',head:'“AKU AKAN MEMBELA AGAMA ALLAH”',text:'BERJUANG [MATI-MATIAN]',size:104,sub:'bersama Baginda Rasulullah ﷺ',shape:'shield',codes:['/kinetic-type','/marker','/oath']},
{t:363.2,m:'tl',head:'KEMUDIAN · PERANG UHUD',act:2,nodes:[['BADAR','tidak ikut'],['SUMPAH','dalam hati'],['UHUD','berangkat'],['SYAHID','di Uhud']],sub:'berangkat dengan persiapan senjata yang lengkap',subAt:2,codes:['/timeline','/node-map','/progress']},
{t:373.0,m:'c',head:'PERANG UHUD',copy:'Berperang melawan orang-orang kafir',sub:'kemudian wafat, syahid di dalam Perang Uhud',shape:'shield',codes:['/shield','/explainer','/glow']},
{t:381.9,m:'counter',head:'DIDAPATI DI TUBUHNYA',lbl:'TUSUKAN & SAYATAN PEDANG',val:80,suf:'+',dur:1.8,sub:'lebih daripada delapan puluh',codes:['/counter','/big-number','/punch-zoom']},
{t:388.4,m:'verse',head:'ALLAH MENURUNKAN AYAT',ref:'AL-AHZAB 33:23 (potongan)',ar:'رِجَالٌ صَدَقُوا مَا عَاهَدُوا اللَّهَ عَلَيْهِ',arAt:392.4,arDur:2,fs:70,codes:['/scripture','/word-reveal','/paper']},
{t:394.7,m:'k',head:'INILAH CONTOH',text:'MENEPATI [JANJI] DENGAN ALLAH',size:86,sub:'orang yang jujur dalam menepati janjinya',shape:'check',codes:['/kinetic-type','/marker','/seal']},
{t:402.2,m:'doaline',head:'MUDAH-MUDAHAN',copy:'Kita semua bisa seperti beliau, sahabat Baginda Rasulullah ﷺ',shape:'dua',codes:['/doa-card','/glow','/kinetic-type']},
// 5 · AMAL
{t:408.4,m:'track',n:5,id:'JUJUR PERBUATAN',codes:['/progress-tracker','/arabic-title','/impact']},
{t:414.2,m:'def',lines:[{ar:'فَلَا يَكُونُ ظَاهِرُهُ أَصْلَحَ مِنْ بَاطِنِهِ',at:.1,dur:2.4}],tr:'Tidaklah zahirnya lebih baik daripada hatinya',trAt:2.7,codes:['/definition-card','/word-reveal','/typewriter']},
{t:420.0,m:'def',lines:[{ar:'بَلْ بَاطِنُهُ أَصْلَحُ مِنْ ظَاهِرِهِ',at:.1,dur:2}],tr:'Bahkan hatinya lebih baik daripada zahirnya',trAt:2.3,codes:['/definition-card','/word-reveal','/typewriter']},
{t:425.3,m:'c',head:'ZAHIR & BATIN',copy:'Jujur pada seluruh anggota tubuh beserta hatinya',sub:'hatinya lebih baik daripada zahirnya',items:['ZAHIR','BATIN ▲'],shape:'iceberg',codes:['/iceberg','/layers','/card-stack']},
{t:433.3,m:'source',head:'DOA',codes:['/search-tab','/source-check','/camera-tour']},
{t:445.0,m:'doa',head:'ARTI DOA',ar:'اللَّهُمَّ اجْعَلْ سَرِيرَتِي خَيْرًا مِنْ عَلَانِيَتِي، وَاجْعَلْ عَلَانِيَتِي صَالِحَةً',arDur:1.6,tr:'Ya Allah, jadikan batinku lebih saleh daripada zahirku, dan jadikan zahirku saleh',codes:['/doa-card','/word-reveal','/glow']},
{t:450.0,m:'k',head:'ARTINYA',text:'HATI [LEBIH SALEH] DARIPADA ZAHIR',size:80,shape:'mirror',codes:['/kinetic-type','/marker','/mirror']},
// 6 · MAQAM
{t:453.5,m:'track',n:6,id:'JUJUR PADA MAQAM AGAMA',fs:96,codes:['/progress-tracker','/arabic-title','/impact']},
{t:459.3,m:'ladder',head:'MAQAM-MAQAM AGAMA',steps:[['مَقَامُ التَّوْبَةِ','TAUBAT'],['مَقَامُ الْوَرَعِ','WARA‘'],['مَقَامُ الزُّهْدِ','ZUHUD']],gap:1,codes:['/ladder','/steps','/levels']},
{t:463.4,m:'c',head:'CONTOH · TAUBAT',copy:'Jika sudah benar bertaubat dari satu dosa',sub:'sampai mati tidak akan mau mengulangi dosa tersebut',shape:'lock',codes:['/lock','/explainer','/callout']},
{t:470.4,m:'k',head:'PETANDA',text:'TAUBAT YANG [BENAR]',size:110,shape:'check',codes:['/kinetic-type','/marker','/seal']},
{t:474.7,m:'c',head:'BENAR-BENAR BERTAUBAT',copy:'Merasa diri sangat jauh dari maqam wara‘ dan zuhud',sub:'nah ini namanya benar-benar bertaubat',shape:'path',codes:['/humility','/path','/explainer']},
{t:482.5,m:'vs',head:'BAHAYA',L:{k:'BENAR',v:'MERASA JAUH',list:['dari wara‘ & zuhud']},R:{k:'BAHAYA',v:'MERASA SUDAH',list:['menjadi orang wara‘ & zuhud']},gap:.8,stamp:'DUSTA',stampAt:4.8,stampX:1200,codes:['/versus','/stamp','/warning']},
{t:489.6,m:'c',head:'KATAKAN DI DALAM HATI',copy:'Kita belum sanggup sampai kepada sifat-sifat mulia itu',items:['MULIA','AGUNG','BELUM SANGGUP'],shape:'heart',codes:['/inner-voice','/orbit','/card-stack']},
{t:500.7,m:'k',head:'JANGAN',text:'MERASA DIRI [HEBAT]',size:110,sub:'dan lupa kepada Allah',shape:'rays',codes:['/kinetic-type','/marker','/warning']},
{t:504.1,m:'c',head:'INGATKAN HATI SELALU',copy:'Kita butuh bantuan serta pertolongan daripada Allah',shape:'rays',codes:['/rays','/explainer','/glow']},
// RANGKUMAN & GELAR
{t:510.7,m:'check',head:'BILAMANA KITA BISA ENAM PERKARA INI',rows:[['صِدْقُ اللِّسَانِ','JUJUR LISAN'],['صِدْقُ النِّيَّةِ','JUJUR NIAT'],['صِدْقُ الْعَزْمِ','JUJUR CITA-CITA'],['صِدْقُ الْوَفَاءِ','MENEPATI CITA-CITA'],['صِدْقُ الْعَمَلِ','JUJUR PERBUATAN'],['صِدْقُ الْمَقَامِ','JUJUR DALAM TAUBAT']],at:[513.2,514.3,515.6,518.5,520.0,523.0],badge:'6 / 6',badgeAt:12.6,codes:['/recap','/checklist','/progress']},
{t:524.1,m:'badge',head:'MAKA KITA MENDAPAT GELAR',ar:'صِدِّيق',lbl:'ORANG YANG SANGAT JUJUR',codes:['/badge','/seal','/punch-zoom']},
{t:529.3,m:'k',head:'KALAU ADA YANG BERTANYA',text:'APA GUNANYA GELAR [SHIDDIQ]?',size:84,shape:'question',codes:['/question-hook','/kinetic-type','/marker']},
{t:533.5,m:'gate',head:'SHIDDIQ ADALAH',ar:'مِنْ أَهْلِ الْجَنَّةِ الْفِرْدَوْسِ',lbl:'PENGHUNI SURGA FIRDAUS',codes:['/gate','/glow','/arabic-title']},
{t:538.4,m:'c',head:'MUDAH-MUDAHAN ALLAH MEMBERIKAN',copy:'Kekuatan, kemampuan, hidayah, taufik dan inayah',items:['KEKUATAN','KEMAMPUAN','HIDAYAH','TAUFIK','INAYAH'],shape:'rays',codes:['/doa-card','/card-stack','/rays']},
{t:545.1,m:'c',head:'AGAR MENJADI ORANG YANG JUJUR',copy:'dalam segala hal ihwal kita',items:['DIRI KITA','KELUARGA','ANAK KETURUNAN','MUSLIMIN & MUSLIMAT'],shape:'tree',codes:['/family-tree','/card-stack','/glow']},
{t:554.5,m:'doa',head:'SEMOGA MENDAPAT GELAR SHIDDIQ',ar:'مِنْ أَهْلِ الْجَنَّةِ الْفِرْدَوْسِ',arAt:6.4,arDur:1.6,tr:'dan ditempatkan Allah di Surga Firdaus',codes:['/doa-card','/gate','/word-reveal']},
{t:562.6,m:'doa',ar:'آمِينَ يَا اللَّهُ، آمِينَ يَا رَبَّ الْعَالَمِينَ',arDur:1.4,codes:['/doa-card','/word-reveal','/glow']},
{t:564.5,m:'doa',head:'SHALAWAT',ar:'اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِ سَيِّدِنَا مُحَمَّدٍ',arDur:3.2,codes:['/doa-card','/word-reveal','/glow']},
{t:568.4,m:'doa',ar:'اللَّهُمَّ أَحْسِنْ عَاقِبَتَنَا فِي الْأُمُورِ كُلِّهَا، وَأَجِرْنَا مِنْ خِزْيِ الدُّنْيَا وَعَذَابِ الْآخِرَةِ',arDur:4,codes:['/doa-card','/word-reveal','/glow']},
{t:573.0,m:'doa',ar:'اللَّهُمَّ اجْعَلْ آخِرَ كَلَامِنَا لَا إِلَهَ إِلَّا اللَّهُ، مُحَمَّدٌ رَسُولُ اللَّهِ',arDur:5,codes:['/doa-card','/word-reveal','/glow']},
{t:579.2,m:'doa',head:'DOA UNTUK PALESTINA',ar:'اللَّهُمَّ انْصُرْ إِخْوَانَنَا الْمُجَاهِدِينَ فِي فِلَسْطِينَ',arDur:2.2,codes:['/doa-card','/word-reveal','/glow']},
{t:583.6,m:'doa',ar:'أَسْتَغْفِرُ اللَّهَ لِلْمُسْلِمِينَ وَالْمُسْلِمَاتِ',arDur:2.2,codes:['/doa-card','/word-reveal','/glow']},
{t:586.4,m:'outro',head:'TERIMA KASIH',codes:['/end-card','/subscribe','/polaroid']}
];
const B=R.map((b,i)=>({...b,z:R[i+1]?.t??TOTAL37}));
for(let i=1;i<B.length;i++)if(B[i].t<=B[i-1].t)throw new Error('urutan beat '+i);
B.forEach((b,i)=>{b.mode=b.m;});
B.forEach((b,i)=>codeTag(b.t,b.z,i+1,b.codes));
function addCardSfx(b,t0){if(!b.items?.length)return;const step=Math.min(2,Math.max(.72,(b.z-t0)/(b.items.length+1)));b.items.forEach((_,i)=>sfx(t0+.12+i*step,'click',.3));}
function doaLine(b){frame(b.head,b.t,b.z);diagram(b.t+.1,b.z,b.shape||'dua',[960,620,1.2]);lineAt(b.copy,b.t+.3,b.z,'left:300px;top:420px;width:1320px',{fs:50,color:YL});}
function render37(b){scene(b.t,b.z,{cut:'none'});const M={intro:introBeat,verse:verseBeat,k:kineticBeat,names:namesBeat,track:trackerBeat,def:defBeat,vs:versusBeat,counter:counterBeat,bubble:bubbleBeat,pie:pieBeat,story:storyBeat,tl:timelineBeat,check:checkBeat,badge:badgeBeat,gate:gateBeat,ladder:ladderBeat,doa:doaBeat,doaline:doaLine,source:sourceBeat,outro:outroBeat};
 if(b.m==='c'){contentBeat(b);if(b.shape)sfx(b.t+.1,'draw',.55);if(b.copy)sfx(b.t+.24,'mark',.3);addCardSfx(b,b.t+.42);return;}M[b.m](b);}
B.forEach(render37);
