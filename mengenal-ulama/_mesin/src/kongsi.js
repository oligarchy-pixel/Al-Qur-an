// ---------- hiasan songket pucuk rebung ----------
function songket(y,col,alpha=1,h=20,x0=0,x1=W){
  ctx.save();ctx.beginPath();ctx.rect(x0,y-2,x1-x0,h+20);ctx.clip();
  ctx.globalAlpha*=alpha;ctx.fillStyle=col;ctx.strokeStyle=col;
  const step=36;for(let x=-step/2;x<W+step;x+=step){
    ctx.beginPath();ctx.moveTo(x,y+h);ctx.lineTo(x+step/2,y);ctx.lineTo(x+step,y+h);ctx.closePath();ctx.globalAlpha*=.9;ctx.fill();ctx.globalAlpha/=.9;
    ctx.beginPath();ctx.moveTo(x+step/2,y+h+5);ctx.lineTo(x+step/2+5,y+h+10);ctx.lineTo(x+step/2,y+h+15);ctx.lineTo(x+step/2-5,y+h+10);ctx.closePath();ctx.fill();
  }
  ctx.fillRect(0,y+h+1,W,2);ctx.restore();
}
// ---------- glob ----------
function drawGlobe(p,theme){
  const path=d3.geoPath(p,ctx);const s=p.scale(),c=p.translate();
  if(theme==='light'){
    const g=ctx.createLinearGradient(0,0,0,1300);g.addColorStop(0,'#efe3c8');g.addColorStop(1,'#e8d9b8');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
    if(s<1400){ctx.save();ctx.shadowColor='rgba(80,60,20,.35)';ctx.shadowBlur=60;ctx.shadowOffsetY=20;ctx.beginPath();ctx.arc(c[0],c[1],s,0,7);ctx.fillStyle='#f4ecda';ctx.fill();ctx.restore();}
    ctx.beginPath();path({type:'Sphere'});const sg=ctx.createRadialGradient(c[0]-s*.3,c[1]-s*.3,s*.1,c[0],c[1],s);sg.addColorStop(0,'#f8f1e2');sg.addColorStop(1,'#eadcbd');ctx.fillStyle=sg;ctx.fill();
    ctx.beginPath();path(graticule);ctx.strokeStyle='rgba(150,120,60,.12)';ctx.lineWidth=1.2;ctx.stroke();
    ctx.save();ctx.translate(0,5);ctx.beginPath();path(countries);ctx.fillStyle='rgba(20,50,35,.22)';ctx.fill();ctx.restore();
    const lg=ctx.createLinearGradient(0,0,0,1000);lg.addColorStop(0,'#3b7a5a');lg.addColorStop(1,'#245a41');
    ctx.beginPath();path(countries);ctx.fillStyle=lg;ctx.fill();ctx.strokeStyle='rgba(225,240,220,.28)';ctx.lineWidth=1.3;ctx.stroke();
    if(s<1400){ctx.beginPath();path({type:'Sphere'});ctx.strokeStyle='rgba(200,150,47,.6)';ctx.lineWidth=3;ctx.stroke();}
  }else{
    ctx.fillStyle='#0f1512';ctx.fillRect(0,0,W,H);
    const glow=ctx.createRadialGradient(c[0],c[1],s*.9,c[0],c[1],s*1.25);glow.addColorStop(0,'rgba(227,182,90,.25)');glow.addColorStop(1,'rgba(227,182,90,0)');ctx.fillStyle=glow;ctx.beginPath();ctx.arc(c[0],c[1],s*1.25,0,7);ctx.fill();
    ctx.beginPath();path({type:'Sphere'});const sg=ctx.createRadialGradient(c[0]-s*.3,c[1]-s*.3,s*.1,c[0],c[1],s);sg.addColorStop(0,'#1d2a24');sg.addColorStop(1,'#0c1210');ctx.fillStyle=sg;ctx.fill();
    ctx.beginPath();path(graticule);ctx.strokeStyle='rgba(212,170,80,.10)';ctx.lineWidth=1;ctx.stroke();
    const lg=ctx.createLinearGradient(0,c[1]-s,0,c[1]+s);lg.addColorStop(0,'#e3b65a');lg.addColorStop(1,'#a87c2c');
    ctx.beginPath();path(countries);ctx.fillStyle=lg;ctx.fill();ctx.strokeStyle='rgba(40,30,10,.5)';ctx.lineWidth=.8;ctx.stroke();
    ctx.beginPath();path({type:'Sphere'});ctx.strokeStyle='rgba(227,182,90,.55)';ctx.lineWidth=2;ctx.stroke();
  }
  return path;
}
function extrude(path,f,lift,alpha){
  if(alpha<=0||!f)return;const b=path.bounds(f);if(!isFinite(b[0][1])||!isFinite(b[1][1]))return;
  ctx.save();ctx.globalAlpha=alpha;ctx.shadowColor='rgba(80,50,0,.45)';ctx.shadowBlur=30;ctx.shadowOffsetY=10;
  ctx.beginPath();path(f);ctx.fillStyle='#8f6820';ctx.fill();ctx.shadowColor='transparent';
  for(let k=Math.round(lift);k>=1;k--){ctx.save();ctx.translate(0,-(lift-k));ctx.beginPath();path(f);ctx.fillStyle=k>lift*.5?'#9a7226':'#b08431';ctx.fill();ctx.restore();}
  ctx.translate(0,-lift);const g=ctx.createLinearGradient(0,b[0][1],0,b[1][1]);g.addColorStop(0,'#f6d47e');g.addColorStop(1,'#d9a440');
  ctx.beginPath();path(f);ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='rgba(255,246,210,.9)';ctx.lineWidth=2;ctx.stroke();ctx.restore();
}
function visible(p,ll){const r=p.rotate();return d3.geoDistance(ll,[-r[0],-r[1]])<Math.PI/2-.02;}
function ship(x,y,ang,s=1){
  ctx.save();ctx.translate(x,y);ctx.scale(s,s);
  const dir=Math.cos(ang)>=0?1:-1;ctx.scale(dir,1);
  ctx.fillStyle='rgba(0,0,0,.18)';ctx.beginPath();ctx.ellipse(0,14,34,6,0,0,7);ctx.fill();
  ctx.fillStyle='#5a3a1c';ctx.beginPath();ctx.moveTo(-32,0);ctx.lineTo(32,0);ctx.lineTo(22,13);ctx.lineTo(-24,13);ctx.closePath();ctx.fill();
  ctx.fillStyle='#7a5228';ctx.fillRect(-30,-2,60,4);
  ctx.strokeStyle='#4a2f15';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-2,0);ctx.lineTo(-2,-46);ctx.stroke();
  ctx.fillStyle='#fffaf0';ctx.beginPath();ctx.moveTo(0,-44);ctx.quadraticCurveTo(26,-26,2,-6);ctx.closePath();ctx.fill();
  ctx.beginPath();ctx.moveTo(-5,-40);ctx.quadraticCurveTo(-26,-24,-5,-8);ctx.closePath();ctx.fillStyle='#f3e6c4';ctx.fill();
  ctx.fillStyle='#c8962f';ctx.beginPath();ctx.moveTo(-2,-46);ctx.lineTo(12,-50);ctx.lineTo(-2,-54);ctx.closePath();ctx.fill();
  ctx.restore();
}
function drawLeg(p,L,t){
  if(t<L.a)return;const prog=L.sea?eIO(ramp(t,L.a,L.b)):eOut(ramp(t,L.a,L.b));
  const n=L.dense.length-1,upto=prog*n;
  const pts=[];for(let i=0;i<=Math.floor(upto);i++)pts.push(L.dense[i]);
  if(upto<n){const i=Math.floor(upto),f=upto-i;pts.push(d3.geoInterpolate(L.dense[i],L.dense[i+1])(f));}
  ctx.save();
  const scr=pts.map(q=>visible(p,q)?p(q):null);
  ctx.setLineDash(L.sea?[4,10]:[14,12]);ctx.lineCap='round';ctx.lineWidth=L.sea?5:4;ctx.strokeStyle=L.sea?'rgba(31,111,139,.85)':'#c8962f';
  ctx.beginPath();let pen=false;scr.forEach(q=>{if(!q){pen=false;return;}pen?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]);pen=true;});ctx.stroke();
  ctx.restore();
  if(L.sea&&prog>0&&prog<1&&scr.length>1){
    const a=scr[scr.length-1],b=scr[Math.max(0,scr.length-3)];if(a&&b){
      ctx.save();for(let k=1;k<5;k++){ctx.beginPath();ctx.arc(a[0]-(a[0]-b[0])*k*.6,a[1]-(a[1]-b[1])*k*.6+12,4+k*2,0,7);ctx.strokeStyle=`rgba(255,255,255,${.5-k*.1})`;ctx.lineWidth=2;ctx.stroke();}ctx.restore();
      ship(a[0],a[1]-4,Math.atan2(a[1]-b[1],a[0]-b[0]),.95+.03*Math.sin(t*6));
    }
  }
}
function scroll(cx,y,wMax,h,prog,ar,lat,sub){
  if(prog<=0)return;const w=wMax*eIO(prog);
  ctx.save();ctx.shadowColor='rgba(60,40,10,.3)';ctx.shadowBlur=30;ctx.shadowOffsetY=12;
  const g=ctx.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#f7ecd2');g.addColorStop(1,'#e9d6aa');ctx.fillStyle=g;ctx.fillRect(cx-w/2,y,w,h);ctx.shadowColor='transparent';
  ctx.strokeStyle='rgba(160,120,50,.5)';ctx.lineWidth=2;ctx.strokeRect(cx-w/2+14,y+14,w-28,h-28);
  [-1,1].forEach(s=>{const x=cx+s*w/2;const rg=ctx.createLinearGradient(x-14,0,x+14,0);rg.addColorStop(0,'#5a3a1c');rg.addColorStop(.5,'#a8743a');rg.addColorStop(1,'#5a3a1c');
    ctx.fillStyle=rg;rr(x-14,y-18,28,h+36,12);ctx.fill();ctx.fillStyle='#d4a243';ctx.beginPath();ctx.arc(x,y-20,9,0,7);ctx.fill();ctx.beginPath();ctx.arc(x,y+h+20,9,0,7);ctx.fill();});
  ctx.beginPath();ctx.rect(cx-w/2+16,y,w-32,h);ctx.clip();
  const ta=ramp(prog,.6,1);ctx.globalAlpha=ta;ctx.textAlign='center';ctx.direction='rtl';ctx.font='700 64px Amiri';ctx.fillStyle='#3b2a12';ctx.fillText(ar,cx,y+h*.45);ctx.direction='ltr';
  ctx.font='italic 600 32px Playfair';ctx.fillStyle='#8a5f1d';ctx.fillText(lat,cx,y+h*.72);ctx.font='500 20px Poppins';ctx.fillStyle='#7a6a48';ctx.fillText(sub,cx,y+h*.88);
  ctx.restore();
}
function pin(p,key,u){
  const ll=PT(key);if(!visible(p,ll))return;const pt=p(ll);const pa=eOut(clamp(u/.6));if(pa<=0)return;
  ctx.save();ctx.globalAlpha=pa;const pulse=((u%1.6)+1.6)%1.6/1.6;
  ctx.beginPath();ctx.arc(pt[0],pt[1]-14,10+pulse*55,0,7);ctx.strokeStyle=`rgba(255,240,190,${(1-pulse)*.9})`;ctx.lineWidth=3;ctx.stroke();
  ctx.beginPath();ctx.arc(pt[0],pt[1]-14,9,0,7);ctx.fillStyle='#fff6dc';ctx.fill();ctx.lineWidth=3;ctx.strokeStyle='#b8862b';ctx.stroke();
  const top=pt[1]-14-110*pa;const lg=ctx.createLinearGradient(0,top,0,pt[1]);lg.addColorStop(0,'#f7da8a');lg.addColorStop(1,'rgba(247,218,138,.2)');
  ctx.fillStyle=lg;ctx.fillRect(pt[0]-4,top,8,pt[1]-14-top);
  const sc=eBack(clamp((u-.1)/.55));ctx.translate(pt[0],top-10);ctx.scale(sc,sc);
  ctx.font='600 34px Playfair';const tw=ctx.measureText(LABEL[key]).width;const bw=tw+44+36,bh=66;let bx=-bw/2;
  const gx=pt[0]+bx*sc;if(gx<30)bx+=(30-gx)/sc;if(pt[0]+(bx+bw)*sc>W-110)bx-=(pt[0]+(bx+bw)*sc-(W-110))/sc;
  ctx.shadowColor='rgba(40,30,0,.3)';ctx.shadowBlur=24;ctx.shadowOffsetY=8;rr(bx,-bh,bw,bh,14);ctx.fillStyle='#fffaf0';ctx.fill();ctx.shadowColor='transparent';
  ctx.lineWidth=2;ctx.strokeStyle='#e6c77e';ctx.stroke();ctx.beginPath();ctx.moveTo(-12,0);ctx.lineTo(12,0);ctx.lineTo(0,14);ctx.closePath();ctx.fillStyle='#fffaf0';ctx.fill();
  ctx.beginPath();ctx.arc(bx+34,-bh/2,9,0,7);ctx.fillStyle='#d4a243';ctx.fill();
  ctx.fillStyle='#1f3d2e';ctx.textBaseline='middle';ctx.textAlign='left';ctx.fillText(LABEL[key],bx+56,-bh/2+2);
  ctx.restore();
}
function button(x,y,w,label,state,color){
  ctx.save();ctx.translate(x,y);const s=1-.08*Math.sin(Math.PI*clamp(state));ctx.scale(s,s);const done=state>=.5;
  rr(-w/2,-42,w,84,42);ctx.fillStyle=done?color:'rgba(255,255,255,.08)';ctx.fill();ctx.lineWidth=3;ctx.strokeStyle=color;ctx.stroke();
  ctx.fillStyle=done?'#0f1512':'#f6eedb';ctx.font='600 32px Poppins';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText((done?'✓ ':'')+label,0,2);ctx.restore();
}
function tapHand(x,y,u){if(u<=0||u>=1)return;ctx.save();ctx.beginPath();ctx.arc(x,y,20+u*60,0,7);ctx.strokeStyle=`rgba(255,255,255,${(1-u)*.8})`;ctx.lineWidth=4;ctx.stroke();ctx.beginPath();ctx.arc(x,y,18,0,7);ctx.fillStyle=`rgba(255,255,255,${.6*(1-u)})`;ctx.fill();ctx.restore();}
function heart(x,y,s,fill){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.beginPath();ctx.moveTo(0,30);ctx.bezierCurveTo(-60,-10,-40,-60,0,-30);ctx.bezierCurveTo(40,-60,60,-10,0,30);ctx.closePath();ctx.fillStyle=fill;ctx.fill();ctx.restore();}
