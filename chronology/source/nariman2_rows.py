# ============================================================================
# SWEEP 6 - the rest of Nariman's bibliography (1787-1986): every section
# other than the two translation sections done in sweep 4.
#
# How these were found: the scan was run through text recognition (Persian
# model) to locate entries carrying Nariman's translator mark /w/ or a
# "from <language>" phrase; each located entry was then read from the page
# image. Entries whose mark the recognition missed are not here.
# Kurdish titles are typed as printed. In these sections Nariman usually gives
# title, translator, year, place, press and pages - often no author and no
# source language.
# ============================================================================
def M(no, year, ku, en, translator, place, typ, src="", orig="", frm="", **kw):
    """orig = original language if known; frm = language Nariman names as the source."""
    if frm and not orig:
        notes = kw.pop("notes", "")
        R("N-%s" % no, "into", year, kw.pop("date", str(year)), kw.pop("conf", "firm"), en, translator, UNK,
          ku=ku, src=src or "not named by Nariman", relay="", route="Not verified",
          routewhy="Nariman: translated from %s; he names no author, so whether %s is the original language is not established." % (frm, frm),
          sub=kw.pop("sub", ""), script=kw.pop("script", "Arabic"), form="Book, " + place, typ=typ,
          ev=kw.pop("ev", "STRONG"), best=NB(no), notes=notes, dialect=kw.pop("dialect", SOR),
          basis="printing, as listed by Nariman")
        return
    N(no, year, ku, en, src or "not named by Nariman", orig or "not stated", frm, translator, place, typ, **kw)

AR, FA, TU, RUS, ENG = "Arabic", "Persian", "Turkish", "Russian", "English"
REL, CRIT = "Religious text", "Literary criticism"

# ---- religion (nos 84-253)
M(84, 1974, "فتح القریب بە کوردی", "Fath al-Qarib in Kurdish", "Jum'a Muhammad Mahmud", "Kirkuk: Tijariya press, 125 pp.", REL,
  src="Fath al-Qarib (Shafi'i law manual)", orig=AR, notes="Source language not named by Nariman; the work is an Arabic law manual.", ev="MEDIUM")
M(102, 1985, "ئایا ڕاستە داروینزم هەرەسی هێنا", "Is It True that Darwinism Has Collapsed?", "Salar Ahmad Fattah", "Baghdad: Hawadith press, 160 pp.", REL)
M(105, 1950, "بۆ گەنجەکان", "For the Young", "Nizamaddin Abdulhamid", "Baghdad, 56 pp.", REL)
M(108, 1985, "بێ سەرپەرشتان", "Those Without a Guardian", "Muhammadi Shilmashi", "Baghdad: Hawadith press, 208 pp.", REL)
M(111, 1984, "پەیامی بیماران", "Message for the Sick", "Faruq Rasul Yahya", "Baghdad: Hawadith press, 160 pp.", REL,
  src="Probably Said Nursi (author not named by Nariman)", ev="MEDIUM")
M(112, 1984, "پەیامی پیران", "Message for the Elderly", "Faruq Rasul Yahya", "Baghdad: Hawadith press, 157 pp.", REL,
  src="Probably Said Nursi (author not named by Nariman)", ev="MEDIUM")
M(115, 1977, "خوا", "God", "Muhsin Jwamer", "Baghdad: As'ad press, 24 pp.", REL)
M(117, 1978, "خوا لە ڕوانگەی زانیارییەوە", "God from the Viewpoint of Science", "Ahmad Kaka Mahmud", "Sulaimani: Kamaran press, 67 pp.", REL)
M(119, 1980, "دایە باوە کێ خراوە", "Mother, Father, Who Is to Blame?", "Hejar (Abdurrahman Sharafkandi)", "Tehran, 132 pp.", REL,
  src="Probably Ali Shariati (author not named by Nariman)", ev="MEDIUM", sub="Iranian Sorani")
M(120, 1980, "دروشمی یەکتاپەرستی", "The Emblem of Monotheism", "Lawan (pen-name)", "36 pp.", REL)
M(139, 1985, "وتە بچوکەکان", "The Little Words", "Faruq Rasul Yahya", "Baghdad: Hawadith press, 111 pp.", REL,
  src="Probably Said Nursi (author not named by Nariman)", ev="MEDIUM")
M(150, 1985, "خەونامەی کوردی", "The Kurdish Dream Book", "Abdulsalam Muhammad Nabi Khoshnaw", "Baghdad, 248 pp.", "Dream interpretation")
M(180, 1973, "قەصیدەی بوردییە", "The Burda Ode", "Husen Sheikh Saadi", "Erbil: Roshinbiri press, 68 pp.", "Religious poetry",
  src="al-Busiri, Qasidat al-Burda", orig=AR, notes="Source language not named by Nariman; the ode is Arabic.")
M(233, 1955, "غەزای بەدر و حنین", "The Battles of Badr and Hunayn", "Mala Sharif Khala Baziyani", "Kirkuk: Taraqi press, 104 pp., at the expense of Muhammad Amin Asri", "Religious verse narrative",
  notes="Entry number read as 233; the digit is unclear in the scan.", ev="MEDIUM")
M(234, 1956, "غەزای جبل ئەحود", "The Battle of Mount Uhud", "Abdulsalam Haydari", "Kirkuk: Taraqi press, 28 pp., at the expense of Muhammad Amin Asri", "Religious verse narrative")
M(235, 1965, "غەزەواتی محمد حەنیفە", "The Campaigns of Muhammad ibn al-Hanafiyya", "Ali Bapir Agha", "Kirkuk: Taraqi press, 104 pp., at the expense of Muhammad Amin Asri", "Religious verse narrative")
M(239, 1945, "ارشاد المذنبین", "Irshad al-Mudhnibin (Guidance of Sinners)", "Mirza Aziz Zandiya", "Tehran, 248 pp.", REL)
M(240, 1974, "ئنجیلی ڕزگارکەر", "The Gospel of the Saviour", "Karim Zand and Fr Yusuf Pari", "Sulaimani: Raparin press, 396 pp.", "Scripture")
M(247, 1933, "کلیات دەرهەق عیسا", "General Remarks about Jesus", "R. Drambyan", "Yerevan, 34 pp.", "Anti-religious pamphlet (probable)",
  dialect=KMJ, script="Latin (Soviet)", ev="MEDIUM")

# ---- language (nos 338-377)
M(338, 1984, "ڕێزمانی کوردی بە کەرەستەی دیالیکتی کرمانجی و سۆران", "Kurdish Grammar, on the Material of the Kurmanji and Sorani Dialects",
  "Kurdistan Mukriyani", "384 pp., published by the General Secretariat", "Grammar", src="K. K. Kurdoev (author not named by Nariman)", orig=RUS, frm=RUS)
M(375, 1985, "مێژووی زمانی کوردی", "History of the Kurdish Language", "Yusuf Rauf Ali", "Baghdad: Dar al-Hurriya press, 119 pp., Cultural Institution", "Linguistics",
  src="Zubayr Bilal Ismail")

# ---- "From the literature of the peoples" (nos 538-595): a third section of translated literature
M(538, 1982, "ئەدەبی بێگانان", "Foreign Literature (four volumes)", "Aziz Gardi and others", "Baghdad: Hawadith press, 104 pp. (vol. 1)", "Anthology",
  src="English literature", orig=ENG, frm=ENG, notes="Nos 538-541. Volumes 2 to 4 have 88, 72 and an unread number of pages; volume 4 is credited to Aziz Gardi alone.")
M(542, 1970, "ئەفراندێت بژارتی", "Selected Works", "Ima Yusuf, Emerike Serdar and Egide Xudo", "Yerevan, 146 pp.", "Poetry and tales",
  src="Hovhannes Tumanyan", orig="Armenian", frm="Armenian", dialect=KMJ, script="Cyrillic")
M(543, 1986, "ئەفسانە", "Legend", "Muhammad Badri", "Ala' press, 86 pp., Cultural Institution", "Fiction", frm=AR)
M(544, 1959, "ئەم برسێتیە بۆ؟", "Why This Hunger?", "Kamal Muhammad Tahir", "Sulaimani: Kamaran press, 54 pp.", "Essay", frm=AR)
M(545, 1983, "پوشکین", "Pushkin", "Muhammadi Mala Karim", "Baghdad, 312 pp., Cultural Institution", "Poetry or biography (not specified)")
M(546, 1978, "چەشەی ئەدەبی", "Literary Taste", "Aziz Gardi", "Baghdad: al-Jami'a press, 108 pp., General Secretariat", CRIT,
  src="Probably Arnold Bennett, Literary Taste (author not named)", orig=ENG, frm=ENG)
