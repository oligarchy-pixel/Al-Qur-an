// ===== Enjin episod berasaskan data (120 s, zon selamat Shorts) =====
let E=null,P={},LABEL={},LEGS=[],HLID={};
const PT=k=>P[k];
function setupEpisode(d){
  E=d;P={};LABEL={};HLID={};
  Object.entries(d.places).forEach(([k,v])=>{P[k]=v.ll;LABEL[k]=v.label;HLID[k]=v.hl;});
  LEGS=d.legs.map(L=>{const pts=L.pts||[P[L.from],P[L.to]];const dense=[];
    for(let i=0;i<pts.length-1;i++){const f=d3.geoInterpolate(pts[i],pts[i+1]);for(let k=0;k<20;k++)dense.push(f(k/20));}
    dense.push(pts[pts.length-1]);return {...L,dense};});
}
function camAt(t){
  const K=E.cams;let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;
  const a=K[i],b=K[i+1];const raw=clamp((t-a[0])/(b[0]-a[0]));
  const moving=Math.hypot(b[1]-a[1],b[2]-a[2])>.5||Math.abs(Math.log(b[3]/a[3]))>.3;
  if(!moving)return [a[1],a[2],Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),raw))];
  const e=ease(raw),dl=Math.hypot(b[1]-a[1],b[2]-a[2]);const minS=Math.min(a[3],b[3]);const bump=minS>900?Math.min(1.2,dl/28)*Math.sin(Math.PI*e):0;
  return [lerp(a[1],b[1],e),lerp(a[2],b[2],e),Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),e)-bump)];
}
function yearAt(t){const K=E.timeline.keys;let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1];return lerp(a[1],b[1],ease(clamp((t-a[0])/(b[0]-a[0]))));}

