import re
R=[]
for ln in open('ep46raw.txt'):
  m=re.match(r'\[(\d+):(\d+)–(\d+):(\d+)\]\s*(.*)',ln.strip())
  if m: R.append([int(m[1])*60+int(m[2]),int(m[3])*60+int(m[4]),m[5]])
FIX=[('⟦kurang pasti: bertempat⟧','berlindung'),('⟦kurang pasti: Daqyanus (terdengar “Diki Qianus”)⟧','Daqyanus'),
('⟦kurang pasti: Maksalmina⟧, ⟦kurang pasti: Tamlikha⟧, ⟦kurang pasti: Martunis⟧, ⟦kurang pasti: Ninus⟧, ⟦kurang pasti: Juno⟧ ⟦kurang pasti: Anis⟧, ⟦kurang pasti: Sariulis⟧ dan ⟦kurang pasti: Falistatiulis⟧','Maksalmina, Tamlikha, dan seterusnya'),
('⟦kurang pasti: frasa “haji ayat”⟧ ini','ayat ini'),('⟦kurang pasti: terdengar “azab” (mungkin “ajaran”)⟧','ajaran'),('⟦Bacaan Surah Al-Kahfi ayat 110⟧ ','')]
out=[]
for i,(a,b,t) in enumerate(R):
  for x,y in FIX: t=t.replace(x,y)
  t=re.sub(r'⟦kurang pasti: frasa[^⟧]*⟧,?\s*','',t)
  nb=R[i+1][0] if i+1<len(R) else b
  e=min(b,nb) if nb>a else b
  if e-a<1: e=a+1
  out.append(f'[{a//60:02d}:{a%60:05.2f}–{int(e)//60:02d}:{e%60:05.2f}] {t}')
open('ep46Alquran.txt','w').write('\n'.join(out)+'\n')
print(len(out))
