// Komponen panel sumber Ep34; diambil sebagai helper terpisah agar mesin Ep33 tidak dimuat ganda.
const IVORY34 = '#f7f2e7', GOLD34 = '#b8913f', ESP34 = '#2b2219';
function searchFind(t0, t1, o) {
  const T = o.times || {};
  const typeAt = t0 + (T.type ?? .5), scanAt = t0 + (T.scan ?? 2.0), resAt = t0 + (T.res ?? 3.2), clickAt = t0 + (T.click ?? 4.4), detAt = t0 + (T.det ?? 4.8);
  const res = o.results;
  const n = node(`<div style="width:1500px;height:860px;background:${IVORY34};border-radius:14px;overflow:hidden;box-shadow:0 40px 100px rgba(0,0,0,.7);color:${ESP34};font-family:Inter">
   <div style="height:58px;background:#e8dfcc;display:flex;align-items:flex-end;padding:0 18px;gap:8px">
     <div style="background:#efe7d6;padding:10px 22px;border-radius:10px 10px 0 0;font:600 18px Inter;color:#8a7a60">${o.tabTitle || 'Penelusuran kitab'}</div>
     <div class="tab2" style="background:${IVORY34};padding:10px 22px;border-radius:10px 10px 0 0;font:600 18px Inter">Pencarian kitab</div>
     <div class="plus" style="font:700 30px Inter;color:#8a7a60;padding:0 10px 8px">+</div></div>
   <div style="height:70px;display:flex;align-items:center;padding:0 24px;gap:16px;border-bottom:1px solid #e3d8c2">
     <div style="font:700 20px Inter;color:${GOLD34}">◆ pustaka kitab</div>
     <div style="flex:1;height:46px;border:2px solid ${GOLD34};border-radius:23px;display:flex;align-items:center;justify-content:flex-end;padding:0 22px"><span class="q ar" style="font-size:30px"></span></div>
     <div style="background:${GOLD34};color:#fff;font:700 18px Inter;padding:12px 22px;border-radius:22px">CARI</div></div>
   <div style="display:flex;height:732px">
     <div class="shelf" style="width:330px;border-right:1px solid #e3d8c2;padding:20px;position:relative">
       <div class="mono" style="font-size:14px;color:#8a7a60">RAK KITAB</div>
       ${o.shelf.map((b, i) => `<div class="bk" style="margin-top:12px;padding:12px 14px;border:1px solid #e3d8c2;border-radius:8px;font:600 17px Inter;display:flex;justify-content:space-between"><span>${b[0]}</span><span class="ar" style="font-size:20px;color:#8a7a60">${b[1]}</span></div>`).join('')}
       <div class="scan" style="position:absolute;left:0;right:0;height:60px;background:linear-gradient(transparent,rgba(184,145,63,.25),transparent)"></div></div>
     <div class="list" style="flex:1;padding:20px 28px;overflow:hidden;position:relative">
       <div class="cnt mono" style="font-size:15px;color:#8a7a60"></div>
       <div class="rows">${res.map((r, i) => `<div class="rr" data-i="${i}" style="margin-top:14px;padding:16px 18px;border:1px solid #e6dcc6;border-radius:10px;background:#fffdf8">
          <div style="display:flex;justify-content:space-between"><span style="font:700 19px Inter">${r.title}</span><span class="mono" style="font-size:14px;color:${GOLD34}">${r.tag}</span></div>
          <div class="ar" style="font-size:26px;margin-top:6px;text-align:right">${r.ar}</div>${r.sub ? `<div style="font:500 16px Inter;color:#6b5d45;margin-top:4px">${r.sub}</div>` : ''}</div>`).join('')}</div></div>
     <div class="det" style="width:470px;border-left:1px solid #e3d8c2;padding:24px;background:#fbf7ee">
       <div class="mono" style="font-size:14px;color:#8a7a60">RINCIAN SUMBER</div>
       <div style="font:800 26px Inter;margin-top:10px">${o.det.title}</div>
       <div class="ar" style="font-size:26px;margin-top:6px;color:${GOLD34}">${o.det.ar}</div>
       ${o.det.rows.map(r => `<div class="dr" style="margin-top:${o.det.rows.length > 5 ? 8 : 12}px;font:500 ${o.det.rows.length > 5 ? 16 : 18}px Inter;line-height:1.3"><span class="mono" style="font-size:12px;color:#8a7a60;display:block">${r[0]}</span>${r[1]}</div>`).join('')}
       <div class="dq" dir="ltr" style="margin-top:18px;padding:16px;background:#fff;border-left:6px solid ${GOLD34};font-size:30px;line-height:1.7;direction:ltr;text-align:left">${o.det.quote}</div></div></div></div>
   <div class="curs" style="position:absolute;width:28px;height:28px"><svg width="28" height="28"><path d="M2 2 L2 24 L8 18 L13 27 L17 25 L12 16 L21 16Z" fill="#fff" stroke="#000" stroke-width="2"/></svg></div>`, o.css || 'left:210px;top:110px');
  const q = n.querySelector('.q'), word = o.q, rows = n.querySelectorAll('.rr'), books = n.querySelectorAll('.bk'), det = n.querySelector('.det'), cur = n.querySelector('.curs'), cnt = n.querySelector('.cnt'), tab2 = n.querySelector('.tab2'), scan = n.querySelector('.scan'), dq = n.querySelector('.dq');
  sfx(t0 + .2, 'click', .7); sfx(clickAt, 'click', .9); for (let i = 0; i < word.length; i += 2) sfx(typeAt + i * .05, 'tick', .55); sfx(scanAt, 'draw', .6); sfx(detAt, 'paper', .6);
  const pick = o.pick || 0;
  item(t0, t1, n, (lt, t, it) => {
    const k = eo(lt / .45);
    n.style.opacity = clamp(lt / .2) * clamp((it.t1 - t) / .3);
    n.style.transform = `translateY(${(1 - k) * 60}px) scale(${.96 + .04 * k})`;
    tab2.style.opacity = t > t0 + .2 ? 1 : 0;
    q.textContent = word.slice(0, clamp(Math.floor((t - typeAt) / .05), 0, word.length));
    scan.style.top = (60 + ((t - scanAt) * 520) % 640) + 'px'; scan.style.opacity = t > scanAt && t < resAt + .4 ? 1 : 0;
    books.forEach((b, i) => { const on = t > scanAt + i * .18 && t < resAt + .4; b.style.background = (on && Math.floor((t - scanAt) / .18) === i) ? '#f1e3c2' : (t > resAt && i === (o.shelfPick || 0) ? '#f1e3c2' : ''); b.style.borderColor = t > resAt && i === (o.shelfPick || 0) ? GOLD34 : '#e3d8c2'; });
    cnt.textContent = t > resAt ? `${o.count || res.length} hasil ditemukan` : (t > scanAt ? 'memindai rak kitab…' : '');
    rows.forEach((r, i) => { const v = clamp((t - resAt - i * .18) / .3); r.style.opacity = v; r.style.transform = `translateY(${(1 - v) * 20}px)`; const sel = t > clickAt && i === pick; r.style.background = sel ? '#fff4d1' : '#fffdf8'; r.style.borderColor = sel ? GOLD34 : '#e6dcc6'; });
    const ls = t > resAt + 1 ? Math.min(1, (t - resAt - 1) / .8) * (o.scroll || 0) : 0; n.querySelector('.rows').style.transform = `translateY(${-ls}px)`;
    det.style.opacity = clamp((t - detAt) / .35); det.querySelectorAll('.dr').forEach((d, i) => d.style.opacity = clamp((t - detAt - .3 - i * .2) / .3));
    dq.style.opacity = clamp((t - detAt - .8) / .4);
    const P = [[1490, 40, t0], [1490, 40, t0 + .2], [900, 110, typeAt], [900, 110, resAt], [700, 250 + pick * 130 - ls, clickAt], [1250, 300, detAt + .6]];
    let cx = P[0][0], cy = P[0][1];
    for (let j = 0; j < P.length - 1; j++) if (t >= P[j][2] && t <= P[j + 1][2]) { const u = eio((t - P[j][2]) / Math.max(.01, P[j + 1][2] - P[j][2])); cx = P[j][0] + (P[j + 1][0] - P[j][0]) * u; cy = P[j][1] + (P[j + 1][1] - P[j][1]) * u; } else if (t > P[P.length - 1][2]) { cx = P[P.length - 1][0]; cy = P[P.length - 1][1]; }
    cur.style.left = cx + 'px'; cur.style.top = cy + 'px';
    const clk = [t0 + .2, clickAt].some(c => t >= c && t < c + .15); cur.style.transform = clk ? 'scale(.8)' : '';
  });
  return n;
}
