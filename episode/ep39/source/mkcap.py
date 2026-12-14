import re,json
lat=lambda s: len(re.findall(r'[A-Za-z]',s))>=5
L=[]
for ln in open('ep39Alquran.txt'):
  m=re.match(r'\[(\d+):(\d+\.\d+)–(\d+):(\d+\.\d+)\]\s*(.*)',ln.strip())
  if not m: continue
  a=int(m[1])*60+float(m[2]); b=int(m[3])*60+float(m[4]); t=m[5]
  def A(p): return ''.join(re.escape(c)+'[\u064B-\u0652\u0670]*' if c!=' ' else '\\s+' for c in p)
  for p,r in [('صلى الله عليه وسلم','ﷺ'),('سبحانه وتعالى','ﷻ'),('رسول الله','Rasulullah'),('مكية','Makkiyyah'),('يا الله','ya Allah'),('عليه السلام','AS')]: t=re.sub(A(p),r,t)
  t=t.replace('Rasulullah ﷺ','Rasulullah ﷺ')
  t=re.sub(r'\s*\([؀-ۿ ]+\)','',t); t=re.sub(r'\s*⟦kurang pasti:[^⟧]*⟧','',t)
  L.append([a,b,t.strip()])
NOLOW0=1
NOLOW=('Hud','Draw','Imam','Mekah','Nabi','Yunus','Ninawa','Allah','Rasulullah','Baginda','Imam','Al-','Surah','Anas','Tsa','Perang','Islam','Ya')
for i in range(1,len(L)):
  p,t=L[i-1][2],L[i][2]
  if t[:1].isupper() and not re.search(r'[.?!”"]$',p) and lat(p) and not t.startswith(NOLOW): L[i][2]=t[0].lower()+t[1:]
M=[]
for a,b,t in L:
  if M and lat(t) and lat(M[-1][2]) and not re.search(r'[.?!”"]$',M[-1][2]) and b-M[-1][0]<9:
    M[-1][1]=b; M[-1][2]+=' '+t
  else: M.append([a,b,t])
KW=['riya','ikhlas','berhala','azab','angin','raksasa','munafik','dosa besar','neraka','ridha','syurga','silaturahim','arak','kezaliman','paling kuat','dakwah','harta rampasan','dunia','manusia','sutera','ilmu','menipu','ejekan','solat','sedekah']
out=[]
for a,b,t in M:
  if not lat(t): continue
  words=t.split(); chunks=[];cur=''
  for w in words:
    if len(cur)+len(w)+1>78 and cur: chunks.append(cur);cur=w
    else: cur=(cur+' '+w).strip()
  chunks.append(cur)
  tot=sum(len(c) for c in chunks); s=a
  for c in chunks:
    d=(b-a)*len(c)/tot; lc=c.lower()
    for k in KW:
      mm=re.search(r'\b'+re.escape(k.lower())+r'\b',lc);i=mm.start() if mm else -1
      if i>=0: c=c[:i]+'['+c[i:i+len(k)]+']'+c[i+len(k):];break
    out.append([round(s,2),round(s+d,2),c]); s+=d
open('cap39.js','w').write('const CAP39='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(out)); [print(o) for o in out[4:12]]
