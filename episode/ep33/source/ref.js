// Ep33: bar bab kuning dan geometri astrolab samar, tanpa tekstur/noise/scanline/3D.
(() => {
 const st=document.createElement('style');
 st.textContent=`.glow svg path,.glow svg circle,.glow svg rect{filter:none}
 #chap{position:absolute;left:520px;top:22px;width:880px;z-index:55}#chap .tt{font:600 15px 'DejaVu Sans Mono';letter-spacing:.22em;color:#e9f23a;text-align:center}
 #chap .row{display:flex;gap:6px;margin-top:8px}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.2);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}
 #chap .lb{font:600 10px 'DejaVu Sans Mono';letter-spacing:.08em;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}`;
 document.head.appendChild(st);
 const CH=[['PENGANTAR',0,56.5],['QS 6:136',56.5,127.1],['TAFSIR',127.1,178.4],['CERMIN EKONOMI',178.4,363.2],['PILIHAN KELUARGA',363.2,437],['PENUTUP KAJIAN',437,462.6],['SALAM & DOA',462.6,TOTAL]];
 const bar=document.createElement('div');bar.id='chap';bar.innerHTML=`<div class="tt">مَعْرِفَةُ الْقُرْآنِ · EPISODE 33</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;document.getElementById('hud').appendChild(bar);
 let seed=33;const rand=()=> (seed=(seed*16807)%2147483647)/2147483647;let g='';
 [170,300,430,560,700].forEach((r,i)=>g+=`<circle cx="960" cy="560" r="${r}" fill="none" stroke="rgba(233,242,58,${i%2?.045:.07})" stroke-width="${i===2?1.6:1}" ${i===3?'stroke-dasharray="4 12"':''}/>`);
 for(let k=0;k<72;k++){const a=k/72*Math.PI*2,l=k%6?10:22;g+=`<line x1="${960+Math.cos(a)*430}" y1="${560+Math.sin(a)*430}" x2="${960+Math.cos(a)*(430+l)}" y2="${560+Math.sin(a)*(430+l)}" stroke="rgba(233,242,58,.1)" stroke-width="1"/>`;}
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;g+=`<line x1="960" y1="560" x2="${960+Math.cos(a)*700}" y2="${560+Math.sin(a)*700}" stroke="rgba(233,242,58,.035)" stroke-width="1"/>`;}
 const starData=[];let sg='';for(let k=0;k<72;k++){const x=rand()*1920,y=rand()*1080,r=.65+rand()*.65,phase=rand()*6.28,speed=.45+rand()*1.1;starData.push({phase,speed});sg+=`<circle class="st" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#e9f23a" opacity=".05"/>`;}
 const as=document.createElement('div');as.id='astro';as.style.cssText='position:absolute;inset:0;z-index:0;pointer-events:none';as.innerHTML=`<svg width="1920" height="1080"><g class="rot">${g}</g><g class="stars">${sg}</g></svg>`;document.body.insertBefore(as,document.getElementById('cam'));
 const rot=as.querySelector('.rot'),dots=[...as.querySelectorAll('.st')],BI=[...bar.querySelectorAll('.bar i')],SG=[...bar.querySelectorAll('.sg')],base=window.setTime;
 ITEMS.forEach(it=>{if(it.n.querySelector&&it.n.querySelector('svg'))it.n.classList.add('glow');});
 window.setTime=function(t){base(t);rot.setAttribute('transform',`rotate(${(t*.55)%360} 960 560)`);dots.forEach((el,i)=>el.setAttribute('opacity',(0.025+0.055*(.5+.5*Math.sin(t*starData[i].speed+starData[i].phase))).toFixed(3)));CH.forEach((c,i)=>{BI[i].style.width=(clamp((t-c[1])/(c[2]-c[1]))*100)+'%';SG[i].classList.toggle('on',t>=c[1]&&t<c[2]);});};
 })();
