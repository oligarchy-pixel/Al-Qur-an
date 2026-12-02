const fs=require('fs'), vm=require('vm'), path=require('path');
const root=__dirname;
const src=fs.readFileSync(path.join(root,'ep32.js'),'utf8');
const match=src.match(/const B=\[([\s\S]*?)\n\];/);
if(!match) throw new Error('Beat map B tidak ditemukan di ep32.js');
const beats=vm.runInNewContext('['+match[1]+']',{at:(m,s)=>m*60+s});
const codes=[...new Set(beats.map(x=>x.code))];
for(let i=1;i<beats.length;i++) if(Math.abs(beats[i].t-beats[i-1].z)>.002) throw new Error(`Celah/overlap di beat ${i+1}`);
const fmt=n=>{const m=Math.floor(n/60),s=(n-m*60).toFixed(1).padStart(4,'0');return `${String(m).padStart(2,'0')}:${s}`;};
const esc=s=>String(s||'').replace(/\|/g,'\\|').replace(/\n/g,' ');
const frameTimes=beats.map(b=>{
  const d=b.z-b.t; let t=b.t+Math.min(3.3,Math.max(.35,d*.52));
  if(b.mode==='verse') {
    const start=b.arAt??b.t+.35, dur=b.arDur??Math.min(6.5,d*.74);
    t=Math.min(b.z-.2,start+dur+.35);
  } else if(b.mode==='source') t=Math.min(b.z-.5,b.t+36);
  else if(b.mode==='intro') t=b.t+Math.min(5,d*.65);
  else if(b.mode==='outro') t=b.t+d*.65;
  return +t.toFixed(3);
});
fs.mkdirSync(path.join(root,'previews','frames'),{recursive:true});
fs.writeFileSync(path.join(root,'previews','preview_times.json'),JSON.stringify(frameTimes,null,2)+'\n');
const rows=beats.map((b,i)=>{
  let voice=[b.copy,b.sub].filter(Boolean);
  if(b.ar) voice.push(`عَرَبِيّ: ${b.ar}`);
  if(b.ar2) voice.push(`إِعَادَة: ${b.ar2}`);
  if(b.trans) voice.push(`Terjemah: ${b.trans}`);
  if(b.extra) voice.push(`Atribusi: ${b.extra}`);
  if(b.mode==='source') voice=['Tafsir al-Qurṭubī · hadis lima perkara gaib · larangan mendatangi peramal'];
  const visual=b.mode==='intro'?'Foto penyampai berjarak wajar; judul seri; daftar surah/ayat; garis waktu kuning.':b.mode==='outro'?'Foto penyampai + avatar bulat + @alurziyadahku; tahan pada ekor audio tanpa ujaran baru.':b.mode==='source'?'Satu tab “◆ pustaka kitab”; lima rak, empat hasil, rincian tujuh poin; tur kamera menyapu area data.':b.mode==='verse'?'Kartu krem untuk Arab yang jelas; teks bertanda tidak pasti tidak direkonstruksi.':`${b.shape||'grafik garis'} 2D; kartu/urutan ${Array.isArray(b.items)?b.items.join(' · '):''}.`;
  const image=`[Frame ${String(i+1).padStart(2,'0')}](previews/frames/f_${frameTimes[i].toFixed(2).padStart(7,'0')}.jpg)`;
  return `| ${String(i+1).padStart(2,'0')} | ${fmt(b.t)}–${fmt(b.z)} | ${esc(voice.join(' / '))} | \`${b.code}\` | ${esc(visual)} | ${image} |`;
}).join('\n');
const imgLinks=Array.from({length:Math.ceil(beats.length/12)},(_,i)=>`![Lembar storyboard Ep32 ${String(i+1).padStart(2,'0')}](previews/storyboard_ep32_sheet_${String(i+1).padStart(2,'0')}.png)`).join('\n\n');
const md=`# Storyboard Ep32 — Mengenal Al-Qur’an

## Spesifikasi produksi

- Audio sumber: \`ep32_Alquran.mp3\`, durasi **599,719184 detik**; audio dipertahankan utuh sampai ekor, tanpa menambah ujaran.
- Kanvas 1920×1080, 30 fps, H.264; latar hitam, teks putih, aksen kuning \`#e9f23a\`, kertas krem untuk kutipan.
- Satu tag kode visual aktif pada satu waktu. Rangkaian memakai **${codes.length} kode unik** dan **${beats.length} beat**; visual grafis 2D, tanpa noise/scanline/3D atau penggambaran individu.
- Foto penyampai hanya pada pembuka dan ekor penutup, ditampilkan berjarak wajar. Tidak ada gambaran Allah, Nabi, Maryam, sahabat, Hawariyyun, malaikat, anak, atau orang lain.
- Audio: suara asli dinormalisasi I=-15 / TP=-1.5; SFX ×1.6 dengan limiter; tanpa musik atau dengung.
- Sumber yang dibahas di video hanya satu tab berlabel **“◆ pustaka kitab”**. Nama perpustakaan dan derajat hadis tidak ditampilkan di layar.
- Tiga bagian Arab yang transkrip tandai tidak pasti tidak direka: sekitar 03:08,8–03:17,3, ujung pertanyaan 03:55–04:01,1, dan lanjutan doa Sya‘ban 09:33,2–09:43,3. Bagian jelas di sekitarnya ditampilkan dengan elipsis bila perlu.

## Beat map

| # | Waktu | Fokus ujaran / teks yang tampil | Kode | Rancangan visual | Pratinjau |
|---:|---|---|---|---|---|
${rows}

## Lembar storyboard

Setiap frame mewakili satu beat pada titik baca yang dipilih setelah animasi masuk. Frame sumber penuh ada di \`previews/frames/\` dan tertaut pada setiap baris beat.

${imgLinks}

## Catatan penyuntingan

Urutan scene mengikuti transkrip, bukan episode sebelumnya: QS Al-An‘ām 6:137, QS An-Naḥl 16:58–59, riwayat tentang mendidik anak perempuan, uraian tentang kejujuran dan penjagaan keluarga, QS Al-An‘ām 6:59, penjelasan al-Qurṭubī, hadis tentang peramal, dan doa penutup. Perbedaan redaksi atau penilaian sumber dipisahkan ke [dossier cek sumber](CEK_SUMBER_EP32.md); tidak mengoreksi ujaran di layar.
`;
fs.writeFileSync(path.join(root,'storyboard.md'),md);
console.log(JSON.stringify({beats:beats.length,codes:codes.length,frameTimes,storyboard:path.join(root,'storyboard.md')},null,2));