M(547, 1972, "دەربارەی ڕەخنە", "On Criticism", "Jalal Taqi", "Sulaimani: Raparin press, 92 pp.", CRIT, frm=RUS)
M(548, 1975, "دەنگی ئینسانی ڕەش، دەنگی ئاوارەکان", "The Voice of the Black Man, the Voice of the Exiles", "Abdullah Abbas", "Baghdad: Ajyal press, 48 pp.", "Poetry")
M(549, 1982, "ڕۆمان و پیشەی ڕۆمان نووسین", "The Novel and the Craft of Novel-Writing", "Azhi Goran", "Baghdad: al-Mashriq press, 55 pp.", CRIT, frm=AR)
M(550, 1980, "ڕەخنە و لێکۆڵینەوەی کتێبی کوردستانی", "Criticism and Study of the Book 'Kurdistani'", "Karimi Husami", "Baghdad, 64 pp.", CRIT)
M(551, 1986, "سەرهەڵدانی ڕۆمانی ئنگلیزی", "The Rise of the English Novel", "Rauf Begard", "Baghdad: Ala' press, 127 pp., Cultural Institution", CRIT, frm=AR)
M(553, 1978, "شیعر و فەلسەفە", "Poetry and Philosophy", "Fuad Majid Misri", "Baghdad: Ala' press, 96 pp.", CRIT, frm=AR)
M(554, 1978, "شیعرە بەناوبانگەکانی مایکۆفسکی", "The Famous Poems of Mayakovsky", "Dilzar", "al-Ruwwad press, 126 pp.", "Poetry", src="Vladimir Mayakovsky", orig=RUS)
M(555, 1975, "وێرانە خاک", "The Waste Land", "Mahmud Zamdar", "Baghdad: Zaman press, 32 pp.", "Poetry",
  src="T. S. Eliot (author not named by Nariman)", orig=ENG, frm=AR, ev="MEDIUM")
M(556, 1979, "هونەری شیعر", "The Art of Poetry", "Hamid Aziz", "Baghdad: Zaman press, 54 pp.", CRIT, frm=AR)
M(557, 1985, "هونەری کورتە چیرۆک نووسین", "The Art of Writing the Short Story", "Mustafa Salih Karim", "Baghdad: Dar al-Hurriya press, 88 pp., Cultural Institution", CRIT, frm=AR)
M(558, 1983, "یادداشتەکانی ڕۆژنامەنووسێک", "Memoirs of a Journalist", "Hama Saeed Hama Karim", "Baghdad, 120 pp.", "Memoir", frm=AR)
M(560, 1986, "ئەفسانەی چیای ئاگری", "The Legend of Mount Ararat", "Shukur Mustafa", "Baghdad: Kurdish Academy, 178 pp.", "Novel", src="Yasar Kemal", orig=TU, frm=TU)
M(562, 1977, "ئەفسانەی لەیلێ و مەجنون", "The Legend of Layla and Majnun", "Sabir Hamad Gird-Azaban", "Sulaimani: Kamaran press, 135 pp.", "Verse romance")
M(567, 1981, "داستانی شێخ بەدرەدین کوڕی قازی سیماونە", "The Epic of Sheikh Bedreddin, Son of the Judge of Simavna", "Shukur Mustafa", "Baghdad: Hawadith press, 78 pp.", "Poetry",
  src="Nazim Hikmet", orig=TU, frm=TU)
M(575, 1979, "کوێر ئۆغڵی", "Koroglu", "Shukur Mustafa", "Baghdad: Dar al-Hurriya press, 190 pp., Cultural Institution", "Novel", src="Yasar Kemal", orig=TU, frm=TU)
M(578, 1984, "ئەوێ دبلۆماسی", "The Diplomat", "Salah Saadallah", "Baghdad: Dar Afaq Arabiya press, 735 pp., General Secretariat", "Novel",
  src="James Aldridge", orig=ENG, frm=ENG, dialect=KMJ, sub="Badini")
M(579, 1982, "برا کوژی", "Fratricide", "Karim Shekhani", "Baghdad: Ala' press, 432 pp.", "Novel", frm=AR,
  notes="Author not named; possibly Kazantzakis's The Fratricides, through Arabic.")
M(580, 1981, "تەنەکە", "Teneke (The Drumming-Out)", "Shukur Mustafa", "Baghdad: Adib press, 202 pp.", "Novel", src="Yasar Kemal", orig=TU, frm=TU)
M(582, 1986, "حەمە دۆک", "Memed, My Hawk", "Abdullah Hasanzada", "Baghdad: Sumer press, 551 pp., Cultural Institution", "Novel", src="Yasar Kemal", orig=TU, frm=FA)
M(584, 1981, "خۆرهەڵاتی ناوەڕاست", "The Middle East", "Salih Muhammad Amin and Anwar Qadir", "Baghdad: Hawadith press, 268 pp.", "Novel", frm=AR,
  notes="Author not named; listed among novels, so possibly Abd al-Rahman Munif's Sharq al-Mutawassit.")
M(585, 1980, "خەندەلێو", "Title read as 'Xendelew'", "Rauf Ahmad Alani", "Baghdad: Babil press, 216 pp., for the Nali bookshop", "Novel", frm=AR, ev="MEDIUM",
  notes="The title is hard to read in the scan.")
M(591, 1983, "کاریتە یان ئەودیوی چیا", "The Wind from the Plain (Ortadirek), or The Other Side of the Mountain", "Shukur Mustafa", "Baghdad, 432 pp., General Secretariat", "Novel",
  src="Yasar Kemal", orig=TU, frm=TU)
M(593, 1978, "کێڵە پیاو", "A novel by Aziz Nesin (Kurdish title: Kele Piyaw)", "Abdullah Hasanzada", "Baghdad: Dar al-Hurriya press, 381 pp., Cultural Institution", "Novel",
  src="Aziz Nesin", orig=TU)
M(595, 1986, "نینا", "Nina", "Karimi Danishyar", "Sweden: Hangaw centre for Kurdish culture, 464 pp.", "Novel", src="Sabit Rahman", orig="Azerbaijani", frm="Azerbaijani")

# ---- poetry sections: translations between Kurdish varieties
M(847, 1971, "دیوانی صەیدی هەورامی", "The Divan of Saydi Hawrami, put into Sorani", "Osman Hawrami", "Sulaimani: Raparin press, 110 pp.", "Poetry",
  src="Saydi Hawrami", orig="Hawrami (Gorani)", frm="Hawrami", notes="Nariman: translated 'into Lower Kurmanji', his term for Sorani.")
M(978, 1964, "شیرین و فەرهاد", "Shirin and Farhad", "Habib Ali Mirani", "Erbil: Kurdistan press, 86 pp.", "Verse romance",
  src="Khana Qubadi", orig="Gorani", notes="Second edition 1973, published by Giw Mukriyani. Nariman marks it as translated without naming the language; Khana Qubadi wrote in Gorani.")

# ---- found on the second, wider pass
M(88, 1985, "کەلەپور بەشکردن", "Dividing an Inheritance", "Abdullah Farhadi", "24 pp., General Secretariat for Culture and Youth", REL)
M(114, 1986, "پیتۆڵی دانانی ڕەوای ئیسلامی", "The Essentials of Sound Islamic Legislation (title translated loosely)", "Ibrahim Omar", "Baghdad: Sumer press, 180 pp., General Secretariat", REL, ev="MEDIUM")
M(126, 1986, "سروشت هونەرە یان هونەرمەندە", "Is Nature the Art or the Artist?", "Faruq Rasul Yahya", "Baghdad: Hawadith press, 72 pp.", REL,
  src="Probably Said Nursi (author not named by Nariman)", ev="MEDIUM")
M(130, 1980, "عیرفان بەرامبەر ئازادی", "Mysticism, Equality, Freedom", "Hejar (Abdurrahman Sharafkandi)", "48 pp.", REL,
  src="Probably Ali Shariati (author not named by Nariman)", ev="MEDIUM", sub="Iranian Sorani")
M(132, 1985, "گەڕانەوە سەرخۆ", "Return to the Self", "Sidiq Borekeyi Safizada", "45 pp.", REL,
  src="Probably Ali Shariati (author not named by Nariman)", ev="MEDIUM", sub="Iranian Sorani")
M(178, 1972, "قەصیدەی بوردییە", "The Burda Ode", "Mala Abdulrahman Yahya", "Sulaimani: Raparin press, 54 pp.", "Religious poetry",
  src="al-Busiri, Qasidat al-Burda", orig=AR, notes="One of three Kurdish versions of the Burda printed in 1972-1973.")
