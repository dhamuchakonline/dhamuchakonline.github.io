# नया सेशन — सबसे पहले सिर्फ़ यह पढ़ो (छोटा रखा है ताकि usage कम लगे)

नियम: सरल हिंदी, छोटे जवाब, कुछ मत पूछो। सब मुफ़्त, YouTube नहीं। password/कोड कभी मत माँगो।
किताब का पाठ हूबहू नहीं। अक्षर+अंक के बीच \u2060 (WORD JOINER)। रात में मैसेज नहीं। टीचर पैनल मत छेड़ो।

## अभी की हालत (14 नवंबर 2026)
- कक्षा 10: हिंदी 1–24, संस्कृत 1–14 स्क्रिप्ट बन चुकी हैं; वीडियो queue में (`_pipeline/jobs_c10.txt`)।
- अंग्रेज़ी 1, 2, 5, 11–16 रुके हैं (सर कहें तब)। हिंदी 2–6 छोटे हैं (सर कहें तब बढ़ाना)।
- स्टूडेंट साइट नया डिज़ाइन: student.css, student.js, school.jpg, नाम "SMART CLASSROOM"।

## 14 नवंबर रात 10 बजे — नया काम: छोटे चैप्टर लंबे (~20 मिनट) करना (सर ने कहा)
- छोटे: कक्षा 11–12 सब (2–3 मिनट!), कक्षा 10 English सब, 10 गणित/विज्ञान/SST (11–15 मिनट), 9 विज्ञान 1–11, 9 संस्कृत कुछ।
- जाँच: `python3 -c` से chapters.json का `minutes` देखो (<15 = छोटा)।
- हिंदी 10 के 2–6: `extra/` में अतिरिक्त scenes + `merge_extra.py` से जोड़े। 11–12 के लिए नया पूरा स्क्रिप्ट (c11_phy_ch1 जैसा, ~33 scenes, ~2200+ शब्द)।
- क्रम: कक्षा 11 (भौतिकी→रसायन→गणित→जीव→बाकी) → 12 → 10 English → 10 बाकी → 9। ✅ हो चुके: c10_hin 2–6, c11_phy_ch1।
- लंबे स्क्रिप्ट बनाने के बाद: `bash _pipeline/q.sh <नाम> <विषय> <n>` (कॉपी+जाँच+queue)। ✅ c11_phy 1–11 के स्क्रिप्ट तैयार; वीडियो 2–4 चढ़े।
- अगर सेशन रुकने से build बीच में मरे (log में EXIT नहीं): `_web.mp4` अधूरा हो सकता है → ffmpeg से `.mp4` से दोबारा बनाओ (build.py पंक्ति ~187 वाली कमांड), फिर publish.py। या बस log मिटाकर jobs.txt में फिर डालो।
- कक्षा 11/12 के लंबे वीडियो ~11 MB (crf 30) — जगह की चिंता कम।
- स्वागत पेज सादा कर दिया (बड़ा लोगो, कम लिखावट, नीचे © और 'Website made by Ankush Sir')।

## 15 नवंबर दोपहर — स्थिति
- कक्षा 11–12 के सब छोटे चैप्टर बढ़ाकर queue में (ext तरीका: /tmp/ext.py जैसा — नए scenes "अभ्यास…" प्रश्न से पहले, ext=1/2/3)।
- 10 English 1,2,5,11–16 बढ़ा दिए। 9 विज्ञान 3–11, 9 संस्कृत 5,7–11 बढ़ा दिए।
- लॉगिन पेज: नीले बॉक्स में लोगो + 👉 (बड़ी स्क्रीन) / 👇 (मोबाइल) वाला हाथ।
- workers हमेशा PYTHONPATH=/home/claude/videos/scripts के साथ चलाओ (q.sh वाला तरीका), वरना "No module named" से EXIT 1।
## वीडियो काम फिर से चालू करना
1. dco को /home/claude/dco में clone करो (push चाहिए तो add_repo से dhamuchakonline के repos जोड़ो)।
2. `bash /home/claude/dco/_pipeline/resume.sh` — बाकी repos clone, सामान install, queue और 3 worker यही चालू करता है।
3. worker 0 हो जाएँ तो resume.sh फिर चलाओ (2 घंटे वाला watchdog लूप भी लगा दो)।
4. पूरी जानकारी चाहिए तभी `HANDOFF.md` खोलो (बड़ी फ़ाइल है)।

## कहाँ तक हुआ — सर को बताने की ज़रूरत नहीं, खुद पता करो
- resume.sh खुद `chapters.json` देखकर बने हुए वीडियो छोड़ देता है और सिर्फ़ बचे हुए queue में डालता है।
- बचे वीडियो: `cat /home/claude/videos/jobs.txt` · स्क्रिप्ट कौन सी बनी: `ls _pipeline/scripts/`
- नया काम (जैसे अंग्रेज़ी के रुके चैप्टर) तभी जब सर कहें; वरना बस queue पूरा करो।

## बाद का काम — सर को याद दिलाना (अभी शुरू नहीं करना)
- जब कक्षा 9–12 के सारे विषयों के चैप्टर पूरे हो जाएँ, तब सर को याद दिलाओ:
  1. संगीत (Music), योग और ऐसे बाकी विषय — खोजकर जोड़ने हैं।
  2. फिर कंप्यूटर साइंस से जुड़ा कुछ।

## स्क्रिप्ट के नियम (ज़रूरी)
- compare scene: `"left": {"icon":"👉","t":"शीर्षक","d":"पंक्ति1<br>पंक्ति2"}` (points/title नहीं चलता — KeyError 'icon')
- title/end में icon नहीं; eq में words+eq+note; table में eq+rows; question में q, a, pause।
- हर नई स्क्रिप्ट के बाद `q.sh` से कतार में डालें; रुके workers `q.sh` फिर चला देता है; log में "EXIT 0" देखें।

## 15 नवंबर शाम — हैंडओवर (अगले हफ़्ते यहीं से शुरू)
**पहला कदम:** `bash /home/claude/dco/_pipeline/resume.sh` (repo clone/pull, tools को /tmp में कॉपी, बचे jobs कतार में, 3 worker PYTHONPATH के साथ)। फिर `/tmp/mon.sh 1` से जाँच।
- tools: `_pipeline/tools/` — new.py (नई स्क्रिप्ट mk()), ext.py (ext(name,scenes,lv) से लंबा करना), qh.sh (`/tmp/qh.sh <name> <subject> <n>` कतार में सबसे आगे), mon.sh।
- बचा कतार: `tools/pending_jobs.txt` (~257); resume.sh बने हुए वीडियो (chapters.json में video) छोड़ देता है।
- **हर अध्याय ~20 मिनट (≈2000 शब्द, 35–40 scene)** — सर का पक्का नियम। अभी ज़्यादातर नए ~13–16 मिनट हैं।

