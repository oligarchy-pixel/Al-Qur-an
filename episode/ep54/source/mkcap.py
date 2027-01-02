import re,json
lat=lambda s: len(re.findall(r'[A-Za-z]',s))>=5
L=[]
for ln in open('ep54Alquran.txt'):
  m=re.match(r'\[(\d+):(\d+\.\d+)–(\d+):(\d+\.\d+)\]\s*(.*)',ln.strip())
  if not m: continue
  a=int(m[1])*60+float(m[2]); b=int(m[3])*60+float(m[4]); t=m[5]
  if len(re.findall(r'[A-Za-z]',re.sub(r'⟦[^⟧]*⟧','',t)))<5: continue
  t=re.sub(r'[\u064B-\u0652\u0670]','',t).replace('سبحانه و تعالى','سبحانه وتعالى')
  t=re.sub(r'\s*⟦[^⟧]*⟧','',t).replace('،',',');t=t.replace('ذُكِرَ في القرآن الكريم منهم خمسة وعشرون.','').replace('وقال الله تعالى في القرآن الكريم:','').replace('القرآن, ','Al-Qur’an: ').replace('فَنَبِيٌّ وَرَسُولٌ','').replace(' (آسية)','').replace(' (السيدة مريم بنت عمران)','')
  for p_,r_ in [('السابع والعشرون من سور القرآن, سورة النمل',''),('سورة النمل','Surah An-Naml'),('سميت من النمل لكثرة النمل فيها',''),('النمل','An-Naml'),('هجرة','hijrah'),('مكية','Makkiyyah'),('الخطاب','al-Khaththab radhiyallahu ‘anhu'),('عمر بن الخطاب','‘Umar bin al-Khaththab radhiyallahu ‘anhu'),('عمر','‘Umar'),('الفرات','Furat'),('فتح الأبواب','“fathul abwab”:'),('سهل الحجاب','“sahlul hijab”:'),('انتصار المظلوم من الظالم','“intisharul mazhlum minazh zhalim”:'),('بالعدل والحق','“… bil-‘adli wal-haqq”,'),('الشفقة والنصيحة على رعيته','“asy-syafaqatu wan-nashihatu ‘ala ra‘iyyatihi”:'),('إمام عادل','“imamun ‘adil”'),('رفيق','“rafiq”'),('رسول الله صلى الله عليه وسلم','Rasulullah ﷺ'),('عليه السلام','‘alaihissalam'),('رضي الله عنه','radhiyallahu ‘anhu'),('الله سبحانه وتعالى','Allah ﷻ'),('القرآن الكريم','Al-Qur’an al-Karim'),('إن شاء الله','insya Allah'),('مكة','Makkah'),('المدينة','Madinah')]: t=t.replace(p_,r_)
  t=re.sub(r'(?:[\u0600-\u06FF\u064B-\u0670ـ]+[\s،,:.؟?]+){2,}[\u0600-\u06FF\u064B-\u0670ـ]+[.،,]?',' ',t);t=t.replace('"وَيْلَكُمْ"','“wailakum”,');t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+"','',t);t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+$','',t).replace("Mi'raj",'Mi‘raj')
  def A(p): return ''.join(re.escape(c)+'[\u064B-\u0652\u0670]*' if c!=' ' else '\\s+' for c in p)
  for p,r in [('سورة النور','Surah An-Nur'),('النور','An-Nur,'),('النكاح','nikah'),('سورة','surah'),('سورة المؤمنون','Surah Al-Mu’minun'),('المؤمنون','Al-Mu’minun'),('قد أفلح','“qad aflaha”'),('بظاهر القلب','“bi-zhahiril qalb”:'),('ومائكته',''),('وملائكته',''),('وكتبه',''),('واليوم الآخر',''),('رجل من أهل الجنة',''),('سلامة الصدر','“salamatush shadr”:'),('وترك ما لا يعني','“wa tarku ma la ya‘ni”:'),('جددوا إيمانكم',''),('وآياتها',''),('سورة الحج','Surah Al-Hajj'),('الحج','Al-Hajj'),('إبراهيم','Ibrahim'),('الكعبة','Ka‘bah'),('مدنية','Madaniyyah'),('سورة الأنبياء','Surah Al-Anbiya’'),('معنى الأنبياء','Makna Al-Anbiya’'),('الأنبياء','Al-Anbiya’'),('الأولياء','al-auliya’'),('إنسانٌ','“insan”'),('حُرٌّ','“hurr”,'),('فرعون','Fir‘aun'),('آدم','Adam'),('الخضر','Khidir'),('لقمان الحكيم','Luqman al-Hakim'),('طالوت','Thalut'),('سليمان','Sulaiman'),('أيوب','Ayyub'),('آسية','Asiyah'),('العلم خزائن','“al-‘ilmu khaza’in”'),('السائل','as-sa’il,'),('والعالم','al-‘alim'),('والمستمع','al-mustami‘,'),('والمحب لهم','al-muhibbu lahum,'),('لَا أَدْرِي','“la adri”'),('وآياتها',''),('اثنتا عشرة ومائة',''),('أصحاب الكهف','Ash-habul Kahfi'),('فتنة الدجال','fitnah Dajjal'),('الكهف','Al-Kahfi'),('الاستقامة','istiqamah'),('يس','Yasin'),('الملك, تبارك','Al-Mulk (Tabarak)'),('الم السجدة','Alif Lam Mim As-Sajdah'),('الواقعة','Al-Waqi‘ah'),('قطمير','Qithmir'),('القرطبي','Imam al-Qurthubi'),('هو الشرك الأكبر, الشرك','syirik akbar, syirik'),('الشرك المتوسط, الشرك','syirik mutawassith, syirik'),('الرياء, الشرك','riya’, syirik'),('الشرك','syirik'),('الرياء','riya’'),('سهل','Sahl'),('عبد الله التستري','‘Abdullah at-Tustari'),('الإمام الغزالي','Imam al-Ghazali'),('حب المدح','hubbul madh'),('خوف المذمة','khauful madzammah'),('طمع فيما في أيدي الناس','thama‘'),('فَلْيَعْمَلْ عَمَلًا صَالِحًا','“falya‘mal ‘amalan shalihan”'),('فليعمل عملا صالحا','“falya‘mal ‘amalan shalihan”'),('اللهم إني أعوذ بك','Allahumma inni a‘udzu bika'),('أن أشرك بك','an usyrika bika'),('وأستغفرك لما لا أعلم','wa astaghfiruka lima la a‘lam'),('الحمد لله','Alhamdulillah'),('(مكية)',''),('الإمام محمد بن إدريس الشافعي','Imam Muhammad bin Idris asy-Syafi‘i'),('الإمام الشافعي','Imam asy-Syafi‘i'),('الإمام أبو حنيفة','Imam Abu Hanifah'),('الشافعي','asy-Syafi‘i'),('رضي الله عنه','radhiyallahu ‘anhu'),('القرآن الكريم','Al-Qur’an al-Karim'),('مكة المكرمة','Makkah al-Mukarramah'),('البيت المعمور','Baitul Ma‘mur'),('سدرة المنتهى','Sidratul Muntaha'),('أصلي لله تعالى','Ushalli lillahi ta‘ala'),('أستغفر الله العظيم','Astaghfirullahal ‘azhim'),('أستغفر الله','Astaghfirullah'),('أصلي','ushalli'),('يا جبريل','Ya Jibril'),('جبريل','Jibril'),('يا رسول الله','Ya Rasulullah'),('فاطمة','Fatimah'),('الإسراء','Al-Isra’'),('مكة','Makkah'),('المدينة','Madinah'),('فلسطين','Palestina'),('القنوت','qunut'),('الخنزير','babi'),('الحمار','keledai'),('النميمة','namimah'),('نبي','Nabi'),('(حياة الحيوان الكبرى)',''),('صلى الله عليه وسلم','ﷺ'),('عليهم السلام','‘alaihimussalam'),('إن شاء الله','insya Allah'),('القرآن','Al-Qur’an'),('الرعد','Ar-Ra‘d'),('سبحانه وتعالى','ﷻ'),('رسول الله','Rasulullah'),('مكية','Makkiyyah'),('عبد الله بن عمر','‘Abdullah bin ‘Umar'),('الصراط المستقيم','shirath'),('قبلية','qabliyah'),('بعدية','ba‘diyah'),('أصحاب الحجر','Ash-habul Hijr'),('الوقار','al-waqar'),('يا الله','ya Allah'),('عليه السلام','‘alaihissalam'),('اتحاد','ittihad'),('طاعة الأمر','tha‘atul amr'),('ذو شجاعة','dzu syaja‘ah'),('لا إله إلا الله','La ilaha illallah'),('المؤمن كالنحلة','“al-mu’minu kan-nahlah”'),('يا','Wahai'),('الله','Allah')]: t=re.sub(A(p),r,t)
  t=t.replace('Rasulullah ﷺ','Rasulullah ﷺ').replace('. insya','. Insya').replace('"ya Allah','"Ya Allah').replace('Dan ayat-ayatnya,','Dan ayat-ayatnya').replace('insya Allah di lain','Insya Allah di lain')
  t=re.sub(r'\s*\([؀-ۿ ]+\)','',t); t=re.sub(r'[\u0600-\u06FF][\u0600-\u06FF\s،.]*','',t); t=re.sub(r'\s+([,.])',r'\1',re.sub(r'\s{2,}',' ',t)).strip(' ,.') + ('.' if t.rstrip().endswith('.') else ''); t=t.lstrip('—–:, ').strip();t=re.sub(r"\s*'ala\b|\s*'alayh\b",'',t)
  L.append([a,b,t.strip()])