M(179, 1973, "قەصیدەی بوردییە", "The Burda Ode", "Rashad Muhammad Mufti", "Erbil: Kurdistan press, 28 pp.", "Religious poetry",
  src="al-Busiri, Qasidat al-Burda", orig=AR)
M(236, 1955, "فەتحی قەڵای خەیبەر", "The Conquest of the Fortress of Khaybar", "not named (Nariman: 'none')", "Kirkuk: Taraqi press, 160 pp., at the expense of Muhammad Amin Asri", "Religious verse narrative")
M(288, 1978, "فەرهەنگی لەک و لوڕ", "Dictionary of Lak and Lur", "Mahmud Zamdar", "Baghdad: Kurdish Academy, 230 pp.", "Dictionary", src="Hamid Izadpanah", orig=FA)
M(552, 1986, "شەکسپیر هاوچەرخمانە", "Shakespeare Our Contemporary", "Kamal Ghambar", "Baghdad: Ala' press, 296 pp., Cultural Institution", CRIT,
  src="Jan Kott (author not named by Nariman)", orig="Polish", frm=AR, ev="MEDIUM")
M(566, 1956, "حکایەتی چل طوطی", "The Tale of the Forty Parrots", "Abdulrahman Salami", "Kirkuk: Taraqi press, 120 pp., at the expense of Muhammad Amin Asri", "Tale cycle",
  src="Tutinama tradition", notes="Second edition Baghdad, Zaman press, 1982.")
M(574, 1975, "قەڵای دمدم", "The Castle of Dimdim", "Shukur Mustafa", "Baghdad: Kurdish Academy, 366 pp.", "Novel",
  src="Erebe Semo, Dimdim", orig="Kurmanji", frm="Kurmanji", notes="Nariman: 'brought into Kurdish spelling and Lower Kurmanji', that is, Sorani in Arabic script. Second edition 1984.")
M(576, 1986, "لە دەمی شمشێر دڵت نەلەرزێ", "Let Your Heart Not Tremble at the Sword's Edge", "Kamal Ghambar", "Baghdad: Dar al-Jahiz press, 93 pp., General Secretariat", "Play", frm=AR,
  notes="Listed a second time among the plays (no. 1610), there dated 1985.")

# ---- children's books (nos 1421-1529)
CH = "Children's book"
YER = dict(dialect=KMJ, script="Latin (Soviet)")
M(1421, 1977, "بەفرە خلێسکێ", "Sledging on the Snow", "General Directorate (teaching aids)", "Baghdad: Dar al-Iraq press, 16 pp.", CH)
M(1422, 1982, "بەلێ لۆتا کارێ بازۆ", "Of Course Lotta Can Ride a Bike", "Mehmed Emin Bozarslan", "Boras, Sweden, 32 pp.", CH, src="Astrid Lindgren", orig="Swedish", dialect=KMJ, script="Latin")
M(1432, 1979, "پێکەنینی خۆر", "The Sun's Laughter", "Abdulwahab Talabani", "Baghdad: Hawadith press, 44 pp.", CH, frm=AR)
M(1433, 1985, "تاڤگە", "The Waterfall", "Jamal Arif", "Sulaimani: Sarkawtin press, 22 pp.", CH, frm=AR)
M(1434, 1981, "تۆپە زەردەکە", "The Yellow Ball", "Mahmud Zamdar", "General Secretariat", CH, src="Zakariya Tamir", orig=AR)
M(1438, 1982, "جەژنانە", "A Holiday Gift", "Izzaddin Mustafa Rasul", "Baghdad: al-Adib press, 80 pp., General Secretariat", CH, frm=RUS)
M(1443, 1979, "جوتیارێکی زیرەک", "A Clever Farmer", "Aziz Gardi", "Baghdad: Dar al-Hurriya press, 16 pp., General Directorate", CH, frm=ENG)
M(1447, 1981, "چۆلەکە بچکۆلە", "The Little Sparrow", "Kakay Fallah", "Sulaimani: Kakay Fallah press, 19 pp.", CH, src="Maxim Gorky", orig=RUS, frm=AR)
M(1451, 1978, "چیرۆک بۆ مناڵان", "Stories for Children", "Ahmad Sayid Ali Barzinji", "Baghdad: Zaman press, 32 pp., with the Teachers' Union", CH, src="Leo Tolstoy", orig=RUS, frm=AR)
M(1452, 1980, "چیرۆک بۆ منداڵان", "Stories for Children", "Kamal Ghambar and Tariq Haydar", "Baghdad: Dar al-Hurriya press, 168 pp., Cultural Institution", CH, frm=AR)
M(1455, 1936, "خوەیی و خولام", "Master and Servant", "Casime Celil", "Yerevan, 12 pp.", CH, **YER)
M(1457, 1984, "خێزانۆچکەیەکی ڕوخۆش", "A Cheerful Little Family", "Awrahmani Haji Marif", "Baghdad: Hawadith press, 132 pp.", CH, frm=RUS)
M(1462, 1969, "دنیای چیرۆک بۆ منداڵان", "The World of Stories for Children", "Shukur Mustafa", "Baghdad: Salman al-A'zami press, 88 pp., General Directorate", CH, frm=TU)
M(1468, 1936, "ڕۆبنسون", "Robinson", "Cerdoye Genco", "Yerevan, 26 pp.", CH, src="Probably Defoe's Robinson Crusoe, adapted (author not named)", ev="MEDIUM", **YER)
M(1471, 1982, "ڕێوی و قەلەڕەشکە", "The Fox and the Crow", "Muhsin Rashid", "22 pp., General Secretariat", CH, frm=AR)
M(1481, 1972, "سێ چیرۆکی مناڵان", "Three Children's Stories", "Jum'a Muhammad Mahmud", "Kirkuk: Tijariya press, 26 pp.", CH, frm=AR)
M(1487, 1937, "شیرێد پرۆزێک", "Title read as 'Shired Prozek' (perhaps prose poems)", "Emine Evdal", "Yerevan, 27 pp.", CH, ev="MEDIUM", **YER)
M(1496, 1981, "کت و مشک", "Cat and Mouse", "Ahmad Qazi", "Tehran, 18 pp.", "Verse tale", src="Probably Obeyd Zakani's Mush o Gorbeh (author not named)", ev="MEDIUM", sub="Iranian Sorani")
M(1497, 1981, "کچا شالوت لوتا", "A Lotta book (Kurmanji title read as 'Kica salut Lotta')", "not named (Nariman: 'none')", "Sweden, 56 pp.", CH,
  src="Probably Astrid Lindgren (author not named)", ev="MEDIUM", dialect=KMJ, script="Latin")
M(1499, 1932, "گیکۆر", "Gikor", "Emine Evdal and Heciye Cindi", "Yerevan, 40 pp.", CH, src="Hovhannes Tumanyan (author not named by Nariman)", orig="Armenian", frm="Armenian", **YER)
M(1500, 1981, "کۆمەڵە ڕازێکی منداڵان", "A Collection of Children's Tales", "Shukriya Rasul", "Baghdad: Hawadith press, 62 pp.", CH, frm=RUS)
M(1502, 1984, "کەچەڵی کۆترباز", "The Bald Pigeon-Keeper", "Jaza Ali Amin and Abdullah Salih", "Baghdad: al-Mu'assasa al-Iraqiya press, 32 pp., '100 Kurdish books' project", CH,
  src="Samad Behrangi (author not named by Nariman)", orig=FA, ev="MEDIUM")
M(1507, 1983, "کینو دیگوت ئالیکەری بیکیم", "Kino Said: Let Me Help", "not named", "Stockholm, 32 pp.", CH, orig="Swedish", frm="Swedish", dialect=KMJ, script="Latin")
M(1517, 1981, "مات و ترسنوک", "Mat and the Coward (title translated here)", "not named", "Sweden, 30 pp.", CH, ev="MEDIUM", dialect=KMJ, script="Latin")
M(1518, 1978, "ماسییە ڕەشە بچکۆلەکە", "The Little Black Fish", "Abdulkarim Mahmud Shekhani", "Biri Nwe press, 54 pp.", CH, src="Samad Behrangi", orig=FA,
  notes="A second Sorani version, separate from the Mahabad one.")
M(1522, 1937, "مشکا پشکێرا چاوا شەڕ کرن", "How the Mice Fought the Cat (title translated here)", "Casime Celil", "Yerevan, 12 pp.", CH, **YER)
M(1523, 1978, "مناڵێکی بەختەوەر", "A Happy Child", "Sabir Gird-Azabani", "Sulaimani: Raparin press, 30 pp.", CH, frm=AR)
M(1524, 1949, "منداڵەکانی دارستانی تازە", "The Children of the New Forest", "Muhammad Rushdi Dizayi", "Baghdad: Ma'arif press, 124 pp.", "Novel for young readers",
  src="Frederick Marryat (author not named by Nariman)", orig=ENG, frm=ENG)
