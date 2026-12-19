# -*- coding: utf-8 -*-
import random
from mk import *
import e10
def A(q,o,a,c,h,t="Easy",d="Easy"): return (q,o,a,c,h,t,d)
T="Tenses";V="Vocabulary";P="Prepositions";G="Grammar"
BANK=list(e10.M)+[
A("They ___ football every evening.",["plays","play","playing","played"],2,T,"Plural subject they के साथ Simple Present में V1: play।","Plural subject = V1 (s/es नहीं)।"),
A("The train ___ before we reached the station.",["left","had left","has left","leaves"],2,T,"दो past क्रियाओं में पहले हुई क्रिया Past Perfect में आती है: had left।","पहले हुई क्रिया = had + V3।","Medium"),
A("She ___ reading a novel now.",["is","are","was","has"],1,T,"Now के साथ Present Continuous: is reading।","Now, at present = Continuous।"),
A("I ___ to Delhi next week.",["go","went","will go","have gone"],3,T,"Next week भविष्य है, इसलिए will go।","Next/tomorrow = Future।"),
A("He ___ in this city for ten years.",["lives","has lived","is living","lived"],2,T,"for ten years अवधि है, इसलिए Present Perfect: has lived।","for/since = Present Perfect।","Medium"),
A("The teacher ___ the students yesterday.",["teach","teaches","taught","teaching"],3,T,"Yesterday के साथ Simple Past: taught।","teach का V2 taught होता है।"),
A("Water ___ at 100°C.",["boil","boils","boiling","boiled"],2,T,"सार्वभौमिक सत्य Simple Present में लिखा जाता है: boils।","Universal truth = Simple Present।"),
A("I look forward ___ you.",["to meet","to meeting","meeting","for meeting"],2,P,"look forward to के बाद V-ing आता है: meeting।","to के बाद V-ing वाले phrase याद रखिए।","Hard"),
A("He is afraid ___ snakes.",["from","of","with","at"],2,P,"afraid के साथ of आता है।","afraid of, fond of, proud of।"),
A("She is good ___ English.",["in","at","on","with"],2,P,"good at (किसी विषय में अच्छा होना)।","good at, weak in।","Medium"),
A("He was born ___ 1990.",["on","at","in","by"],3,P,"वर्ष के साथ in आता है।","in + year/month, on + date/day।"),
A("The cat jumped ___ the table.",["on","onto","into","at"],2,P,"जब गति के साथ ऊपर चढ़ना हो तो onto (या on) आता है।","into अंदर जाने के लिए।","Medium"),
A("Choose the synonym of 'happy':",["sad","joyful","angry","tired"],2,V,"happy का पर्याय joyful है।","sad विलोम है।"),
A("Choose the synonym of 'big':",["tiny","huge","weak","thin"],2,V,"big = huge।","tiny विलोम है।"),
A("Choose the antonym of 'success':",["victory","failure","gain","profit"],2,V,"success का विलोम failure है।","victory पर्याय है।"),
A("Choose the antonym of 'brave':",["bold","coward","strong","kind"],2,V,"brave का विलोम coward है।","bold पर्याय है।"),
A("One who studies stars:",["Astrologer","Astronomer","Archaeologist","Geologist"],2,V,"तारों/अंतरिक्ष का वैज्ञानिक अध्ययन astronomer करता है।","astrologer ज्योतिषी होता है।","Medium"),
A("A person who cannot read or write:",["Illiterate","Literate","Orphan","Atheist"],1,V,"अनपढ़ व्यक्ति को illiterate कहते हैं।","literate साक्षर है।"),
A("A person who loves his country:",["Patriot","Traitor","Rebel","Citizen"],1,V,"देशभक्त = patriot।","traitor देशद्रोही है।"),
A("'To break the ice' means:",["to start a conversation","to break something","to be angry","to run away"],1,"Idioms","Break the ice का अर्थ है बातचीत की शुरुआत करना।","Idioms का शाब्दिक अर्थ न लें।"),
A("'Once in a blue moon' means:",["very rarely","very often","every day","at night"],1,"Idioms","बहुत कम कभी-कभार।","'Rarely' इसका सबसे सही अर्थ है।","Medium"),
A("'To bite the dust' means:",["to eat dust","to be defeated","to clean","to run fast"],2,"Idioms","Bite the dust = हार जाना या गिर पड़ना।","idiom याद करें।","Medium"),
A("'Apple of one's eye' means:",["a favourite person","a fruit","a bad person","an enemy"],1,"Idioms","अति प्रिय व्यक्ति।","अर्थ संदर्भ से समझिए।"),
A("Passive of 'She writes a letter.':",["A letter is written by her.","A letter was written by her.","A letter writes her.","A letter has written."],1,"Voice","Simple Present passive: is/am/are + V3।","Active का tense वही रहता है।","Medium"),
A("Passive of 'They will finish the work.':",["The work is finished by them.","The work will be finished by them.","The work was finished.","The work finished them."],2,"Voice","Future passive: will be + V3।","will be + V3 याद रखिए।","Medium"),
A("He said, 'I am tired.' Indirect:",["He said that he was tired.","He said that I am tired.","He said he is tired.","He told that he tired."],1,"Narration","am → was, I → he।","tense पीछे जाता है।","Medium"),
A("She said, 'I will help you.' Indirect:",["She said that she would help me.","She said that I will help you.","She said she helps you.","She said that she will help me."],1,"Narration","will → would और you → me।","will का would बनता है।","Hard"),
A("'Where do you live?' he asked me. Indirect:",["He asked me where I lived.","He asked me where did I live.","He asked me where do I live.","He asked where I live me."],1,"Narration","प्रश्नवाचक वाक्य में assertive क्रम होता है: where I lived।","do/did हट जाता है।","Hard"),
A("There ___ many books on the table.",["is","are","was","has"],2,"Subject-Verb Agreement","Many books बहुवचन है, इसलिए are।","there + plural = are।"),
A("Either of the two ___ correct.",["are","is","were","have"],2,"Subject-Verb Agreement","Either एकवचन होता है।","either, neither, each: singular।","Medium"),
A("A number of students ___ absent.",["is","are","was","has"],2,"Subject-Verb Agreement","A number of बहुवचन के साथ आता है।","The number of एकवचन।","Hard"),
A("He is ___ university student.",["a","an","the","no article"],1,"Articles","university का उच्चारण /yoo/ से शुरू होता है, इसलिए a।","उच्चारण देखिए।","Medium"),
A("___ Ganga is a holy river.",["A","An","The","No article"],3,"Articles","नदी के नाम से पहले the लगता है।","नदी, पर्वत शृंखला, सागर के पहले the।","Medium"),
A("He is ___ taller of the two.",["a","an","the","no article"],3,"Articles","Two में तुलना और superlative-जैसे प्रयोग में the आता है।","the + comparative of two।","Hard"),
A("This is the ___ book I have read.",["good","better","best","well"],3,"Degrees","the के बाद superlative: best।","the + superlative।"),
A("She is as ___ as her sister.",["tall","taller","tallest","more tall"],1,"Degrees","as ... as के बीच positive degree आती है।","as + positive + as।"),
A("Choose the correct spelling:",["Accomodation","Accommodation","Acommodation","Acomodation"],2,"Spelling","Accommodation में दो c और दो m होते हैं।","दो c, दो m।","Medium"),
A("Choose the correct spelling:",["Occassion","Ocasion","Occasion","Ocassion"],3,"Spelling","Occasion: दो c और एक s।","दो c, एक s।","Medium"),
A("The plural of 'tooth' is:",["tooths","teeth","teeths","toothes"],2,"Nouns","tooth का बहुवचन teeth।","अनियमित बहुवचन।"),
A("Past participle of 'go' is:",["went","gone","going","goes"],2,"Verbs","go - went - gone।","V1 V2 V3 याद कीजिए।"),
A("He ___ his homework yet.",["didn't finish","hasn't finished","doesn't finish","not finished"],2,T,"yet के साथ Present Perfect: hasn't finished।","yet, already, just = Present Perfect।","Medium"),
A("'Look before you leap' is a:",["proverb","idiom","phrase","clause"],1,G,"यह एक नीतिपरक कहावत (proverb) है।","Proverb = सीख देने वाली कहावत।","Medium"),
A("Which is a noun?",["happiness","happy","happily","happier"],1,G,"happiness भाववाचक संज्ञा है।","-ness से अक्सर noun बनता है।"),
A("Which sentence is correct?",["He don't like tea.","He doesn't like tea.","He not like tea.","He doesn't likes tea."],2,G,"He के साथ doesn't + V1 आता है।","doesn't के बाद V1।"),
A("'Please open the door.' is a/an ___ sentence.",["interrogative","imperative","exclamatory","assertive"],2,G,"अनुरोध/आदेश वाला वाक्य imperative होता है।","Imperative = आदेश/अनुरोध।"),
]
SB=list(e10.S)+[
("Change into passive: The boys are playing cricket.","Voice",["Present Continuous का passive: is/am/are + being + V3।","<b>Cricket is being played by the boys.</b>"],"being न भूलिए।","Medium"),
("Change into passive: She sang a song.","Voice",["Simple Past का passive: was/were + V3।","<b>A song was sung by her.</b>"],"sing के V3 में sung आता है।","Easy"),
("Change into indirect speech: He said, 'I have finished my work.'","Narration",["Present Perfect का Past Perfect बनता है: have finished → had finished।","I → he, my → his।","<b>He said that he had finished his work.</b>"],"Present Perfect → Past Perfect।","Medium"),
("Change into indirect speech: She said to me, 'Where are you going?'","Narration",["said to → asked, और प्रश्न का क्रम सीधा हो जाता है।","are going → was going, you → I।","<b>She asked me where I was going.</b>"],"Question mark हट जाता है।","Hard"),
("Fill in the blank with a suitable preposition: He is fond ___ music.","Prepositions",["fond के साथ of आता है।","<b>He is fond of music.</b>"],"fond of, proud of, afraid of।","Easy"),
("Rewrite using 'as soon as': No sooner did he see me than he ran away.","Transformation",["No sooner ... than का अर्थ as soon as से भी बनता है।","<b>As soon as he saw me, he ran away.</b>"],"Past tense बनाए रखिए।","Hard"),
("Form a sentence with the idiom 'a blessing in disguise'.","Idioms",["अर्थ: ऐसी बात जो पहले बुरी लगे पर बाद में लाभदायक निकले।","<b>His failure turned out to be a blessing in disguise.</b>"],"पहले अर्थ और फिर वाक्य।","Easy"),
("Add a question tag: She is a teacher, ___?","Grammar",["Positive statement के बाद negative tag आता है।","<b>She is a teacher, isn't she?</b>"],"Positive के बाद negative और negative के बाद positive tag।","Medium"),
("Write the antonym of: (i) generous (ii) permanent","Vocabulary",["(i) generous का विलोम <b>stingy / selfish</b>।","(ii) permanent का विलोम <b>temporary</b>।"],"दोनों शब्द लिखिए।","Easy"),
("Correct the sentence: She don't has a pen.","Grammar",["Subject she के साथ does आता है और does के बाद V1।","<b>She doesn't have a pen.</b>"],"does not + V1।","Easy"),
]
LB=list(e10.L)+[
("Write an application to the Principal for a transfer certificate (TC).","Letter Writing",["सेवा में, प्रधानाचार्य, उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक","<b>विषय: स्थानांतरण प्रमाणपत्र (TC) के लिए आवेदन।</b>","महोदय, मेरे पिताजी का स्थानांतरण दूसरे शहर में हो गया है, इसलिए मुझे विद्यालय बदलना है।","अतः मुझे कृपया स्थानांतरण प्रमाणपत्र प्रदान करने की कृपा करें।","आपका आज्ञाकारी शिष्य, (नाम), कक्षा 10, अनुक्रमांक ..."],"Subject line में आवेदन का उद्देश्य साफ़ लिखिए।","Easy"),
("Write a letter to your friend inviting him/her to your birthday party.","Letter Writing",["पता और तिथि ऊपर दाईं ओर।","Dear Rahul, I hope you are fine. I am happy to invite you to my birthday party on 5th January at my house at 5 p.m.","Your presence will make the day special. Please come with your family.","Yours lovingly, (Name)"],"Informal letter में Dear friend और Yours lovingly लिखते हैं।","Easy"),
("Write a paragraph in about 100 words on 'Importance of Education'.","Paragraph Writing",["Introduction: Education is the light of life.","Benefits: it gives knowledge, builds character and helps us earn a living.","Society: an educated person serves the nation better.","Conclusion: therefore, every child must get education."],"4-5 साफ़ वाक्य पर्याप्त हैं।","Medium"),
("Write a paragraph in about 100 words on 'A Visit to a Fair'.","Paragraph Writing",["Introduction: Last Sunday I visited a fair with my family.","Description: There were swings, sweets, toys and many shops.","Enjoyment: I enjoyed a ride and ate jalebi.","Conclusion: We returned home happily in the evening."],"Past tense का एकसमान प्रयोग कीजिए।","Medium"),
("Translate into English: मेरे पिताजी किसान हैं। वे रोज़ खेत पर काम करते हैं।","Translation",["मेरे पिताजी किसान हैं = My father is a farmer.","वे रोज़ खेत पर काम करते हैं = He works in the field every day.","<b>My father is a farmer. He works in the field every day.</b>"],"'रोज़' से Simple Present पहचानिए।","Easy"),
("Translate into English: कल मैं बाज़ार गया था। मैंने वहाँ से किताबें खरीदीं।","Translation",["कल मैं बाज़ार गया था = I went to the market yesterday.","मैंने वहाँ से किताबें खरीदीं = I bought books from there.","<b>I went to the market yesterday. I bought books from there.</b>"],"'कल' + भूतकाल = Simple Past।","Easy"),
]
def paper(n):
    R=random.Random(9000+n*97)
    M=R.sample(BANK,20);S=R.sample(SB,6);L=R.sample(LB,3);return M,S,L
def build(n,out):
    M,S,L=paper(n);return make(10,"अंग्रेज़ी","English","112","अंग्रेज़ी",M,S,L,out,n=n)
if __name__=="__main__":
    import sys
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1): print(build(n,f'/home/claude/dco/exam/c10_english_model{n}.pdf'))
