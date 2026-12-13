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