NOLOW0=1
NOLOW=('Al-Hajj','Ibrahim','Ka‘bah','Imam','Baitullah','Labbaik','Al-Anbiya','Sulaiman','Ayyub','Fir‘aun','Asiyah','Khidir','Luqman','Thalut','Adam','Makna','Fulan','Surah','Sayyidah','Siti','Maryam','Nabi','Allahumma','Baitul','Jahannam','Ash-habul','Al-Kahfi','Daqyanus','Tarsus','Qithmir','Maksalmina','Sahl','Allahumma','Kahfi','Jibril','Fatimah','Fulan','Makkah','Madinah','Palestina','Baitul','Sidratul','Ushalli','Astaghfirullah','Rasul','Wahai','Madu','Tuhan','Lebah','Kitab','An-Nahl','Hayat','Ihsan','Adil','Ya','Zuhur','Petir','Takut','Madaniyah','Makkah','Yusuf','Ya‘qub','Ishaq','Ibrahim','Syekh','Kamaluddin','Bunyamin','Mesir','Arasy','Hud','Draw','Imam','Mekah','Nabi','Yunus','Ninawa','Allah','Rasulullah','Baginda','Imam','Al-','Surah','Anas','Tsa','Perang','Islam','Ya')
for i in range(1,len(L)):
  p,t=L[i-1][2],L[i][2]
  if t[:1].isupper() and not re.search(r'[.?!”"]$',p) and lat(p) and not t.startswith(NOLOW): L[i][2]=t[0].lower()+t[1:]
