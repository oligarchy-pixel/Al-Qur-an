import re
R=[]
for ln in open('ep47raw.txt'):
  m=re.match(r'\[(\d+):(\d+)–(\d+):(\d+)\]\s*(.*)',ln.strip())
  if m: R.append([int(m[1])*60+int(m[2]),int(m[3])*60+int(m[4]),m[5]])
FIX=[('ayat, sembilan puluh','Sembilan puluh'),('⟦kurang pasti: terdengar “terporak handak” (mungkin “terpaut hendak”)⟧','…')]
out=[]
for i,(a,b,t) in enumerate(R):
  for x,y in FIX: t=t.replace(x,y)
  t=re.sub(r'⟦kurang pasti: frasa[^⟧]*⟧,?\s*','',t)
  nb=R[i+1][0] if i+1<len(R) else b
  e=min(b,nb) if nb>a else b
  if e-a<1: e=a+1
  out.append(f'[{a//60:02d}:{a%60:05.2f}–{int(e)//60:02d}:{e%60:05.2f}] {t}')
open('ep47Alquran.txt','w').write('\n'.join(out)+'\n')
print(len(out))
