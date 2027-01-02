// Ep34 time-driven motion-graphics engine; source audio is kept intact in the assembly pipeline.
const S = document.getElementById('stage'), CAMEL = document.getElementById('cam');
const ITEMS = [], SFX = [], CUTS = [], PUNCH = [], LIGHT = [], CAMS = [];
const TOTAL = 595.121633;
let SC = null;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const sfx = (t, type, g = 1) => SFX.push({ t: +t.toFixed(3), type, g });
function scene(t0, t1, opt = {}) { SC = { t0, t1 }; CUTS.push({ t: t0, kind: opt.cut || 'none' }); if (opt.light) LIGHT.push([t0, t1]); if (opt.cut && opt.cut !== 'none') sfx(t0, opt.cut === 'hard' ? 'impact' : 'whoosh', .45); }
function node(html, css = '', cls = '') { const d = document.createElement('div'); d.className = 'ab ' + cls; d.style.cssText = css; d.innerHTML = html; d.style.display = 'none'; S.appendChild(d); return d; }
function item(t0, t1, n, fn) { ITEMS.push({ t0, t1: t1 ?? SC.t1, n, fn }); return n; }
function show(n, t0, kind = 'up', t1, dur = .45) { return item(t0, t1, n, (lt, t, it) => { const k = eo(lt / dur), out = clamp((it.t1 - t) / .25); let tr = ''; if (kind === 'up') tr = `translateY(${(1 - k) * 34}px)`; if (kind === 'scale') tr = `scale(${.94 + .06 * k})`; if (kind === 'left') tr = `translateX(${(1 - k) * -48}px)`; n.style.opacity = k * out; n.style.transform = tr + (n.dataset.rot ? ` rotate(${n.dataset.rot}deg)` : ''); }); }
function kin(n, text, t0, opt = {}) { const iv = opt.iv || .045, plain = text.replace(/[\[\]]/g, ''), dur = plain.length * iv; for (let i = 0; i < plain.length; i += 2) if (plain[i] !== ' ') sfx(t0 + i * iv, 'tick', .5); const segs = text.split(/(\[[^\]]+\])/).filter(Boolean); const build = c => { let out = '', idx = 0, m = 0; for (const s of segs) { const isM = s.startsWith('['), w = isM ? s.slice(1, -1) : s, part = w.slice(0, clamp(c - idx, 0, w.length)); if (isM) out += `<span class="mk" data-m="${m++}">${part}</span>`; else out += part; idx += w.length; } return out; }; const mt = opt.marks || []; item(t0, opt.t1, n, (lt, t, it) => { const c = Math.floor(lt / iv); n.innerHTML = build(c) + (lt < dur + .6 ? '<span class="cur"></span>' : ''); n.querySelectorAll('.mk').forEach((e, i) => { const tm = mt[i]; if (tm === undefined) return; const k = eo((t - tm) / .35); e.style.backgroundSize = `${k * 100}% 92%`; if (k > .5) e.classList.add('on'); }); n.style.opacity = clamp((it.t1 - t) / .25); }); mt.forEach(tm => sfx(tm, 'mark', .6)); return n; }
function arw(n, text, t0, dur, opt = {}) { if (typeof text === 'number') { opt = dur || {}; dur = t0; t0 = text; text = n.innerHTML; } const segs = text.split(/(\[[^\]]+\])/).filter(Boolean); let m = 0; n.innerHTML = segs.map(s => s.startsWith('[') ? `<span class="mk" data-m="${m++}" style="background-position:right 60%">${s.slice(1, -1)}</span>` : s).join(''); n.classList.add('ar'); const nw = text.replace(/[\[\]]/g, '').trim().split(/\s+/).length, mt = opt.marks || []; item(t0, opt.t1, n, (lt, t, it) => { const p = clamp(Math.floor(clamp(lt / dur) * nw + .999) / nw), sm = eo(lt / dur), pp = Math.min(p, sm + 1 / nw); n.style.clipPath = `inset(-20% 0 -20% ${(1 - pp) * 100}%)`; n.style.opacity = clamp((it.t1 - t) / .25); n.querySelectorAll('.mk').forEach((e, i) => { const tm = mt[i]; if (tm === undefined) return; const k = eo((t - tm) / .35); e.style.backgroundSize = `${k * 100}% 92%`; if (k > .5) e.classList.add('on'); }); }); return n; }
function svgDraw(svgHtml, css, t0, dur = 1.2, t1) { const n = node(svgHtml, css); const paths = () => n.querySelectorAll('[data-d]'); item(t0, t1, n, (lt, t, it) => { n.style.opacity = clamp(lt / .2) * clamp((it.t1 - t) / .25); paths().forEach(p => { const L = +p.dataset.d, del = +(p.dataset.del || 0), k = eio((lt - del) / dur); p.style.strokeDasharray = L; p.style.strokeDashoffset = L * (1 - k); }); }); return n; }
function stamp(text, css, t0, t1, col) { const n = node(`<div class="stamp" style="${col ? `border-color:${col};color:${col}` : ''}">${text}</div>`, css); return item(t0, t1, n, (lt, t, it) => { const k = eo(lt / .22); n.style.opacity = Math.min(1, lt / .08) * clamp((it.t1 - t) / .25); n.style.transform = `scale(${1.5 - .5 * k})`; }); }
function punch(t0, t1, ox, oy, k = 1.9) { PUNCH.push({ t0, t1, ox, oy, k }); }
const G = document.getElementById('glitch');
window.setTime = function (t) {
  for (const it of ITEMS) { const on = t >= it.t0 && t < it.t1; if (on) { it.n.style.display = ''; it.fn(t - it.t0, t, it); } else it.n.style.display = 'none'; }
  let sc = SC0(t), cx = 960, cy = 540, z = 1.018 + .022 * clamp((t - sc.t0) / Math.max(1, sc.t1 - sc.t0));
  for (const c of CAMS) { if (t >= c.k[0][0] && t < c.k[c.k.length - 1][0]) { let j = 0; while (j < c.k.length - 2 && t >= c.k[j + 1][0]) j++; const A = c.k[j], B = c.k[j + 1], u = eio((t - A[0]) / Math.max(.01, B[0] - A[0])); cx = A[1] + (B[1] - A[1]) * u; cy = A[2] + (B[2] - A[2]) * u; z = A[3] + (B[3] - A[3]) * u; } }
  const HUDK = Math.max(0, Math.min(1, 1 - (z - 1.02) / .14));
  for (const p of PUNCH) if (t >= p.t0 - .05 && t < p.t1 + .4) { const k = eio((t - p.t0) / .35) * (1 - eio((t - p.t1) / .4)); z = z + (p.k - z) * k; cx = 960 + (p.ox - 960) * k; cy = 540 + (p.oy - 540) * k; }
  const dx = Math.sin(t * .19) * 2.0, dy = Math.cos(t * .16) * 1.5, rot = Math.sin(t * .11) * .08;
  cx = 960 + (cx - 960) * .9; cy = 52 + cy * .9;
  CAMEL.style.transformOrigin = `${cx}px ${cy}px`; CAMEL.style.transform = `translate(${960 - cx + dx}px,${540 - cy + dy}px) scale(${z}) rotate(${rot}deg)`;
  document.getElementById('tc').textContent = `00:${String(Math.floor(t / 60)).padStart(2, '0')}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
  document.getElementById('prog').style.width = (t / TOTAL * 1920) + 'px';
  document.getElementById('hud').style.opacity = HUDK;
};
function SC0(t) { let s = { t0: 0, t1: TOTAL }; for (let i = 0; i < CUTS.length; i++) if (t >= CUTS[i].t) s = { t0: CUTS[i].t, t1: CUTS[i + 1] ? CUTS[i + 1].t : TOTAL }; return s; }
window.getSFX = () => SFX.filter(e => e.t < TOTAL - .3).sort((a, b) => a.t - b.t);
const Y = '#e9f23a';
function seg(text, t0, css = 'left:140px;top:380px;width:1640px', opt = {}) { return kin(node('', css + ';font-weight:800;font-size:' + (opt.size || 92) + 'px;line-height:1.05;letter-spacing:-.02em' + (opt.color ? ';color:' + opt.color : ''), 'dimmable'), text, t0, opt); }
function paper(t0, css, inner = '', t1) { const n = node(inner, css, 'paper dimmable'); show(n, t0, 'up', t1); return n; }
function label(text, t0, css, t1) { const n = node(text, css + ';font:600 24px "DejaVu Sans Mono";letter-spacing:.12em;color:#fff'); show(n, t0, 'fade', t1); return n; }
function chip(text, t0, css, t1, col) { const n = node(`<span class="chip" style="${col ? `border-color:${col};color:${col}` : ''}">${text}</span>`, css); show(n, t0, 'scale', t1); return n; }
function block(lbl, val, bg, fg, t0, css, t1) { const n = node(`<div class="blk" style="background:${bg};color:${fg}"><small>${lbl}</small><div>${val}</div></div>`, css); show(n, t0, 'up', t1); return n; }
function steps(list, t0, gap, css, t1) { const n = node('<div style="display:flex;align-items:center">' + list.map((s, i) => `<div class="step" data-i="${i}">${s}</div>${i < list.length - 1 ? '<div style="font:800 56px Inter;color:#e9f23a;margin:0 26px">→</div>' : ''}`).join('') + '</div>', css); item(t0, t1, n, (lt, t, it) => { n.style.opacity = clamp(lt / .3) * clamp((it.t1 - t) / .25); n.querySelectorAll('.step').forEach(e => { const i = +e.dataset.i, on = lt >= i * gap; e.style.borderColor = on ? Y : '#fff'; e.style.color = on ? '#000' : '#fff'; e.style.background = on ? Y : '#000'; }); }); return n; }
