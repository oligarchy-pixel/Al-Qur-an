import re
# transkrip per kata: [hh:mm:ss] teks → gabungkan menjadi kalimat; akhir = awal kalimat berikutnya
W=[]
for ln in open('ep52_src.txt'):
  m=re.match(r'\[(\d+):(\d+):(\d+)\]\s*(.*)',ln.strip())
  if m: W.append([int(m[1])*3600+int(m[2])*60+int(m[3]),m[4]])
FIX=[('"Az-Zaniatu,"','“Az-zaniyatu,”'),('"Waz-Zani,"','“waz-zani,”'),('"Faqtuluh,"','“faqtuluh,”'),('Ib\'aduhum','')]
S=[];cur=None
for t,x in W:
  for a,b in FIX: x=x.replace(a,b)
  x=re.sub(r'\s*⟦[^⟧]*⟧','…',x).strip()
  if x.startswith('…'):
    if cur is not None and not cur[1].rstrip().endswith('…'): cur[1]+=' …'
    if cur is not None: S.append(cur);cur=None
    x=x.lstrip('… ').strip()
  if x in ('Wujuh','laha.'): continue
  if not x: continue
  assert '⟦' not in x,x
  if cur is None: cur=[t,x]
  else: cur[1]+=' '+x
  if re.search(r'[.?!]["”]?$|،$',x.strip()) or re.search(r'[.?!]["”]?\s',x):
    # pecah bila ada titik di tengah: sisa setelah titik terakhir jadi awal kalimat baru
    parts=re.split(r'(?<=[.?!])\s+(?=[A-Za-z\u0600-\u06FF“"])',cur[1])
    if len(parts)>1 and not re.search(r'[.?!]["”]?$|،$',parts[-1].strip()):
      S.append([cur[0],' '.join(parts[:-1])]);cur=[t,parts[-1]]
    else: S.append(cur);cur=None
if cur: S.append(cur)
M=[]
for a,x in S:
  if M and len(x.split())<=2 and not re.search(r'[A-Za-z]{3}',x) and x.strip()!='…': M[-1][1]+=' '+x
  elif M and a<=M[-1][0]: M[-1][1]+=' '+x
  else: M.append([a,x])
S=M
FIX2=[('"Wala Taqrabuz Zina Innahu Kana Fahishatan وَ Sa\'a Sabila."','“Wala taqrabuz zina, innahu kana fahisyatan wa sa’a sabila.”'),('"Man Zana Biumra\'atin Kanat Mutazawwijatan Kana Alaiha وَ عَلَيْهِ Fil Qabri Nafsan Azabiha Bil Ummah."','“Man zana bimra’atin kanat mutazawwijatan kana ‘alaiha wa ‘alaihi fil qabri nishfu ‘adzabi hadzihil ummah.”'),('Ya ayyuhalladzina amanu qu anfusakum وَ ahlikum nara.','“Ya ayyuhalladzina amanu qu anfusakum wa ahlikum nara.”'),('Iffatul walidain.','')]
out=[]
for i,(a,x) in enumerate(S):
  e=S[i+1][0] if i+1<len(S) else a+4
  if e-a<1: e=a+1
  x=re.sub(r'\s+',' ',x).strip().rstrip('،').strip()
  for p,q in FIX2: x=x.replace(p,q)
  x=re.sub(r'…(\s*…)+','…',x)
  out.append(f'[{a//60:02d}:{a%60:05.2f}–{e//60:02d}:{e%60:05.2f}] {x}')
open('ep52Alquran.txt','w').write('\n'.join(out)+'\n');print(len(out))
