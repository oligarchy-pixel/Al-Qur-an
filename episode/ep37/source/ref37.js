// Ep37: bar bab dan geometri astrolab tipis; tanpa figur, tekstur, noise, atau 3D.
(()=>{
 const st=document.createElement('style');
 st.textContent=`#chap{position:absolute;left:420px;top:62px;width:1220px;z-index:55}#chap .tt{display:none}#chap .row{display:flex;gap:8px}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.18);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}#chap .lb{font:600 9px 'DejaVu Sans Mono';letter-spacing:0;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}@keyframes glimmer{0%,100%{opacity:.035}50%{opacity:.12}}#astro .star{animation:glimmer 4.8s ease-in-out infinite}`;
 document.head.appendChild(st);
 const CH=[['PEMBUKA',0,66.6],['QS 9:119',66.6,85.5],['6 PERKARA',85.5,103.1],['1 LISAN',103.1,120.4],['2 NIAT',120.4,166.3],['3 CITA-CITA',166.3,264.7],['4 MENEPATI',264.7,408.4],['5 AMAL',408.4,453.5],['6 MAQAM',453.5,510.7],['SHIDDIQ',510.7,562.6],['DOA',562.6,TOTAL]];
 const bar=document.createElement('div');
 bar.id='chap';
 bar.innerHTML=`<div class="tt">MENGENAL AL-QUR’AN · EPISODE 37</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;
 document.getElementById('hud').appendChild(bar);
 let g='';
 [210,320,440].forEach((r,i)=>g+=`<circle cx="960" cy="560" r="${r}" fill="none" stroke="rgba(233,242,58,${i===1?.035:.055})" stroke-width="1"/>`);
 for(let k=0;k<48;k++){
  const a=k/48*Math.PI*2,l=k%4?7:13;
  g+=`<line x1="${960+Math.cos(a)*440}" y1="${560+Math.sin(a)*440}" x2="${960+Math.cos(a)*(440+l)}" y2="${560+Math.sin(a)*(440+l)}" stroke="rgba(233,242,58,.06)" stroke-width="1"/>`;
 }
 for(let k=0;k<72;k++){
  const x=86+((k*197)%1748),y=96+((k*311)%890),r=k%9===0?2:1,delay=(k%16)*.21;
  g+=`<circle class="star" cx="${x}" cy="${y}" r="${r}" fill="#e9f23a" style="animation-delay:${delay}s"/>`;
 }
 const as=document.createElement('div');
 as.id='astro';as.style.cssText='position:absolute;inset:0;z-index:0;pointer-events:none';
 as.innerHTML=`<svg width="1920" height="1080"><g class="rot">${g}</g></svg>`;
 document.body.insertBefore(as,document.getElementById('cam'));
 const rot=as.querySelector('.rot'),BI=[...bar.querySelectorAll('.bar i')],SG=[...bar.querySelectorAll('.sg')],base=window.setTime;
 window.setTime=function(t){
  base(t);rot.setAttribute('transform',`rotate(${(t*.18)%360} 960 560)`);
  CH.forEach((c,i)=>{BI[i].style.width=(clamp((t-c[1])/(c[2]-c[1]))*100)+'%';SG[i].classList.toggle('on',t>=c[1]&&t<c[2]);});
 };
})();
