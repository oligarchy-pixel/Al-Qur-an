import re,json
lat=lambda s: len(re.findall(r'[A-Za-z]',s))>=5
L=[]
for ln in open('ep53Alquran.txt'):
  m=re.match(r'\[(\d+):(\d+\.\d+)–(\d+):(\d+\.\d+)\]\s*(.*)',ln.strip())
  if not m: continue
  a=int(m[1])*60+float(m[2]); b=int(m[3])*60+float(m[4]); t=m[5]
  if len(re.findall(r'[A-Za-z]',re.sub(r'⟦[^⟧]*⟧','',t)))<5: continue
  t=re.sub(r'[\u064B-\u0652\u0670]','',t).replace('سبحانه و تعالى','سبحانه وتعالى')
  t=re.sub(r'\s*⟦[^⟧]*⟧','',t).replace('،',',');t=t.replace('ذُكِرَ في القرآن الكريم منهم خمسة وعشرون.','').replace('وقال الله تعالى في القرآن الكريم:','').replace('القرآن, ','Al-Qur’an: ').replace('فَنَبِيٌّ وَرَسُولٌ','').replace(' (آسية)','').replace(' (السيدة مريم بنت عمران)','')
  for p_,r_ in [('الإمام فخر الدين الرازي','Imam Fakhruddin ar-Razi'),('سلطان المتكلمين','“Sulthanul Mutakallimin”'),('الغرفة في الجنة','“al-ghurfah fil jannah”,'),('الفارق بين الحق والباطل','“al-fariq bainal haqqi wal-bathil”:'),('العروة الوثقى','Al-‘Urwatul Wutsqa,'),('الصراط المستقيم','Ash-Shirathal Mustaqim,'),('النبأ العظيم','An-Naba’ul ‘Azhim'),('الخامس والعشرون من سور القرآن، سورة الفرقان',''),('سورة الفرقان','Surah Al-Furqan'),('الفرقان','Al-Furqan'),('الأمراء الظالمين','“Al-umara’ azh-zhalimin”:'),('الأغنياء البخلاء','“Al-aghniya’ al-bukhala’”:'),('الحكام','“Al-hukkam”:'),('الوزراء','“Al-wuzara’”:'),('النساء المتبرجات','“An-nisa’ al-mutabarrijat”:'),('العلماء','“Al-‘ulama’…”'),('يعمل بالعلم',''),('ابن عباس','Sayyidina ‘Abdullah bin ‘Abbas radhiyallahu ‘anhuma'),('توفيق','taufiq'),('تواضع','tawadhu‘'),('حلم','“hilm”'),('هداية','hidayah'),('هجرة','hijrah'),('جهنم','Jahannam'),('عملا','amal'),('سلاما','“salaman”'),('الباطل','batil'),('مكة','Makkah'),('المدينة','Madinah'),('أمير المؤمنين سيدنا عمر بن الخطاب رضي الله عنه','Amirul Mukminin Sayyidina ‘Umar bin al-Khaththab radhiyallahu ‘anhu'),('الإمام الذهبي','Imam adz-Dzahabi'),('رضي الله عنه','radhiyallahu ‘anhu'),('عليه السلام','‘alaihissalam'),('تقوية الإيمان','“Taqwiyatul iman”:'),('بكثرة الغيرة عليها','“bi-katsratil ghirah ‘alaiha”'),('إبعاد النفس عن الزنا','“ib‘adun nafsi ‘aniz zina”:'),('عفوا تعف نساؤكم','“‘iffu ta‘iffa nisa’ukum.”'),('الإمام فخر الدين الرازي','Imam Fakhruddin ar-Razi'),('الشيخ الزرقاني','Syaikh az-Zarqani'),('عبد الله بن سلام','‘Abdullah bin Salam'),('الإمام الشافعي رضي الله عنه','Imam asy-Syafi‘i RA'),('رسول الله صلى الله عليه وسلم','Rasulullah ﷺ'),('إبراهيم عليه السلام','Ibrahim AS'),('لبيك اللهم لبيك','Labbaik Allahumma labbaik'),('بيت الله الحرام','Baitullah al-Haram'),('الإمام الحسن البصري','Imam al-Hasan al-Bashri'),('الإمام الغزالي','Imam al-Ghazali'),('سيدنا محمد صلى الله عليه وسلم','Sayyidina Muhammad ﷺ'),('رسول الله صلى الله عليه وسلم','Rasulullah ﷺ'),('الله سبحانه وتعالى','Allah ﷻ'),('القرآن الكريم','Al-Qur’an al-Karim'),('إن شاء الله','insya Allah')]: t=t.replace(p_,r_)
  t=re.sub(r'(?:[\u0600-\u06FF\u064B-\u0670ـ]+[\s،,:.؟?]+){2,}[\u0600-\u06FF\u064B-\u0670ـ]+[.،,]?',' ',t);t=t.replace('"وَيْلَكُمْ"','“wailakum”,');t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+"','',t);t=re.sub(r',?\s*"[\u0600-\u06FF\s\u064B-\u0670.,]+$','',t).replace("Mi'raj",'Mi‘raj')
  def A(p): return ''.join(re.escape(c)+'[\u064B-\u0652\u0670]*' if c!=' ' else '\\s+' for c in p)
  for p,r in [('سورة النور','Surah An-Nur'),('النور','An-Nur,'),('النكاح','nikah'),('سورة','surah'),('سورة المؤمنون','Surah Al-Mu’minun'),('المؤمنون','Al-Mu’minun'),('قد أفلح','“qad aflaha”'),('بظاهر القلب','“bi-zhahiril qalb”:'),('ومائكته',''),('وملائكته',''),('وكتبه',''),('واليوم الآخر',''),('رجل من أهل الجنة',''),('سلامة الصدر','“salamatush shadr”:'),('وترك ما لا يعني','“wa tarku ma la ya‘ni”:'),('جددوا إيمانكم',''),('وآياتها',''),('سورة الحج','Surah Al-Hajj'),('الحج','Al-Hajj'),('إبراهيم','Ibrahim'),('الكعبة','Ka‘bah'),('مدنية','Madaniyyah'),('سورة الأنبياء','Surah Al-Anbiya’'),('معنى الأنبياء','Makna Al-Anbiya’'),('الأنبياء','Al-Anbiya’'),('الأولياء','al-auliya’'),('إنسانٌ','“insan”'),('حُرٌّ','“hurr”,'),('فرعون','Fir‘aun'),('آدم','Adam'),('الخضر','Khidir'),('لقمان الحكيم','Luqman al-Hakim'),('طالوت','Thalut'),('سليمان','Sulaiman'),('أيوب','Ayyub'),('آسية','Asiyah'),('العلم خزائن','“al-‘ilmu khaza’in”'),('السائل','as-sa’il,'),('والعالم','al-‘alim'),('والمستمع','al-mustami‘,'),('والمحب لهم','al-muhibbu lahum,'),('لَا أَدْرِي','“la adri”'),('وآياتها',''),('اثنتا عشرة ومائة',''),('أصحاب الكهف','Ash-habul Kahfi'),('فتنة الدجال','fitnah Dajjal'),('الكهف','Al-Kahfi'),('الاستقامة','istiqamah'),('يس','Yasin'),('الملك, تبارك','Al-Mulk (Tabarak)'),('الم السجدة','Alif Lam Mim As-Sajdah'),('الواقعة','Al-Waqi‘ah'),('قطمير','Qithmir'),('القرطبي','Imam al-Qurthubi'),('هو الشرك الأكبر, الشرك','syirik akbar, syirik'),('الشرك المتوسط, الشرك','syirik mutawassith, syirik'),('الرياء, الشرك','riya’, syirik'),('الشرك','syirik'),('الرياء','riya’'),('سهل','Sahl'),('عبد الله التستري','‘Abdullah at-Tustari'),('الإمام الغزالي','Imam al-Ghazali'),('حب المدح','hubbul madh'),('خوف المذمة','khauful madzammah'),('طمع فيما في أيدي الناس','thama‘'),('فَلْيَعْمَلْ عَمَلًا صَالِحًا','“falya‘mal ‘amalan shalihan”'),('فليعمل عملا صالحا','“falya‘mal ‘amalan shalihan”'),('اللهم إني أعوذ بك','Allahumma inni a‘udzu bika'),('أن أشرك بك','an usyrika bika'),('وأستغفرك لما لا أعلم','wa astaghfiruka lima la a‘lam'),('الحمد لله','Alhamdulillah'),('(مكية)',''),('الإمام محمد بن إدريس الشافعي','Imam Muhammad bin Idris asy-Syafi‘i'),('الإمام الشافعي','Imam asy-Syafi‘i'),('الإمام أبو حنيفة','Imam Abu Hanifah'),('الشافعي','asy-Syafi‘i'),('رضي الله عنه','radhiyallahu ‘anhu'),('القرآن الكريم','Al-Qur’an al-Karim'),('مكة المكرمة','Makkah al-Mukarramah'),('البيت المعمور','Baitul Ma‘mur'),('سدرة المنتهى','Sidratul Muntaha'),('أصلي لله تعالى','Ushalli lillahi ta‘ala'),('أستغفر الله العظيم','Astaghfirullahal ‘azhim'),('أستغفر الله','Astaghfirullah'),('أصلي','ushalli'),('يا جبريل','Ya Jibril'),('جبريل','Jibril'),('يا رسول الله','Ya Rasulullah'),('فاطمة','Fatimah'),('الإسراء','Al-Isra’'),('مكة','Makkah'),('المدينة','Madinah'),('فلسطين','Palestina'),('القنوت','qunut'),('الخنزير','babi'),('الحمار','keledai'),('النميمة','namimah'),('نبي','Nabi'),('(حياة الحيوان الكبرى)',''),('صلى الله عليه وسلم','ﷺ'),('عليهم السلام','‘alaihimussalam'),('إن شاء الله','insya Allah'),('القرآن','Al-Qur’an'),('الرعد','Ar-Ra‘d'),('سبحانه وتعالى','ﷻ'),('رسول الله','Rasulullah'),('مكية','Makkiyyah'),('عبد الله بن عمر','‘Abdullah bin ‘Umar'),('الصراط المستقيم','shirath'),('قبلية','qabliyah'),('بعدية','ba‘diyah'),('أصحاب الحجر','Ash-habul Hijr'),('الوقار','al-waqar'),('يا الله','ya Allah'),('عليه السلام','‘alaihissalam'),('اتحاد','ittihad'),('طاعة الأمر','tha‘atul amr'),('ذو شجاعة','dzu syaja‘ah'),('لا إله إلا الله','La ilaha illallah'),('المؤمن كالنحلة','“al-mu’minu kan-nahlah”'),('يا','Wahai'),('الله','Allah')]: t=re.sub(A(p),r,t)
  t=t.replace('Rasulullah ﷺ','Rasulullah ﷺ').replace('. insya','. Insya').replace('"ya Allah','"Ya Allah').replace('Dan ayat-ayatnya,','Dan ayat-ayatnya').replace('insya Allah di lain','Insya Allah di lain')
  t=re.sub(r'\s*\([؀-ۿ ]+\)','',t); t=re.sub(r'[\u0600-\u06FF][\u0600-\u06FF\s،.]*','',t); t=re.sub(r'\s+([,.])',r'\1',re.sub(r'\s{2,}',' ',t)).strip(' ,.') + ('.' if t.rstrip().endswith('.') else ''); t=t.lstrip('—–:, ').strip()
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
OVR={31.0:[[31,33,'Allah ﷻ berfirman dalam Al-Qur’an al-Karim:'],[41,53,'Maha banyak kebaikan Allah yang telah menurunkan Al-Furqan di hati baginda Rasulullah ﷺ, agar Nabi kita memberikan petunjuk dan menjadi peringatan bagi seluruh alam semesta ini.']],
 53.0:[[53,63,'Al-Furqan adalah salah satu dari sekian banyaknya nama Al-Qur’an, kerana Al-Qur’an al-Karim mempunyai lebih daripada empat puluh nama.'],[63,69,'Ada An-Nur, ada Al-‘Urwatul Wutsqa, ada Ash-Shirathal Mustaqim, ada An-Naba’ul ‘Azhim, dan banyak lagi.']],
 66.0:[],71.0:[[71,76,'Apa makna Al-Furqan? Al-Furqan itu artinya “al-fariq bainal haqqi wal-bathil”:']],
 251.0:[[251,258,'Bila mana datang kepadanya orang-orang jahil, maka ia berkata: “salaman”.']],
 298.0:[[298,302,'Baginda Rasulullah ﷺ mengatakan dalam sebuah hadis:']],
 348.0:[[348,350,'Kata Nabi ﷺ:']],
 434.0:[[434,440,'Dan lagi, orang-orang yang menempati syurga tertingginya Allah itu adalah'],[440,445,'orang-orang yang senantiasa berdoa kepada Allah: … Ya Allah,']]}
