import re
R=[]
for ln in open('ep48raw.txt'):
  m=re.match(r'\[(\d+):(\d+)–(\d+):(\d+)\]\s*(.*)',ln.strip())
  if m: R.append([int(m[1])*60+int(m[2]),int(m[3])*60+int(m[4]),m[5]])
# gabungkan baris 00:58 (sambungan lafaz hadis yang kurang pasti) ke baris sebelumnya
for i in range(len(R)):
  if R[i][2].startswith('بِهِ فِي الْجَنَّةِ'):
    R[i-1][1]=R[i][1]; R[i]=None
R=[r for r in R if r]
FIX=[('mengabarkan kepada kita, "⟦kurang pasti: كُلُّ قُرْآنٍ يُدْعَى عَلَى أَهْلِ الْجَنَّةِ وَلَا يَقْرَؤُونَ مِنْهُ شَيْئًا إِلَّا طه ويس فَإِنَّهُمْ يَقْرَؤُونَ⟧','mengabarkan kepada kita, "…"'),
 ('⟦kurang pasti: terdengar “ditolak oleh الله سبحانه وتعالى menjadi penghuni syurganya الله”⟧','… menjadi penghuni syurganya الله'),
 ('⟦kurang pasti: “amalan dijauhkan daripada siksa kubur”⟧','…'),
 ('bangungkan','bangunkan')]
out=[]
for i,(a,b,t) in enumerate(R):
  for x,y in FIX: t=t.replace(x,y)
  t=re.sub(r'\s*⟦kurang pasti: frasa[^⟧]*⟧','',t)
  assert '⟦' not in t, t
  nb=R[i+1][0] if i+1<len(R) else b
  e=min(b,nb) if nb>a else b
  if e-a<1: e=a+1
  out.append(f'[{a//60:02d}:{a%60:05.2f}–{int(e)//60:02d}:{e%60:05.2f}] {t}')
open('ep48Alquran.txt','w').write('\n'.join(out)+'\n')
print(len(out))
