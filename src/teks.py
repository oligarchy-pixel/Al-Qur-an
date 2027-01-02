"""Tukar pengekodan teks quran.com kepada gaya mushaf Madinah (KFGQPC), lalu sahkan dengan data/quran_ms.json.  python3 src/teks.py 2"""
import json,sys,os,re,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));N=int(sys.argv[1]);f=f'{R}/build/{N:03d}/kata.json'
M=[('\u064b\u06ed','\u08f0'),('\u064c\u06ed','\u08f1'),('\u064d\u06e2','\u08f2'),('\u064b\u06e2','\u064e\u06e2'),('\u064c\u06e2','\u064f\u06e2'),('\u064d\u06ed','\u0650\u06ed'),('\u0652','\u06e1')]
def fix(w):
    w=re.sub('([\u064b\u064c\u064d])(\u0651)',r'\2\1',w)
    for a,b in M: w=w.replace(a,b)
    return re.sub(r'(?<=\S) (?=[\u06d6-\u06dc])','',w)
k=json.load(open(f));k={v:[fix(w) for w in ws] for v,ws in k.items()};json.dump(k,open(f,'w'),ensure_ascii=False)
A={str(a['no']):a['arab'] for a in json.load(open(R+'/data/quran_ms.json'))[N-1]['ayat']}
T='\u064b\u064c\u064d\u08f0\u08f1\u08f2\u064e\u064f\u0650\u0651\u06e1\u06e2\u06ed';C=lambda s:collections.Counter(c for c in s if c in T)
def rasm(s): return re.sub('[^\u0628-\u063a\u0641-\u0648]','',s.replace('\u0626','ي'))
bt=[v for v in A if any(C(' '.join(k[v]))[c]!=C(A[v])[c] for c in '\u064b\u064c\u064d\u08f0\u08f1\u08f2\u0651')]
br=[v for v in A if rasm(' '.join(k[v]))!=rasm(A[v])]
print('beda tanwin/syaddah:',len(bt),bt[:12]);print('beda huruf:',len(br),br[:12])
for v in (bt[:3]+br[:4]): print(v,C(' '.join(k[v]))-C(A[v]),C(A[v])-C(' '.join(k[v])),'\n ',' '.join(k[v])[:160],'\n ',A[v][:160])
