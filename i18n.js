// हिन्दी ⇄ English: पूरी साइट की भाषा बदलने वाला छोटा अनुवादक (सिर्फ़ दिखने वाला पाठ; वीडियो/नोट्स की भाषा अलग)
(function () {
  const KEY = "dco_lang";
  let lang = "hi";
  try { lang = localStorage.getItem(KEY) || "hi"; } catch (e) {}
  const D = {
"📘 English सीखें — बिल्कुल फ्री":"📘 Learn English — completely free","कक्षा 9–12 · चैप्टर के टेस्ट, ग्रामर, पुराने बोर्ड प्रश्न":"Class 9–12 · chapter tests, grammar, old board questions","Vocabulary — शब्दों के अर्थ आसान भाषा में":"Vocabulary — word meanings in simple language","अगर ऊपर के बटन से न खुले, तो नीचे का लिंक कॉपी करके ब्राउज़र में पेस्ट करें:":"If the button above does not open, copy the link below and paste it in your browser:","✨ इस साइट पर आपको क्या-क्या मिलेगा?":"✨ What will you get on this site?",
"🎬 हर अध्याय की वीडियो क्लास":"🎬 Video class for every chapter","कक्षा 9–12 · सभी विषय · आसान भाषा में":"Classes 9–12 · all subjects · in simple language",
"📄 हर चैप्टर की PDF":"📄 PDF for every chapter","इंडेक्स जैसे साफ़ नोट्स, रंगीन और प्रिंट योग्य":"Clean index-style notes, colourful and printable",
"📝 अभ्यास प्रश्न और सार":"📝 Practice questions & summary","परीक्षा की तैयारी के लिए":"For exam preparation",
"🧠 हर चैप्टर का क्विज़":"🧠 Quiz for every chapter","खुद को जाँचें, तुरंत नतीजा":"Test yourself, instant result",
"🆓 100% फ्री":"🆓 100% Free","कोई फ़ीस नहीं, कोई छिपा खर्च नहीं":"No fees, no hidden cost",
"📱 मोबाइल पर कभी भी":"📱 Anytime on mobile","जहाँ छोड़ा था, वहीं से आगे शुरू":"Continue right where you left off",
"🌐 भाषा / Language:":"🌐 भाषा / Language:","🌐 हिन्दी / English":"🌐 Hindi / English","ऊपर के बटन से भाषा बदलें":"Change language with the button above",
"उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक":"Upgraded Higher Secondary School, Dhamuchak",
"उत्क्रमित उच्च माध्यमिक (+2) विद्यालय, धामुचक":"Upgraded Higher Secondary (+2) School, Dhamuchak",
"स्मार्ट क्लासरूम — उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक":"Smart Classroom — Upgraded Higher Secondary School, Dhamuchak",
"रजौली, नवादा (बिहार)":"Rajauli, Nawada (Bihar)","अंचल रजौली · जिला नवादा · बिहार":"Block Rajauli · District Nawada · Bihar",
"धामुचक स्कूल के बच्चों के लिए ऑनलाइन फ्री क्लास":"Free online classes for the children of Dhamuchak School",
"लोड हो रहा है":"Loading","लोड हो रहा है…":"Loading…","स्वागत":"Welcome","कक्षा":"Class","अध्याय":"Chapter",
"डेमो मोड — Firebase जोड़ने पर असली साइट चालू होगी":"Demo mode — the real site starts once Firebase is added","Logout":"Logout","ठीक है":"OK","नहीं":"No","हाँ":"Yes","रद्द करें":"Cancel","सेव करें":"Save","हाँ/नहीं":"Yes/No","बंद करें":"Close","चुनें":"Choose",
"शुरू करें":"Start","जारी है":"In progress","नया":"New","जल्द आ रहा है":"Coming soon","पीछे":"Back","← पीछे":"← Back","← पिछला चैप्टर":"← Previous chapter",
"अगला चैप्टर →":"Next chapter →","पूरी स्क्रीन":"Full screen","फिर कोशिश करें":"Try again","फिर से प्ले करें":"Play again",
"पढ़ाई शुरू करें →":"Start studying →","लॉगिन यहाँ करें":"Login here","लॉगिन नीचे करें":"Login below",
"Logout करें":"Log out","हाँ, Logout":"Yes, log out","Logout करें?":"Log out?",
"Logout करने के बाद दोबारा खोलने के लिए फिर से नाम, कक्षा और स्कूल का UDISE कोड डालना होगा। Logout करें?":"After logging out you will need to enter your name, class and school UDISE code again. Log out?",
"नाम, कक्षा और UDISE कोड डालें।":"Enter your name, class and UDISE code.","अपना नाम लिखें।":"Enter your name.","अपनी कक्षा चुनें।":"Choose your class.",
"स्कूल का UDISE कोड डालें।":"Enter the school UDISE code.","UDISE कोड गलत है। अपने स्कूल का सही कोड डालें।":"Wrong UDISE code. Enter your school's correct code.",
"जाँच हो रही है…":"Checking…","आपका login रुक गया है। फिर से login करें या टीचर से संपर्क करें।":"Your login has stopped. Log in again or contact the teacher.",
"इंटरनेट चालू करके फिर कोशिश करें।":"Turn on the internet and try again.","कुछ गड़बड़ हुई:":"Something went wrong:",
"लोड नहीं हो पाया। इंटरनेट देखकर फिर कोशिश करें।":"Could not load. Check the internet and try again.",
"चैप्टर लोड हो रहे हैं…":"Loading chapters…","विषय लोड हो रहे हैं…":"Loading subjects…","Quiz लोड हो रहा है…":"Loading quiz…",
"इस विषय के चैप्टर अभी नहीं जुड़े हैं।":"Chapters for this subject have not been added yet.","टीचर जल्द ही जोड़ेंगे।":"The teacher will add them soon.",
"इस चैप्टर का वीडियो जल्द आएगा।":"The video for this chapter is coming soon.","तब तक नीचे के नोट्स पढ़ें।":"Read the notes below until then.",
"इस चैप्टर का Quiz जल्द आएगा":"The quiz for this chapter is coming soon",
"अपना संकाय (Stream) चुनें":"Choose your stream","— विषय चुनें और वीडियो देखें":"— choose a subject and watch videos",
"कोई भी चैप्टर खोजें…":"Search any chapter…","कुछ नहीं मिला 🤔 दूसरा शब्द लिखकर देखो":"Nothing found 🤔 try another word",
"डार्क / लाइट मोड":"Dark / Light mode","जहाँ छोड़ा था वहीं से शुरू करो":"Continue from where you left","पिछली बार यहाँ थे ·":"Last time you were at ·",
"वीडियो चलाएँ":"Play video","वीडियो प्ले करें":"Play video","▶ वीडियो":"▶ Video","📝 नोट्स":"📝 Notes","📄 हर चैप्टर की PDF (इंडेक्स जैसी नोट्स)":"📄 PDF of every chapter (index-style notes)","📝 अभ्यास प्रश्न और सार":"📝 Practice questions & summary",
"✓ पूरा":"✓ Done","✓ पूरा हुआ":"✓ Completed","📄 PDF डाउनलोड करें":"📄 Download PDF","जवाब देखें 👀":"Show answer 👀",
"🧠 आज का सवाल":"🧠 Question of the day","💡 आज का विचार":"💡 Thought of the day","आज का संदेश":"Today's message","पंकज सर":"Pankaj Sir",
"(प्रधानाध्यापक) ·":"(Headmaster) ·","🏫 प्रस्तुति:":"🏫 Presented by:","अपने स्कूल के साथ":"With your school","घर बैठे पढ़ाई,":"Study from home,",
"सर्वाधिकार सुरक्षित":"All rights reserved","कॉपीराइट उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक":"Copyright Upgraded Higher Secondary School, Dhamuchak",
"शिक्षा विभाग, बिहार सरकार":"Department of Education, Government of Bihar",
"🎓 100% फ्री · कक्षा 9–12":"🎓 100% Free · Classes 9–12","🎓 कक्षा 9–12 · हर विषय की वीडियो क्लास":"🎓 Classes 9–12 · Video class for every subject",
"🎬 वीडियो क्लास":"🎬 Video class","🎬 हर अध्याय की वीडियो क्लास":"🎬 Video class for every chapter","📱 मोबाइल पर कभी भी":"📱 Anytime on mobile",
"📚 Bihar Board · हर चैप्टर की लंबी क्लास":"📚 Bihar Board · Full-length class for every chapter","🔥 नए वीडियो रोज़ आ रहे हैं — जुड़े रहो":"🔥 New videos coming every day — stay with us",
"✅ बिल्कुल सही!":"✅ Absolutely right!","❌ ग़लत — सही जवाब हरे रंग में है":"❌ Wrong — the correct answer is in green","🎉 Correct! शाबाश!":"🎉 Correct! Well done!",
"Perfect Score! आप तो स्टार हो! 🌟":"Perfect Score! You are a star! 🌟","बहुत बढ़िया! ऐसे ही आगे बढ़ो 💪":"Very good! Keep going 💪",
"कोई बात नहीं, वीडियो दोबारा देखो और फिर कोशिश करो 📖":"No problem, watch the video again and try once more 📖",
"सुप्रभात":"Good morning","शुभ दोपहर":"Good afternoon","शुभ संध्या":"Good evening","शुभ रात्रि":"Good night",
"नई सुबह, नई पढ़ाई — चलो शुरू करें!":"A new morning, new learning — let's begin!","थोड़ा पढ़कर समय पर सो जाना 😴":"Study a little and sleep on time 😴",
"खाना खाकर थोड़ा आराम, फिर थोड़ी पढ़ाई 📚":"Rest a little after lunch, then study a bit 📚","शाम की पढ़ाई सबसे अच्छी याद रहती है ✨":"Evening study is remembered best ✨",
"स्वतंत्रता दिवस की शुभकामनाएँ! जय हिंद":"Happy Independence Day! Jai Hind","गणतंत्र दिवस की शुभकामनाएँ! जय हिंद":"Happy Republic Day! Jai Hind",
"शिक्षक दिवस की शुभकामनाएँ! अपने गुरुजनों को धन्यवाद कहो":"Happy Teachers' Day! Thank your teachers","बाल दिवस की ढेरों शुभकामनाएँ!":"Warm wishes on Children's Day!",
"गांधी जयंती — सत्य और अहिंसा का दिन":"Gandhi Jayanti — the day of truth and non-violence","शुभ दीपावली! ज्ञान का दीया हमेशा जलता रहे":"Happy Diwali! May the lamp of knowledge always burn",
"छठ पूजा की हार्दिक शुभकामनाएँ! जय छठी मइया":"Heartfelt wishes on Chhath Puja! Jai Chhathi Maiya","होली की रंग-भरी शुभकामनाएँ! रंग खेलो, पढ़ाई भी करो":"Happy Holi! Play with colours, and study too",
"सरस्वती पूजा की शुभकामनाएँ! माँ सरस्वती का आशीर्वाद बना रहे":"Happy Saraswati Puja! May Maa Saraswati's blessings stay with you","नया साल मुबारक! इस साल और आगे बढ़ना है":"Happy New Year! Let's go further this year",
"अच्छी आदतें बनाओ: समय पर उठो, समय पर पढ़ो, समय पर सोओ। ⏰":"Build good habits: wake up on time, study on time, sleep on time. ⏰",
"अच्छी नींद और अच्छा खाना भी पढ़ाई का हिस्सा है।":"Good sleep and good food are part of studying too.","अनुशासन ही सफलता की पहली सीढ़ी है। 🪜":"Discipline is the first step to success. 🪜",
"अपने गुरुजनों का सम्मान करो, ज्ञान अपने आप आएगा। 🙏":"Respect your teachers and knowledge will come by itself. 🙏","आज का छोटा कदम, कल की बड़ी जीत बनेगा। 🚶‍♂️🏆":"Today's small step will become tomorrow's big win. 🚶‍♂️🏆",
"आज की मेहनत, कल की कामयाबी।":"Today's effort, tomorrow's success.","आज जो सीखा, उसे किसी दोस्त को समझाओ — दोनों की पढ़ाई पक्की। 🤝":"Explain what you learned today to a friend — both of you will remember it. 🤝",
"आपकी मेहनत ही आपकी पहचान बनेगी। ✨":"Your hard work will become your identity. ✨","कठिन चैप्टर से भागो मत, उसे दो बार पढ़ो — आसान लगेगा। 🔁":"Don't run from a hard chapter, read it twice — it will feel easy. 🔁",
"किताब और मेहनत — ये दो दोस्त कभी धोखा नहीं देते। 📚":"Books and hard work — these two friends never betray you. 📚","किताब सबसे अच्छी दोस्त है — कभी धोखा नहीं देती।":"A book is the best friend — it never betrays you.",
"गलतियों से डरो मत, उनसे सीखो — यही असली पढ़ाई है। 📘":"Don't fear mistakes, learn from them — that is real learning. 📘","गलती करना बुरा नहीं, उससे न सीखना बुरा है।":"Making a mistake is not bad; not learning from it is.",
"छोटे-छोटे कदम भी मंज़िल तक पहुँचाते हैं।":"Even small steps reach the destination.","जिस सवाल पर अटके हो, उसे पूछो — पूछना समझदारी है। 🙋":"Ask the question you are stuck on — asking is wisdom. 🙋",
"जो आज पढ़ेगा, वही कल आगे बढ़ेगा। 🚀":"Whoever studies today will move ahead tomorrow. 🚀","जो आज सीखा, उसे किसी दोस्त को समझाओ — पक्का याद रहेगा।":"Explain today's lesson to a friend — you will remember it well.",
"जो रोज़ दोहराता है, वही परीक्षा में मुस्कुराता है। 😊":"One who revises daily smiles in the exam. 😊","जो सवाल समझ न आए, उसे पूछने में शर्म मत करो।":"Don't feel shy to ask a question you don't understand.",
"दूसरों से नहीं, कल वाले खुद से आगे निकलो।":"Don't compete with others — beat yesterday's you.","धामुचक के बच्चे किसी से कम नहीं — खुद पर भरोसा रखो! 🇮🇳":"Dhamuchak's children are second to none — believe in yourself! 🇮🇳",
"ध्यान से पढ़ा एक घंटा, बिना ध्यान के पाँच घंटों से बेहतर है। 🎯":"One focused hour beats five unfocused hours. 🎯","पढ़ाई के साथ अच्छे इंसान बनना भी ज़रूरी है। 💛":"Along with studies, being a good person matters too. 💛",
"पढ़ाई बोझ नहीं, अपने भविष्य में निवेश है। 🌱":"Studying is not a burden, it is an investment in your future. 🌱","पढ़ाई में सबसे बड़ा हथियार है — दोहराना (Revision)।":"The biggest weapon in studies is revision.",
"परीक्षा से डरना नहीं, तैयारी से उसे जीतना है। 🏅":"Don't fear the exam, win it with preparation. 🏅","बड़ा सोचो, छोटे से शुरू करो, अभी शुरू करो।":"Think big, start small, start now.",
"बड़े सपने देखो, पर शुरुआत आज के छोटे काम से करो। 🌄":"Dream big, but start with today's small task. 🌄","मंज़िल दूर लगे तो मुड़कर देखो, कितना आगे आ चुके हो! 🌈":"If the goal feels far, look back at how far you've come! 🌈",
"माता-पिता के सपनों को अपनी मेहनत से सच कीजिए। 🙏":"Make your parents' dreams come true with your hard work. 🙏","मेहनत का कोई शॉर्टकट नहीं होता। रोज़ एक चैप्टर, और सफलता पक्की। 💪":"There is no shortcut to hard work. One chapter a day, and success is certain. 💪",
"मोबाइल को खेल का नहीं, ज्ञान का साधन बनाइए। 📱✨":"Make your mobile a tool for knowledge, not just games. 📱✨","मोबाइल को पढ़ाई का साथी बनाओ, समय बर्बाद करने का नहीं।":"Make your mobile a study partner, not a time-waster.",
"रोज़ थोड़ा-थोड़ा पढ़ना, एक दिन बहुत पढ़ने से अच्छा है।":"Studying a little every day beats studying a lot in one day.","रोज़ थोड़ा-थोड़ा, बूँद-बूँद से सागर भरता है। 🌊":"A little every day — drop by drop the ocean fills. 🌊",
"विद्या सबसे बड़ा धन है। हर दिन थोड़ा सीखिए, कल आप खुद पर गर्व करेंगे। 🌟":"Knowledge is the greatest wealth. Learn a little every day and you will be proud of yourself tomorrow. 🌟",
"शिक्षा वह दीपक है जो जीवन भर रास्ता दिखाता है। 🪔":"Education is the lamp that lights the way for life. 🪔","सच्चाई और ईमानदारी — यही सबसे बड़ी डिग्री है। 🤍":"Truth and honesty — that is the greatest degree. 🤍",
"सपने वो नहीं जो सोते में आएँ, सपने वो हैं जो सोने न दें। मेहनत करो!":"Dreams are not what you see in sleep, but what won't let you sleep. Work hard!","समय की कद्र करो — बीता समय लौटकर नहीं आता। ⏳":"Value time — time gone never returns. ⏳",
"समय की कद्र करो, समय तुम्हारी कद्र करेगा।":"Value time and time will value you.","स्कूल आपका परिवार है — हम सब आपके साथ हैं। 🏫":"The school is your family — we are all with you. 🏫",
"स्वस्थ शरीर में ही स्वस्थ मन रहता है — खेलो भी, पढ़ो भी। ⚽📖":"A healthy mind lives in a healthy body — play and study. ⚽📖","हर दिन कुछ नया सीखो — यही असली कमाई है।":"Learn something new every day — that is the real earning.",
"हर दिन खुद से एक वादा: कल से थोड़ा बेहतर बनूँगा। 🌟":"Every day a promise to yourself: I'll be a little better than yesterday. 🌟","हार मान लेना ही असली हार है, कोशिश जारी रखो। 🔥":"Giving up is the only real defeat, keep trying. 🔥","हार मान लेना ही असली हार है।":"Giving up is the only real defeat."
  };
  // संख्या वाले पैटर्न
  const R = [
    [/^अध्याय (\d+)\s*[–-]\s*(.*)$/, (m, a, b) => "Chapter " + a + " – " + T(b)],
    [/^अध्याय (\d+)$/, "Chapter $1"], [/^कक्षा (\d+)$/, "Class $1"], [/^कक्षा (\d+) (.*)$/, (m, a, b) => "Class " + a + " " + T(b)],
    [/^(\d+) चैप्टर$/, "$1 chapters"], [/^(\d+) पूरे$/, "$1 done"], [/^(\d+)\/(\d+) पूरे$/, "$1/$2 done"],
    [/^(\d+) चैप्टर · (\d+) पूरे$/, "$1 chapters · $2 done"], [/^(⏱ )?(\d+) मिनट$/, "$1$2 min"], [/^· (\d+) मिनट$/, "· $1 min"],
    [/^(\d+)% हो गया — आगे देखो$/, "$1% done — keep going"], [/^वीडियो प्ले करें · (\d+)% देखा$/, "Play video · $1% watched"],
    [/^(.*) · कक्षा (\d+)$/, (m, a, b) => a + " · Class " + b], [/^(\d+)% पढ़ा$/, "$1% studied"],
    [/^पिछले ~?10 मिनट में खोलने वाले$/, "Opened in the last ~10 minutes"],
    [/^🔒 PDF · पूरी क्लास देखने पर खुलेगा · (.*)$/, "🔒 PDF · opens after watching the full class · $1"]
  ];
  const DM = {"सोमवार":"Monday","मंगलवार":"Tuesday","बुधवार":"Wednesday","गुरुवार":"Thursday","शुक्रवार":"Friday","शनिवार":"Saturday","रविवार":"Sunday",
    "जनवरी":"January","फ़रवरी":"February","फरवरी":"February","मार्च":"March","अप्रैल":"April","मई":"May","जून":"June","जुलाई":"July","अगस्त":"August","सितंबर":"September","सितम्बर":"September","अक्टूबर":"October","नवंबर":"November","नवम्बर":"November","दिसंबर":"December","दिसम्बर":"December"};
  const DT = new RegExp(Object.keys(DM).join("|"), "g");
  let titles = {}, subj = {};
  const reD = /[ऀ-ॿ]/;
  function T(s) {
    if (!s || !reD.test(s)) return s;
    const t = s.trim(); if (!t) return s;
    let r = D[t] || titles[t] || subj[t];
    if (!r) for (const [re, to] of R) { if (re.test(t)) { r = t.replace(re, to); break; } }
    if (!r) {   // शुरू में emoji/चिह्न हों तो उन्हें छोड़कर बाक़ी का अनुवाद
      const m = t.match(/^([^ऀ-ॿA-Za-z0-9(]+)\s*([ऀ-ॿ].*)$/);
      if (m) { const x = T(m[2]); if (x !== m[2]) r = m[1] + " " + x; }
    }
    if (!r) {   // "हिन्दी (Hindi)" → "Hindi"
      const m = t.match(/^[ऀ-ॿ][^()]*\(([A-Za-z][^()]*)\)\s*$/);
      if (m) r = m[1];
    }
    if (!r && DT.test(t)) r = t.replace(DT, (w) => DM[w]);   // तारीख़
    return r ? s.replace(t, r) : s;
  }
  const A = ["placeholder", "title", "aria-label", "alt"];
  const orig = new WeakMap();
  function node(n) {
    if (n.nodeType === 3) {
      if (n.parentNode && n.parentNode.closest && n.parentNode.closest(".langsw")) return;
      const o = n.__o !== undefined ? n.__o : n.nodeValue;
      if (n.__o === undefined && !reD.test(o)) return;
      if (n.__o !== undefined && n.__t !== n.nodeValue) { n.__o = n.nodeValue; }   // पाठ बदल गया
      const src = n.__o !== undefined ? n.__o : n.nodeValue;
      const v = lang === "en" ? T(src) : src;
      if (n.__o === undefined) n.__o = src;
      n.__t = v; if (n.nodeValue !== v) n.nodeValue = v;
    } else if (n.nodeType === 1) {
      if (/^(SCRIPT|STYLE|VIDEO)$/.test(n.tagName)) return;
      for (const a of A) if (n.hasAttribute && n.hasAttribute(a)) {
        const k = "__o_" + a; const cur = n.getAttribute(a);
        if (n[k] === undefined || (n[k + "t"] !== cur)) n[k] = cur;
        const v = lang === "en" ? T(n[k]) : n[k]; n[k + "t"] = v; if (cur !== v) n.setAttribute(a, v);
      }
      for (const c of n.childNodes) node(c);
    }
  }
  let busy = false;
  function run(root) { if (busy) return; busy = true; try { node(root || document.body); } finally { busy = false; } }
  const mo = new MutationObserver((ms) => {
    if (busy) return; busy = true;
    try { mark(); for (const m of ms) { if (m.type === "characterData") node(m.target); else for (const n of m.addedNodes) node(n); if (m.type === "attributes") node(m.target); } }
    finally { busy = false; }
  });
  function mark() { document.querySelectorAll(".langsw button").forEach((b) => b.classList.toggle("on", b.dataset.l === lang)); }
  function setLang(l) {
    lang = l; try { localStorage.setItem(KEY, l); } catch (e) {}
    document.documentElement.lang = l === "en" ? "en" : "hi";
    run(); document.title = l === "en" ? T(document.title) : (document.__ot || document.title);
    mark();
  }
  function init() {
    document.__ot = document.title;
    document.addEventListener("click", (e) => { const t = e.target.closest && e.target.closest(".langsw button"); if (t) setLang(t.dataset.l); });
    mo.observe(document.body, { childList: true, subtree: true, characterData: true });
    fetch("chapters.json").then((r) => r.json()).then((d) => { d.forEach((c) => { if (c.title && c.title_en) titles[c.title] = c.title_en; }); if (lang === "en") run(); }).catch(() => {});
    import("./config.js").then((m) => { const all = (g) => (Array.isArray(g) ? g : Object.values(g || {})).flat(Infinity); const add = (x) => { if (x && x.name && x.en && reD.test(x.name)) subj[x.name] = x.en; };
      (m.STREAMS || []).forEach(add);
      const walk = (o) => { if (!o) return; if (Array.isArray(o)) o.forEach(walk); else if (typeof o === "object") { if (o.name && o.en) add(o); Object.values(o).forEach(walk); } };
      try { walk(m); ['9','10','11','12'].forEach((c) => (c > 10 ? ['science','arts','commerce'] : [undefined]).forEach((st) => { try { walk(m.subjectGroups(c, st)); } catch (e) {} })); } catch (e) {} if (lang === "en") run(); }).catch(() => {});
    if (lang === "en") setLang("en");
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