### हो चुका (स्क्रिप्ट लिखी + कतार में)
- c11 अंग्रेज़ी ch1–25 · c9 कंप्यूटर ch1–8 · c9 नृत्य ch1–8 · c9 संगीत ch1–8 · c9 योग ch1–3 (ch3 ~10 मिनट, ext से लंबा करना है)

### बचा काम (इसी क्रम में)
1. c9 योग ch3 लंबा करो; फिर ch4 सूर्य नमस्कार, ch5 शारीरिक शिक्षा-फ़िटनेस, ch6 स्वास्थ्य-पोषण-स्वच्छता, ch7 खेल व नियम, ch8 प्राथमिक चिकित्सा-सुरक्षा (subject: yoga)।
2. c9 ललित कला (finearts) और गृह विज्ञान (homescience) — 6–8 अध्याय।
3. c11 अंग्रेज़ी ch26–31 (Lankapuri, Letter to Martha, Of Remembering God, Letter to Cork, I Am the Daughter of the Land of Dravida – Amrita Pritam, Spring) — लेखक/सामग्री पक्की करके ही लिखो (evidyarthi important-questions पेज WebSearch से)।
4. c10 कंप्यूटर (इंटरनेट, HTML5, XML, JavaScript) और c10 बाक़ी extra विषय; फिर c11/c12 extra (computer, multimedia, yoga)।
5. c11 हिंदी (पूरी किताब) — अभी नहीं है।
6. छोटे (<15 मिनट) अध्याय ext से ~20 मिनट तक बढ़ाना।
7. class-11 वीडियो repo ~720MB+ है, 1GB के पास पहुँचे तो सर को बताना (नया repo चाहिए)।

## 21 नवंबर — 11-12 छोटे अध्याय लंबे किए (ext lv=1)
- हो गए (~4-9 मिनट → ~10-15 मिनट): c12 के bus 1-12, eco 1-11, his 1-12, pol 1-15, geo 11-17, math 1-13, chem 1-10, bio 1,4-13, phy 11,12; c11 math 13-14। सब qh.sh से लाइन में सबसे ऊपर लगे।
- बाकी (lv=1): c12 bio 2,3; c12 phy 1-10,13,14; c12 geo 1-10; c12 eng/hin छोटे वाले; c11 के <1450 शब्द वाले (math, chem, bio, eco, bus, geo, pol)। सूची निकालने के लिए chk/शब्द गिनती चलाएँ।
- फिर दूसरा पास (lv=2) ताकि ~20 मिनट हो। उसके बाद योग, ललित कला, गृह विज्ञान, कंप्यूटर आदि।
- ext.py: 'अभ्यास' न मिले तो 'सार' से पहले डालता है। script में P नाम का variable मत बनाओ (ext.py का path है), PQ इस्तेमाल करो।
- ज़रूरी सुधार (21 नवंबर शाम): मेरे lv=1 ext ने पुराने "ext":1 वाले सीन हटा दिए थे। 103 अध्यायों में वे सीन "ext":4 के साथ वापस डाल दिए। अब ये 103 अध्याय ~11–15 मिनट के हैं, और tools/jobs_hold.txt में रोके गए हैं (लाइन में नहीं)। हर एक में lv=5 का ext जोड़कर ~2000 शब्द करें, फिर qh.sh से लाइन में लगाएँ और hold से हटाएँ। आगे नए ext में कभी पुराना lv (1,2,3,4) इस्तेमाल न करें — script में पहले से कौन से ext नंबर हैं, देख लें।
- सर का नियम: हर छोटा अध्याय एक ही बार में ~20 मिनट (≈2000 शब्द) का बनाओ, दो किस्तों में नहीं।

## 21 नवंबर 4:05 बजे — हैंडओवर (नया सेशन यहीं से शुरू करे)
1. `bash /home/claude/dco/_pipeline/resume.sh` — यह tools/pending_jobs.txt (142 job, ताज़ा लाइन) से लाइन बनाता है, tools/jobs_hold.txt वाले अध्याय छोड़ देता है, और 3 worker चालू करता है। फिर `/tmp/mon.sh 1`।
2. hold वाले ~99 अध्याय (c12 के ज़्यादातर + c11 math 13,14): हर एक में `ext(name,new,5)` से ~800 शब्द जोड़कर ~2000 शब्द (~20 मिनट) करो, फिर `/tmp/qh.sh name subject n` और hold से वह लाइन हटाओ। हो चुके (~20 मिनट): c12 bus 2,3,4,5,6,7,11,12; eco 1,6,8,9,10; his 6,7,10,11।
3. उसके बाद बाकी छोटे अध्याय (c12 bio 2,3; c12 geo 1-10; c12 eng/hin; c11 के <1450 शब्द वाले) — एक ही बार में ~20 मिनट। फिर योग 4-8, ललित कला, गृह विज्ञान, कंप्यूटर, c11 English 26-31, c11 Hindi।
4. ext नंबर: 1-4 पहले से इस्तेमाल हैं; नया पास 5 या 6 से करो। script में P नाम मत रखो, PQ लो।

## 21 नवंबर शाम — हैंडओवर 2 (नया सेशन यहीं से शुरू करे)
1. `bash /home/claude/dco/_pipeline/resume.sh`, फिर `/tmp/mon.sh 1`।
2. hold वाले सारे 86 अध्याय (c12 bio, bus, chem, eco, geo, his, math, phy, pol) ext 5/6 से ~15–19 मिनट के कर दिए गए और qh.sh से लाइन में लगा दिए गए। tools/jobs_hold.txt अब खाली है। (नोट: कुछ ~14–15 मिनट के हैं; चाहें तो ext 7 से और बढ़ाएँ।)
3. आगे: बाकी छोटे अध्याय (c12 bio 2,3; c12 geo 1-10; c12 eng/hin; c11 के <1450 शब्द वाले), फिर योग 4-8, ललित कला, गृह विज्ञान, कंप्यूटर, c11 English 26-31, c11 Hindi — एक ही बार में ~20 मिनट।
4. ext नंबर: 1-6 इस्तेमाल हो चुके हैं; नया पास 7 से करो। लिखी हुई ext स्क्रिप्टें tools/e5/ में हैं।

