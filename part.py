#!/usr/bin/env python3
"""python3 part.py <surah> <part|semua|a-b> [--cek t1,t2] [--siap]   (--siap: timeline + cover + caption sahaja)"""
import json,sys,os,subprocess,re
R=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);K=f'{N:03d}';B=f'{R}/build/{K}'
opt=lambda k:sys.argv[sys.argv.index(k)+1] if k in sys.argv else ''
L=[l for l in open(f'{R}/surah/{K}.txt').read().splitlines() if l and l[0]!='#'];nama,arab,arti,tag=L[0].split('|');P=[l.split('|') for l in L[1:]]
fr=json.load(open(f'{B}/frasa.json'));kt=json.load(open(f'{B}/kata.json'));D=json.load(open(f'{B}/dur.json'))
seg={a['verse_key'].split(':')[1]:{s[1]:s for s in a['segments'] if len(s)>3} for a in json.load(open(f'{B}/segments.json'))['audio_files']}
ang=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
def timeline(i):
    a,z,jud,tg,sl=P[i-1];a,z=int(a),int(z);t=2.6;F=[];aud=[];st={}
    if i==1 and N not in (1,9):
        aud.append((f'{R}/build/001/a1.mp3',t));g=[(60,610),(620,1310),(1320,2450),(2460,5970)]
        F.append({'ayat':0,'melayu':'Dengan nama Allah, Yang Maha Pemurah, lagi Maha Mengasihani','words':[{'t':w,'s':t+x/1000,'e':t+y/1000} for w,(x,y) in zip('بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ'.split(),g)],'in':t-.2,'end':t+6.3});t+=6.5
    for v in range(a,z+1):
        aud.append((f'{B}/a{v}.mp3',t));st[v]=t;W=kt[str(v)];s=seg[str(v)];last=0
        for n in range(1,len(W)+1):
            if n not in s: q=s.get(n-1,[0,0,0,0])[3];s[n]=[0,n,q-200 if q>200 else q,q]
        for k,(x,y,m) in enumerate(fr[str(v)]):
            ws=[{'t':W[n-1],'s':t+s[n][2]/1000,'e':t+s[n][3]/1000} for n in range(x,y+1)]
            F.append({'ayat':v,'melayu':m.strip(),'words':ws,'in':max(t-.05 if k==0 else 0,ws[0]['s']-.12),'end':t+D[str(v)]+.04})
        t+=D[str(v)]+.1
    for j,f in enumerate(F): f['out']=F[j+1]['in'] if j+1<len(F) else f['end']
    for f in F: f['label']=f'سورة {arab}' + (f' ﴿{ang(f["ayat"])}﴾' if f['ayat'] else '')
    t1=t;tot=t1+2.9;sc=[];cnt={}
    for j,x in enumerate(sl.split(';')):
        q,ad,lb=x.split(':',2);v,_,d=q.partition('.');v=int(v);s=0 if j==0 else st[v]+(float('0.'+d)*D[str(v)] if d else 0)
        if d: s=min((f['in'] for f in F),key=lambda u:abs(u-s))
        if sc: sc[-1]['end']=s
        sc.append({'id':ad,'start':s,'label':lb,'ayat':v,'v':(i+j)%2,'flip':j%2==1 and ad not in('hilal',)})
    sc[-1]['end']=tot
    assert all(s['end']-s['start']>2 for s in sc),[(s['label'],s['start'],s['end']) for s in sc]
    tl={'surah':nama,'arab':arab,'judul':jud,'part':i,'parts':len(P),'ayat':f'{a}' if a==z else f'{a}–{z}','frasa':F,'scenes':sc,'t0':2.6,'t1':t1,'total':tot,'gaya':i%8,
        'next':P[i][2] if i<len(P) else None,'audio':aud}
    return tl,tg
def caption(tl,tg):
    i=tl['part'];ay=tl['ayat'];mn=[s['label'] for s in tl['scenes']]
    nx=f"Bahagian seterusnya: {tl['next']}." if tl['next'] else f"Alhamdulillah, tamat Surah {nama}."
    aj=['Simpan video ini untuk diulang dengar, dan kongsikan kepada yang tersayang.','Kongsikan kepada keluarga dan sahabat, moga menjadi pahala yang berpanjangan.','Ikut siri ini supaya anda tidak terlepas bahagian seterusnya.','Tulis "Aamiin" di ruangan komen dan kongsikan kebaikan ini.'][i%4]
    return f"""{tl['judul'].upper()}
Surah {nama} | Bahagian {i}/{tl['parts']} | Ayat {ay}

Dalam bahagian ini:
"""+'\n'.join('• '+m for m in dict.fromkeys(mn))+f"""

Bacaan: Syeikh Mishary Rashid Alafasy
Terjemahan: Abdullah Muhammad Basmeih

{aj}
{nx}

{tag} {tg} #AlQuran #Quran #TilawahQuran #BacaanQuran #TerjemahanQuran #MisharyRashidAlafasy #AnimasiIslam #KisahQuran #DakwahIslam #ReelsIslam
"""
S=sys.argv[2];ids=range(1,len(P)+1) if S=='semua' else range(int(S.split('-')[0]),int(S.split('-')[-1])+1)
O=f'{R}/output/{K}_{nama}'
for i in ids:
    tl,tg=timeline(i);d=f'{B}/p{i:02d}';os.makedirs(d,exist_ok=True);slug=f"{i:02d}_"+re.sub(r'[^A-Za-z0-9]+','-',tl['judul']);o=f'{O}/{slug}';os.makedirs(o,exist_ok=True)
    json.dump(tl,open(d+'/timeline.json','w'),ensure_ascii=False)
    open(o+'/caption.txt','w').write(re.sub(r'(#\w+)(?=.*\b\1\b)','\\1',caption(tl,tg)))
    if opt('--cek'): subprocess.run(['node',R+'/src/render.js',d,opt('--cek')],check=True);continue
    if '--siap' in sys.argv: print(i,slug,round(tl['total'],1));assert tl['total']<=170.5;continue
    mp4=f'{o}/video.mp4'
    if os.path.exists(mp4): continue
    inp,fl=[],[];n=len(tl['audio'])
    for j,(f,s) in enumerate(tl['audio']): inp+=['-i',f];fl.append(f'[{j}]aresample=48000,aformat=channel_layouts=stereo,adelay={int(s*1000)}:all=1[x{j}]')
    fl.append(''.join(f'[x{j}]' for j in range(n))+f'amix={n}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur={tl["total"]}[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[a]','-t',str(tl['total']),d+'/audio.wav'],check=True)
    subprocess.run(['node',R+'/src/render.js',d],check=True,stdout=subprocess.DEVNULL)
    open(d+'/list.txt','w').write(''.join(f"file 'part{j}.mp4'\n" for j in range(4)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',d+'/list.txt','-i',d+'/audio.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',d+'/siap.mp4'],check=True)
    os.replace(d+'/siap.mp4',mp4)
    for j in range(4): os.remove(f'{d}/part{j}.mp4')
    os.remove(d+'/audio.wav');print('SIAP',i,round(tl['total'],1),os.path.getsize(mp4)//1048576,'MB',flush=True)