for i in range(len(L)):
  t=L[i][2].replace('Nabi ﷺ karena','Nabi ﷺ … karena').replace('artinya.','artinya…').replace("’'",'’').replace('di Palestina','… di Palestina').replace('as-sa’il orang','As-sa’il: orang').replace('Al-‘alim, orang','Al-‘alim: orang').replace('al-mustami‘ orang','Al-mustami‘: orang').replace('al-muhibbu lahum orang','Al-muhibbu lahum: orang').replace('siapa yang mengatakan “Sub','Siapa yang mengatakan “Sub')
  if t[:1].islower() and (i==0 or re.search(r'[.?!”"]$',L[i-1][2]) or not lat(L[i-1][2])): t=t[0].upper()+t[1:]
  L[i][2]=t
M=[]
for a,b,t in L:
  if M and lat(t) and lat(M[-1][2]) and not re.search(r'[.?!”"]$',M[-1][2]) and b-M[-1][0]<9 and a-M[-1][1]<0.3:
    M[-1][1]=b; M[-1][2]+=' '+t
  else: M.append([a,b,t])
M=[m for m in M if m[2].strip(' .,…') not in ('','Ya Allah','Nah')]
OVR={154.0:[[154,161,'“Unzhur ila syafaqati Sulaiman ‘alan naml.” Tengoklah olehmu kasih sayangnya Nabi Sulaiman ‘alaihissalam kepada semut.']]}
M2=[]
for m_ in M:
  k=round(m_[0],1)
  if k in OVR: M2+= [list(x) for x in OVR[k]]
  else: M2.append(m_)
M=M2
for m_ in M:
  for x_,y_ in [('”:.','”:'),('jannah”,,','jannah”,'),('hidupnya perilakunya','hidupnya, perilakunya'),('kerusakan tidak','kerusakan, tidak'),('“Al-‘ulama’…” ….','“Al-‘ulama’ … ya‘malu bil-‘ilm”:'),('pegawai buruh','pegawai, buruh'),('manusia berpakaian','manusia; berpakaian'),('dihina difitnah','dihina, difitnah'),('melawan tidak','melawan, tidak'),('menanggapi','menanggapi,'),('membalas tidak','membalas, tidak'),('Nah apa','Nah, apa'),('Wahai dan keturunan','Dan keturunan'),('pasangan-pasangan. Dan','pasangan-pasangan; dan'),('dikatakan disebut','dikatakan, disebut'),('membelanjakan mengeluarkan hartanya duitnya','membelanjakan, mengeluarkan hartanya, duitnya'),('palsu','palsu,'),('benar yang tidak adil','benar, yang tidak adil'),('kita ragu-ragu','kita ragu-ragu'),('nama Al-Qur’an kerana','nama Al-Qur’an kerana')]: m_[2]=m_[2].replace(x_,y_)
