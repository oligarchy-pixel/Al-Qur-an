#!/usr/bin/env python3
"""Render satu episod: python3 render.py 1 [--cek 1.5,6,12]"""
import json,sys,os,subprocess,urllib.request
R=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);K=f'{N:03d}';B=f'{R}/build/{K}';os.makedirs(B,exist_ok=True);os.makedirs(f'{R}/output',exist_ok=True)
ep=json.load(open(f'{R}/episodes/{K}.json'));S=json.load(open(f'{R}/data/quran_ms.json'))[N-1]
sf=f'{B}/segments.json'
if not os.path.exists(sf):
    u=f'https://api.quran.com/api/v4/recitations/7/by_chapter/{N}?fields=segments&per_page=300'
    open(sf,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'})).read())
seg={int(a['verse_key'].split(':')[1]):a['segments'] for a in json.load(open(sf))['audio_files']}
start,dur,t={},{},ep['intro']
for v in dict.fromkeys(f['ayat'] for f in ep['frasa']):
    m=f'{B}/a{v}.mp3'
    if not os.path.exists(m): subprocess.run(['curl','-sf','-o',m,f'https://everyayah.com/data/Alafasy_128kbps/{N:03d}{v:03d}.mp3'],check=True)
    dur[v]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',m]));start[v]=t;t+=dur[v]+ep['jeda']
t1=t-ep['jeda'];total=t1+ep['outro'];fr=[]
for f in ep['frasa']:
    v=f['ayat'];w=S['ayat'][v-1]['arab'].split();a,b=f['kata'];g={x[1]:x for x in seg[v]}
    assert len(w)==len(seg[v]),(v,len(w),len(seg[v]))
    ws=[{'t':w[i-1],'s':start[v]+g[i][2]/1000,'e':start[v]+g[i][3]/1000} for i in range(a,b+1)]
    fr.append({**f,'words':ws,'in':ws[0]['s']-(.3 if a==1 else .12),'last':b==len(w),'end':start[v]+dur[v]+.45})
for i,f in enumerate(fr): f['out']=f['end'] if f['last'] else fr[i+1]['in']
sc=[]
for i,f in enumerate(fr):
    s=0 if i==0 else (fr[i-1]['out']+f['in'])/2
    if sc: sc[-1]['end']=s
    if not sc or sc[-1]['id']!=f['adegan']: sc.append({'id':f['adegan'],'start':s})
sc[-1]['end']=t1+.5;sc.append({'id':ep.get('adegan_penutup','taman'),'start':t1+.5,'end':total})
tl={**ep,'arab':S['nama_arab'] and ep.get('arab',ep['label'].split()[1]),'frasa':fr,'scenes':sc,'t0':ep['intro'],'t1':t1,'total':total}
json.dump(tl,open(f'{B}/timeline.json','w'),ensure_ascii=False)
cek=sys.argv[3] if '--cek' in sys.argv else ''
subprocess.run(['node',f'{R}/src/render.js',B,cek],check=True)
if cek: sys.exit()
inp,fl=[],[]
for i,(v,s) in enumerate(start.items()): inp+=['-i',f'{B}/a{v}.mp3'];fl.append(f'[{i}]aresample=48000,aformat=channel_layouts=stereo,adelay={int(s*1000)}:all=1[x{i}]')
n=len(start);fl.append(''.join(f'[x{i}]' for i in range(n))+f'amix={n}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur={total}[a]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[a]','-t',str(total),f'{B}/audio.wav'],check=True)
base=f"{R}/output/EP{K}_{ep['judul']}"
open(f'{B}/list.txt','w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(4)))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',f'{B}/list.txt','-i',f'{B}/audio.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',base+'.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}/audio.wav','-b:a','192k',base+'.mp3'],check=True);print(base)
