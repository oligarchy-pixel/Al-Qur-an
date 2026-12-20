// ===== Sampul cerah HD 2160x3840 =====
cv.width=2160;cv.height=3840;cv.style.width='2160px';cv.style.height='3840px';ctx.scale(2,2);
function sunburst(cx,cy){
  ctx.save();ctx.translate(cx,cy);
  for(let k=0;k<36;k++){ctx.rotate(Math.PI*2/36);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(-40,-1100);ctx.lineTo(40,-1100);ctx.closePath();
    ctx.fillStyle=k%2?'rgba(227,182,90,.10)':'rgba(255,255,255,.18)';ctx.fill();}
  ctx.restore();
  const g=ctx.createRadialGradient(cx,cy,100,cx,cy,800);g.addColorStop(0,'rgba(255,248,225,.95)');g.addColorStop(1,'rgba(255,248,225,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
}
function lens(E,cx,cy,R){
  ctx.save();ctx.shadowColor='rgba(120,90,30,.35)';ctx.shadowBlur=60;ctx.shadowOffsetY=24;ctx.beginPath();ctx.arc(cx,cy,R+18,0,7);ctx.fillStyle='#fffaf0';ctx.fill();ctx.restore();
  const rg=ctx.createLinearGradient(cx-R,cy-R,cx+R,cy+R);rg.addColorStop(0,'#f6d47e');rg.addColorStop(.5,'#c8962f');rg.addColorStop(1,'#f3cf7a');
  ctx.beginPath();ctx.arc(cx,cy,R+18,0,7);ctx.lineWidth=10;ctx.strokeStyle=rg;ctx.stroke();
  ctx.save();ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.clip();
  const p=d3.geoOrthographic().rotate([-E.cam[0],-E.cam[1]]).scale(E.cam[2]).translate([cx,cy]).clipAngle(90);const path=d3.geoPath(p,ctx);
  const sg=ctx.createRadialGradient(cx-R*.3,cy-R*.4,20,cx,cy,R*1.1);sg.addColorStop(0,'#eaf6f7');sg.addColorStop(1,'#bfe0e4');ctx.fillStyle=sg;ctx.fillRect(cx-R,cy-R,2*R,2*R);
  if(E.cam[2]<R*1.4){ctx.beginPath();path({type:'Sphere'});ctx.fillStyle='#cfe8ea';ctx.fill();}
  ctx.beginPath();path(graticule);ctx.strokeStyle='rgba(60,120,130,.15)';ctx.lineWidth=1;ctx.stroke();
  ctx.save();ctx.translate(0,5);ctx.beginPath();path(countries);ctx.fillStyle='rgba(20,60,40,.18)';ctx.fill();ctx.restore();
  const lg=ctx.createLinearGradient(0,cy-R,0,cy+R);lg.addColorStop(0,'#5aa77c');lg.addColorStop(1,'#2f7a55');
  ctx.beginPath();path(countries);ctx.fillStyle=lg;ctx.fill();ctx.strokeStyle='rgba(255,255,255,.45)';ctx.lineWidth=1.2;ctx.stroke();
  E.hl.forEach(id=>extrude(path,byId[id],8,1));
  ctx.save();ctx.lineCap='round';
  const drawLine=(lls,dash,col)=>{ctx.setLineDash(dash);ctx.strokeStyle=col;ctx.lineWidth=5;ctx.beginPath();let pen=false;
    for(let i=0;i<lls.length-1;i++){const f=d3.geoInterpolate(lls[i],lls[i+1]);for(let k=0;k<=20;k++){const ll=f(k/20);if(!visible(p,ll)){pen=false;continue;}const q=p(ll);pen?ctx.lineTo(...q):ctx.moveTo(...q);pen=true;}}ctx.stroke();};
  ctx.shadowColor='rgba(255,255,255,.9)';ctx.shadowBlur=8;
  if(E.route)drawLine(E.route.map(k=>E.pts[k]),[16,12],'#a8741f');
  if(E.seaRoutes)E.seaRoutes.forEach(r=>drawLine(r,[4,11],'#1f5f7a'));
  ctx.restore();
  Object.entries(E.pts).forEach(([k,ll])=>{if(!visible(p,ll))return;const q=p(ll);const big=k===E.star;
    ctx.beginPath();ctx.arc(q[0],q[1],big?13:9,0,7);ctx.fillStyle='#fffaf0';ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=big?'#c8962f':'#1f3d2e';ctx.stroke();
    if(big){ctx.beginPath();ctx.arc(q[0],q[1],26,0,7);ctx.strokeStyle='rgba(200,150,47,.7)';ctx.lineWidth=3;ctx.stroke();}
    ctx.font=(big?'700 30px':'600 24px')+' Poppins';ctx.textAlign='center';ctx.lineWidth=7;ctx.strokeStyle='rgba(255,250,240,.95)';ctx.lineJoin='round';
    const o=(E.off&&E.off[k])||[0,-22,'center'];ctx.textAlign=o[2];ctx.strokeText(k,q[0]+o[0],q[1]+o[1]);ctx.fillStyle=big?'#8a5f1d':'#1f3d2e';ctx.fillText(k,q[0]+o[0],q[1]+o[1]);});
  if(E.ship){const q=p(E.ship);ship(q[0],q[1]-4,Math.PI,1.6);}
  const hg=ctx.createRadialGradient(cx-R*.45,cy-R*.55,10,cx-R*.45,cy-R*.55,R*.9);hg.addColorStop(0,'rgba(255,255,255,.35)');hg.addColorStop(1,'rgba(255,255,255,0)');ctx.fillStyle=hg;ctx.fillRect(cx-R,cy-R,2*R,2*R);
  ctx.restore();
}
window.drawCoverData=function(E,n){
  ctx.save();ctx.clearRect(0,0,W,H);
  const bg=ctx.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#fffaf0');bg.addColorStop(.55,'#fbefd2');bg.addColorStop(1,'#f3e0b5');ctx.fillStyle=bg;ctx.fillRect(0,0,W,H);
  sunburst(W/2,900);
  songket(96,'#c8962f',.85,22);
  ctx.font='600 26px Poppins';ctx.letterSpacing='7px';const tw=ctx.measureText(E.label).width;ctx.letterSpacing='0px';
  rr(W/2-tw/2-36,170,tw+72,64,32);ctx.fillStyle='#1f3d2e';ctx.fill();ctx.fillStyle='#f3cf7a';ctx.textAlign='center';ctx.textBaseline='middle';spaced(E.label,W/2+4,203,7);ctx.textBaseline='alphabetic';
  ctx.direction='rtl';{let fs=118;ctx.font='700 '+fs+'px Amiri';while(ctx.measureText(E.ar).width>960&&fs>60){fs-=2;ctx.font='700 '+fs+'px Amiri';}}ctx.fillStyle='#1f3d2e';ctx.fillText(E.ar,W/2,395);ctx.direction='ltr';
  lens(E,W/2,880,400);
  {let fs=110;ctx.font='700 '+fs+'px Playfair';while(ctx.measureText(E.t1+E.t2).width>960&&fs>56){fs-=2;ctx.font='700 '+fs+'px Playfair';}twoTone(E.t1,E.t2,W/2,1445,'#1f3d2e','#b8862b');}
  {let fs=50;ctx.font='italic 400 '+fs+'px Playfair';while(ctx.measureText(E.tag).width>960&&fs>34){fs-=2;ctx.font='italic 400 '+fs+'px Playfair';}}ctx.fillStyle='#4a4636';ctx.fillText(E.tag,W/2,1525);
  ctx.font='600 30px Poppins';const yw=ctx.measureText(E.years).width;rr(W/2-yw/2-30,1565,yw+60,58,29);ctx.fillStyle='#c8962f';ctx.fill();ctx.fillStyle='#fffaf0';ctx.textBaseline='middle';ctx.fillText(E.years,W/2,1595);ctx.textBaseline='alphabetic';
  ctx.font='italic 400 28px Playfair';ctx.fillStyle='#8c7a50';ctx.fillText(E.doa||'rahimahullah',W/2,1675);
  songket(1720,'#c8962f',.85,22);
  ctx.font='500 26px Poppins';ctx.fillStyle='#8c7a50';spaced(HANDLE,W/2,1830,5);
  ctx.restore();
};