## 22 नवंबर शाम — हैंडओवर 3
- कतार पूरी ख़ाली है; कोई वीडियो फेल नहीं। सभी 538 अध्यायों के वीडियो साइट पर हैं, hold वाले 86 अध्याय ~15–19 मिनट के हो चुके हैं।
- ज़रूरी: publish के लिए ये repos सेशन में जुड़े होने चाहिए: class-9, class-9-a, class-9-b, class-10, class-10-b, class-11, class-12 (नहीं तो 403 आता है)।
- आगे (सर के कहने पर): कुछ ~14 मिनट वाले अध्याय ext 7 से और बढ़ाना; नई साइट-बदलाव।

## आवाज़ बदलने की योजना (22 Nov रात, सर की मंज़ूरी)
- सर को Piper की हिंदी लड़के वाली आवाज़ें पसंद आईं: **hi_IN-pratham-medium** और **hi_IN-rohan-medium**।
- पहले 16–20 मिनट वाला सारा काम पूरा करना है। उसके **बाद** सारे वीडियो की आवाज़ बदलनी है।
- हर चैप्टर में अपने हिसाब से pratham या rohan लगाओ (या मिलाकर), दोनों ठीक हैं।
- मॉडल: `pip install piper-tts`; फ़ाइलें `https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/<pratham|rohan>/medium/hi_IN-<name>-medium.onnx` (+ `.onnx.json`)। इसके लिए नेटवर्क में huggingface.co और us.aws.cdn.hf.co खुले होने चाहिए (सर ने जोड़े हैं)।
- उपयोग: `echo "पाठ" | python3 -m piper -m hi_pratham.onnx -f out.wav`। `build.py` में gTTS (लाइन ~163) की जगह यह लगाना है।

## 25 नवंबर — हैंडओवर 4 (Piper आवाज़ का काम पूरा)
- सभी 548 चैप्टर के वीडियो Piper की पुरुष आवाज़ों में दोबारा बनकर साइट पर हैं। कतार ख़ाली है, कोई FAIL नहीं, हर वीडियो 16–20 मिनट का है।
- आवाज़: `build.py` नाम के अक्षरों के योग (`sum(map(ord,name))`) के जोड़/विषम से `pratham` या `rohan` चुनता है। मॉडल `/home/claude/videos/voices/hi_pratham.onnx`, `hi_rohan.onnx` (+ `.json`) में हैं; सेशन बदले तो यहीं से कॉपी करें या huggingface से फिर लाएँ।
- लंबाई: `build.py` हर चैप्टर की गति नापकर `length_scale` तय करता है (लक्ष्य 18.8 मिनट, सीमा 0.8–1.8)। इस बार 15.6–15.9 मिनट वाले 12 वीडियो इसी लक्ष्य से दोबारा बने।
- `out_` फ़ोल्डर में `.piper2` निशान न हो तो build.py पुराना फ़ोल्डर मिटा देता है (पुरानी gTTS फ़ाइलें दोबारा इस्तेमाल नहीं होतीं)।
- कतार: `/home/claude/videos/jobs.txt` (लाइन: `name subject n`), `worker.sh` वही job छोड़ देता है जिसके `log_<name>.txt` में "EXIT 0" हो — दोबारा बनाना हो तो पहले वह log मिटाएँ। 3 worker चलाएँ; `/tmp/mon.sh <सेकंड>` उन्हें फिर चालू कर देता है। worker तभी चलते हैं जब सेशन सक्रिय हो; सर्वर रीस्टार्ट पर अधूरे job (log में EXIT नहीं) दोबारा लगाएँ।
- विषय-कुंजियाँ (jobs/qh के लिए): social, polsci, business, hindi, yoga, biology, geography, english, math/maths, economics, chemistry, physics, history, music, dance, sanskrit, science, computer। कक्षा 10 में अध्याय 2,3,4,5,6,8,10,11,12,14 का विषय `math` (repo class-10-b), बाक़ी (और कक्षा 9/11/12) `maths`; `tools/jobs_second.txt` में उन 10 का `maths` वाला दोहरा publish है।
- ext.py: स्तर 7, 8, 9 अब इस्तेमाल हो चुके हैं (9 = टॉप-अप); नया पास 10 से करें। ext स्क्रिप्टें `tools/e7/` में हैं। जिस चैप्टर का वीडियो अभी बन रहा हो उसे दोबारा लाइन में न लगाएँ।
- लिखने के नियम: संख्या/सूत्र हिंदी शब्दों में, अंग्रेज़ी देवनागरी में, कोई अंग्रेज़ी अक्षर के बाद ASCII अंक नहीं (Unicode subscript लें)।

## 26 नवंबर — हैंडओवर 5 (फ़ोटो वाली क्लासें)
- **फ़ोटो ज़रूर:** कला/योग/कंप्यूटर/संगीत जैसे विषयों के वीडियो में असली फ़ोटो हों (अंकुश सर की माँग)। content स्लाइड में `"img": "<file>", "cap": "<श्रेय>"`; `photo` kind भी है। फ़ोटो `/home/claude/videos/img/` में, नक़ल `_pipeline/images/` में, श्रेय `images/CREDITS.tsv` में।
- **फ़ोटो के स्रोत (allow हैं):** `tools/e10/pxh.py` (pxhere.com, CC0; `python3 pxh.py नाम "query" must-शब्द…`; स्लग में must-शब्द होना ज़रूरी, पर नतीजे अक्सर गलत/पश्चिमी — contact sheet से ज़रूर देखें, बुरे हटाएँ)। `tools/img.py` (Wikimedia Commons: सही फ़ोटो पर upload.wikimedia.org 429 से बहुत धीमा; Openverse रोज़ की सीमा से बंद हो जाता है)। Unsplash/Pexels/Pixabay बिना चाबी नहीं।
- `tools/e10/apply.py` (योग ch4–8) और `apply_cc.py` (कंप्यूटर) स्क्रिप्ट में img/cap जोड़ते हैं (केवल मौजूद फ़ाइल)। ext लेवल 10, 11 इस्तेमाल हो चुके — अगला 12।
- बने: c9 योग ch4–8 (फ़ोटो सहित), c10 computer ch1–4 (इंटरनेट, HTML5, XML, JavaScript)।
- बाक़ी: c9 finearts/homescience, c10 अन्य, c11/12 computer-multimedia-yoga, c11 English ch26–31, c11 Hindi, music/dance। हर वीडियो में फ़ोटो।

