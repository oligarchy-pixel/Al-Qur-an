# python3 mksfx.py <nombor episod> <fail keluaran.wav>  — efek bunyi (tiada muzik)
import json,sys,os,numpy as np,wave,scipy.signal as ss
n=int(sys.argv[1]);d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'eps/ep{n:02d}.json')))
sr=48000;T=120;N=sr*T;rng=np.random.default_rng(100+n);out=np.zeros((N,2));t=np.arange(N)/sr
w=ss.lfilter([1],[1,-0.995],rng.standard_normal(N));w=ss.sosfilt(ss.butter(2,[60,600],'bandpass',fs=sr,output='sos'),w)
bed=w/np.abs(w).max()*0.025*(0.6+0.4*np.sin(2*np.pi*t/11)*np.sin(2*np.pi*t/29))
out+=np.stack([bed,np.roll(bed,900)],1)*(np.clip(t/2,0,1)*np.clip((T-t)/1.5,0,1))[:,None]
def add(s,y):
    s=int(s*sr);m=min(len(y),N-s)
    if m<=0:return
    out[s:s+m]+=y[:m] if y.ndim==2 else np.stack([y[:m],y[:m]],1)
def whoosh(at,dur=1.2,g=0.17):
    m=int(dur*sr);x=rng.standard_normal(m);tt=np.linspace(0,1,m);y=np.zeros(m)
    for i in range(0,m,1024):
        f=300+2500*np.sin(np.pi*i/m);y[i:i+1024]=ss.sosfilt(ss.butter(2,[f*.6,f*1.4],'bandpass',fs=sr,output='sos'),x[i:i+1024])
    y=y/np.abs(y).max()*np.sin(np.pi*tt**.7)**2*g;pan=np.linspace(-.6,.6,m);add(at,np.stack([y*(1-pan)*.7,y*(1+pan)*.7],1))
def boom(at,g=0.32,f0=52):
    m=4*sr;tt=np.arange(m)/sr;add(at,np.sin(2*np.pi*f0*tt*(1+.3*np.exp(-tt*4)))*np.exp(-tt*1.2)*g)
def tap(at,g=0.2):
    m=int(.12*sr);tt=np.arange(m)/sr;add(at,(np.sin(2*np.pi*1800*tt)*.5+rng.standard_normal(m)*.3)*np.exp(-tt*60)*g)
def shimmer(at,g=0.045):
    m=3*sr;tt=np.arange(m)/sr;y=ss.sosfilt(ss.butter(2,[4000,9000],'bandpass',fs=sr,output='sos'),rng.standard_normal(m));y=y/np.abs(y).max()*np.sin(np.pi*tt/3)**2*g;add(at,np.stack([y,np.roll(y,400)],1))
def waves(a,b,g=0.06):
    m=int((b-a)*sr);tt=np.arange(m)/sr;x=ss.sosfilt(ss.butter(2,[150,1800],'bandpass',fs=sr,output='sos'),rng.standard_normal(m));x=x/np.abs(x).max()
    y=x*(0.55+0.45*np.sin(2*np.pi*tt/2.6))**2*np.clip(tt/0.8,0,1)*np.clip((b-a-tt)/0.8,0,1)*g;add(a,np.stack([y,np.roll(y,1200)],1))
boom(0.4,.22,60);boom(12.2,.3);boom(107,.36);boom(8.2,.2,46)
K=d['cams']
for a,b in zip(K,K[1:]):
    if a[0]>=11 and (abs(b[1]-a[1])+abs(b[2]-a[2])>1 or abs(np.log(b[3]/a[3]))>.4): whoosh(a[0]-.1)
for L in d['legs']:
    if L.get('sea'): waves(L['a'],L['b'])
for o in d.get('overlays',[]): shimmer(o['a'])
if d.get('v',1)>=2:
    for c in d['chapters']:
        for it in c['items']: tap(it[0],.07)
    for o in d.get('overlays',[]):
        g=o.get('gap',1.4 if o['type']=='era' else 1.3)
        if o['type']=='era': [tap(o['a']+.5+i*g,.09) for i in range(len(o['rows']))]
        elif o['type']=='ibrah': [tap(o['a']+.5+i*g,.09) for i in range(len(o['items']))]
        elif o['type']=='sanad':
            [tap(o['a']+.3+i*.4,.08) for i in range(len(o.get('guru',[])))];boom(o['a']+2,.12,70);[tap(o['a']+3.6+i*.4,.08) for i in range(len(o.get('murid',[])))]
        elif o['type']=='fakta': boom(o['a']+.2,.1,80)
for s in [10.5,57.5,114.5,115.4,116.3]: tap(s)
shimmer(117.4)
out=np.clip(out,-1,1)
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((out*32767).astype('<i2').tobytes())