M(1528, 1937, "نەزەرێ میرخاس", "Nazar the Brave", "Casime Celil", "Yerevan, 32 pp.", CH, src="Probably Hovhannes Tumanyan (author not named)", ev="MEDIUM", **YER)
M(1529, 1981, "نیشتمانی جوان", "Beautiful Homeland", "Hama Saeed Hama Karim", "Baghdad: Ala' press, 101 pp., General Secretariat", CH)

# ---- theatre (nos 1539-1623)
PL = "Play"
M(1539, 1979, "ئادابا", "Adapa", "Fuad Majid Misri", "Baghdad: Ala' press, 96 pp.", PL, frm=AR)
M(1542, 1968, "ئامۆژگاری دڵداری", "Love's Counsel (title translated here)", "Bakir Diler", "Baghdad: al-Jami'a press, 92 pp.", PL, frm=ENG)
M(1544, 1983, "ئۆتیللو", "Othello", "Ahmad Salar", "Baghdad, 200 pp.", PL, src="William Shakespeare (author not named by Nariman)", orig=ENG, frm=AR)
M(1546, 1978, "ئۆدیبی پاشا", "Oedipus the King", "Kakay Fallah", "132 pp., for the Nali bookshop", PL, src="Sophocles (author not named by Nariman)", orig="Greek", frm=AR)
M(1547, 1982, "ئەڤگینا لە ئۆلیس", "Iphigenia in Aulis", "Ahmad Salar", "Sulaimani: Sarkawtin press, 96 pp., General Secretariat", PL, src="Euripides (author not named by Nariman)", orig="Greek", frm=AR)
M(1548, 1958, "ئەمرەکەی بەگم", "The Bey's Order", "Amini Mirza Karim", "Sulaimani: Kamaran press, 54 pp.", PL, frm=AR)
M(1551, 1984, "بووکەکانی کاچیپورا", "The Billy-Club Puppets", "Haji Ahmad", "Baghdad: Hawadith press, 124 pp.", PL, src="Federico Garcia Lorca", orig="Spanish", frm=ENG)
M(1554, 1986, "بە تۆڕەیی ئاوڕێک لە ڕابوردو بدەوە", "Look Back in Anger", "Sherzad Hasan", "Baghdad: Dar al-Jahiz press, 202 pp., General Secretariat", PL,
  src="John Osborne (author not named by Nariman)", orig=ENG, frm=ENG)
M(1558, 1985, "چاو", "The Eye", "Ahmad Rebwar", "Baghdad: Hawadith press, 96 pp.", PL, src="Gowhar Morad (Gholam-Hossein Sa'edi)", orig=FA)
M(1560, 1979, "خانم و سەگەکەی", "The Lady with the Dog", "Jalal Taqi", "Sulaimani: Raparin press, 150 pp.", "Stories", src="Anton Chekhov", orig=RUS, frm=RUS)
M(1562, 1981, "خەرمانی خەم و پەژارە", "The Harvest of Sorrow", "Nawzad", "Tehran, 53 pp.", PL, sub="Iranian Sorani")
M(1566, 1935, "درێیا دەولەمەندبونێدا", "On the Road to Prosperity (title translated here)", "Heciye Cindi", "Yerevan, 59 pp.", PL, ev="MEDIUM", **YER)
M(1569, 1981, "دوژمنان", "Enemies", "Awrahmani Haji Marif and Muhammadi Mala Karim", "Baghdad: Dar al-Iraq press, 204 pp.", PL, src="Maxim Gorky", orig=RUS)
M(1576, 1934, "ڕیا تازە", "The New Road", "Heciye Cindi", "Yerevan, 75 pp.", PL, **YER)
M(1577, 1935, "زمانێ چویی", "Title read as 'Zimane Cuyi'", "Casime Celil", "Yerevan, 52 pp.", PL, ev="MEDIUM", **YER)
M(1581, 1982, "ژیانی گالیلۆ", "Life of Galileo", "Fuad Majid Misri", "Baghdad: Husam press, 223 pp., Cultural Institution", PL, src="Bertolt Brecht", orig="German", frm=AR)
M(1591, 1980, "شۆڕشی مردوەکان", "The Revolt of the Dead", "Yasin Qadir Barzinji", "Baghdad: Hawadith press, 114 pp.", PL)
M(1598, 1984, "کالیگۆلا", "Caligula", "Fuad Abdulrahman", "112 pp.", PL, src="Albert Camus", orig="French")
M(1599, 1985, "کاوە", "Kawa", "Gushad Hama Saeed", "Baghdad: Hawadith press, 176 pp., at the expense of Sabah Pirbal", PL, src="M. A. Beh-Azin", orig=FA)
M(1603, 1983, "کێشەکانی شانۆی هاوچەرخ", "Problems of the Contemporary Theatre", "Mahmud Zamdar", "Baghdad: Dar al-Hurriya press, 113 pp., Cultural Institution", "Theatre criticism", frm=AR)
M(1606, 1986, "گەشتی چارەنوس", "The Journey of Fate", "Mahmud Zamdar", "Roshinbiri press, 88 pp., General Secretariat", PL, frm=AR)
M(1608, 1959, "لە پێناوی دادپەروەریا", "For the Sake of Justice", "Osman Uzeri", "Sulaimani: Zhin press, 32 pp.", PL, frm=AR)
M(1609, 1980, "لە چاوەڕوانی گۆدۆدا", "Waiting for Godot", "Ahmad Muhammad Ablakhi", "Dar al-Hurriya press, 154 pp., Cultural Institution", PL,
  src="Samuel Beckett (author not named by Nariman)", orig="French", frm=AR)
M(1612, 1985, "مردنی دێوەرەیەک", "Death of a Salesman", "Azad Hama Sharif", "Baghdad: Dar al-Hurriya press, 168 pp., Cultural Institution", PL,
  src="Arthur Miller (author not named by Nariman)", orig=ENG, frm=ENG)
M(1623, 1985, "یاخی بوونی ئافرەتان", "The Revolt of the Women", "Ahmad Muhammad Ismail", "Baghdad: Dar al-Hurriya press, 64 pp., Cultural Institution", PL, src="Nazim Hikmet", orig=TU, frm=TU)

# ---- history, geography, biography, travel, society (nos 1669-1932)
HI, BIO = "History", "Biography"
M(1669, 1984, "بازرگانی کۆیلەکان لە ئەفەریقادا", "The Slave Trade in Africa", "Burhan Qani", "Baghdad: Hawadith press, 29 pp.", HI)
M(1673, 1959, "بەرزان و نهێنییەکانی", "Barzan and its Secrets", "Maruf Qaradaghi", "Baghdad: Ma'arif press, 154 pp.", HI, frm=FA)
M(1675, 1974, "بەرکوتێکی خەرمانی کوردناسی لە ئەوروپادا", "Gleanings from the Harvest of Kurdology in Europe", "Awrahmani Haji Marif and Jamal Nabaz",
  "Baghdad: Kurdish Academy, 160 pp.", "Kurdology", src="Qanate Kurdo (K. K. Kurdoev)",
  notes="Bwar's bibliography lists the same book (nos 47 and 558) with no translator; Nariman names two.")
M(1676, 1956, "پاڵەوانی زەند", "The Hero of the Zands", "Hasan Fahmi Jaf", "Baghdad: Ma'arif press, 149 pp.", HI, frm=FA, notes="Second edition 1985.")
M(1687, 1984, "خۆراگرتن یان مردو خۆرەکان", "Holding Out, or the Eaters of the Dead", "Burhan Qani", "Baghdad: Hawadith press, 80 pp.", HI)
M(1690, 1970, "چمکێک لە مێژووی هەورامان و مەریوان", "A Glimpse of the History of Hawraman and Mariwan", "Muhammadi Mala Karim", "Baghdad: Salman al-A'zami press, 149 pp.", HI, frm=FA)
M(1698, 1986, "چینی کرێکارانی عیراق: دروستبون و سەرەتای بزوتنەوەی", "The Iraqi Working Class: its Formation and Early Movement", "Fuad Majid Misri",
  "Baghdad: Ala' press, 290 pp., General Secretariat", HI, src="Kamal Mazhar Ahmad", orig=AR, frm=AR)