## 26 नवंबर रात — हैंडओवर 6
- सब वीडियो डिफ़ॉल्ट 1.25x (student.js में setR(1.25)).
- नई स्क्रिप्ट: c9_homescience ch1, c9_finearts ch1,4,5,6, c9 computer ch1–8 (cm_* फ़ोटो), yoga ch1–3 / music ch1,4,5,8 में फ़ोटो जोड़े।
- ext levels अब 14, 15 तक इस्तेमाल हुए → अगला 16।
- बाकी: dance 1–8, music 2,3,6,7 (फ़ोटो नहीं), c10/c11/c12 extras, c11 English ch26–31, पुराने सब अध्यायों में फ़ोटो।
- पुराना ऑडियो नहीं बचता (out_ डिरेक्टरी डिस्क के लिए मिटती है); रीबिल्ड में TTS दोबारा चलता है (मशीन का समय, usage नहीं)।
- Commons फ़ोटो: tools/e10/pri_plan.py चल रहा (/tmp/pri.log); सितार, तबला आ चुके → music ch4 रीबिल्ड करें।
- qh.sh से कतार में डालने से पहले ext पूरा करें, वरना बिल्ड टकराते हैं।

## 29 नवंबर
- फ़ोटो बग ठीक: build.py में फ़ोटो data-URI से एम्बेड (workers /home/claude/videos/build.py चलाते हैं, _pipeline की कॉपी sync रखें)।
- वर्कर शुरू करते समय PYTHONPATH=/home/claude/videos/scripts ज़रूरी, वरना सारे जॉब तुरंत फ़ेल।
- फ़ोटो वाले सभी चैप्टर दोबारा कतार में हैं (pending_jobs.txt)।

## 1 दिसंबर
- सब्जेक्ट कुंजी: साइट लंबी कुंजी (english, hindi, maths, science, social, biology…) इस्तेमाल करती है। छोटी कुंजी (eng, sci…) से publish करने पर डुप्लिकेट बनता है। chapters.json में 304 डुप्लिकेट मिलाकर हटाए।
- नए repo: class-9-c, class-10-c, class-11-b, class-11-c। publish.py में POOL है (सबसे कम भरा repo)। इनका .git blobless है (git fetch --filter=blob:none), ताकि डिस्क बचे।
- बाक़ी: main repo के videos/c12 में 1.3 GB है (सीमा 1 GB) → class-12-b बनवाकर कुछ विषय ले जाएँ (/home/claude/mig.py: move(src,dirs,dst) देखें; यह main repo के लिए अलग से लिखना होगा)।

## 6 दिसंबर नोट
- फ़ोटो का तेज़ रास्ता: `_pipeline/tools/e10/ov.py <file>` (Openverse; line `name|query`, हर query से 2 फ़ोटो `<name>a/b`, CREDITS अपने-आप)। हर फ़ोटो contact sheet में देखकर ही रखें; ग़लत वाले हटाएँ।
- पहले से बने स्क्रिप्ट में फ़ोटो जोड़ने के लिए: `tools/e10/addp.py "script:photo:label,..."` (मौजूदा फ़ोटो बने रहते हैं), फिर `tools/qh.sh script subj 0`।
- Wikimedia Commons बहुत धीमा (429); Openverse तेज़ है पर 429 पर `time.sleep(3)` ज़रूरी।
- सेशन रुकने पर workers मरते हैं: `/tmp/mon.sh` जैसा restart (PYTHONPATH=/home/claude/videos/scripts), अधूरे out_* जॉब दोबारा queue करें। चल रहे जॉब को qh.sh से दोबारा queue न करें (log हट जाता है)।

## 6 दिसंबर रात — नए विषयों की तैयारी (उर्दू/अरबी/फ़ारसी/बांग्ला/मैथिली/भोजपुरी/उच्च गणित…)
- आवाज़ें /home/claude/videos/voices में: ur_fasih, ar_kareem, fa_amir, bn_google (HuggingFace rhasspy/piper-voices से डाउनलोड हो जाता है); मैथिली/भोजपुरी/मगही = हिंदी आवाज़।
- फ़ॉन्ट /home/claude/videos/fonts: noto naskh arabic (उर्दू/अरबी/फ़ारसी), noto sans bengali। build.py में META["voice"]="ur_fasih" आदि और RTL (unicode-bidi:plaintext) जोड़ दिया; नमूना स्लाइड ठीक दिखीं।
- रुकावट: इन विषयों की बिहार की किताबों की चैप्टर-सूची (अनुक्रमणिका) नेट पर टेक्स्ट में नहीं मिली → सर से अनुक्रमणिका की फ़ोटो चाहिए (सिर्फ़ शीर्षकों की सूची; सामग्री हम अपने शब्दों में बनाएँगे)।

## 7 दिसंबर — सर का क्रम (बिना याद दिलाए, बारी-बारी करना)
1. फ़ोटो वाले बचे वीडियो (वर्कर चालू रखो, मरें तो /tmp/mon.sh)।
2. उर्दू कक्षा 9 (31), 10 (32), 11 (12) — सूचियाँ lists/urdu*.txt में। स्क्रिप्ट: META["voice"]="ur_fasih", say उर्दू लिपि में, c9_urdu_chN नाम, qh.sh से subj "urdu"। पहला नमूना c9_urdu_ch4 कतार में।
3. जितनी सूचियाँ मिलें (सर के स्क्रीनशॉट से: मैथिली 9, भोजपुरी 11, बांग्ला 12, उर्दू 12, फ़ारसी, अरबी, उच्च गणित) उतने विषय बनाओ। site पर विषय "जल्द आ रहा है" से बदलना, class 12 non-science → class-12-b repo (publish.py में जोड़ना)।
4. उसके बाद पुराने सभी वीडियो में बदलाव: (क) स्क्रीन पर छोटे बिंदु (3–4, 4–6 शब्द), आवाज़ पूरी बात बोले — कन्फ़्यूज़न कम; (ख) विज्ञान में ख़ुद-बनी एनिमेशन (बर्फ़ पिघलना, जलना, बुलबुले, रंग बदलना, जंग, भाप ~10 का सेट) — पहले बर्फ़ वाली टेस्ट करो।
5. सर के नियम: छोटी हिंदी, सवाल मत पूछो, रात 22–06 में बिना पूछे संदेश नहीं, पहले ख़ुद लाइट/डार्क में जाँचो।

