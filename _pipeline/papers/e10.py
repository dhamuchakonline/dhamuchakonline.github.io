# -*- coding: utf-8 -*-
from mk import *
G="English Grammar"
M=[
("She ___ to school every day.",["go","goes","going","gone"],2,"Tenses","Subject she (singular) के साथ Simple Present में verb में s/es लगता है, इसलिए goes।","He/She/It + V1 + s/es।","Easy"),
("I have ___ my homework.",["do","did","done","doing"],3,"Tenses","have के बाद Past Participle (V3) आता है: done।","have/has/had + V3।","Easy"),
("He is ___ honest man.",["a","an","the","no article"],2,"Articles","honest का h नहीं बोला जाता, पहली ध्वनि स्वर जैसी है, इसलिए an।","लिखावट नहीं, उच्चारण देखिए।","Medium"),
("The sun rises ___ the east.",["on","at","in","from"],3,"Prepositions","दिशा के साथ in the east।","in the east/west/north/south।","Easy"),
("Choose the synonym of 'brave':",["timid","courageous","weak","lazy"],2,"Vocabulary","brave = courageous (साहसी)।","timid का अर्थ डरपोक है।","Easy"),
("Choose the antonym of 'ancient':",["old","modern","past","historic"],2,"Vocabulary","ancient (प्राचीन) का विलोम modern (आधुनिक)।","old, ancient का पर्याय है, विलोम नहीं।","Easy"),
("He said, 'I am happy.' (Indirect)",["He said that he was happy.","He said that I was happy.","He says that he is happy.","He said he is happy."],1,"Narration","Present Simple का Past Simple बनता है: am → was, I → he।","Reporting verb past हो तो reported speech का tense पीछे जाता है।","Medium"),
("The letter ___ by Ram. (write)",["wrote","is written","was written","has wrote"],3,"Voice","Simple past के Passive में was/were + V3 आता है।","Passive = be + V3।","Medium"),
("Neither of the boys ___ present.",["are","were","is","have"],3,"Subject-Verb Agreement","Neither एकवचन माना जाता है, इसलिए is।","Each, either, neither के साथ singular verb।","Medium"),
("One-word substitution: a person who writes books",["Author","Actor","Doctor","Teacher"],1,"Vocabulary","Author वह जो पुस्तकें लिखता है।","One word आम तौर पर परीक्षा में पूछा जाता है।","Easy"),
("'A piece of cake' means:",["a slice","very easy","tasty","expensive"],2,"Idioms","A piece of cake का अर्थ है बहुत आसान काम।","Idiom का शाब्दिक अर्थ न लें।","Easy"),
("I ___ him since 2010.",["know","knew","have known","am knowing"],3,"Tenses","since के साथ Present Perfect: have known।","since/for के साथ Present Perfect (Continuous)।","Medium"),
("If it rains, we ___ at home.",["stay","will stay","stayed","would stay"],2,"Conditionals","If + Simple Present, will + V1 (सच्ची संभावना)।","Type 1 conditional।","Medium"),
("He is taller ___ his brother.",["than","then","from","as"],1,"Comparison","तुलना में comparative degree के साथ than आता है।","then समय का शब्द है, तुलना का नहीं।","Easy"),
("Plural of 'child' is:",["childs","childen","children","childrens"],3,"Nouns","child का अनियमित बहुवचन children है।","man-men, woman-women, foot-feet भी याद रखिए।","Easy"),
("She sings ___ beautifully.",["very","much","more","so"],1,"Adverbs","beautifully के पहले degree बताने के लिए very आता है।","much सामान्यतः verb के साथ आता है।","Medium"),
("Choose the correct spelling:",["Recieve","Receive","Receeve","Receve"],2,"Spelling","नियम: i before e, except after c, इसलिए receive।","c के बाद ei आता है।","Easy"),
("'Honesty is the best policy.' The sentence is:",["Interrogative","Imperative","Assertive","Exclamatory"],3,"Sentence Types","यह एक सामान्य कथन है, इसलिए Assertive।","कथन = Assertive, प्रश्न = Interrogative, आदेश = Imperative।","Easy"),
("He ___ a letter when I came.",["writes","was writing","wrote","has written"],2,"Tenses","जब दूसरी क्रिया past में हुई, तो चल रही पहली क्रिया Past Continuous में होगी।","was/were + V-ing।","Medium"),
("Which is a conjunction?",["quickly","but","table","green"],2,"Parts of Speech","but दो वाक्यांशों को जोड़ने वाला शब्द है, इसलिए conjunction।","and, but, or, because भी conjunction हैं।","Easy"),
]
S=[
("Change into passive voice: Ram eats a mango.","Voice",["Object (a mango) को subject बनाइए।","eats (simple present) का passive: is eaten।","<b>A mango is eaten by Ram.</b>"],"Tense वही रहता है, केवल रूप बदलता है।","Easy"),
("Change into indirect speech: She said, 'I like tea.'","Narration",["Reporting verb said (past) है।","like → liked और I → she।","<b>She said that she liked tea.</b>"],"Inverted commas हटाकर that लगाइए।","Medium"),
("Fill in the blanks with a/an/the: ___ moon goes around ___ earth.","Articles",["Moon और earth अद्वितीय हैं, इसलिए दोनों से पहले the लगता है।","<b>The moon goes around the earth.</b>"],"अद्वितीय वस्तुओं (sun, moon, earth) से पहले the।","Easy"),
("Make a sentence with the idiom 'to burn the midnight oil'.","Idioms",["Meaning: देर रात तक मेहनत से पढ़ना या काम करना।","<b>Ravi burnt the midnight oil to prepare for his exams.</b>"],"पहले अर्थ, फिर वाक्य लिखिए।","Easy"),
("Rewrite using 'too ... to': He is so weak that he cannot walk.","Transformation",["so ... that ... cannot का अर्थ too ... to से भी बनता है।","<b>He is too weak to walk.</b>"],"too के बाद adjective और फिर to + V1।","Medium"),
("Correct the sentence: He do not know the answer.","Subject-Verb Agreement",["Subject He (singular) के साथ does आता है।","<b>He does not know the answer.</b>"],"do not / does not में s/es का ध्यान रखिए।","Easy"),
]
L=[
("Write an application to the Principal for two days' leave because of your illness.","Letter Writing",["सेवा में, प्रधानाचार्य, उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक","<b>विषय: दो दिन के अवकाश के लिए आवेदन।</b>","महोदय, सविनय निवेदन है कि मैं बीमार हूँ और विद्यालय आने में असमर्थ हूँ।","अतः कृपया मुझे दिनांक ... से ... तक दो दिन का अवकाश देने की कृपा करें।","आपका आज्ञाकारी शिष्य, (नाम), कक्षा 10, अनुक्रमांक ..., दिनांक ..."],"Format सही रखिए: To, Subject, Salutation, Body, Yours obediently।","Easy"),
("Write a paragraph in about 100 words on 'My School'.","Paragraph Writing",["Introduction: My school is Utkramit Uchch Madhyamik Vidyalaya, Dhamuchak.","Features: it has a big playground, a library and kind teachers.","Daily life: we study, play and celebrate festivals together.","Closing: I am proud of my school and I love it."],"4-5 साफ़ वाक्य और सही grammar से पूरे अंक मिलते हैं।","Medium"),
("Translate into English: मैं रोज़ सुबह टहलने जाता हूँ। सुबह की सैर स्वास्थ्य के लिए अच्छी है।","Translation",["मैं रोज़ सुबह टहलने जाता हूँ = I go for a walk every morning.","सुबह की सैर स्वास्थ्य के लिए अच्छी है = A morning walk is good for health.","<b>I go for a walk every morning. A morning walk is good for health.</b>"],"पहले verb और tense पहचानिए। यहाँ Simple Present है।","Easy"),
]
if __name__=="__main__":
    print(make(10,"अंग्रेज़ी","English","112","अंग्रेज़ी",M,S,L,'/home/claude/dco/exam/c10_english_model1.pdf'))
