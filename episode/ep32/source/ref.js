// ===== Ep31: bar bab dan astrolab geometri kuning tipis; tanpa tekstur, glow, atau bintik acak
(() => {
  const st = document.createElement('style');
  st.textContent = `.glow svg path,.glow svg circle,.glow svg rect{filter:none}
  #chap{position:absolute;left:520px;top:22px;width:880px;z-index:55}#chap .tt{font:600 15px 'DejaVu Sans Mono';letter-spacing:.22em;color:#e9f23a;text-align:center}
  #chap .row{display:flex;gap:6px;margin-top:8px}#chap .sg{flex:1;min-width:0}#chap .bar{height:3px;background:rgba(233,242,58,.2);border-radius:2px;overflow:hidden}#chap .bar i{display:block;height:100%;width:0;background:#e9f23a}
  #chap .lb{font:600 10px 'DejaVu Sans Mono';letter-spacing:.08em;margin-top:6px;text-align:center;color:#fff;white-space:nowrap}#chap .on .lb{color:#e9f23a}`;
  document.head.appendChild(st);
  const CH = [
    ['PENGANTAR',0,68],
    ['AN-NAḤL 58–59',68,111.9],
    ['JAHILIAH',111.9,188.8],
    ['HADIS & DIDIKAN',188.8,333.3],
    ['AKHLAK',333.3,426.2],
    ['QS 6:59',426.2,511.5],
    ['TAFSIR & DOA',511.5,TOTAL]
  ];
  const bar = document.createElement('div'); bar.id = 'chap';
  bar.innerHTML = `<div class="tt">مَعْرِفَةُ الْقُرْآنِ · EPISODE 32</div><div class="row">${CH.map(c=>`<div class="sg"><div class="bar"><i></i></div><div class="lb">${c[0]}</div></div>`).join('')}</div>`;
  document.getElementById('hud').appendChild(bar);
  // Astrolab abstrak: lingkar dan jari-jari tipis, tanpa tekstur abu-abu.
  let s = 30; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; let g = '';
  [170,300,430,560,700].forEach((rr,i)=>g += `<circle cx="960" cy="560" r="${rr}" fill="none" stroke="rgba(233,242,58,${i%2?.045:.07})" stroke-width="${i===2?1.6:1}" ${i===3?'stroke-dasharray="4 12"':''}/>`);
  for (let k=0;k<72;k++) { const a=k/72*Math.PI*2, l=k%6?10:22; g += `<line x1="${960+Math.cos(a)*430}" y1="${560+Math.sin(a)*430}" x2="${960+Math.cos(a)*(430+l)}" y2="${560+Math.sin(a)*(430+l)}" stroke="rgba(233,242,58,.1)" stroke-width="1"/>`; }
  for (let k=0;k<12;k++) { const a=k/12*Math.PI*2; g += `<line x1="960" y1="560" x2="${960+Math.cos(a)*700}" y2="${560+Math.sin(a)*700}" stroke="rgba(233,242,58,.035)" stroke-width="1"/>`; }
  const st2='';
  const as=document.createElement('div'); as.id='astro'; as.style.cssText='position:absolute;inset:0;z-index:0;pointer-events:none';
  as.innerHTML=`<svg width="1920" height="1080"><g class="rot">${g}</g>${st2}</svg>`; document.body.insertBefore(as,document.getElementById('cam'));
  const rot=as.querySelector('.rot'), BI=[...bar.querySelectorAll('.bar i')], SG=[...bar.querySelectorAll('.sg')];
  const GLOW=[[65.4,178.2],[178.2,365],[365,447.7],[447.7,TOTAL]];
  ITEMS.forEach(it=>{if(it.n.querySelector&&it.n.querySelector('svg')&&GLOW.some(([a,b])=>it.t0>=a&&it.t0<b))it.n.classList.add('glow');});
  const base=window.setTime;
  window.setTime=function(t){base(t);
    rot.setAttribute('transform',`rotate(${(t*.55)%360} 960 560)`);
    CH.forEach((c,i)=>{const k=clamp((t-c[1])/(c[2]-c[1]));BI[i].style.width=(k*100)+'%';SG[i].classList.toggle('on',t>=c[1]&&t<c[2]);});
  };
})();