M(1701, 1984, "ڕاپەڕینی نیکاراگوا", "The Nicaraguan Uprising", "Burhan Qani", "Baghdad: Hawadith press, 160 pp., General Secretariat", HI, frm=FA)
M(1703, 1984, "ڕەوشتەکانی ئیمپریالیزم لە سایگۆن", "The Ways of Imperialism in Saigon", "Burhan Qani", "Baghdad: Hawadith press, 32 pp.", HI, frm=FA)
M(1704, 1984, "ڕینیسانس", "The Renaissance", "Fuad Majid Misri", "Baghdad: Hawadith press, 188 pp.", HI, src="Kamal Mazhar Ahmad", orig=AR, frm=AR)
M(1707, 1984, "سپارتاکوس: شۆڕشی کۆیلەکان", "Spartacus: the Slaves' Revolt", "Burhan Qani", "Baghdad: Hawadith press, 32 pp.", HI, frm=FA)
M(1708, 1968, "سوکرات لە بەردەم دادگادا", "Socrates before the Court", "Shakir Fattah", "Sulaimani: Kamaran press, 39 pp.", "Philosophy", frm=AR)
M(1723, 1957, "صلاح الدین و فێڵی بەنگ کێشان", "Saladin and the Plots of the Assassins", "A. B. Hawri", "Baghdad: Ma'arif press, 156 pp., for the Gelawezh bookshop", "Historical novel",
  src="Probably Jurji Zaydan (author not named by Nariman)", orig=AR, frm=AR, ev="MEDIUM")
M(1729, 1984, "کورد", "The Kurds", "Hama Saeed Hama Karim", "Sulaimani: University press, 192 pp.", HI, src="Vladimir Minorsky; Arabic version by Marif Khaznadar", orig=RUS, frm=AR)
M(1730, 1927, "کورد لە کەیەوە خەریکە", "Since When Have the Kurds Been Striving?", "Ali Irfan", "Baghdad: Furat press, 51 pp.", HI, frm=TU)
M(1739, 1961, "کورد و مەسەلەی کورد", "The Kurds and the Kurdish Question", "Amin Mutabchi", "Sulaimani: Kamaran press, 88 pp.", HI, frm=AR)
M(1744, 1969, "کۆماری ئەفلاتون", "Plato's Republic", "Shakir Fattah", "Sulaimani: Kamaran press, 62 pp.", "Philosophy", src="Plato", orig="Greek", frm=AR)
M(1745, 1979, "کۆماری کورد لە ساڵی ١٩٤٦دا", "The Kurdish Republic of 1946", "Muhammadi Samadi", "146 pp.; vol. 2 Mahabad, 1982, 125 pp.", HI,
  src="Probably William Eagleton (author not named by Nariman)", ev="MEDIUM", sub="Iranian Sorani", notes="Nos 1745-1746.")
M(1749, 1986, "کۆمارە کوردییەکەی مەهاباد", "The Kurdish Republic of Mahabad", "Abdulhamid Husayni", "Bonn, 77 pp.", HI)
M(1750, 1961, "گیروگرفتی ئەڵمانیە", "The German Problem", "Goran", "Baghdad: Wafa' press, 54 pp.", "Politics", frm=AR)
M(1753, 1939, "لە وڵاتی ئادەمیزادە سەربەستەکان", "In the Land of Free Men", "A. W. Nuri", "Baghdad: Suryan press, 34 pp.", "Prose", frm=TU)
M(1754, 1970, "لە وڵاتی گوڵە زەنبەقی سپیدا", "In the Land of the White Lilies", "Salih Qaftan", "Baghdad: Salman al-A'zami press, 157 pp.", "Prose",
  src="Probably Grigory Petrov (author not named by Nariman)", ev="MEDIUM")
M(1756, 1947, "مسئلەی کوردەکان", "The Question of the Kurds", "Abdulqadir Hishmat", "Baghdad: Ma'arif press, 17 pp., published by Dengi Geti Taze", HI, frm=ENG)
M(1762, 1984, "مێژووی خەباتی گەلی ڤیەتنام", "History of the Struggle of the Vietnamese People", "Farhad Hamza Muhammad", "Baghdad: As'ad press, 166 pp.", HI, frm=AR)
M(1764, 1959, "مێژووی شەڕی ئەهلی صەلیب", "History of the Crusades", "Muhammad Jamil Osmani", "Sulaimani: Kamaran press, 170 pp.", HI, frm=AR,
  notes="Bwar's bibliography (no. 25) lists Osmani as the author; Nariman marks the book as translated from Arabic.")
M(1778, 1986, "هۆزەکانی کورد", "The Kurdish Tribes", "Husen Jaf", "Baghdad: Dar al-Hurriya press, 82 pp., Cultural Institution", HI, frm=ENG)
M(1779, 1973, "هۆزی لەبیرکراوی گاوان", "The Forgotten Tribe of Gawan", "Hejar (Abdurrahman Sharafkandi)", "Baghdad: Kurdish Academy, 108 pp.", HI, src="Mustafa Jawad", orig=AR, frm=AR)
SF = "Shakir Fattah"
for _no, _yr, _ku, _en, _pl in (
    (1789, 1985, "ئیمیل", "Emile", "Baghdad: Hawadith press, 64 pp."),
    (1790, 1985, "بوودا", "Buddha", "Baghdad: Hawadith press, 64 pp."),
    (1801, 1970, "چارلسی یەکەم", "Charles the First", "Sulaimani: Kamaran press, 39 pp."),
    (1809, 1968, "دیڤالیرا", "De Valera", "Sulaimani: Zhin press, 28 pp."),
    (1811, 1985, "ڕاسپۆتین لەبەردەم دادگاهدا", "Rasputin before the Court", "Baghdad: As'ad press, 32 pp."),
    (1818, 1970, "سۆسان ئەنتۆنی", "Susan Anthony", "Sulaimani: Kamaran press, 32 pp."),
    (1821, 1983, "سێر والتەر ڕالی", "Sir Walter Raleigh", "32 pp."),
    (1826, 1972, "عومەر خەیام", "Omar Khayyam", "Sulaimani: Kakay Fallah press, 52 pp."),
    (1829, 1970, "ڤۆڵتێر", "Voltaire", "Sulaimani: Kamaran press, 48 pp."),
    (1834, 1985, "کۆنفۆجیوس", "Confucius", "Baghdad: As'ad press, 45 pp."),
    (1835, 1986, "گاریباڵدی", "Garibaldi", "Sulaimani: Zhin press, 28 pp."),
    (1838, 1968, "لویس پاستێر", "Louis Pasteur", "Sulaimani: Kamaran press, 38 pp."),
    (1841, 1968, "مادام کوری", "Madame Curie", "Sulaimani: Zhin press, 36 pp."),
):
    M(_no, _yr, _ku, _en, SF, _pl, BIO, frm=AR, notes="One of Shakir Fattah's series of short lives, all given as translated from Arabic.")
M(1795, 1970, "تانیا", "Tanya", "Jalal Dabbagh", "Sulaimani: Raparin press, 40 pp.", BIO, frm=AR)
M(1799, 1970, "جەنگاوەرێکی ڤیەتنامی", "A Vietnamese Fighter", "Muhammadi Mala Karim", "Baghdad: Shafiq press, 147 pp.", BIO, frm=AR)
M(1812, 1967, "زەردەشت", "Zoroaster", "Ibrahim Omar", "Baghdad: Ma'arif press, 164 pp.", BIO, frm=AR)
M(1819, 1931, "سەرهاتیا جاسم", "The Story of Casim", "Heciye Cindi and Emine Evdal", "Yerevan, 32 pp.", "Story", orig="Armenian", frm="Armenian", **YER)
M(1820, 1932, "سەرهاتیا مارکس", "The Life of Marx", "Casime Celil", "Yerevan, 64 pp.", BIO, **YER)
M(1844, 1975, "محمد ئیقباڵ فەیلەسوف و ئەدیب", "Muhammad Iqbal, Philosopher and Man of Letters", "Muhammadi Mala Salihi Sharazuri", "Sulaimani: Raparin press, 67 pp.", BIO)
M(1884, 1978, "لە دەفتەری گەشتی ڕێگای ژیانەوە", "From the Notebook of a Journey along the Road of Life", "Jalal Dabbagh", "Baghdad: Ruwwad press, 40 pp.", "Travel", frm=AR)
M(1894, 1939, "بەختنامە", "The Book of Fortune", "Bashir Mushir", "Baghdad, 40 pp.", "Popular lore", frm=AR)
M(1896, 1936, "بەرەڤکرنا کلاما", "A Collection of Songs", "Casime Celil", "Yerevan, 102 pp.", "Songs", ev="MEDIUM", **YER)
M(1904, 1953, "حەکایەتی مەلای مەشهور", "The Tale of the Famous Mulla", "not named (Nariman: no translator's name on the book)", "Kirkuk: Taraqi press, 88 pp., at the expense of Muhammad Amin Asri", "Tales",
  notes="Second edition 1985.")