M2=[]
for m_ in M:
  k=round(m_[0],1)
  if k in OVR: M2+= [list(x) for x in OVR[k]]
  else: M2.append(m_)
M=M2
for m_ in M:
  for x_,y_ in [('”:.','”:'),('jannah”,,','jannah”,'),('hidupnya perilakunya','hidupnya, perilakunya'),('kerusakan tidak','kerusakan, tidak'),('“Al-‘ulama’…” ….','“Al-‘ulama’ … ya‘malu bil-‘ilm”:'),('pegawai buruh','pegawai, buruh'),('manusia berpakaian','manusia; berpakaian'),('dihina difitnah','dihina, difitnah'),('melawan tidak','melawan, tidak'),('menanggapi','menanggapi,'),('membalas tidak','membalas, tidak'),('Nah apa','Nah, apa'),('Wahai dan keturunan','Dan keturunan'),('pasangan-pasangan. Dan','pasangan-pasangan; dan'),('dikatakan disebut','dikatakan, disebut'),('membelanjakan mengeluarkan hartanya duitnya','membelanjakan, mengeluarkan hartanya, duitnya'),('palsu','palsu,'),('benar yang tidak adil','benar, yang tidak adil'),('kita ragu-ragu','kita ragu-ragu'),('nama Al-Qur’an kerana','nama Al-Qur’an kerana')]: m_[2]=m_[2].replace(x_,y_)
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
KW=['Al-Furqan','pemisah','tenteram','kerusakan','zalim','kikir','jahil','sabar','taufiq','taubat','boros','syurga','dosa','tertinggi','sembilan']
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
open('cap53.js','w').write('const CAP53='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(out)); [print(o) for o in out[4:12]]