## 7 दिसंबर दोपहर — उर्दू स्थिति
- build.py को /home/claude/videos/ में भी कॉपी करना ज़रूरी (वर्कर वहीं का इस्तेमाल करते हैं) — पहले पुरानी कॉपी से "rohan" आवाज़ आई थी।
- gen/poet.py (+ c9_poems.py, c10_poems.py, c9_more.py, c10_more.py) उर्दू कविता/गद्य साँचा बनाते हैं। लेखक/तथ्य पक्के हों तभी जोड़ो; अनजान लेखक वाले पाठ अनुक्रमणिका की फ़ोटो (लेखक के नाम सहित) आने पर।
- नमूना c11_urdu_ch2 जाँचा: स्लाइड ठीक, आवाज़ ur_fasih।
- एनिमेशन: anim/anim_lib.py (ice_melt, paper_burn, bubbles, color_change, rust, evaporate; सब ख़ुद-बनी SVG/CSS)। build.py में scene kind "anim" (points वैकल्पिक, cap, say)। tools/add_anim.py PLAN में (script: [(scene_index, anim)]) जोड़कर चलाओ → स्क्रिप्ट में डालता है; फिर videos/scripts में कॉपी, log हटाकर jobs.txt के अंत में जोड़ो। जोड़े गए: c9_sci_ch1/2/14, c10_sci_ch1/2, c11_phy_ch10, c11_chem_ch7।
- स्क्रीन के लंबे बिंदु: माध्यिका 4 शब्द; सिर्फ़ ~1.3% बिंदु 14+ शब्द के (कहानी/संवाद वाले) → पुराने वीडियो में स्वचालित छोटा नहीं किया। नए वीडियो में 3–5 बिंदु, छोटे।

## 10 दिसंबर — कक्षा 10 विज्ञान का अध्याय 5
- किताब में अध्याय 5 = "तत्वों का आवर्त वर्गीकरण" था, जो छूट गया था। स्क्रिप्ट `scripts/c10_sci_ch14.py` (स्लॉट 14, generator `gen/c10_sci_ch5_new.py`) है।
- पुराने स्लॉट 5–13 अब साइट पर अध्याय 6–14 दिखते हैं (`publish.py` में `disp`)। id/फ़ाइल नाम वही रहे।
- स्क्रिप्ट 4–13 में अध्याय नंबर और "अगली क्लास" वाली लाइन ठीक की; इन्हें दोबारा बनाने को कतार में डाला (पुराने वीडियो में अभी पुराना नंबर है)।
- मॉनिटर स्क्रिप्ट /tmp/mon.sh से पुराने mp4 मिटाने वाली लाइन हटाई (वह बने हुए वीडियो मिटा देती थी)।