M(1906, 1971, "خەوننامەی ئیبن سیرین", "The Dream Book of Ibn Sirin", "Giw Mukriyani", "Erbil: Kurdistan press, 310 pp.", "Dream interpretation", src="Attributed to Ibn Sirin", orig=AR)
M(1908, 1984, "دڵداری", "Love", SF, "Baghdad: Ma'arif press, 32 pp.", "Essay", frm=AR)
M(1912, 1982, "ڕێگای سەرکەوتن", "The Road to Success", SF, "Baghdad: Najah press, 62 pp.", "Essay")
M(1917, 1982, "سامانێک بۆ دابەشکردن", "A Fortune to Share", SF, "Baghdad: Sarmad press, 56 pp.", "Essay", frm=AR)
M(1923, 1981, "کچانی کورد", "Kurdish Girls (Daughters of Allah)", "Naji Abbas", "Baghdad: Kurdish Academy, 205 pp.", "Ethnography", src="Henny Harald Hansen", orig="Danish", frm=ENG)
M(1932, 1967, "مەلای مەشهور", "The Famous Mulla", "Muhammad Mustafa", "Erbil: Kurdistan press, 105 pp., at the expense of Giw Mukriyani", "Tales", notes="Second edition 1971.")

# ---- folklore, arts, science, health, education, agriculture, politics (nos 1958-2247)
M(1958, 1984, "پەندی پێشینان و قسەی نەستەقی کورد", "Kurdish Proverbs and Sayings", "Jalal Taqi and Shukriya Rasul", "Baghdad: al-Adib press, 154 pp., General Secretariat", "Folklore", frm=RUS)
M(1978, 1982, "داب و نەریتی کوردەکان", "Customs and Manners of the Kurds", "Shukriya Rasul", "Baghdad: al-Adala press, 98 pp.", "Ethnography",
  src="Mela Mehmude Bayezidi", orig="Kurmanji", frm=RUS, notes="A Kurmanji text of the 1850s reaching Sorani through its Russian edition.")
M(2000, 1967, "زەمبیلفرۆش", "Zembilfirosh (The Basket-Seller)", "Mala Ahmad", "Erbil: Kurdistan press, 32 pp.", "Verse tale",
  src="Murad Khan Bayazidi", orig="Kurmanji", frm="Kurmanji", notes="Nariman: 'into Lower Kurmanji', his term for Sorani.")
SCI = "Popular science"
M(2116, 1984, "دێلا کروا", "Delacroix", "Muhammad Arif", "Baghdad: al-Adib press, 74 pp., General Secretariat", "Art", frm=RUS)
M(2117, 1986, "ڕووبنسن", "Rubens", "Muhammad Arif", "143 pp., Cultural Institution", "Art", frm=RUS)
M(2119, 1985, "میلیە", "Millet", "Muhammad Arif", "66 pp., General Secretariat", "Art", frm=RUS)
M(2149, 1985, "بۆمبای نیۆترۆنی", "The Neutron Bomb", "Sidiq Sheikh Mahmud", "Sulaimani: Sarkawtin press, 146 pp., General Secretariat", SCI)
M(2153, 1979, "تەلەفزیۆن چۆن کار دەکات", "How Television Works", "Teaching-aids unit, General Directorate", "Baghdad: al-Iraq press, 21 pp.", SCI)
M(2161, 1985, "فەرهەنگی نوێ", "The New Culture", "Burhan Qani", "Baghdad: Hawadith press, 200 pp.", "Essays")
M(2168, 1970, "یەکەم ئادەمیزاد کە پێی نایە سەر مانگ", "The First Man to Set Foot on the Moon", "Kamal Jalal Gharib", "Sulaimani: Kamaran press, 54 pp.", SCI)
M(2169, 1984, "باش بخۆ و خۆش بژی", "Eat Well and Live Well", SF, "Baghdad: Ma'arif press, 32 pp.", "Health")
M(2170, 1933, "تراخوما", "Trachoma", "Heciye Cindi and a second translator (name unclear)", "Yerevan, 12 pp.", "Health", orig="Armenian", frm="Armenian", **YER)
M(2172, 1973, "جگەرە چ زیانێک بە ماڵ و تەندروستی دەگەیەنێ", "The Harm Cigarettes Do to Purse and Health", "Ministry of Education", "Baghdad: Government press, 28 pp.", "Health")
M(2173, 1935, "خەڤاتا جان ساغیێ مەکتابادا", "Health Work in the School", "W. Bakoev", "Yerevan, 80 pp.", "Health", **YER)
M(2175, 1936, "دەرهەق چەند نەخۆشیادا", "On Certain Diseases", "R. Drambyan", "Yerevan, 75 pp.", "Health", **YER)
M(2176, 1934, "سلامەتیا ژنا", "Women's Health", "Heciye Cindi", "Yerevan, 25 pp.", "Health", **YER)
M(2178, 1940, "لاوینە وریابن", "Young People, Be Alert", "Abdullah Aziz", "24 pp.", "Health", frm=TU)
M(2191, 1983, "دەرون زانی", "Psychology", "Hiwa Omar Ahmad", "97 pp., Cultural Institution", "Psychology")
M(2194, 1977, "ڕاژەنینی لانکی مرۆڤایەتی", "Rocking the Cradle of Humanity", "Hiwa Omar Ahmad", "Sulaimani: Kamaran press, 47 pp., for the Nali bookshop", "Education")
M(2197, 1986, "شیعر نوسین لە قوتابخانەکاندا", "Writing Poetry in Schools", "Hasib Qaradaghi", "Baghdad: Dar al-Hurriya press, 104 pp., Cultural Institution", "Education")
M(2202, 1977, "گیروگرفتە پەروەردەییەکانی قوتابخانە و پێشنیازی چارەکردنیان", "The Educational Problems of the School and Proposals for Solving Them", "Abdullah Raza", "Sulaimani: Kamaran press, 174 pp.", "Education", frm=AR)
M(2203, 1975, "لە ماڵ و لە قوتابخانەدا", "At Home and at School", "Muhammadi Mala Karim", "Baghdad: Ajyal press, 260 pp.", "Education")
M(2207, 1978, "مناڵ و یاری کردن", "The Child and Play", "Sherzad Abdulrahman", "Sulaimani: Raparin press, 15 pp.", "Education")
AG = "Agriculture"
M(2216, 1933, "ئالتکرنا پێنج ساڵێ", "The Victory of the Five-Year Plan (rest of the title unclear in the scan)", "R. Drambyan", "Yerevan, 51 pp.", "Politics", orig="Armenian", frm="Armenian", ev="MEDIUM", **YER)
M(2217, 1937, "تعلیماتی پاراستنی دارستان", "Instructions for Protecting Forests", "Directorate of Agriculture", "Baghdad: Government press, 4 pp.", AG)
M(2221, 1935, "چەڤا کورمێ هەڤرمیش خڤەیی دکە", "How to Raise Silkworms", "Casime Celil", "Yerevan, 8 pp.", AG, **YER)
M(2223, 1935, "حەیواناتی کولخوزی ژ نەخۆشیا", "Kolkhoz Livestock and Disease", "R. Drambyan", "Yerevan, 80 pp.", AG, **YER)
M(2226, 1934, "دەرهەقا خوەیکرنا پێزدا", "On Sheep-Rearing", "R. Drambyan", "Yerevan, 35 pp.", AG, **YER)
M(2230, 1960, "ڕاپۆرتێک دەربارەی ئیسلاحی زراعی", "A Report on Agrarian Reform", "Maruf Barzinji", "Baghdad: Wafa' press, 107 pp., published by Azadi", "Politics")
M(2244, 1960, "ئومەمیەت و نەتەوایەتی", "Internationalism and Nationalism", "Goran", "Sulaimani: Zhin press, 64 pp.", "Politics")
M(2246, 1946, "ئیمپریالیزم", "Imperialism", "Shekha Shal (Sheikh Muhammad)", "Baghdad: Dar al-Hikma press, 32 pp., published by the Erbil bookshop", "Politics", frm=AR)

# ---- script conversions that Nariman lists with the translator mark
def TL(no, year, ku, en, who, place, src, note):
    R("N-%s" % no, "into", year, str(year), "firm", en, who, "Kurmanji", ku=ku, src=src, relay="", route="Not interlingual",
      routewhy="A Kurmanji text moved from Latin or Cyrillic letters into Arabic script; Nariman lists it with his translator mark.",
      script="Arabic", form="Book, " + place, typ="Script conversion", ev="STRONG", best=NB(no), notes=note, dialect=KMJ,
      basis="printing, as listed by Nariman")