for m_ in M:
  for x_,y_ in [('berjumlah, sembilan', 'berjumlah sembilan'), ('“imamun ‘adil” “rafiq”', '“imamun ‘adilun rafiq”'), ('mengatakan bahwa', 'mengatakan bahawa:'), ('Rasulullah ﷺ mengatakan bahawa', 'Rasulullah ﷺ mengatakan bahawa:'), ('”:,', '”,'), ('lagi… “…', 'lagi: “…'), ('“intisharul mazhlum minazh zhalim”: Kalau', '“Intisharul mazhlum minazh zhalim”: kalau'), ('Nabi kita? … …', 'Nabi kita?'), ('kawan-kawannya ujar semut Wahai kawan-kawanku', 'kawan-kawannya. Ujar semut: “Wahai kawan-kawanku,'), ('masuklah ke tempat kalian masing-masing.', 'masuklah ke tempat kalian masing-masing.”'), ('Wahai pasukan kata Nabi Sulaiman kita berdiam.', '“Wahai pasukan,” kata Nabi Sulaiman, “kita berdiam.”'), ('seorang nabi seorang raja', 'seorang nabi, seorang raja'), ('pemimpin seorang pejabat', 'pemimpin, seorang pejabat'), ('miskin artinya', 'miskin, artinya'), ('rakyat jabatan', 'rakyat, jabatan'), ('keperluan maka akan- Demikian halnya', 'keperluan, demikian halnya'), ('layak lebih pantas yang lebih', 'layak, lebih pantas, yang lebih'), ('pemerintah undang-undang', 'pemerintah, undang-undang'), ('dunia belum', 'dunia, belum'), ('susah masih', 'susah, masih'), ('menjabat dia', 'menjabat, dia'), ('lagi ingin', 'lagi, ingin'), ('menyampaikan Wahai manusia hanya saja', 'menyampaikan: “Wahai manusia, hanya saja'), ('bisa mati.', 'bisa mati.”'), ('peribadinya pernah', 'peribadinya, pernah'), ('balas silakanlah', 'balas, silakanlah'), ('bahawa dan kalian', 'bahawa: “Kalian'), ('aku musuhi', 'aku musuhi,”'), ('orang-orang yang pejabat', 'para pejabat'), ('ke dua puluh tujuh', 'ke-27'), ('Dan Insya', 'Dan insya'), ('berkumpul maka', 'berkumpul, maka'), ('itu sedangkan', 'itu, sedangkan'), ('Nah ini', 'Nah, ini'), ('Alhamdulillah pada', 'Alhamdulillah, pada'), ('terzalimi', 'terzalimi,'), ('Kerana permusuhan', '“Kerana permusuhan'), ('daripada akhlak.', 'daripada akhlak.”'), ('aku hidup pernah', 'aku hidup, pernah'), ('An-Naml artinya', 'An-Naml, artinya')]: m_[2]=m_[2].replace(x_,y_)
for m_ in M:
  t_=m_[2].strip()
  if t_.startswith("'azamu minhu"): m_[2]='“Wa a‘zhamu minhu…”'
  if t_=='menjelaskan, merincikan apa yang dimaksud pada ayat ini.': m_[2]='… ﷺ menjelaskan, merincikan apa yang dimaksud pada ayat ini.'
  if t_=='Berkata-kata.': m_[2]='“Lisanuha”… berkata-kata.'
  if t_=='Mereka.': m_[2]='“Libasuhunna”… mereka.'
  if t_.startswith('Anak kita keluar rumah'): m_[2]='… a'+t_[1:]
  if t_.lower().startswith('ajarkan olehmu'): m_[2]='“A'+t_[1:].replace(' ini.',' ini.”')
for m_ in M:
  if m_[2].rstrip().endswith('…'): m_[1]=min(m_[1],m_[0]+len(m_[2])/13+1.6)
for m_ in M:
  if m_[2]=='Baginda': m_[2]='Baginda:'
for m_ in M:
  for x_,y_ in [('،',','),('؟','?'),('Surah yang ke dua puluh lima','Surah yang ke-25'),('Ya Allah\n',''),('Nabi kita','Nabi kita'),('Kalau Nabi ﷺ','Kata Nabi ﷺ:'),('Nah,','Nah,')]: m_[2]=m_[2].replace(x_,y_)
KW=['semut','kasih sayang','pemimpin','adil','pintu','rahmat','laknat','teraniaya','mengkhianati','syurga','taubat','diredai','keredaan','Furat','enam kilometer','jin']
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
out=[[x,y,z.replace('::',':').replace('”, Membagi','”, membagi').replace('[teraniaya] maka','[teraniaya], maka')] for x,y,z in out]
open('cap54.js','w').write('const CAP54='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(out)); [print(o) for o in out[4:12]]
