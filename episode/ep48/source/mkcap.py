import re,json
lat=lambda s: len(re.findall(r'[A-Za-z]',s))>=5
L=[]
for ln in open('ep48Alquran.txt'):
  m=re.match(r'\[(\d+):(\d+\.\d+)–(\d+):(\d+\.\d+)\]\s*(.*)',ln.strip())
  if not m: continue
  a=int(m[1])*60+float(m[2]); b=int(m[3])*60+float(m[4]); t=m[5]
  if len(re.findall(r'[A-Za-z]',re.sub(r'⟦[^⟧]*⟧','',t)))<5: continue
  t=re.sub(r'\s*⟦[^⟧]*⟧','',t).replace('،',',');t=t.replace('"وَيْلَكُمْ"','“wailakum”,');t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+"','',t);t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+$','',t).replace("Mi'raj",'Mi‘raj')
  def A(p): return ''.join(re.escape(c)+'[\u064B-\u0652\u0670]*' if c!=' ' else '\\s+' for c in p)
  for p,r in [('وَآيَاتُهَا',''),('خمس وثلاثون ومئة',''),('بسم الله الرحمن الرحيم','Bismillahirrahmanirrahim'),('يَا رَجُلُ','“ya rajul”'),('سُبْحَانَ اللَّهِ الْعَظِيمِ وَبِحَمْدِهِ','“Subhanallahil ‘azhim wa bihamdih”'),('سورة طه','Surah Thaha'),('طه','Thaha'),('ويس','dan Yasin'),('سورة الدخان','Surah ad-Dukhan'),('ابن عباس رضي الله عنه','Ibnu ‘Abbas RA'),('ابن عباس','Ibnu ‘Abbas'),('قريش','Quraisy'),('أبو جهل','Abu Jahal'),('قارون','Qarun'),('محمد','Muhammad'),('الإمام الفخر الرازي','Imam Fakhruddin ar-Razi'),('تفسير هذه الآية','Tafsir ayat ini'),('وَيْلَكُمْ','“wailakum”'),('الميزان','mizan'),('يوم الحساب','hari hisab'),('الصراط المستقيم','shirathal mustaqim'),('يا Baginda','Ya Baginda'),('أصحاب الكهف','Ash-habul Kahfi'),('فتنة الدجال','fitnah Dajjal'),('الكهف','Al-Kahfi'),('الاستقامة','istiqamah'),('يس','Yasin'),('الملك, تبارك','Al-Mulk (Tabarak)'),('الم السجدة','Alif Lam Mim As-Sajdah'),('الواقعة','Al-Waqi‘ah'),('قطمير','Qithmir'),('القرطبي','Imam al-Qurthubi'),('هو الشرك الأكبر, الشرك','syirik akbar, syirik'),('الشرك المتوسط, الشرك','syirik mutawassith, syirik'),('الرياء, الشرك','riya’, syirik'),('الشرك','syirik'),('الرياء','riya’'),('سهل','Sahl'),('عبد الله التستري','‘Abdullah at-Tustari'),('الإمام الغزالي','Imam al-Ghazali'),('حب المدح','hubbul madh'),('خوف المذمة','khauful madzammah'),('طمع فيما في أيدي الناس','thama‘'),('فَلْيَعْمَلْ عَمَلًا صَالِحًا','“falya‘mal ‘amalan shalihan”'),('فليعمل عملا صالحا','“falya‘mal ‘amalan shalihan”'),('اللهم إني أعوذ بك','Allahumma inni a‘udzu bika'),('أن أشرك بك','an usyrika bika'),('وأستغفرك لما لا أعلم','wa astaghfiruka lima la a‘lam'),('الحمد لله','Alhamdulillah'),('(مكية)',''),('الإمام محمد بن إدريس الشافعي','Imam Muhammad bin Idris asy-Syafi‘i'),('الإمام الشافعي','Imam asy-Syafi‘i'),('الإمام أبو حنيفة','Imam Abu Hanifah'),('الشافعي','asy-Syafi‘i'),('رضي الله عنه','RA'),('القرآن الكريم','Al-Qur’an al-Karim'),('مكة المكرمة','Makkah al-Mukarramah'),('البيت المعمور','Baitul Ma‘mur'),('سدرة المنتهى','Sidratul Muntaha'),('أصلي لله تعالى','Ushalli lillahi ta‘ala'),('أستغفر الله العظيم','Astaghfirullahal ‘azhim'),('أستغفر الله','Astaghfirullah'),('أصلي','ushalli'),('يا جبريل','Ya Jibril'),('جبريل','Jibril'),('يا رسول الله','Ya Rasulullah'),('فاطمة','Fatimah'),('الإسراء','Al-Isra’'),('مكة','Makkah'),('المدينة','Madinah'),('فلسطين','Palestina'),('القنوت','qunut'),('الخنزير','babi'),('الحمار','keledai'),('النميمة','namimah'),('نبي','Nabi'),('(حياة الحيوان الكبرى)',''),('صلى الله عليه وسلم','ﷺ'),('عليهم السلام','AS'),('إن شاء الله','insya Allah'),('القرآن','Al-Qur’an'),('الرعد','Ar-Ra‘d'),('سبحانه وتعالى','ﷻ'),('رسول الله','Rasulullah'),('مكية','Makkiyyah'),('عبد الله بن عمر','‘Abdullah bin ‘Umar'),('الصراط المستقيم','shirath'),('قبلية','qabliyah'),('بعدية','ba‘diyah'),('أصحاب الحجر','Ash-habul Hijr'),('الوقار','al-waqar'),('يا الله','ya Allah'),('عليه السلام','AS'),('اتحاد','ittihad'),('طاعة الأمر','tha‘atul amr'),('ذو شجاعة','dzu syaja‘ah'),('لا إله إلا الله','La ilaha illallah'),('المؤمن كالنحلة','“al-mu’minu kan-nahlah”'),('يا','Wahai'),('الله','Allah')]: t=re.sub(A(p),r,t)
  t=t.replace('Rasulullah ﷺ','Rasulullah ﷺ').replace('. insya','. Insya').replace('"ya Allah','"Ya Allah').replace('Dan ayat-ayatnya,','Dan ayat-ayatnya').replace('insya Allah di lain','Insya Allah di lain')
  t=re.sub(r'\s*\([؀-ۿ ]+\)','',t); t=re.sub(r'[\u0600-\u06FF][\u0600-\u06FF\s،.]*','',t); t=re.sub(r'\s+([,.])',r'\1',re.sub(r'\s{2,}',' ',t)).strip(' ,.') + ('.' if t.rstrip().endswith('.') else ''); t=t.lstrip('—– ').strip()
  L.append([a,b,t.strip()])