TL(577, 1977, "مەمێ ئالان", "Meme Alan", "Salih Ali Salih and Anwar Qadir", "Baghdad: Kurdish Academy, 170 pp.", "Meme Alan (folk epic)", "Nariman: 'from Latin letters'.")
TL(1966, 1978, "چریکەی خەج و سیامەند", "The Ballad of Khaj and Siyamand", "Sarwat Muhammad Amin", "Sulaimani: Raparin press, 39 pp.", "Text collected by Ubeydullah Ayyubiyan", "Nariman: 'from Latin letters into Arabic letters'.")
TL(2004, 1978, "سترانێ زارگوتنا کوردیە تاریقی", "Kurdish Historical Folk Songs", "Shukur Mustafa and Anwar Qadir", "Baghdad: Kurdish Academy, 517 pp.", "Ordixane Celil", "")
TL(2007, 1980, "سیابەند و خەجێ", "Siyabend and Xece", "Shukur Mustafa", "Baghdad: Kurdish Academy, 192 pp.", "Semend Siyabendov", "Nariman: 'brought into Kurdish spelling'.")
TL(2034, 1976, "کۆمەڵە تێکستی فۆلکلۆری کوردی", "A Collection of Kurdish Folklore Texts", "Shukur Mustafa and Anwar Qadir", "Baghdad: Kurdish Academy, 274 pp.", "Qanate Kurdo", "Nariman: 'brought into Kurdish spelling'.")

# ---- entries completed from the page edges
M(561, 1976, "ئەفسانەی کاوەی ئاسنگەر", "The Legend of Kawa the Blacksmith", "Sabir Hamad Gird-Azaban", "Sulaimani: Raparin press, 88 pp.", "Verse tale")
M(586, 1978, "دایک", "Mother", "Karimi Husami", "Baghdad: Kurdish Academy, 502 pp.", "Novel", src="Maxim Gorky", orig=RUS, frm=FA)
M(1412, 1986, "ئاوازەکان", "The Melodies", "Omar Hasan Dawlat", "Kamaran press, 15 pp., published by the newspaper Hawsar", CH)
M(1492, 1979, "قەندیلۆکە", "The Little Lantern", "Abbas Muhammad Husen and Tariq Jambaz", "Baghdad: Hawadith press, 29 pp.", CH, src="Ghassan Kanafani", orig=AR)
M(1556, 1985, "پیرەمێرد", "The Old Man", "Abdulwahab Talabani", "98 pp., Cultural Institution", PL, src="Maxim Gorky", orig=RUS, frm=AR)
M(1813, 1967, "زەردەشت", "Zoroaster", SF, "Baghdad: Salman al-A'zami press, 83 pp.", BIO, frm=AR, notes="A second Kurdish 'Zoroaster' from Arabic in the same year as Ibrahim Omar's.")
M(1837, 1978, "گیڤارای شۆڕشگێڕ", "Guevara the Revolutionary", "Abubakr Khoshnaw", "Baghdad: As'ad press, 40 pp., for a bookshop in Erbil", BIO, frm=AR)
M(1847, 1981, "مۆزار", "Mozart", SF, "Hawadith press, 45 pp.", BIO, frm=AR, notes="One of Shakir Fattah's series of short lives, all given as translated from Arabic.")
M(2227, 1977, "ڕابەری ڕۆشنبیری جوتیاران", "The Farmers' Cultural Guide, part 1", "Jamal Khaznadar", "Survey Directorate press, 36 pp.", AG, frm=AR)
M(2154, 1984, "تیۆری نیسبی چییە؟", "What Is the Theory of Relativity?", "Rauf Hasan", "place and press not read", SCI)
M(1760, UNDATED, "مێژووی جولانەوەی مامۆستایان", "History of the Teachers' Movement", "Osman Uzeri", "Sulaimani: Zhin press, 40 pp.", HI, frm=AR, date="undated", conf="weak", notes="Nariman prints no year.")
M(1833, UNDATED, "کورتەی ژیان و کردەوەکانی لینین", "A Short Account of the Life and Work of Lenin", "Kamal Karim", "Baghdad: Ruwwad press, 248 pp.", BIO, date="undated", conf="weak", notes="Nariman prints no year.")
M(1869, UNDATED, "یادداشتەکانی مێجەر نوئیل", "The Diary of Major Noel", "Husen Jaf and Husen Nergisajari", "details not printed", HI, src="E. W. C. Noel", orig=ENG, frm=ENG, date="undated", conf="weak",
  notes="The entry breaks off at the foot of the page with no year.")
M(1915, UNDATED, "ژیانی کوردەواری", "Kurdish Life", "Hama Saeed Hama Karim", "Sulaimani: University press, 290 pp., Cultural Institution", "Ethnography",
  src="Thomas Bois; Arabic version by Awaz Zangana", orig="French", frm=AR, date="undated", conf="weak", notes="Nariman prints no year.")
M(1851, 1960, "میر کچان", "Title read as 'Mir Kichan'", "Initials only (read as M. Ch. H.)", "Baghdad: Najah press, 30 pp.", BIO, ev="MEDIUM")

# ---- politics (nos 2265-2348)
PO = "Politics"
M(2265, 1958, "پیلانێک لە زدی گەلی چین", "A Plot against the Chinese People", "Muhammadi Mala Karim", "Kirkuk: Shimal press, 30 pp.", PO)
M(2266, 1933, "تەمێی لینین", "Lenin's Behest", "R. Drambyan", "Yerevan, 20 pp.", PO, **YER)
M(2268, 1960, "چارەکردنی ناکۆکیەکانی ناو گەل", "On the Handling of Contradictions among the People", "Muhammadi Mala Karim", "Sulaimani: Zhin press, 90 pp.", PO,
  src="Probably Mao Zedong (author not named by Nariman)", ev="MEDIUM")
M(2269, 1972, "چەپکێک لە قسەکانی ماو", "A Selection of Mao's Sayings", "Biri Nwe bookshop", "Baghdad: al-Iraq press, 358 pp.", PO, src="Mao Zedong", orig="Chinese")
M(2271, 1960, "چەند تیۆرێکی زانیاری", "Some Scientific Theories", "Initials only (read as M. Ch. H.)", "Baghdad: Najah press, 48 pp.", SCI, ev="MEDIUM")
M(2275, 1934, "خەبەردانا هەڤ", "Talking Together (title translated here)", "R. Drambyan", "Yerevan, 31 pp.", PO, ev="MEDIUM", **YER)
M(2277, 1942, "دوانێک لە بابەت پەیڕەوی میللییەوە", "A Talk on the National Programme", "A. W. Nuri", "Baghdad: Ma'arif press, 20 pp.", PO, frm=AR)
M(2278, 1959, "دۆست و دوژمنمان کێن", "Who Are Our Friends and Our Enemies?", "Amini Mirza Karim", "Sulaimani: Kamaran press, 24 pp.", PO, frm=AR)
M(2283, 1972, "دەربارەی کادیر", "On Cadres", "Jalal Dabbagh", "Baghdad: al-Jahiz press, 16 pp.", PO)
M(2284, 1974, "دەسەڵاتی سۆڤیەت و باری ئافرەت", "Soviet Power and the Status of Women", "Samiya Shakir Chawishli", "Baghdad: Ruwwad press, 16 pp.", PO,
  src="Probably V. I. Lenin (author not named by Nariman)", ev="MEDIUM")
