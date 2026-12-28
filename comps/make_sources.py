import json
T="""1|Fedorov|1953|Introduction to Translation Theory
2|Jakobson|1959|On Linguistic Aspects of Translation
3|Nida|1964|Toward a Science of Translating
4|Catford|1965|Translation Shifts
5|Levý|1966|The Art of Translation
6|Holmes|1972|The Name and Nature of Translation Studies
7|Snell-Hornby|1995|Translation Studies: An Integrated Approach
8|Halverson|1997|The Concept of Equivalence in Translation Studies
9|Bassnett|2002|Translation Studies (pp. 22–44)
10a|Cheung|2006|An Anthology of Chinese Discourse on Translation, vol. 1
10b|Cheung & Neather|2017|An Anthology of Chinese Discourse on Translation, vol. 2
11|Tymoczko|2007|A Positivist History of Translation Studies (ch. 1)
12|Malmkjær|2019|Translation and Creativity
13|Delabastita|1989|Translation and Mass-Communication
14|Folaron|2006|A Discipline Coming of Age in the Digital Age
15|Díaz Cintas|2012|Clearing the Smoke to See the Screen
16|Gambier|2018|Translation Studies, Audiovisual Translation and Reception
17|Schleiermacher|1813|On the Different Methods of Translation
18|Lefevere|1992|Translation, Rewriting, and the Manipulation of Literary Fame
19|Benjamin|1923|The Task of the Translator
20|Fedorov|1927|Problems of Verse Translation
21|Venuti|2018|The Translator's Invisibility
22|May|1994|The Translator in the Text
23|Bassnett & Bush|2006|The Translator as Writer
24|Boase-Beier|2006|Stylistic Approaches to Translation
25|Trivedi|2007|Translating Culture vs. Cultural Translation
26|Davier|2014|The Paradoxical Invisibility of Translation in the Highly Multilingual Context of News Agencies
27|Valdeón|2015|Fifteen Years of Journalistic Translation Research and More
28|van Doorslaer|2021|Journalism and Translation: Overlapping Practices
29|Wright|1993|Technical Translation and the American Translator (editors' remarks)
30|Olohan & Salama-Carr|2011|Translating Science
31|Olohan|2016|Science, Translation and the Mangle
32|Doron|1981|In Scholarly Pursuit
33|Cassin|2014|Dictionary of Untranslatables (introduction)
34|Baer|2023|Academic Translation and/as Scholarship
35|Vermeer|1989|Skopos and Commission in Translational Action
36|Neubert & Shreve|1992|Translation as Text
37|Nord|1997|Translating as a Purposeful Activity
38|Gambier|2003|Working with Relay: An Old Story and a New Challenge
39|Pięta et al.|2022|Indirect Translation Explained (introduction)
40|Toury|1995|Descriptive Translation Studies and Beyond
41|Pym et al.|2008|Beyond Descriptive Translation Studies (chs 7, 8, 9, 17)
42|Toury|2012|Descriptive Translation Studies and Beyond, revised edition
43|Even-Zohar|1990|The Position of Translated Literature within the Literary Polysystem
44|Chesterman|1993|From “Is” to “Ought”: Laws, Norms and Strategies in Translation Studies
45|Hermans|2000|Translation in Systems
46|Cronin|2003|Translation and the Global Economy (ch. 1)
47|Inghilleri|2005|The Sociology of Bourdieu and the Construction of the “Object” in Translation and Interpreting Studies
48|Wolf|2007|The Emergence of a Sociology of Translation (introduction)
49|Berman|1992|The Experience of the Foreign
50|Krontiris|1992|Oppositional Voices
51|Bastin & Bandia|2006|Charting the Future of Translation History
52|Delisle & Woodsworth|2012|Translators through History
53|Rundle|2012|Translation as an Approach to History
54|Maier|1985|A Woman in Translation, Reflecting
55|Godard|1990|Theorizing Feminist Discourse/Translation
56|Maier & Massardier-Kenney|1996|Gender in/and Translation
57|Massardier-Kenney|1997|Towards a Redefinition of Feminist Translation Practice
58|Chamberlain|1988|Gender and the Metaphorics of Translation
59|Simon|1996|Gender in Translation
60|Harvey|1998|Translating Camp Talk
61|Larkosh|2011|Re-Engendering Translation (introduction)
62|Niranjana|1992|Siting Translation (introduction)
63|Spivak|1992|The Politics of Translation
64|Bassnett|2013|Postcolonialism and/as Translation
65|Choi|2020|Translation Is a Mode = Translation Is an Anti-Neocolonial Mode
66|Edwards|2003|The Practice of Diaspora (prologue)
67|Keene|2016|Translating Poetry, Translating Blackness
68|Cabrera & Kripper|2023|Delineating a Latin American Approach to Literary Translation
69|Hansen Esplin|2023|Translation and the Multiethnic Literature of the United States
70|House|1997|Translation Quality Assessment: A Model Revisited
71|Zanettin|2012|Translation-Driven Corpora
72|Harris & Sherwood|1978|Translating as an Innate Skill
73|Tirkkonen-Condit|2000|Uncertainty in Translation Processes
74|Shreve|2002|Knowing Translation: Cognitive and Experiential Aspects of Translation Expertise
75|Shreve & Angelone|2010|Translation and Cognition: Recent Developments
76|Jääskeläinen|2010|Are All Professionals Experts?
77|Halverson|2010|Cognitive Translation Studies: Developments in Theory and Method
78|O'Brien|2011|Cognitive Explorations of Translation (introduction)
79|Muñoz Martín|2016|Reembedding Translation Process Research (introduction)
80|Schwieter & Ferreira|2017|The Handbook of Translation and Cognition (introduction)
81|Jääskeläinen & Lacruz|2018|Translation, Cognition, Affect, and Beyond
82|Alves & Jakobsen|2020|The Routledge Handbook of Translation and Cognition (introduction)
83|Colina|2003|Teaching Translation: From Research to the Classroom
84|Kelly|2005|A Handbook for Translator Trainers
85|Kiraly|2000|A Social Constructivist Approach to Translator Education
86|Kussmaul|1995|Training the Translator
87|Tennent|2005|Training for the New Millennium
88|Kearns|2008|Translator and Interpreter Training: Issues, Methods and Debates
89|Hubscher-Davidson & Borodo|2012|Global Trends in Translator and Interpreter Training
90|Balashov|2020|The Translator's Extended Mind
91|Núñez|2016|Translation Policy in a Linguistically Diverse World
92|Merkle & Lane-Mercier|2018|Toward an Ethos of Diversity (introduction)
93|Bowker|2002|Computer-Aided Translation Technology: A Practical Introduction
94|Forcada|2017|Making Sense of Neural Machine Translation
95|Way & Hearne|2011|On the Role of Translations in State-of-the-Art Statistical Machine Translation
96|Schwartz|2018|The History and Promise of Machine Translation
97|Ehrensberger-Dow & Massey|2017|Socio-Technical Issues in Professional Translation Practice
98|Risku et al.|2019|Researching Workplaces
99|Berman|1995|Toward a Translation Criticism
100|Reiss|2000|Translation Criticism: The Potentials and Limitations"""
HIGH="1 2 3 4 6 10a 11 35 37 38 39 40 41 43 44 45 46 47 48 62 63 65 85 91 92".split()
LATER="9 10b 12 17 18 20 21 22 23 25 26 27 28 33 34 42 49 51 52 53 64 67 68 99".split()
READ={"15","18","38","39"}   # recorded as read by Harem before this page existed
R=[(1,12,"gen"),(13,16,"medium"),(17,25,"lit"),(26,28,"news"),(29,31,"sci"),(32,34,"acad"),(35,37,"text"),(38,39,"dir"),(40,42,"dts"),(43,48,"sys"),(49,53,"hist"),(54,61,"gender"),(62,65,"postcol"),(66,69,"race"),(70,71,"product"),(72,82,"process"),(83,89,"train"),(90,90,"edit"),(91,92,"policy"),(93,93,"cat"),(94,96,"mt"),(97,98,"work"),(99,100,"crit")]
out=[]
for l in T.split("\n"):
    n,a,y,t=l.split("|"); k=int(n.rstrip("ab"))
    out.append(dict(n=n,author=a,year=y,title=t,theme=next(c for x,z,c in R if x<=k<=z),priority="high" if n in HIGH else "later" if n in LATER else "low",status="read" if n in READ else "unread",note=""))
assert len(out)==101 and len(HIGH)==25 and len(LATER)==24
json.dump(out,open("sources.json","w"),ensure_ascii=False,indent=1)
