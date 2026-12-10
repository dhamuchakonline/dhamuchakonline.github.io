from gen_lib import *
KW=dict(pre="c12_computer_ch",cls="12",sub="कंप्यूटर विज्ञान",ssay="कंप्यूटर विज्ञान")
items=[
C("💬","SQL की भाषा",["DDL: CREATE, ALTER, DROP","DML: INSERT, UPDATE, DELETE","DQL: SELECT","SQL बड़े-छोटे अक्षर नहीं देखता; अंत में ;"],
 "आज हम एस क्यू एल पढ़ेंगे। इसके कमांड वर्गों में बँटे हैं। डी डी एल, यानी CREATE, ALTER और DROP, जो संरचना बनाते-बदलते हैं। डी एम एल, यानी INSERT, UPDATE और DELETE, जो डेटा बदलते हैं। और डी क्यू एल, यानी SELECT, जो डेटा खोजता है। एस क्यू एल में कमांड के अंत में सेमीकोलन लगता है।"),
C("🏗️","डेटाबेस और तालिका बनाना",["CREATE DATABASE school;","USE school;","CREATE TABLE student (rollno INT PRIMARY KEY, name VARCHAR(30) NOT NULL, marks INT, city VARCHAR(20));","SHOW TABLES; DESCRIBE student;"],
 "पहले डेटाबेस बनाइए, CREATE DATABASE school, फिर USE school। तालिका बनाने के लिए CREATE TABLE student, जिसमें rollno प्राथमिक कुंजी, name नॉट नल, marks और city। SHOW TABLES तालिकाओं की सूची दिखाता है और DESCRIBE तालिका की संरचना।"),
T("📋","मुख्य डेटा टाइप","MySQL",[["टाइप","अर्थ"],["INT","पूर्ण संख्या"],["FLOAT / DECIMAL","दशमलव संख्या"],["CHAR(n)","निश्चित लंबाई का पाठ"],["VARCHAR(n)","बदलती लंबाई का पाठ"],["DATE","तारीख़ (YYYY-MM-DD)"]],
 "मुख्य डेटा टाइप देखिए। INT पूर्ण संख्या। FLOAT और DECIMAL दशमलव संख्या। CHAR निश्चित लंबाई का पाठ और VARCHAR बदलती लंबाई का पाठ। DATE तारीख़ के लिए, वर्ष, महीना, दिन के रूप में।"),
C("➕","INSERT और SELECT",["INSERT INTO student VALUES (1,'अमन',85,'गया');","SELECT * FROM student;","SELECT name, marks FROM student;","DISTINCT: दोहराव हटाकर दिखाना"],
 "INSERT INTO से नई पंक्ति जोड़ी जाती है। SELECT तारा FROM student सब दिखाता है। चुने हुए फ़ील्ड भी लिख सकते हैं। DISTINCT दोहराव हटाकर अलग-अलग मान दिखाता है।"),
Q("तालिका की संरचना देखने का कमांड कौन-सा है?","DESCRIBE","आइए जाँचें। तालिका की संरचना देखने का कमांड कौन सा है? ... DESCRIBE।"),
C("🎯","WHERE और शर्तें",["WHERE marks > 80","AND, OR, NOT","BETWEEN 60 AND 90","IN ('गया','पटना')"],
 "WHERE से पंक्तियाँ छाँटी जाती हैं, जैसे marks अस्सी से बड़े। कई शर्तें AND, OR और NOT से जुड़ती हैं। BETWEEN सीमा के बीच के मान चुनता है और IN सूची में से किसी मान से मेल।"),
C("🔤","LIKE और NULL",["LIKE 'अ%' — अ से शुरू","% = कोई भी अक्षर-समूह; _ = एक अक्षर","IS NULL / IS NOT NULL","NULL का अर्थ शून्य नहीं, 'मान नहीं'"],
 "LIKE पैटर्न मिलान करता है। प्रतिशत चिह्न कोई भी अक्षर समूह और अंडरस्कोर एक अक्षर दर्शाता है। NULL की जाँच IS NULL से करते हैं, बराबर चिह्न से नहीं। NULL का अर्थ शून्य नहीं, बल्कि कोई मान नहीं है।"),
C("↕️","ORDER BY, LIMIT",["ORDER BY marks DESC","ORDER BY name ASC","LIMIT 3 — शीर्ष 3","अलियास: SELECT marks AS अंक"],
 "ORDER BY से क्रम तय होता है, DESC घटते क्रम और ASC बढ़ते क्रम के लिए। LIMIT तीन से केवल पहली तीन पंक्तियाँ आती हैं। और AS से स्तंभ को अलग नाम दिया जा सकता है।"),
C("✏️","UPDATE और DELETE",["UPDATE student SET marks = 90 WHERE rollno = 1;","DELETE FROM student WHERE rollno = 3;","WHERE भूलने पर सब बदल/मिट जाता है","ALTER TABLE: स्तंभ जोड़ना/हटाना; DROP TABLE"],
 "UPDATE से डेटा बदलता है और DELETE से पंक्ति मिटती है। WHERE भूल गए तो सभी पंक्तियाँ बदल या मिट जाएँगी। ALTER TABLE से स्तंभ जोड़ या हटा सकते हैं। DROP TABLE पूरी तालिका हटा देता है।"),
T("📋","समूह फ़ंक्शन","एकल-पंक्ति और समूह",[["फ़ंक्शन","काम"],["COUNT(*)","पंक्तियाँ गिनना"],["SUM(marks)","जोड़"],["AVG(marks)","औसत"],["MAX / MIN","सबसे बड़ा / छोटा"]],
 "समूह फ़ंक्शन देखिए। COUNT पंक्तियाँ गिनता है। SUM जोड़ देता है। AVG औसत निकालता है। MAX और MIN सबसे बड़ा और छोटा मान देते हैं।"),
C("👥","GROUP BY और HAVING",["SELECT city, AVG(marks) FROM student GROUP BY city;","GROUP BY: समूह बनाना","HAVING: समूह पर शर्त (WHERE पंक्ति पर)","HAVING AVG(marks) > 70"],
 "GROUP BY से पंक्तियों के समूह बनते हैं, और हर समूह पर फ़ंक्शन चलता है। जैसे शहर के अनुसार औसत अंक। HAVING समूह पर शर्त लगाता है, जबकि WHERE अलग-अलग पंक्तियों पर।"),
C("🔗","JOIN का परिचय",["दो तालिकाओं को जोड़कर देखना","SELECT s.name, c.cname FROM student s, class c WHERE s.cid = c.cid;","INNER JOIN ... ON","कार्तीय गुणनफल: शर्त बिना जोड़ → सारे मेल"],
 "जॉइन से दो तालिकाओं को जोड़कर देखा जाता है। साझा फ़ील्ड पर शर्त लगाते हैं, जैसे s dot cid बराबर c dot cid। INNER JOIN के साथ ON का भी प्रयोग होता है। शर्त न दी जाए तो कार्तीय गुणनफल बनता है, यानी सभी पंक्तियों के सारे मेल।"),
]
exam=[("DDL और DML में अंतर लिखिए।","DDL संरचना बदलता; DML डेटा बदलता"),
("CHAR और VARCHAR में अंतर लिखिए।","निश्चित बनाम बदलती लंबाई"),
("WHERE और HAVING में अंतर लिखिए।","WHERE पंक्ति पर; HAVING समूह पर"),
("LIKE में % का क्या अर्थ है?","कोई भी अक्षर-समूह"),
("मानसिक: NULL की जाँच कैसे करते हैं?","IS NULL से"),
("GROUP BY का क्या काम है?","पंक्तियों के समूह बनाना")]
exam[4]=("NULL की जाँच कैसे करते हैं?","IS NULL से")
chap(9,"संरचित क्वेरी भाषा (SQL)","Structured Query Language","कंप्यूटर नेटवर्क","पूनम",
 ("🧮","कहानी: पूनम की मेरिट सूची",["पूनम को 100 छात्रों में से शीर्ष 5 चाहिए","हाथ से छाँटना कठिन","एक SQL पंक्ति ने तुरंत बता दिया","ORDER BY marks DESC LIMIT 5"],
 "पूनम को सौ छात्रों में से शीर्ष पाँच चाहिए थे। हाथ से छाँटना कठिन था। एक एस क्यू एल पंक्ति ने तुरंत बता दिया। ORDER BY marks DESC और LIMIT पाँच। चलिए, हम भी एस क्यू एल सीखते हैं।"),items,exam,**KW)
