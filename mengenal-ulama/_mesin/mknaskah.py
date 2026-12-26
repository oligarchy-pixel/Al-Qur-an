# python3 mknaskah.py <nombor episod> <folder keluaran>  — menjana NASKAH.md daripada eps/epNN.json
import json,sys,os
n=int(sys.argv[1]);d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'eps/ep{n:02d}.json')))
L=[]
L.append(f"# Mengenal Ulama Dunia — Episod {n:02d}: {d['name']['t1']}{d['name']['t2']} {d.get('cover',{}).get('doa','rahimahullah')}\n")
L.append(f"**Durasi:** 2 minit (120 saat) · **Format:** 9:16 · **Bahasa:** Melayu Malaysia · **Jumlah kata narasi:** ±{sum(len(x[2].split()) for x in d['narr'])}\n")
L.append("## Cara merakam\n\n- Baca dengan **laju yang sederhana tetapi bertenaga**; naskah ini padat, jadi elakkan jeda panjang.\n- Pada pembukaan, **berhenti sejenak selepas zikir** supaya penonton sempat mengucapkannya.\n- Sebut **\""+d.get('cover',{}).get('doa','rahimahullah')+"\"** dengan jelas. Berhenti ±0,5 saat pada setiap tanda **/ /**.\n- Hantar rakaman, saya akan selaraskan animasi dengan suara tuan dan pastikan video tepat 2 minit.\n"+(f"- Sebutan: {d['pron']}\n" if d.get('pron') else '')+"\n---\n\n## Naskah narasi\n")
for i,(title,tm,txt) in enumerate(d['narr'],1):
    L.append(f"### {i}. {title} — {tm}\n> "+txt.replace('\n','\n> ')+" / /\n")
X=[o for o in d.get('overlays',[]) if o['type'] in ('era','sanad','fakta','ibrah')]
if X:
    L.append("---\n\n## Adegan sisipan (dipaparkan di atas peta)\n")
    for o in X:
        tm=f"{int(o['a']//60)}:{int(o['a']%60):02d}–{int(o['b']//60)}:{int(o['b']%60):02d}"
        if o['type']=='era': L.append(f"**Dunia pada zamannya** ({tm})\n\n"+'\n'.join(f"- **{r[0]}**: {r[1]}" for r in o['rows'])+"\n")
        elif o['type']=='sanad': L.append(f"**Salasilah ilmu** ({tm})\n\n- Guru: "+', '.join(x.replace('|',' — ') for x in o.get('guru',[]))+("\n- Murid: "+', '.join(x.replace('|',' — ') for x in o['murid']) if o.get('murid') else '')+"\n")
        elif o['type']=='fakta': L.append(f"**Tahukah tuan-tuan?** ({tm})\n\n> {o['text']}"+(f" ({o['src']})" if o.get('src') else '')+"\n")
        elif o['type']=='ibrah': L.append(f"**Ibrah untuk kita** ({tm})\n\n"+'\n'.join(f"{i}. {x}" for i,x in enumerate(o['items'],1))+"\n")
L.append("---\n\n## Biodata (yang dipaparkan dalam video)\n\n| | |\n|---|---|\n| Nama | "+d['fullname']+" |")
for k,v in d['bio']:
    if k!='Nama': L.append(f"| {k} | {v} |")
L.append("\n## Data dan rujukan\n")
for x in d['notes']: L.append(f"- {x}")
L.append("\n**Rujukan:** "+d['refs']+"\n")
L.append("**Tentang gambar tokoh:** tiada gambar sebenar beliau. Video menggunakan medalion kaligrafi nama beliau dan ilustrasi peta.\n")
L.append("**Area aman YouTube Shorts:** semua tulisan di atas ±1.400 px (daripada 1.920) dan berjarak dari tepi kanan.\n\n---\n\n## Kapsyen\n\n> "+d['caption'].replace('\n','\n> ')+"\n")
if d.get('klasik'):
    L.append("---\n\n## Judul dan kapsyen bahasa Melayu klasik\n\n**Judul:** "+d['klasik']['judul']+"\n\n```text\n"+d['klasik']['kapsyen']+"\n```\n")
os.makedirs(sys.argv[2],exist_ok=True)
open(os.path.join(sys.argv[2],'NASKAH.md'),'w').write('\n'.join(L))
