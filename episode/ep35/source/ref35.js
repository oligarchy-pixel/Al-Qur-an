// Ep35: bar bab dan geometri astrolab tipis; tanpa figur, tekstur, noise, atau 3D.
(()=>{
 const st=document.createElement('style');
 st.textContent=`#chap{position:absolute;left:330px;top:62px;width:1260px;z-index:55}#chap .tt{display:none}#chap .row{display:flex;gap:8px}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.18);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}#chap .lb{font:600 9px 'DejaVu Sans Mono';letter-spacing:.02em;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}`;
 document.head.appendChild(st);
 const CH=[['PEMBUKA · AL-ANFAL',0,78.8],['BADAR',78.8,131],['PASUKAN',131,170],['DUEL',170,283],['DOA & PERTOLONGAN',283,379.9],['HARTA RAMPASAN',379.9,451.5],['AHLI BADAR & CINTA',451.5,534.8],['TAWAKAL · PENUTUP',534.8,TOTAL]];
 const bar=document.createElement('div');
 bar.id='chap';
 bar.innerHTML=`<div class="tt">MENGENAL AL-QUR’AN · EPISODE 35</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;
 document.getElementById('hud').appendChild(bar);
 let g='';
 [210,320,440].forEach((r,i)=>g+=`<circle cx="960" cy="560" r="${r}" fill="none" stroke="rgba(233,242,58,${i===1?.035:.055})" stroke-width="1"/>`);
 for(let k=0;k<48;k++){
  const a=k/48*Math.PI*2,l=k%4?7:13;
  g+=`<line x1="${960+Math.cos(a)*440}" y1="${560+Math.sin(a)*440}" x2="${960+Math.cos(a)*(440+l)}" y2="${560+Math.sin(a)*(440+l)}" stroke="rgba(233,242,58,.06)" stroke-width="1"/>`;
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