## 13 दिसंबर शाम — हैंडओवर (नई आवाज़ + महिला शिक्षिका से सारे वीडियो दोबारा बनाना)
- सर का आदेश: **क्लास 9 से 12 तक सारे वीडियो** Kokoro आवाज़ `hf_alpha` और महिला शिक्षिका के साथ दोबारा बनें। सर को हर बार पूछना/बोलना न पड़े; अपने-आप चले।
- कतार: `_pipeline/pending_jobs.txt` (793 पंक्तियाँ `नाम विषय-कुंजी नंबर`, क्लास 9→12 क्रम; सबसे आगे c9_math, c9_sci)। इसे `/home/claude/videos/jobs.txt` में कॉपी करो। पहले से बने (log में "EXIT 0") वर्कर खुद छोड़ देता है।
- अब तक दोबारा बने: क्लास 9 — computer 8, dance 6, eng 10; क्लास 10 — लगभग 91 (SST आदि); क्लास 11 — 1; क्लास 12 — 0। बाकी सब पर अभी पुरानी पुरुष आवाज़ है।
- सेटअप (नई मशीन पर): (1) `pip install --break-system-packages kokoro-onnx soundfile`; (2) Kokoro मॉडल `/home/claude/kk/kokoro-v1.0.onnx` (325 MB) और `voices-v1.0.bin` (28 MB) GitHub releases (thewh1teagle/kokoro-onnx, model-files-v1.0) से — सर पहले इसकी अनुमति दे चुके हैं; (3) `mkdir -p /home/claude/videos/voices; echo hf_alpha > /home/claude/videos/voices/KOKORO_ON`; (4) `echo female > /home/claude/dco/_pipeline/char/who`; (5) `_pipeline/build.py` को `/home/claude/videos/` में कॉपी; (6) scripts को `/home/claude/videos/scripts/` में; `worker.sh`, `phase2.sh`, `cleanup.sh`, run.sh भी `_pipeline/` या `/home/claude/videos/` से। (7) class-* repos clone (publish.py के लिए)।
- वर्कर: `cd /home/claude/videos; rm -f jobs.stop; for k in 1 2 3; do PYTHONPATH=/home/claude/videos/scripts setsid nohup bash worker.sh >/dev/null 2>&1 </dev/null & done; (setsid nohup ./phase2.sh >/tmp/phase2.log 2>&1 </dev/null &)`। फिर ~590 सेकंड के `sleep` वाले foreground loop से सेशन जागा रखो (वरना मशीन बंद होकर वर्कर मर जाते हैं)।
- मशीन में सिर्फ़ 2 CPU; 3 वर्कर से ज़्यादा न चलाओ। हर वीडियो ~20–25 मिनट। डिस्क 6 GB से कम हो तो `cleanup.sh` चलाओ।
- सर की शिकायतें: बाक़ी वीडियो में अब भी पुरुष आवाज़ है; काम बार-बार रुका। इसलिए पहले क्लास 9 पूरी करो, और सर को हर बार साफ़ आँकड़े दो (कितने बने/कितने बाक़ी) — बढ़ा-चढ़ाकर मत बताओ।
- रुका हुआ (सर ने कहा "बाद में"): संस्कृत, मैथिली, उर्दू की अन्य क्लास की चैप्टर-सूचियाँ।
- साइट: login/home/footer में English Test Series (https://enguhsdhamuchak.netlify.app) और Word Meaning (https://vocabuhsdhamuchak.netlify.app) के "Click Here" बॉक्स लग चुके हैं।

## 13 दिसंबर रात — प्रगति (21:50)
- नई आवाज़ + महिला शिक्षिका वाले बन चुके (दोबारा न बनाएँ): c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 
- रोके हुए: फ़ोटो गायब वाले 192 (img/ में फ़ाइलें नहीं; repo में भी नहीं) और उर्दू 29 (piper ur आवाज़ नहीं)। सूची: scripts की img फ़ाइलें और _urdu_ नाम से छाँटें।
- चलाते समय build.py की /home/claude/videos वाली कॉपी में Kokoro चालू होने पर piper आवाज़ लोड करना बंद किया गया है।
- 14 दिसंबर 00:20 तक बन चुके (कुल): c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 
- 14 दिसंबर 02:50 तक बन चुके (कुल): c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch21 c9_hin_ch22 c9_hin_ch24 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_homescience_ch1 c9_homescience_ch2 c9_homescience_ch3 c9_homescience_ch4 c9_homescience_ch5 c9_homescience_ch6 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_music_ch1 c9_music_ch2 c9_music_ch4 c9_music_ch5 c9_san_ch13 c9_san_ch14 c9_san_ch15 c9_san_ch2 c9_san_ch6 c9_san_ch7 c9_san_ch8 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 
- 14 दिसंबर 07:00 तक बन चुके (कुल): c10_sst_ch1 c10_sst_ch12 c10_sst_ch15 c10_sst_ch9 c10_yoga_ch1 c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch21 c9_hin_ch22 c9_hin_ch24 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_homescience_ch1 c9_homescience_ch2 c9_homescience_ch3 c9_homescience_ch4 c9_homescience_ch5 c9_homescience_ch6 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_music_ch1 c9_music_ch2 c9_music_ch4 c9_music_ch5 c9_san_ch13 c9_san_ch14 c9_san_ch15 c9_san_ch2 c9_san_ch6 c9_san_ch7 c9_san_ch8 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 c9_sst_ch1 c9_sst_ch13 c9_sst_ch15 c9_sst_ch16 c9_sst_ch17 c9_sst_ch18 c9_sst_ch19 c9_sst_ch2 c9_sst_ch20 c9_sst_ch22 c9_sst_ch23 c9_sst_ch24 c9_sst_ch3 c9_sst_ch5 c9_yoga_ch1 c9_yoga_ch2 c9_yoga_ch3 c9_yoga_ch4 c9_yoga_ch5 c9_yoga_ch6 c9_yoga_ch7 c9_yoga_ch8 
- 14 दिसंबर 09:45 तक बन चुके (कुल): c10_bhojpuri_ch1 c10_bhojpuri_ch2 c10_bhojpuri_ch3 c10_bhojpuri_ch4 c10_bhojpuri_ch5 c10_bhojpuri_ch6 c10_bhojpuri_ch7 c10_computer_ch1 c10_computer_ch2 c10_computer_ch3 c10_computer_ch4 c10_computer_ch5 c10_computer_ch6 c10_computer_ch7 c10_computer_ch8 c10_dance_ch1 c10_dance_ch2 c10_dance_ch3 c10_dance_ch4 c10_dance_ch5 c10_dance_ch6 c10_dance_ch7 c10_dance_ch8 c10_economics_ch1 c10_economics_ch2 c10_sst_ch1 c10_sst_ch12 c10_sst_ch13 c10_sst_ch15 c10_sst_ch9 c10_yoga_ch1 c10_yoga_ch2 c10_yoga_ch3 c10_yoga_ch4 c10_yoga_ch5 c10_yoga_ch6 c10_yoga_ch7 c10_yoga_ch8 c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch21 c9_hin_ch22 c9_hin_ch24 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_homescience_ch1 c9_homescience_ch2 c9_homescience_ch3 c9_homescience_ch4 c9_homescience_ch5 c9_homescience_ch6 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_music_ch1 c9_music_ch2 c9_music_ch4 c9_music_ch5 c9_san_ch13 c9_san_ch14 c9_san_ch15 c9_san_ch2 c9_san_ch6 c9_san_ch7 c9_san_ch8 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 c9_sst_ch1 c9_sst_ch13 c9_sst_ch15 c9_sst_ch16 c9_sst_ch17 c9_sst_ch18 c9_sst_ch19 c9_sst_ch2 c9_sst_ch20 c9_sst_ch22 c9_sst_ch23 c9_sst_ch24 c9_sst_ch3 c9_sst_ch5 c9_yoga_ch1 c9_yoga_ch2 c9_yoga_ch3 c9_yoga_ch4 c9_yoga_ch5 c9_yoga_ch6 c9_yoga_ch7 c9_yoga_ch8 
- 14 दिसंबर 12:25 तक बन चुके (कुल): c10_bhojpuri_ch1 c10_bhojpuri_ch2 c10_bhojpuri_ch3 c10_bhojpuri_ch4 c10_bhojpuri_ch5 c10_bhojpuri_ch6 c10_bhojpuri_ch7 c10_computer_ch1 c10_computer_ch2 c10_computer_ch3 c10_computer_ch4 c10_computer_ch5 c10_computer_ch6 c10_computer_ch7 c10_computer_ch8 c10_dance_ch1 c10_dance_ch2 c10_dance_ch3 c10_dance_ch4 c10_dance_ch5 c10_dance_ch6 c10_dance_ch7 c10_dance_ch8 c10_economics_ch1 c10_economics_ch2 c10_economics_ch3 c10_economics_ch4 c10_economics_ch7 c10_eng_ch1 c10_eng_ch11 c10_eng_ch13 c10_eng_ch2 c10_eng_ch4 c10_eng_ch7 c10_eng_ch9 c10_finearts_ch1 c10_finearts_ch2 c10_finearts_ch3 c10_finearts_ch4 c10_finearts_ch5 c10_finearts_ch6 c10_hin_ch1 c10_hin_ch2 c10_hin_ch3 c10_hin_ch4 c10_hin_ch5 c10_hin_ch6 c10_hin_ch7 c10_hin_ch8 c10_sst_ch1 c10_sst_ch12 c10_sst_ch13 c10_sst_ch15 c10_sst_ch9 c10_yoga_ch1 c10_yoga_ch2 c10_yoga_ch3 c10_yoga_ch4 c10_yoga_ch5 c10_yoga_ch6 c10_yoga_ch7 c10_yoga_ch8 c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch21 c9_hin_ch22 c9_hin_ch24 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_homescience_ch1 c9_homescience_ch2 c9_homescience_ch3 c9_homescience_ch4 c9_homescience_ch5 c9_homescience_ch6 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_music_ch1 c9_music_ch2 c9_music_ch4 c9_music_ch5 c9_san_ch13 c9_san_ch14 c9_san_ch15 c9_san_ch2 c9_san_ch6 c9_san_ch7 c9_san_ch8 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 c9_sst_ch1 c9_sst_ch13 c9_sst_ch15 c9_sst_ch16 c9_sst_ch17 c9_sst_ch18 c9_sst_ch19 c9_sst_ch2 c9_sst_ch20 c9_sst_ch22 c9_sst_ch23 c9_sst_ch24 c9_sst_ch3 c9_sst_ch5 c9_yoga_ch1 c9_yoga_ch2 c9_yoga_ch3 c9_yoga_ch4 c9_yoga_ch5 c9_yoga_ch6 c9_yoga_ch7 c9_yoga_ch8 

## 14 दिसंबर शाम — ज़रूरी
- जॉब के विषय-नाम (math, eng, hin, sci, sst, san, bio...) साइट के नाम (maths, english, hindi...) से अलग हैं। publish.py अब बदलकर चढ़ाता है; 131 दोहरी प्रविष्टियाँ मिला दी गईं। हर बार /home/claude/videos/verify.py जैसी जाँच से साइट की सूची मिलाएँ।
- 204 फ़ोटो पुराने वीडियो से निकालकर _pipeline/images/ में डालीं; 16 वीडियो फ़ोटो के लिए अब भी रुके हैं, 29 उर्दू के।
- अब तक बन चुके: c10_bhojpuri_ch1 c10_bhojpuri_ch2 c10_bhojpuri_ch3 c10_bhojpuri_ch4 c10_bhojpuri_ch5 c10_bhojpuri_ch6 c10_bhojpuri_ch7 c10_computer_ch1 c10_computer_ch2 c10_computer_ch3 c10_computer_ch4 c10_computer_ch5 c10_computer_ch6 c10_computer_ch7 c10_computer_ch8 c10_dance_ch1 c10_dance_ch2 c10_dance_ch3 c10_dance_ch4 c10_dance_ch5 c10_dance_ch6 c10_dance_ch7 c10_dance_ch8 c10_economics_ch1 c10_economics_ch2 c10_economics_ch3 c10_economics_ch4 c10_economics_ch7 c10_eng_ch1 c10_eng_ch11 c10_eng_ch13 c10_eng_ch2 c10_eng_ch4 c10_eng_ch7 c10_eng_ch9 c10_finearts_ch1 c10_finearts_ch2 c10_finearts_ch3 c10_finearts_ch4 c10_finearts_ch5 c10_finearts_ch6 c10_hin_ch1 c10_hin_ch10 c10_hin_ch11 c10_hin_ch13 c10_hin_ch14 c10_hin_ch15 c10_hin_ch17 c10_hin_ch18 c10_hin_ch19 c10_hin_ch2 c10_hin_ch20 c10_hin_ch21 c10_hin_ch22 c10_hin_ch23 c10_hin_ch24 c10_hin_ch3 c10_hin_ch4 c10_hin_ch5 c10_hin_ch6 c10_hin_ch7 c10_hin_ch8 c10_hin_ch9 c10_homescience_ch1 c10_homescience_ch2 c10_homescience_ch3 c10_homescience_ch4 c10_homescience_ch5 c10_homescience_ch6 c10_maithili_ch4 c10_maithili_ch5 c10_maithili_ch6 c10_sst_ch1 c10_sst_ch12 c10_sst_ch13 c10_sst_ch15 c10_sst_ch24 c10_sst_ch9 c10_yoga_ch1 c10_yoga_ch2 c10_yoga_ch3 c10_yoga_ch4 c10_yoga_ch5 c10_yoga_ch6 c10_yoga_ch7 c10_yoga_ch8 c11_accountancy_ch1 c11_accountancy_ch2 c11_accountancy_ch3 c11_accountancy_ch4 c11_accountancy_ch5 c11_accountancy_ch6 c11_accountancy_ch7 c11_accountancy_ch8 c11_accountancy_ch9 c11_agriculture_ch1 c11_agriculture_ch10 c11_agriculture_ch11 c11_agriculture_ch2 c11_agriculture_ch3 c11_agriculture_ch4 c11_agriculture_ch5 c11_agriculture_ch6 c11_agriculture_ch7 c11_agriculture_ch8 c11_agriculture_ch9 c11_bio_ch1 c11_bio_ch12 c11_bio_ch14 c11_bio_ch15 c11_bio_ch17 c11_bio_ch18 c11_bio_ch19 c11_bio_ch2 c11_bio_ch4 c11_bio_ch7 c9_eng_ch10 c9_eng_ch11 c9_eng_ch15 c9_eng_ch16 c9_eng_ch17 c9_finearts_ch1 c9_finearts_ch2 c9_finearts_ch3 c9_finearts_ch4 c9_finearts_ch5 c9_finearts_ch6 c9_hin_ch1 c9_hin_ch12 c9_hin_ch17 c9_hin_ch18 c9_hin_ch2 c9_hin_ch20 c9_hin_ch21 c9_hin_ch22 c9_hin_ch24 c9_hin_ch5 c9_hin_ch6 c9_hin_ch7 c9_hin_ch9 c9_homescience_ch1 c9_homescience_ch2 c9_homescience_ch3 c9_homescience_ch4 c9_homescience_ch5 c9_homescience_ch6 c9_math_ch10 c9_math_ch12 c9_math_ch13 c9_math_ch14 c9_math_ch2 c9_math_ch3 c9_math_ch4 c9_math_ch7 c9_math_ch8 c9_math_ch9 c9_music_ch1 c9_music_ch2 c9_music_ch4 c9_music_ch5 c9_san_ch13 c9_san_ch14 c9_san_ch15 c9_san_ch2 c9_san_ch6 c9_san_ch7 c9_san_ch8 c9_sci_ch11 c9_sci_ch12 c9_sci_ch13 c9_sci_ch2 c9_sci_ch3 c9_sci_ch4 c9_sci_ch7 c9_sci_ch9 c9_sst_ch1 c9_sst_ch13 c9_sst_ch15 c9_sst_ch16 c9_sst_ch17 c9_sst_ch18 c9_sst_ch19 c9_sst_ch2 c9_sst_ch20 c9_sst_ch22 c9_sst_ch23 c9_sst_ch24 c9_sst_ch3 c9_sst_ch5 c9_yoga_ch1 c9_yoga_ch2 c9_yoga_ch3 c9_yoga_ch4 c9_yoga_ch5 c9_yoga_ch6 c9_yoga_ch7 c9_yoga_ch8 

## 14 दिसंबर रात — सर के भेजे वीडियो (इन्हें कभी मत बदलो/हटाओ)
- c9_english_01 और c10_english_01 का मुख्य वीडियो सर का है (speed:1)। c10_eng के पाठ 1 की किताब-पन्ने वाली जगहें धुंधली की गई हैं।
- class-10-c/revision/ के 3 गणित रिवीज़न वीडियो chapters.json के extra से अध्याय 3,4,6,8,9,10 पर दिखते हैं (speed:1)।
- सर के भेजे वीडियो हमेशा 1x पर खुलें; आवाज़ न बदलें; चढ़ाने से पहले किताब का पन्ना दिखे तो धुंधला करें।
- (बदलाव 15 दिसंबर) रिवीज़न वीडियो अब हर अध्याय में नहीं जुड़े; कक्षा 10 गणित में अलग चैप्टर 15–18 'रिवीज़न क्लास' हैं (chapters.json)। इन्हें हटाना/बदलना मत।

## 15 दिसंबर — इंट्रो संगीत
- सर का `where_answers_bloom.mp3` (`_pipeline/music/intro.mp3`, `/home/claude/videos/music/intro.mp3`) हर नए वीडियो के शुरुआती (title) सीन में हल्की आवाज़ में बजता है और "तो चलिए, शुरू करते हैं!" पर धीरे-धीरे ख़त्म होता है; टीचर की आवाज़ पूरी। build.py में लागू (volume 0.6)। पुराने बन चुके वीडियो में अभी नहीं जोड़ा। इस mp3 को बदलना/हटाना मत।
- सर ने सैंपल देखकर मंज़ूर किया (16:53): intro.mp3 अब चालू रहे, हर नए वीडियो में लगे। पुराने बन चुके वीडियो में नहीं जोड़ना जब तक सर न कहें।
- सर का आदेश (17:21): वीडियो के आख़िरी सीन में भी यही intro.mp3 अंत से लगभग 8 सेकंड पहले हल्का शुरू होकर वीडियो के अंत तक चले (fade-in 2.5s, अंत में fade-out)। build.py में लागू।
- साइट नियम (15 दिसंबर): क्लास/वीडियो ख़त्म होते ही वीडियो शुरुआत पर लौटे और "वीडियो फिर से देखें" वाला कवर दिखे (आख़िरी सीन अटका न रहे)। साइट के किसी भी लेख में यह न लिखें कि क्लास बिहार सरकार/शिक्षा विभाग दे रहा है; क्लास धामुचक विद्यालय की ओर से निःशुल्क है।

- 15 दिसंबर: सर के जीव-विज्ञान ग्रिड (sir_bio_*.jpg) c9_sci_ch6, c10_sci_ch5/6/7/13, c12_bio_ch7/12 में; नालंदा ग्रिड (sir_nal_*.jpg) c12_his_ch4 और c12_his_ch2 में लगे। फिर से बनने के लिए jobs में आगे रखे।

- 15 दिसंबर 20:07: म्यूज़िक वीडियो के पहले ही सेकंड से चले (गाने की शुरुआती ~1.9 सेकंड ख़ामोशी काटी, फ़ेड-इन 0.3 s)। सर ने कहा: टैप करते ही म्यूज़िक चालू होना चाहिए।
- 2026-12-16 13:58: सर के कहने पर c9_eng ch1–17 को म्यूज़िक के साथ दोबारा बनाने के लिए jobs.txt के शुरू में डाला (पुराने वीडियो में म्यूज़िक नहीं था)।
- 2026-12-17 15:05: c9_eng ch2/3/5 की टूटी फ़ोटो हटाकर दोबारा क़तार में; 26 म्यूज़िक-रीबिल्ड के पुराने लॉग हटाकर क़तार में (worker EXIT 0 वाले जॉब छोड़ देता है, इसलिए लॉग हटाना ज़रूरी)।

## 18 दिसंबर — Grammar / Writing / Revision सेक्शन (नोट)
- English Grammar (class 9:7, 10:10, 11:18, 12:14) और Writing (9:5, 10:6, 11:5, 12:5): ids `c{cls}_english_51..`, group "grammar". हर वीडियो में motion + speak_screen (जो स्क्रीन पर लिखा वही बोला जाए) + "उदाहरण" slide + 3 Fill in the Blanks (gram/extras.py, apply_extras.py; scripts दोबारा बनें तो apply_extras.py फिर चलाएँ)।
- Hindi व्याकरण/लेखन: 9:14, 10:10, 11:6, 12:6 (gram/h*.py, hlib.py)। Sanskrit: 9:7, 10:7 (s9.py, s10.py, slib.py)। Maths revision: 9:3, 10:3; Science revision: 9:1, 10:1 (gram/m9.py, mlib.py, flag `letters`)।
- English उच्चारण: ipa2dev.py English शब्द देवनागरी में बदलकर Hindi voice `hf_alpha` से बोलता है (राम→राम, sin→साइन)।
- publish.py: number>=50 और subject english/hindi/sanskrit/maths/science → group "grammar"; class-12 english/hindi grammar → repo class-10-b।
- job नाम: `c9_hin_ch51 hin 51`, `c9_san_ch51 san 51`, `c9_math_ch51 math 51`, `c9_sci_ch51 sci 51`।
- student.js header subject के अनुसार; cache-bust v=20261218f।
- Question/model paper नहीं जोड़ने (सर ने मना किया)।

## 19 दिसंबर — Exam Preparation
- होम पर "🎯 Exam Preparation" बैनर → #exam (Model Paper / Previous Year Questions / Notes) → विषय → PDF सूची। chapters.json में group: papers / pyq / examnotes (number 9000+ रखो, ताकि टीचर पैनल के चैप्टर से न मिले); PDF फ़ील्ड `pdf` = /exam/<नाम>.pdf।
- PDF बनाने का कोड: _pipeline/papers/pdfgen.py (HTML→Chromium PDF, रंगीन कवर, हल-बॉक्स, टिप-बॉक्स, फ़ुटर में "Created by Ankush Sir / by UHS Dhamuchak"), उदाहरण m10pdf.py।
- सिर्फ़ अपने बनाए अभ्यास पेपर; असली बोर्ड पेपर तभी जब सर PDF दें (हर साल का बड़ा बैनर, नया साल नए पेज से)। बाहरी साइट का नाम/सामग्री कभी नहीं।