NOLOW0=1
NOLOW=('Thaha','Yasin','Qarun','Abu Jahal','Ibnu','Quraisy','Muhammad','Tafsir','Surah','Sayyidah','Siti','Maryam','Nabi','Allahumma','Baitul','Jahannam','Ash-habul','Al-Kahfi','Daqyanus','Tarsus','Qithmir','Maksalmina','Sahl','Allahumma','Kahfi','Jibril','Fatimah','Fulan','Makkah','Madinah','Palestina','Baitul','Sidratul','Ushalli','Astaghfirullah','Rasul','Wahai','Madu','Tuhan','Lebah','Kitab','An-Nahl','Hayat','Ihsan','Adil','Ya','Zuhur','Petir','Takut','Madaniyah','Makkah','Yusuf','Ya‘qub','Ishaq','Ibrahim','Syekh','Kamaluddin','Bunyamin','Mesir','Arasy','Hud','Draw','Imam','Mekah','Nabi','Yunus','Ninawa','Allah','Rasulullah','Baginda','Imam','Al-','Surah','Anas','Tsa','Perang','Islam','Ya')
for i in range(1,len(L)):
  p,t=L[i-1][2],L[i][2]
  if t[:1].isupper() and not re.search(r'[.?!”"]$',p) and lat(p) and not t.startswith(NOLOW): L[i][2]=t[0].lower()+t[1:]
for i in range(len(L)):
  t=L[i][2].replace('Nabi ﷺ karena','Nabi ﷺ … karena').replace('artinya.','artinya…').replace("’'",'’').replace('di Palestina','… di Palestina').replace('suatu ketika Qarun','Suatu ketika Qarun').replace('siapa yang mengatakan “Sub','Siapa yang mengatakan “Sub')
  if t[:1].islower() and (i==0 or re.search(r'[.?!”"]$',L[i-1][2]) or not lat(L[i-1][2])): t=t[0].upper()+t[1:]
  L[i][2]=t
M=[]
for a,b,t in L:
  if M and lat(t) and lat(M[-1][2]) and not re.search(r'[.?!”"]$',M[-1][2]) and b-M[-1][0]<9 and a-M[-1][1]<0.3:
    M[-1][1]=b; M[-1][2]+=' '+t
  else: M.append([a,b,t])
KW=['Thaha','Yasin','syurga','Ibnu ‘Abbas','celaka','peringatan','Abu Jahal','memandang','Imam Fakhruddin ar-Razi','Qarun','wailakum','hasad','harta','ilmu','riba','rugi','rumah','pohon kurma','lebih baik','kekal','janji']
out=[]
for a,b,t in M:
  if not lat(t): continue
  words=t.split(); chunks=[];cur=''
  for w in words:
    if len(cur)+len(w)+1>78 and cur: chunks.append(cur);cur=w
    else: cur=(cur+' '+w).strip()
  chunks.append(cur)
  if len(chunks)>1 and len(chunks[-1])<14: x=chunks.pop(); chunks[-1]+=' '+x
  tot=sum(len(c) for c in chunks); s=a
  for c in chunks:
    d=(b-a)*len(c)/tot; lc=c.lower()
    for k in KW:
      mm=re.search(r'\b'+re.escape(k.lower())+r'\b',lc);i=mm.start() if mm else -1
      if i>=0: c=c[:i]+'['+c[i:i+len(k)]+']'+c[i+len(k):];break
    out.append([round(s,2),round(s+d,2),c]); s+=d
open('cap48.js','w').write('const CAP48='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(out)); [print(o) for o in out[4:12]]