function header(){
  let g=ctx.createLinearGradient(0,0,0,300);g.addColorStop(0,'rgba(239,227,200,1)');g.addColorStop(.6,'rgba(239,227,200,.88)');g.addColorStop(1,'rgba(239,227,200,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,300);
  ctx.textAlign='center';ctx.font='500 22px Poppins';ctx.fillStyle='#8c7a50';spaced('MENGENAL ULAMA DUNIA · '+E.epLabel,W/2,118,6);
  ctx.font='700 '+(E.name.hsize||44)+'px Playfair';twoTone(E.name.t1,E.name.t2,W/2,175,'#1f3d2e','#c8962f');
  ctx.font='italic 400 24px Playfair';ctx.fillStyle='#8c7a50';ctx.fillText(E.name.sub,W/2,212);
}
function medallion(x,y,r,a,txt){
  ctx.save();ctx.globalAlpha*=a;
  const g=ctx.createRadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r);g.addColorStop(0,'#2b6a4c');g.addColorStop(1,'#163a2a');
  ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fillStyle=g;ctx.fill();ctx.lineWidth=4;ctx.strokeStyle='#d4a243';ctx.stroke();
  ctx.beginPath();ctx.arc(x,y,r-10,0,7);ctx.lineWidth=1.5;ctx.stroke();
  for(let k=0;k<8;k++){const an=k/8*Math.PI*2;ctx.beginPath();ctx.arc(x+Math.cos(an)*(r-5),y+Math.sin(an)*(r-5),3,0,7);ctx.fillStyle='#d4a243';ctx.fill();}
  ctx.textAlign='center';ctx.direction='rtl';let fs=52;ctx.font='700 '+fs+'px Amiri';while(ctx.measureText(txt).width>r*1.55&&fs>17){fs-=2;ctx.font='700 '+fs+'px Amiri';}
  ctx.fillStyle='#f3cf7a';ctx.fillText(txt,x,y+fs*.3);ctx.direction='ltr';ctx.restore();
}
const BIO_A=14.6,BIO_B=21;
function infoPanel(t){
  const y0=965;let c=null;
  if(t>=BIO_A&&t<BIO_B)c={a:BIO_A,b:BIO_B,chap:'BIODATA',kind:'bio'};else c=E.chapters.find(c=>t>=c.a&&t<c.b);
  if(!c)return;
  const a=win(t,c.a,c.b,.6);ctx.save();ctx.globalAlpha=a;
  const lab=c.n?('BAB '+c.n+' · '+c.chap):c.chap;
  ctx.font='600 22px Poppins';ctx.letterSpacing='6px';const tw=ctx.measureText(lab).width;ctx.letterSpacing='0px';
  rr(W/2-tw/2-28,y0,tw+56,50,25);ctx.fillStyle='#1f3d2e';ctx.fill();ctx.fillStyle='#f3cf7a';ctx.textAlign='center';ctx.textBaseline='middle';spaced(lab,W/2+3,y0+26,6);ctx.textBaseline='alphabetic';
  if(c.kind==='bio'){
    ctx.save();ctx.shadowColor='rgba(90,70,20,.18)';ctx.shadowBlur=40;ctx.shadowOffsetY=14;rr(100,y0+66,880,384,24);ctx.fillStyle='#fffaf0';ctx.fill();ctx.restore();
    songket(y0+76,'#d4a243',.35,12,120,960);
    const ma=eOut(ramp(t,c.a+.2,c.a+1));medallion(220,y0+200,88,ma,E.name.medal);
    ctx.save();ctx.globalAlpha=a*ma;ctx.font='italic 400 17px Playfair';ctx.fillStyle='#8c7a50';ctx.textAlign='center';ctx.fillText('Tiada gambar',220,y0+318);ctx.fillText('sebenar beliau',220,y0+340);ctx.restore();
    ctx.save();ctx.globalAlpha=a*eOut(ramp(t,c.a+.4,c.a+1.2));ctx.direction='rtl';let fs=46;ctx.font='700 '+fs+'px Amiri';while(ctx.measureText(E.name.bioAr).width>600&&fs>28){fs-=2;ctx.font='700 '+fs+'px Amiri';}
    ctx.fillStyle='#1f3d2e';ctx.textAlign='right';ctx.fillText(E.name.bioAr,950,y0+150);ctx.direction='ltr';ctx.restore();
    E.bio.forEach(([k,v],i)=>{const ra=eOut(ramp(t,c.a+.9+i*.4,c.a+1.5+i*.4));ctx.save();ctx.globalAlpha=a*ra;ctx.translate((1-ra)*20,0);const y=y0+200+i*46;
      ctx.textAlign='left';ctx.font='600 20px Poppins';ctx.fillStyle='#a87d26';spaced(k.toUpperCase(),340,y,2);
      let fs=25;ctx.font='500 '+fs+'px Poppins';while(ctx.measureText(v).width>480&&fs>18){fs--;ctx.font='500 '+fs+'px Poppins';}
      ctx.fillStyle='#2b2a22';ctx.fillText(v,460,y);ctx.fillStyle='rgba(200,150,47,.25)';ctx.fillRect(340,y+14,610,1);ctx.restore();});
  }else{
    let y=y0+72;const vis=c.items.filter(it=>t>=it[0]);const show=vis.slice(-3);
    show.forEach((it,k)=>{
      const ia=eOut(ramp(t,it[0],it[0]+.5));const latest=k===show.length-1;const medal=it[1].startsWith('★');const txt=medal?it[1].slice(2):it[1];
      ctx.font=latest?'600 30px Poppins':'500 27px Poppins';const lines=wrap(txt,720);const h=lines.length*(latest?41:37)+32;
      ctx.save();ctx.globalAlpha=a*ia*(latest?1:.75);ctx.translate((1-ia)*40,0);
      rr(100,y,880,h,20);ctx.fillStyle=latest?'#fffaf0':'rgba(255,250,240,.6)';ctx.fill();if(latest){ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();}
      if(medal){ctx.beginPath();ctx.arc(142,y+h/2,17,0,7);const mg=ctx.createRadialGradient(137,y+h/2-5,2,142,y+h/2,17);mg.addColorStop(0,'#fbe3a0');mg.addColorStop(1,'#b8862b');ctx.fillStyle=mg;ctx.fill();
        ctx.fillStyle='#fffaf0';ctx.font='700 18px Poppins';ctx.textAlign='center';ctx.fillText('★',142,y+h/2+6);ctx.font=latest?'600 30px Poppins':'500 27px Poppins';}
      else{ctx.beginPath();ctx.arc(140,y+h/2,11,0,7);ctx.fillStyle=latest?'#d4a243':'#b9a77a';ctx.fill();}
      ctx.textAlign='left';ctx.fillStyle=latest?'#1f3d2e':'#5b5642';lines.forEach((l,j)=>ctx.fillText(l,176,y+16+(latest?41:37)*(j+.78)));
      ctx.restore();y+=h+14;});
  }
  ctx.restore();
}
function timeline(t){
  const T=E.timeline;const y=872,x0=130,x1=910;const yr=yearAt(t);const X=v=>lerp(x0,x1,(v-T.start)/(T.end-T.start));
  ctx.save();ctx.strokeStyle='rgba(31,61,46,.25)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x0,y);ctx.lineTo(x1,y);ctx.stroke();
  ctx.strokeStyle='#c8962f';ctx.beginPath();ctx.moveTo(x0,y);ctx.lineTo(X(yr),y);ctx.stroke();
  T.markers.forEach(([v,l,al,dx])=>{const on=yr>=v-.01;ctx.beginPath();ctx.arc(X(v),y,on?9:7,0,7);ctx.fillStyle=on?'#c8962f':'#cbbd98';ctx.fill();
    ctx.font='500 19px Poppins';ctx.textAlign=al;ctx.fillStyle=on?'#1f3d2e':'#a89c7a';ctx.fillText(l,X(v)+dx,y+40);ctx.fillText(v+' '+T.unit,X(v)+dx,y+64);});
  const mx=X(yr);rr(mx-62,y-62,124,40,20);ctx.fillStyle='#1f3d2e';ctx.fill();ctx.font='600 22px Poppins';ctx.textAlign='center';ctx.fillStyle='#f3cf7a';
  const k=T.known.find(v=>Math.abs(yr-v)<0.5);ctx.fillText(k!=null?k+' '+T.unit:'· · ·',mx,y-34);
  ctx.beginPath();ctx.moveTo(mx-8,y-22);ctx.lineTo(mx+8,y-22);ctx.lineTo(mx,y-12);ctx.closePath();ctx.fillStyle='#1f3d2e';ctx.fill();ctx.restore();
}
const BOOKCOL=[['#1f4d38','#123726'],['#6d2a26','#481a17'],['#1f3f6d','#122848'],['#5a4a1c','#3a2e10']];
function book(x,y,w,h,col,ar,lat,sub,a){
  if(a<=0)return;ctx.save();ctx.globalAlpha*=a;ctx.translate(x,y+(1-a)*30);const d=30;
  ctx.shadowColor='rgba(40,25,0,.35)';ctx.shadowBlur=36;ctx.shadowOffsetY=18;
  ctx.fillStyle='#f3e6c4';ctx.beginPath();ctx.moveTo(w,0);ctx.lineTo(w+d,-d*.6);ctx.lineTo(w+d,h-d*.6);ctx.lineTo(w,h);ctx.closePath();ctx.fill();ctx.shadowColor='transparent';
  ctx.strokeStyle='rgba(150,120,60,.35)';ctx.lineWidth=1;for(let k=4;k<d;k+=4){ctx.beginPath();ctx.moveTo(w+k,-k*.6+4);ctx.lineTo(w+k,h-k*.6-2);ctx.stroke();}
  ctx.fillStyle='#e9d7a8';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(d,-d*.6);ctx.lineTo(w+d,-d*.6);ctx.lineTo(w,0);ctx.closePath();ctx.fill();
  const g=ctx.createLinearGradient(0,0,w,h);g.addColorStop(0,col[0]);g.addColorStop(1,col[1]);rr(0,0,w,h,10);ctx.fillStyle=g;ctx.fill();
  ctx.strokeStyle='#d9b35e';ctx.lineWidth=3;rr(14,14,w-28,h-28,8);ctx.stroke();ctx.lineWidth=1.2;rr(23,23,w-46,h-46,6);ctx.stroke();ctx.fillStyle='rgba(0,0,0,.18)';ctx.fillRect(0,0,18,h);
  ctx.textAlign='center';ctx.direction='rtl';const lines=ar.split('|');let fs=lines.length>1?44:54;ctx.font='700 '+fs+'px Amiri';
  while(Math.max(...lines.map(l=>ctx.measureText(l).width))>w-50&&fs>24){fs-=2;ctx.font='700 '+fs+'px Amiri';}
  ctx.fillStyle='#f3cf7a';lines.forEach((l,i)=>ctx.fillText(l,w/2+6,h*.40+(i-(lines.length-1)/2)*fs*1.15));ctx.direction='ltr';
  ctx.fillStyle='#d9b35e';ctx.fillRect(w/2-24,h*.6,48,2);
  let ls=26;ctx.font='italic 600 '+ls+'px Playfair';while(ctx.measureText(lat).width>w-40&&ls>16){ls--;ctx.font='italic 600 '+ls+'px Playfair';}
  ctx.fillStyle='#f6eedb';ctx.fillText(lat,w/2+6,h*.7);ctx.font='500 17px Poppins';ctx.fillStyle='rgba(246,238,219,.75)';ctx.fillText(sub,w/2+6,h*.79);
  ctx.restore();
}
function veil(a){ctx.fillStyle=`rgba(239,227,200,${.94*a})`;ctx.fillRect(0,225,W,570);}
function drawOverlay(o,t){
  const a=win(t,o.a,o.b,.6);if(a<=0)return;veil(a);ctx.save();ctx.globalAlpha=a;ctx.textAlign='center';
  if(o.title){ctx.font='500 22px Poppins';ctx.fillStyle='#8c7a50';spaced(o.title,W/2,285,6);}
  if(o.type==='books'){
    const n=o.books.length,w=n>2?220:260,h=n>2?320:360,gap=n>2?60:90;const tot=n*w+(n-1)*gap;const x0=(W-tot)/2;
    o.books.forEach((b,i)=>book(x0+i*(w+gap),335,w,h,BOOKCOL[b[3]||i%4],b[0],b[1],b[2],eOut(ramp(t,o.a+.15+i*.35,o.a+.8+i*.35))));
  }else if(o.type==='counter'){
    ctx.font='500 22px Poppins';ctx.fillStyle='#8c7a50';spaced(o.label,W/2,360,5);
    const v=lerp(o.from,o.to,eIO(ramp(t,o.a+.4,o.a+2.2)));ctx.font='700 130px Playfair';ctx.fillStyle='#1f3d2e';ctx.fillText((o.plain?String(Math.round(v)):Math.round(v).toLocaleString('en-US'))+(o.suffix||''),W/2,520);
    ctx.font='600 32px Poppins';ctx.fillStyle='#c8962f';ctx.fillText(o.unit,W/2,580);
    if(o.sub){ctx.font='italic 400 28px Playfair';ctx.fillStyle='#5b5642';wrap(o.sub,820).forEach((l,i)=>ctx.fillText(l,W/2,650+i*38));}
  }else if(o.type==='quote'){
    const s=eOut(ramp(t,o.a,o.a+.6));ctx.save();ctx.translate(0,(1-s)*20);
    rr(110,320,860,420,26);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();
    ctx.font='700 90px Playfair';ctx.fillStyle='rgba(200,150,47,.35)';ctx.fillText('“',190,420);
    ctx.direction='rtl';let fs=50;ctx.font='700 '+fs+'px Amiri';const al=o.ar.split('|');while(Math.max(...al.map(l=>ctx.measureText(l).width))>760&&fs>28){fs-=2;ctx.font='700 '+fs+'px Amiri';}
    ctx.fillStyle='#1f3d2e';al.forEach((l,i)=>ctx.fillText(l,W/2,410+i*fs*1.3));ctx.direction='ltr';
    const ty=410+al.length*fs*1.3+10;ctx.fillStyle='#c8962f';ctx.fillRect(W/2-30,ty-24,60,2);
    ctx.font='italic 600 30px Playfair';ctx.fillStyle='#8a5f1d';wrap(o.tr,760).forEach((l,i)=>ctx.fillText(l,W/2,ty+22+i*40));
    if(o.src){ctx.font='500 20px Poppins';ctx.fillStyle='#8c7a50';ctx.fillText(o.src,W/2,718);}
    ctx.restore();
  }else if(o.type==='hadis'){
    const s=eOut(ramp(t,o.a,o.a+.6));ctx.save();ctx.translate(0,(1-s)*20);
    rr(110,318,860,446,26);const hg=ctx.createLinearGradient(0,318,0,764);hg.addColorStop(0,'#21452f');hg.addColorStop(1,'#163222');ctx.fillStyle=hg;ctx.fill();ctx.lineWidth=3;ctx.strokeStyle='#d9b35e';ctx.stroke();
    ctx.lineWidth=1.2;rr(124,332,832,418,20);ctx.strokeStyle='rgba(217,179,94,.5)';ctx.stroke();
    ctx.font='500 22px Poppins';ctx.fillStyle='#e3b65a';spaced(o.head||'SABDA RASULULLAH',W/2,376,6);
    ctx.font='700 40px Amiri';ctx.fillStyle='#f3cf7a';ctx.fillText('ﷺ',W/2,422);
    ctx.direction='rtl';const al=o.ar.split('|');let fs=Math.min(50,Math.floor(150/(al.length*1.3)));ctx.font='700 '+fs+'px Amiri';while(Math.max(...al.map(l=>ctx.measureText(l).width))>760&&fs>26){fs-=2;ctx.font='700 '+fs+'px Amiri';}
    const ap=eOut(ramp(t,o.a+.3,o.a+1.1));ctx.globalAlpha*=ap;ctx.fillStyle='#f6eedb';al.forEach((l,i)=>ctx.fillText(l,W/2,492+i*fs*1.3));ctx.direction='ltr';
    const ty=492+(al.length-1)*fs*1.3+38;const bp=eOut(ramp(t,o.a+1,o.a+1.8));ctx.globalAlpha=a*bp;
    let tz=29;ctx.font='italic 600 '+tz+'px Playfair';let TL=wrap(o.tr,740);while(ty+18+(TL.length-1)*tz*1.35>700&&tz>21){tz--;ctx.font='italic 600 '+tz+'px Playfair';TL=wrap(o.tr,760);}ctx.fillStyle='#f3cf7a';TL.forEach((l,i)=>ctx.fillText(l,W/2,ty+18+i*tz*1.35));
    ctx.globalAlpha=a*eOut(ramp(t,o.a+1.8,o.a+2.4));ctx.font='600 21px Poppins';ctx.fillStyle='#cfc3a6';ctx.fillText(o.src,W/2,734);
    ctx.restore();
  }else if(o.type==='era'){
    const s=eOut(ramp(t,o.a,o.a+.6));ctx.save();ctx.translate(0,(1-s)*20);
    rr(110,318,860,440,26);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();
    const n=o.rows.length,y0=388,step=n>1?Math.min(120,322/(n-1)):0,gap=o.gap||1.4;
    const lp=eIO(ramp(t,o.a+.4,o.a+.6+(n-1)*gap));ctx.strokeStyle='rgba(200,150,47,.55)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(300,y0);ctx.lineTo(300,y0+(n-1)*step*lp);ctx.stroke();
    o.rows.forEach(([yr,txt,me],i)=>{const ra=eOut(ramp(t,o.a+.5+i*gap,o.a+1.1+i*gap));if(ra<=0)return;const y=y0+i*step;ctx.save();ctx.globalAlpha*=ra;
      ctx.beginPath();ctx.arc(300,y,me?15:11,0,7);ctx.fillStyle=me?'#c8962f':'#1f3d2e';ctx.fill();if(me){ctx.lineWidth=3;ctx.strokeStyle='#f6dc96';ctx.stroke();}
      ctx.textAlign='right';let ys=30;ctx.font='700 '+ys+'px Playfair';while(ctx.measureText(yr).width>150&&ys>20){ys--;ctx.font='700 '+ys+'px Playfair';}ctx.fillStyle=me?'#c8962f':'#1f3d2e';ctx.fillText(yr,274,y+10);
      ctx.textAlign='left';ctx.font=(me?'600 ':'500 ')+'27px Poppins';ctx.fillStyle=me?'#8a5f1d':'#2b2a22';const L=wrap(txt,600);L.forEach((l,j)=>ctx.fillText(l,334+(1-ra)*24,y+10+(j-(L.length-1)/2)*35));
      ctx.restore();});
    ctx.restore();
  }else if(o.type==='sanad'){
    const G=o.guru||[],M=o.murid||[];const cy=M.length?548:600;
    const boxes=(arr,y)=>{const n=arr.length,w=n>2?276:(n>1?390:520),gap=n>2?20:40,x0=(W-(n*w+(n-1)*gap))/2;return arr.map((v,i)=>[x0+i*(w+gap),y,w,v]);};
    const box=([x,y,w,v],a)=>{if(a<=0)return;ctx.save();ctx.globalAlpha*=a;ctx.translate(0,(1-a)*16);rr(x,y,w,78,18);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();
      const [nm,sb]=v.split('|');ctx.textAlign='center';let fs=25;ctx.font='600 '+fs+'px Poppins';while(ctx.measureText(nm).width>w-26&&fs>16){fs--;ctx.font='600 '+fs+'px Poppins';}ctx.fillStyle='#1f3d2e';ctx.fillText(nm,x+w/2,y+(sb?34:48));
      if(sb){let s2=19;ctx.font='italic 400 '+s2+'px Playfair';while(ctx.measureText(sb).width>w-24&&s2>14){s2--;ctx.font='italic 400 '+s2+'px Playfair';}ctx.fillStyle='#8c7a50';ctx.fillText(sb,x+w/2,y+62);}ctx.restore();};
    const link=(x1,y1,x2,y2,p)=>{if(p<=0)return;ctx.save();ctx.strokeStyle='#c8962f';ctx.lineWidth=3;ctx.setLineDash([2,8]);ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(lerp(x1,x2,p),lerp(y1,y2,p));ctx.stroke();ctx.restore();};
    const gb=boxes(G,348),mb=boxes(M,680);ctx.font='600 18px Poppins';ctx.fillStyle='#a87d26';ctx.textAlign='left';
    if(G.length){ctx.save();ctx.globalAlpha*=eOut(ramp(t,o.a+.2,o.a+.7));spaced(o.la||'GURU',116,338,4);ctx.restore();}
    gb.forEach((b,i)=>{box(b,eOut(ramp(t,o.a+.3+i*.4,o.a+.9+i*.4)));link(b[0]+b[2]/2,b[1]+78,W/2,cy-66,eIO(ramp(t,o.a+1.5+i*.15,o.a+2.3+i*.15)));});
    medallion(W/2,cy,62,eOut(ramp(t,o.a+2,o.a+2.7)),E.name.medal);
    if(M.length){mb.forEach((b,i)=>{link(W/2,cy+66,b[0]+b[2]/2,b[1],eIO(ramp(t,o.a+3+i*.15,o.a+3.8+i*.15)));box(b,eOut(ramp(t,o.a+3.6+i*.4,o.a+4.2+i*.4)));});
      ctx.save();ctx.globalAlpha*=eOut(ramp(t,o.a+3.4,o.a+3.9));ctx.font='600 18px Poppins';ctx.fillStyle='#a87d26';ctx.textAlign='left';spaced(o.lb||'MURID',116,670,4);ctx.restore();}
  }else if(o.type==='fakta'){
    const s=eOut(ramp(t,o.a,o.a+.6));ctx.save();ctx.translate(0,(1-s)*20);
    rr(110,318,860,440,26);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();
    const ip=eBack(clamp(ramp(t,o.a+.2,o.a+.8)));ctx.save();ctx.translate(W/2,398);ctx.scale(clamp(ip,0,1.2),clamp(ip,0,1.2));const ig=ctx.createRadialGradient(-12,-12,4,0,0,46);ig.addColorStop(0,'#fbe3a0');ig.addColorStop(1,'#b8862b');ctx.beginPath();ctx.arc(0,0,44,0,7);ctx.fillStyle=ig;ctx.fill();
    ctx.fillStyle='#fffaf0';ctx.font='700 54px Playfair';ctx.textAlign='center';ctx.fillText('!',0,19);ctx.restore();
    ctx.font='italic 600 34px Playfair';const L=wrap(o.text,770);const tot=o.text.length;let k=Math.floor(tot*ramp(t,o.a+.8,o.a+.8+Math.min(3.4,tot/38)));
    ctx.fillStyle='#1f3d2e';ctx.textAlign='left';const y0=508+(5-L.length)*14;
    L.forEach((l,j)=>{if(k<=0)return;const part=l.slice(0,k);k-=l.length+1;const fw=ctx.measureText(l).width;ctx.fillText(part,W/2-fw/2,y0+j*47);});
    if(o.src){ctx.globalAlpha*=eOut(ramp(t,o.a+3.6,o.a+4.2));ctx.textAlign='center';ctx.font='500 20px Poppins';ctx.fillStyle='#8c7a50';ctx.fillText(o.src,W/2,728);}
    ctx.restore();
  }else if(o.type==='ibrah'){
    const s=eOut(ramp(t,o.a,o.a+.6));ctx.save();ctx.translate(0,(1-s)*20);
    rr(110,318,860,440,26);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#e0bf72';ctx.stroke();
    const n=o.items.length,step=Math.min(130,390/n),gap=o.gap||1.3;let y=404+(3-n)*step/2;
    o.items.forEach((txt,i)=>{const ra=eOut(ramp(t,o.a+.5+i*gap,o.a+1.1+i*gap));if(ra<=0){y+=step;return;}ctx.save();ctx.globalAlpha*=ra;ctx.translate((1-ra)*30,0);
      const g=ctx.createRadialGradient(184,y-6,3,190,y,28);g.addColorStop(0,'#fbe3a0');g.addColorStop(1,'#b8862b');ctx.beginPath();ctx.arc(190,y,27,0,7);ctx.fillStyle=g;ctx.fill();
      ctx.fillStyle='#1f3d2e';ctx.font='700 27px Poppins';ctx.textAlign='center';ctx.fillText(String(i+1),190,y+10);
      ctx.textAlign='left';ctx.font='italic 600 31px Playfair';ctx.fillStyle='#1f3d2e';const L=wrap(txt,670);L.forEach((l,j)=>ctx.fillText(l,244,y+11+(j-(L.length-1)/2)*40));ctx.restore();y+=step;});
    ctx.restore();
  }else if(o.type==='scrolls'){
    o.items.forEach((s,i)=>scroll(W/2,330+i*240,740,190,ramp(t,o.a+.2+i*1.2,o.a+1.4+i*1.2),s[0],s[1],s[2]));
  }
  ctx.restore();
}
function sceneMap(t){
  const cam=camAt(t);const p=ortho(...cam);const path=drawGlobe(p,'light');
  const act=E.pins.find(q=>t>=q[1]&&t<q[2]);
  if(act&&HLID[act[0]]){const a=win(t,act[1],act[2],.5);extrude(path,byId[HLID[act[0]]],(cam[2]>2500?14:8)*eOut(a),a*(act[2]-act[1]<2?.85:1));}
  (E.glow||[]).forEach(([id,a0,b0])=>{const a=win(t,a0,b0,.6);if(a>0)extrude(path,byId[id],8*a,a*.9);});
  LEGS.forEach(L=>drawLeg(p,L,t));
  E.pins.forEach(([k,s])=>{if(t>=s+.5&&!(act&&act[0]===k)){const ll=PT(k);if(!visible(p,ll))return;const q=p(ll);ctx.beginPath();ctx.arc(q[0],q[1]-6,7,0,7);ctx.fillStyle='#fff6dc';ctx.fill();ctx.lineWidth=3;ctx.strokeStyle='#b8862b';ctx.stroke();}});
  if(act)pin(p,act[0],t-act[1]);
  let g=ctx.createLinearGradient(0,640,0,790);g.addColorStop(0,'rgba(239,227,200,0)');g.addColorStop(1,'rgba(239,227,200,1)');ctx.fillStyle=g;ctx.fillRect(0,640,W,155);
  ctx.fillStyle='#efe3c8';ctx.fillRect(0,790,W,H-790);
  ctx.textAlign='center';ctx.font='500 24px Poppins';ctx.fillStyle='rgba(255,250,235,.4)';spaced(HANDLE,W/2,690,4);
  ctx.font='500 22px Poppins';ctx.fillStyle='rgba(140,122,80,.55)';spaced(HANDLE,W/2,1460,4);
  (E.overlays||[]).forEach(o=>drawOverlay(o,t));
  header();songket(232,'#c8962f',.45,14);
  timeline(t);infoPanel(t);
}
function sceneHook(t){
  const h=E.hook;const p=ortho(lerp(h.globe[0]-6,h.globe[0]+6,t/8),h.globe[1],350,W/2,830);drawGlobe(p,'dark');
  if(h.arc){const f=d3.geoInterpolate(h.arc[0],h.arc[1]);const prog=eIO(ramp(t,2.4,6.4));
    ctx.save();ctx.setLineDash([4,10]);ctx.lineCap='round';ctx.lineWidth=5;ctx.strokeStyle='#f3cf7a';ctx.shadowColor='rgba(243,207,122,.9)';ctx.shadowBlur=10;ctx.beginPath();
    let pen=false;for(let k=0;k<=80*prog;k++){const ll=f(k/80);if(!visible(p,ll)){pen=false;continue;}const q=p(ll);pen?ctx.lineTo(...q):ctx.moveTo(...q);pen=true;}ctx.stroke();ctx.restore();}
  (h.points||[]).forEach((ll,i)=>{const s=i?6.2:1.8;if(!visible(p,ll)||t<s)return;const q=p(ll);const pr=((t-s)%1.6)/1.6;ctx.beginPath();ctx.arc(q[0],q[1],8+pr*50,0,7);ctx.strokeStyle=`rgba(243,207,122,${1-pr})`;ctx.lineWidth=3;ctx.stroke();ctx.beginPath();ctx.arc(q[0],q[1],8,0,7);ctx.fillStyle='#fff3cf';ctx.fill();});
  songket(220,'#d4a243',.5*eOut(ramp(t,0,1)),16);
  ctx.textAlign='center';
  let ha=eOut(ramp(t,.1,.8));ctx.globalAlpha=ha;ctx.font='500 24px Poppins';ctx.fillStyle='#d4a243';spaced(h.label,W/2,300,8);
  ha=eOut(ramp(t,.4,1.3));ctx.globalAlpha=ha;ctx.save();ctx.shadowColor='rgba(243,207,122,.8)';ctx.shadowBlur=24*ha;ctx.direction='rtl';const HL=h.ar.split('|');let fs=h.arSize||(HL.length>1?58:88);ctx.font='700 '+fs+'px Amiri';while(Math.max(...HL.map(l=>ctx.measureText(l).width))>940&&fs>40){fs-=2;ctx.font='700 '+fs+'px Amiri';}
  ctx.fillStyle='#f6eedb';if(HL.length>1){ctx.fillText(HL[0],W/2,365);ctx.fillText(HL[1],W/2,427);}else ctx.fillText(h.ar,W/2,405);ctx.direction='ltr';ctx.restore();
  ha=eOut(ramp(t,1.1,2));ctx.globalAlpha=ha;ctx.font='italic 600 '+(h.latinSize||40)+'px Playfair';ctx.fillStyle='#e3b65a';ctx.fillText(h.latin,W/2,HL.length>1?470:465);
  h.q.forEach((l,i)=>{const s=3.6+i*1.1;const a=eOut(ramp(t,s,s+.9));ctx.globalAlpha=a;ctx.font=(i===0?'italic 400 ':'italic 600 ')+'46px Playfair';ctx.fillStyle=i===0?'#f4ecda':'#e3b65a';ctx.fillText(l,W/2,1270+i*62+12*(1-a));});
  ctx.globalAlpha=1;
}
function sceneSeries(t){
  const h=E.hook;const p=ortho(h.globe[0]+6,h.globe[1],350,W/2,830);drawGlobe(p,'dark');ctx.fillStyle='rgba(15,21,18,.72)';ctx.fillRect(0,0,W,H);
  songket(330,'#d4a243',.6,16);songket(1300,'#d4a243',.6,16);ctx.textAlign='center';
  let a=eOut(ramp(t,8.1,8.8));ctx.globalAlpha=a;ctx.font='500 28px Poppins';ctx.fillStyle='#d4a243';spaced('MENGENAL ULAMA DUNIA',W/2,560,10);
  a=eOut(ramp(t,8.3,9.1));ctx.globalAlpha=a;ctx.font='700 128px Playfair';ctx.fillStyle='#f6eedb';ctx.fillText(E.epTitle,W/2,700+20*(1-a));
  ctx.font='italic 400 40px Playfair';ctx.fillStyle='#cfc3a6';ctx.fillText(E.seriesSub||'Mengenali para pewaris Nabi, satu demi satu',W/2,780);
  a=eBack(clamp(ramp(t,9.2,9.7)));ctx.globalAlpha=clamp(a);
  ctx.save();ctx.translate(W/2,1000);ctx.scale(clamp(a,0,1.2),clamp(a,0,1.2));button(0,0,340,'Ikuti',ramp(t,10.4,10.8),'#e3b65a');ctx.restore();
  tapHand(W/2+90,1020,ramp(t,10.3,11.1));ctx.globalAlpha=1;
}
function likeOverlay(t){
  const a=win(t,56,60.2,.5);if(a<=0)return;
  ctx.fillStyle=`rgba(15,21,18,${.84*a})`;ctx.fillRect(0,0,W,H);ctx.globalAlpha=a;ctx.textAlign='center';songket(420,'#d4a243',.5,14);
  const hp=ramp(t,57.4,58);const hs=1+.35*Math.sin(Math.PI*hp);heart(W/2,720,3.2*hs,hp>.3?'#e0525a':'rgba(246,238,219,.25)');
  if(hp>.3){for(let k=0;k<8;k++){const ang=k/8*Math.PI*2,r=120+200*ramp(t,57.8,59);ctx.globalAlpha=a*(1-ramp(t,58.4,59.2));heart(W/2+Math.cos(ang)*r,720+Math.sin(ang)*r,.5,'#f3cf7a');}ctx.globalAlpha=a;}
  tapHand(W/2+60,750,ramp(t,57.3,58.2));
  const L=E.like;ctx.font='italic 400 48px Playfair';ctx.fillStyle='#f4ecda';ctx.fillText(L[0],W/2,980);
  ctx.font='italic 600 56px Playfair';ctx.fillStyle='#e3b65a';ctx.fillText(L[1],W/2,1060);if(L[2])ctx.fillText(L[2],W/2,1130);ctx.globalAlpha=1;
}
function sceneOutro(t){
  const h=E.hook;const p=ortho(lerp(h.globe[0],h.globe[0]+15,ramp(t,107,120)),h.globe[1],380,W/2,860);drawGlobe(p,'dark');ctx.fillStyle='rgba(15,21,18,.76)';ctx.fillRect(0,0,W,H);
  songket(300,'#d4a243',.5,16);songket(1400,'#d4a243',.5,16);ctx.textAlign='center';const O=E.outro;
  let a=win(t,107.2,113.6,.7);
  if(a>0){ctx.globalAlpha=a;ctx.font='500 26px Poppins';ctx.fillStyle='#d4a243';spaced(O.label,W/2,450,10);
    let y=590;if(O.ar){ctx.direction='rtl';let fs=76;ctx.font='700 '+fs+'px Amiri';while(Math.max(...O.ar.map(l=>ctx.measureText(l).width))>920&&fs>40){fs-=2;ctx.font='700 '+fs+'px Amiri';}
      ctx.fillStyle='#f6eedb';O.ar.forEach((l,i)=>ctx.fillText(l,W/2,y+i*fs*1.35));y+=O.ar.length*fs*1.35;ctx.direction='ltr';ctx.fillStyle='#d4a243';ctx.fillRect(W/2-50,y-30,100,2);y+=40;}
    const b=eOut(ramp(t,108,108.9));ctx.globalAlpha=a*b;ctx.font='italic 600 '+(O.trSize||50)+'px Playfair';ctx.fillStyle='#e3b65a';O.tr.forEach((l,i)=>ctx.fillText(l,W/2,y+i*66));y+=O.tr.length*66+10;
    if(O.src){ctx.font='500 26px Poppins';ctx.fillStyle='#cfc3a6';ctx.fillText(O.src,W/2,y);y+=80;}
    const c=eOut(ramp(t,110.5,111.4));ctx.globalAlpha=a*c;ctx.font='italic 400 42px Playfair';ctx.fillStyle='#f4ecda';ctx.fillText(O.doa||'Semoga Allah merahmati beliau.',W/2,Math.max(y,1150));
    if(O.ruj){ctx.globalAlpha=a*eOut(ramp(t,111.2,112));ctx.font='500 21px Poppins';ctx.fillStyle='rgba(207,195,166,.85)';spaced('RUJUKAN',W/2,Math.max(y,1150)+110,5);ctx.font='italic 400 25px Playfair';ctx.fillStyle='#cfc3a6';wrap(O.ruj,860).slice(0,3).forEach((l,i)=>ctx.fillText(l,W/2,Math.max(y,1150)+150+i*34));}}
  a=win(t,113.4,117.6,.6);
  if(a>0){ctx.globalAlpha=a;ctx.font='500 26px Poppins';ctx.fillStyle='#d4a243';spaced('JANGAN TERLEPAS EPISOD SETERUSNYA',W/2,560,6);
    [['Ikuti',114.2,'#e3b65a'],['Like',115.1,'#e0525a'],['Langgan',116,'#e3b65a']].forEach(([l,s,c],k)=>{const pp=eBack(clamp(ramp(t,s-.5,s)));ctx.save();ctx.globalAlpha=a*clamp(pp);ctx.translate(W/2,720+k*140);ctx.scale(clamp(pp,0,1.2),clamp(pp,0,1.2));button(0,0,420,l,ramp(t,s+.3,s+.7),c);ctx.restore();tapHand(W/2+120,740+k*140,ramp(t,s+.2,s+1));});
    ctx.globalAlpha=a*eOut(ramp(t,116.3,117));ctx.font='italic 400 40px Playfair';ctx.fillStyle='#f4ecda';ctx.fillText('dan kongsikan kepada keluarga',W/2,1200);}
  a=eOut(ramp(t,117.4,118.2));
  if(a>0){ctx.globalAlpha=a;const N=O.next;ctx.font='500 26px Poppins';ctx.fillStyle='#d4a243';spaced(N.label,W/2,600,10);
    ctx.font='italic 600 60px Playfair';ctx.fillStyle='#f6eedb';N.lines.forEach((l,i)=>ctx.fillText(l,W/2,720+i*75));
    if(N.q!==false){ctx.font='700 120px Playfair';ctx.fillStyle='#e3b65a';ctx.fillText(N.mark||'?',W/2,760+N.lines.length*75+120);}
    ctx.font='500 30px Poppins';ctx.fillStyle='#cfc3a6';ctx.fillText(N.cta||'Teka di ruangan komen',W/2,1200);
    ctx.font='500 24px Poppins';ctx.fillStyle='rgba(233,223,198,.55)';spaced(HANDLE,W/2,1320,4);}
  ctx.globalAlpha=1;
}
function render(t){
  ctx.save();ctx.clearRect(0,0,W,H);ctx.textBaseline='alphabetic';ctx.letterSpacing='0px';ctx.globalAlpha=1;
  if(t<8)sceneHook(t);
  else if(t<8.6){sceneHook(t);ctx.globalAlpha=ramp(t,8,8.6);sceneSeries(t);ctx.globalAlpha=1;}
  else if(t<11.2)sceneSeries(t);
  else if(t<12.2){sceneMap(t);ctx.globalAlpha=1-ramp(t,11.2,12.2);sceneSeries(t);ctx.globalAlpha=1;}
  else if(t<106.5){sceneMap(t);likeOverlay(t);}
  else if(t<107.3){sceneMap(t);ctx.globalAlpha=ramp(t,106.5,107.3);sceneOutro(t);ctx.globalAlpha=1;}
  else sceneOutro(t);
  const fo=ramp(t,119.5,120);if(fo>0){ctx.globalAlpha=1;ctx.fillStyle=`rgba(0,0,0,${fo})`;ctx.fillRect(0,0,W,H);}
  ctx.restore();
}
window.render=render;
window.loadEp=async function(n){const d=await (await fetch('eps/ep'+String(n).padStart(2,'0')+'.json?'+Date.now())).json();setupEpisode(d);return d.cams.length;};