M(2286, 1936, "دەرهەقا خەڤاتا گونددا", "On Work in the Village", "R. Drambyan", "Yerevan, 26 pp.", PO, **YER)
M(2292, 1930, "زندانی و سرگونیدا", "In Prison and Exile", "Aleksanyan", "Yerevan, 22 pp.", PO, frm=RUS, **YER)
M(2293, 1977, "زێدەبایی", "Surplus Value", "Kardo Gallali", "Erbil: Sharawani press, 48 pp.", PO)
M(2295, 1971, "سەرکەوتنی جەنگی گەل", "The Victory of People's War", "Dara Nuri", "Sulaimani: Raparin press, 112 pp.", PO)
M(2300, 1972, "شەڕی پارتیزانی", "Guerrilla Warfare", "Rizgar", "69 pp., Peshawa centre", PO, src="Che Guevara", orig="Spanish")
M(2303, 1937, "قانون نەما بژارتێد شێورا", "Statute on Elections to the Soviets", "Casime Celil", "Yerevan, 24 pp.", PO, ev="MEDIUM", notes="Entry number unclear in the scan.", **YER)
M(2304, 1935, "قانون نەما بژارەیا مالهەبونا ئارتیلا", "Model Statute of the Farm Artel", "R. Drambyan and C. Genco", "Yerevan, 34 pp.", PO, **YER)
M(2307, 1972, "قۆناغەکانی گۆڕانی کۆمەڵ", "The Stages of Social Change", "Jalal Dabbagh", "Sulaimani: Raparin press, 66 pp.", PO)
M(2310, 1979, "کورتە باسێکی ماتیریالیزمی دیالەکتیک", "A Short Account of Dialectical Materialism", "Jalal Dabbagh", "Baghdad: Ruwwad press, 134 pp.", "Philosophy")
M(2313, 1936, "کونستوسیا", "The Constitution", "R. Drambyan", "Yerevan, 31 pp.", PO, **YER)
M(2317, 1978, "لە بارەی هەندێ مەسەلەی تایبەتی شێوە", "On Some Particular Questions of Method", "Jalal Dabbagh", "Baghdad: Ruwwad press, 42 pp.", PO)
M(2318, 1960, "لە بنچینەکانی لەنینیەت", "The Foundations of Leninism", "Husen Arif", "Sulaimani: Zhin press, 32 pp.", PO, src="Probably J. V. Stalin (author not named by Nariman)", ev="MEDIUM")
M(2323, 1943, "لە ڕێگای سەرکەوتنی ئینسانا", "On the Road of Man's Victory", "A. W. Nuri", "Baghdad: Ma'arif press, 21 pp.", "Prose", frm=TU)
M(2325, 1956, "لەنینزم", "Leninism", "Initials only (N. T.)", "Damascus: Karam press, 50 pp.", PO, dialect=KMJ, script="Latin", ev="MEDIUM")
M(2326, 1957, "لینین و عەلی", "Lenin and Ali", "Mikaile Resid", "Yerevan, 20 pp.", PO, dialect=KMJ, script="Cyrillic")
M(2327, 1972, "مافی بڕینەوەی دواڕۆژ", "The Right of Self-Determination", "Muharram Muhammad Amin", "Sulaimani: Kakay Fallah press, 62 pp.", PO,
  src="Probably V. I. Lenin (author not named by Nariman)", ev="MEDIUM")
M(2328, 1934, "مانیفیستا کومونیستا", "The Communist Manifesto", "R. Drambyan", "Yerevan, 71 pp.", PO, src="Marx and Engels (authors not named by Nariman)", orig="German", **YER)
M(2329, 1970, "مانیفێستی حیزبی کومۆنیست", "Manifesto of the Communist Party", "M. A. Rawand", "Baghdad: Dar al-Salam press, 126 pp.", PO,
  src="Marx and Engels (authors not named by Nariman)", orig="German", notes="The first Sorani Manifesto found in this list; the Kurmanji one printed at Yerevan dates from 1934.")
M(2332, 1960, "مەبدەئە بنەڕەتەکانی فەلسەفە", "Elementary Principles of Philosophy", "Muharram Muhammad Amin", "Sulaimani: Kamaran press, 104 pp.", "Philosophy",
  src="Probably Georges Politzer (author not named by Nariman)", ev="MEDIUM")
M(2338, 1960, "مەسەلەی نیشتمانی", "The National Question", "Nafi Yunis", "Baghdad: Wafa' press, 32 pp., published by the newspaper Azadi", PO)
M(2339, 1946, "نیشتمان و نیشتمان پەروەری چییە؟", "What Are Homeland and Patriotism?", "Muhammad Qudsi", "Baghdad: Dar al-Hikma press, 16 pp., published by the Peshkawtin bookshop, Rawanduz", PO)
M(2341, 1973, "هاوبەشێتی بورژوازی بچوک و پرولیتاریا", "The Alliance of the Petty Bourgeoisie and the Proletariat", "Ahmad Hamid and Rauf Zuhdi", "Sulaimani: Raparin press, 48 pp.", PO)
M(2343, 1961, "هەندێ سرنجی ڕەخنەگرانە", "Some Critical Remarks", "Goran", "Wafa' press, 89 pp.", PO, src="Probably V. I. Lenin, Critical Remarks on the National Question (author not named)", ev="MEDIUM")
M(2348, 1958, "یەکگرتنی عەرەب", "Arab Unity", "Directorate of Guidance and Broadcasting", "Baghdad: Dar al-Salam press, 82 pp.", PO)

# ---- three bulk groups, each entered once
def AGG(no, year, date, ku, en, who, src, lang, form, typ, notes):
    R("N-%s" % no, "into", year, date, "approximate", en, who, lang, ku=ku, src=src, relay="", route=UNK,
      routewhy="Nariman marks these as translated without naming the source language.", script="Arabic", form=form, typ=typ,
      ev="STRONG", best=NB(no), notes=notes, dialect=SOR, basis="printing dates, as listed by Nariman", pub="Book")
AGG("2349", 1969, "1969-1986", "وتارەکانی هەڤاڵ صەددام حسێن", "Speeches and writings of Saddam Hussein in Kurdish (about 99 booklets)",
    "Kurdish Cultural and Publishing House; translators not named", "Saddam Hussein; one booklet by Ahmad Hasan al-Bakr", "Arabic",
    "Booklets, Baghdad: mostly Dar al-Hurriya press", "State political literature",
    "Nariman's section 8, nos 2349-2447. He notes that no translator is named on any of them and that the Cultural Institution answers for the Kurdish. "
    "Most date from 1976 to 1986; a few are in Badini. Entered as one item; only a sample was read title by title.")
AGG("2250", 1977, "1977-1985", "بەڵگەنامەکانی حیزبی بەعس و دەوڵەت", "Ba'th Party and Iraqi state documents in Kurdish (about a dozen titles)",
    "Kurdish Cultural and Publishing House; translators not named", "Congress reports, statements and laws", "Arabic",
    "Booklets, Baghdad: Dar al-Hurriya press", "State political literature",
    "Nos 2250, 2253, 2254, 2257, 2260, 2261, 2264, 2285, 2289, 2290, 2346 and 2347, among them the reports of the regional congresses and the autonomy laws. Entered as one item.")
AGG("2279", 1973, "1973-1984", "دەربارەی بیروباوەڕی زوچە", "North Korean pamphlets in Kurdish (five titles)",
    "Embassy of Korea in Baghdad; Biri Nwe bookshop", "Probably Kim Il Sung (author not named by Nariman)", "Korean",
    "Booklets, Baghdad: al-Intisar and Zaman presses", "Foreign state political literature",
    "Nos 2247, 2279, 2280, 2281 and 2316: on the Juche idea, on consolidating the socialist system, on youth. Entered as one item.")
# ---- school textbooks: read page by page, kept in nariman_textbooks.txt, shown on the timeline as one stop
TB_GROUP = "School textbooks translated for Kurdish schools"
_tb = [l.rstrip("\n").split("|") for l in (HERE / "nariman_textbooks.txt").read_text(encoding="utf-8").splitlines()
       if l.strip() and not l.startswith("#")]
for _no, _yr, _ku, _en, _who, _pl, _flag in _tb:
    if _flag:            # 1927-1930 books already in the compiler's sheet, or the same book as another row
        continue
    _und = _yr == "9999"
    R("N-%s" % _no, "into", UNDATED if _und else int(_yr), "undated" if _und else _yr, "weak" if _und else "firm", _en, _who, UNK,
      ku=_ku, src="Iraqi school textbook (author not named by Nariman)", relay="", route="Not verified",
      routewhy="Nariman credits the book to translators without naming the source language; an Arabic ministry textbook is the likely source.",
      script="Arabic", form="Book, " + _pl, typ="School textbook", ev="STRONG", best=NB(_no),
      notes="Nariman prints no year." if _und else "", dialect=SOR, basis="printing, as listed by Nariman", pub="Book")
    ROWS[-1]["group"] = TB_GROUP
print("textbooks: %d with a translator credit, %d entered" % (len(_tb), sum(1 for r in ROWS if r.get("group") == TB_GROUP)))

R("E-II-1935", "into", 1935, "1935", "firm", "The Burda Ode in Kurdish verse", "Mulla Mustafa Safwat", "Arabic", ku="Honrawey Kurdi le Durrey Burde",
  src="al-Busiri, Qasidat al-Burda", route="Direct", routewhy="Edmonds: verse translations from the Arabic.", form="Book, Sulaimani: Jiyan press", typ="Religious poetry", ev="STRONG",
  best="Edmonds, 'A Bibliography of Southern Kurdish, 1937-1944' (1945), additions to Part II", basis="printing, as listed by Edmonds",
  notes="Earlier than the three Burda versions of 1972-1973 in Nariman.")
