#!/usr/bin/env python3
"""Bina halaman galeri: build/web/index.html (+ cover HD c00..c51.jpg). URL video dibaca dari web/urls.json {"00": "/_blob/.."}"""
import json,os,re,glob,shutil,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));W=R+'/build/web'
url=json.load(open(R+'/web/urls.json')) if os.path.exists(R+'/web/urls.json') else {}
cap1="""SURAH AL-FATIHAH
Episod 1 | Surah Al-Fatihah | Ayat 1–7

Tujuh ayat yang kita baca setiap hari dalam solat. Sudahkah kita memahami maknanya?

Bacaan: Syeikh Mishary Rashid Alafasy
Terjemahan: Abdullah Muhammad Basmeih

Simpan video ini untuk diulang dengar, dan kongsikan kepada yang tersayang.
Bahagian seterusnya: Surah Al-Baqarah.

#SurahAlFatihah #AlFatihah #AlQuran #Quran #TilawahQuran #BacaanQuran #TerjemahanQuran #MisharyRashidAlafasy #AnimasiIslam #DakwahIslam #ReelsIslam
"""
D=[{'k':'00','s':'Al-Fatihah','p':0,'j':'Surah Al-Fatihah','a':'1–7','f':'Al-Fatihah','c':cap1}]
for d in sorted(glob.glob(R+'/output/002_Al-Baqarah/*/')):
    n=os.path.basename(d[:-1]);k=n[:2];t=json.load(open(f'{R}/build/002/p{k}/timeline.json'))
    D.append({'k':k,'s':'Al-Baqarah','p':int(k),'j':t['judul'],'a':t['ayat'],'f':'Al-Baqarah_'+n,'c':open(d+'caption.txt').read(),'t':[s['label'] for s in t['scenes']]})
    shutil.copy(d+'cover.jpg',f'{W}/c{k}.jpg')
for x in D:
    v=f'{W}/v{x["k"]}.mp4'
    if os.path.exists(v): x['d']=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v])));x['m']=round(os.path.getsize(v)/1e6)
    x['u']=url.get(x['k'],'')
h=open(R+'/web/index.html').read().replace('/*DATA*/[]',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
open(W+'/index.html','w').write(h);print(len(D),'video;',sum(bool(x['u']) for x in D),'url;',len(h)//1024,'KB')
