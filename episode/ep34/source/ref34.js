// Ep34: chapter bar dan geometri astrolab tipis; tanpa tekstur, noise, scanline, atau 3D.
(() => {
 const st=document.createElement('style');
 st.textContent=`#chap{position:absolute;left:360px;top:62px;width:1200px;z-index:55}#chap .tt{display:none}#chap .row{display:flex;gap:8px;margin-top:0}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.2);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}#chap .lb{font:600 9px 'DejaVu Sans Mono';letter-spacing:.025em;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}`;
 document.head.appendChild(st);
 const CH=[['PEMBUKA',0,17.2],['TIMBANGAN',17.2,49.3],['ZIKIR & AKHLAK',49.3,85.5],['PENDAPAT AL-A‘RĀF',85.5,155.4],['AMAL & ANCAMAN',155.4,356.9],['TAWADUK',356.9,450.8],['QS 7:199',450.8,576.9],['PENUTUP',576.9,TOTAL]];
 const bar=document.createElement('div');bar.id='chap';bar.innerHTML=`<div class="tt">مَعْرِفَةُ الْقُرْآنِ · EPISODE 34</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;document.getElementById('hud').appendChild(bar);
 let g='';
 [190,300,430,560].forEach((r,i)=>g+=`<circle cx="960" cy="560" r="${r}" fill="none" stroke="rgba(233,242,58,${i%2?.035:.055})" stroke-width="${i===2?1.3:1}" ${i===3?'stroke-dasharray="4 14"':''}/>`);
 for(let k=0;k<60;k++){const a=k/60*Math.PI*2,l=k%5?8:16;g+=`<line x1="${960+Math.cos(a)*430}" y1="${560+Math.sin(a)*430}" x2="${960+Math.cos(a)*(430+l)}" y2="${560+Math.sin(a)*(430+l)}" stroke="rgba(233,242,58,.07)" stroke-width="1"/>`;}
 const as=document.createElement('div');as.id='astro';as.style.cssText='position:absolute;inset:0;z-index:0;pointer-events:none';as.innerHTML=`<svg width="1920" height="1080"><g class="rot">${g}</g></svg>`;document.body.insertBefore(as,document.getElementById('cam'));
 const rot=as.querySelector('.rot'),BI=[...bar.querySelectorAll('.bar i')],SG=[...bar.querySelectorAll('.sg')],base=window.setTime;
 window.setTime=function(t){base(t);rot.setAttribute('transform',`rotate(${(t*.22)%360} 960 560)`);CH.forEach((c,i)=>{BI[i].style.width=(clamp((t-c[1])/(c[2]-c[1]))*100)+'%';SG[i].classList.toggle('on',t>=c[1]&&t<c[2]);});};
})();
