import re
W=[]  # (t,word)
L=[l.strip() for l in open('ep45raw.txt') if l.startswith('[')]
P=[]
for l in L:
    m=re.match(r'\[(\d+):(\d+)(?:–(\d+):(\d+))?\]\s*(.*)',l)
    a=int(m[1])*60+int(m[2]); b=int(m[3])*60+int(m[4]) if m[3] else None
    P.append([a,b,m[5]])
for i,(a,b,t) in enumerate(P):
    nxt=P[i+1][0] if i+1<len(P) else 580.8
    e=b if b else min(nxt,a+1.3)
    ws=t.split()
    for k,w in enumerate(ws): W.append((a+(e-a)*k/len(ws), a+(e-a)*(k+1)/len(ws), w+('§' if b and k==len(ws)-1 else '')))
out=[];cur=[]
for s,e,w in W:
    if cur and s-cur[-1][1]>2.5: out.append(cur);cur=[]
    brk=w.endswith('§');w=w.rstrip('§')
    cur.append((s,e,w))
    if brk or re.search(r'[.?!]["”]?$',w) or (len(cur)>=16 and w.endswith(',')): out.append(cur);cur=[]
if cur: out.append(cur)
f=lambda x:f'{int(x//60):02d}:{x%60:05.2f}'
with open('ep45Alquran.txt','w') as o:
    for c in out: o.write(f'[{f(c[0][0])}–{f(c[-1][1])}] '+' '.join(w for _,_,w in c)+'\n')
