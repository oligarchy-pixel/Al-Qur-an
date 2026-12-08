// Ep33: bar bab kuning dan geometri astrolab samar, tanpa tekstur/noise/scanline/3D.
(() => {
 const st=document.createElement('style');
 st.textContent=`.glow svg path,.glow svg circle,.glow svg rect{filter:none}
 #chap{position:absolute;left:520px;top:22px;width:880px;z-index:55}#chap .tt{font:600 15px 'DejaVu Sans Mono';letter-spacing:.22em;color:#e9f23a;text-align:center}
 #chap .row{display:flex;gap:6px;margin-top:8px}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.2);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}
 #chap .lb{font:600 10px 'DejaVu Sans Mono';letter-spacing:.08em;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}`;
 document.head.appendChild(st);
 const CH=[['PENGANTAR',0,50.8],['QS 7:46–47',50.8,73.4],['AL-A‘RĀF',73.4,207.2],['PENGHUNI',207.2,324.5],['TIMBANGAN',324.5,361.3],['AMAL KECIL',361.3,473.3],['UCAPAN & AKIBAT',473.3,522.6],['MUHASABAH',522.6,570.1],['PENUTUP',570.1,TOTAL]];
 const bar=document.createElement('div');bar.id='chap';bar.innerHTML=`<div class="tt">مَعْرِفَةُ الْقُرْآنِ · EPISODE 33</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;document.getElementById('hud').appendChild(bar);
 let g='';
 [170,300,430,560,700].forEach((r,i)=>g+=`<circle cx="960" cy="560" r="${r}" fill="none" stroke="rgba(233,242,58,${i%2?.045:.07})" stroke-width="${i===2?1.6:1}" ${i===3?'stroke-dasharray="4 12"':''}/>`);
 for(let k=0;k<72;k++){const a=k/72*Math.PI*2,l=k%6?10:22;g+=`<line x1="${960+Math.cos(a)*430}" y1="${560+Math.sin(a)*430}" x2="${960+Math.cos(a)*(430+l)}" y2="${560+Math.sin(a)*(430+l)}" stroke="rgba(233,242,58,.1)" stroke-width="1"/>`;}
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;g+=`<line x1="960" y1="560" x2="${960+Math.cos(a)*700}" y2="${560+Math.sin(a)*700}" stroke="rgba(233,242,58,.035)" stroke-width="1"/>`;}

 const as=document.createElement('div');as.id='astro';as.style.cssText='position:absolute;inset:0;z-index:0;pointer-events:none';as.innerHTML=`<svg width="1920" height="1080"><g class="rot">${g}</g></svg>`;document.body.insertBefore(as,document.getElementById('cam'));
 const rot=as.querySelector('.rot'),BI=[...bar.querySelectorAll('.bar i')],SG=[...bar.querySelectorAll('.sg')],base=window.setTime;
 ITEMS.forEach(it=>{if(it.n.querySelector&&it.n.querySelector('svg'))it.n.classList.add('glow');});
 window.setTime=function(t){base(t);rot.setAttribute('transform',`rotate(${(t*.55)%360} 960 560)`);CH.forEach((c,i)=>{BI[i].style.width=(clamp((t-c[1])/(c[2]-c[1]))*100)+'%';SG[i].classList.toggle('on',t>=c[1]&&t<c[2]);});};
 })();
