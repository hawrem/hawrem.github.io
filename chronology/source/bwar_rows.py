# ============================================================================
# SWEEP 5 - Bwar Nureddin, Bibliyografyay kitebi kurdi, vol. 1: History and
# Geography (books of 1925-2010), Erbil 2014.  PDF supplied by the compiler.
#
# The PDF's text layer is in a legacy Kurdish font (private-use glyph codes, in
# visual order). It was decoded with a glyph map read off the embedded font, and
# the result checked against the rendered pages. The volume has 573 numbered
# entries; 285 carry a translator line ("wergerrani le ...ewe"). Fields that come
# straight from the book (Kurdish title, press, city, deposit number, year,
# pages) are in bwar_parsed.json. The English titles, the Latin spellings of the
# names and the original languages of relayed works are supplied here.
# Later editions and further volumes of one translation are folded into the row
# of the first, and listed in its notes.
# ============================================================================
import json, re

BW = {e["n"]: e for e in json.loads((HERE / "bwar_parsed.json").read_text())}
BWAR_USED = set()

CITY = {"سلێمانی": "Sulaimani", "هەولێر": "Erbil", "هەول ێر": "Erbil", "بەغدا": "Baghdad", "بەغداد": "Baghdad",
        "دهۆک": "Duhok", "لوبنان": "Lebanon", "کەرکووک": "Kirkuk", "مەهاباد": "Mahabad", "نەجەف": "Najaf",
        "ستۆکهۆڵم": "Stockholm", "ستۆکهۆڵم- سوید": "Stockholm", "بەیرووت": "Beirut", "بیروت": "Beirut",
        "ئێران- تەوریز": "Tabriz", "؟ (ئەوروپا)": "Europe (place not given)", "سوید (سۆللەنتوونا)": "Sollentuna, Sweden",
        "سوید": "Sweden", "تاران": "Tehran", "قەڵای هەولێر؟": "Erbil (uncertain)", "دیاربەکر": "Diyarbakir",
        "ئێران": "Iran"}
PRESS = {"و-پەروەردە": "Ministry of Education", "و-ڕۆشنبیری": "Ministry of Culture", "سەردەم": "Sardam",
         "چوارچرا": "Chwarchira", "ئاراس": "Aras", "شڤان": "Shvan", "ڕۆژهەڵات": "Rozhhalat", "تیشک": "Tishk",
         "خانی": "Khani", "ڕوون": "Run", "قانع": "Qani", "ڕەنج": "Ranj", "منارە": "Minara", "مەعارف": "Ma'arif",
         "کۆڕ": "Kurdish Academy", "داناز": "Danaz", "حەمدی": "Hamdi", "گەنج": "Ganj", "دارالفکر": "Dar al-Fikr",
         "سایە": "Saya", "سریان": "Suryan", "نعمان": "Nu'man", "ڕاپەڕین": "Raparin", "دارالحریە": "Dar al-Hurriya",
         "الحریە": "Dar al-Hurriya", "قەشەنگ": "Qashang", "خەبات": "Khabat", "ڕۆشنبیری": "Roshinbiri",
         "پەیوەند": "Paywand", "ڕۆژ": "Rozh", "هێڤی": "Hevi", "حاجیهاشم": "Haji Hashim", "دارالمعرفە": "Dar al-Ma'rifa",
         "سەرکەوتن": "Sarkawtin", "کامەران": "Kamaran", "کامەرانی": "Kamaran", "ئەرژنگ": "Arzhang",
         "الحوادپ": "al-Hawadith", "الزمان": "al-Zaman", "أشبیلەالحدیپە": "Ishbiliya al-Haditha", "أسعد": "As'ad",
         "گەلەریزاموا": "Zamwa Gallery", "ژیار": "Zhiyar", "ز-سەڵاحەدین": "Salahaddin University",
         "خاک": "Khak", "عەبدولوەهاب": "Abdulwahab", "تازەنگاه": "Tazanegah", "بەدرخان": "Badirkhan",
         "و-کشتوکاڵ": "Ministry of Agriculture", "زانا": "Zana", "دێکان": "Dekan", "شەهیدئازادهەورامی": "Shahid Azad Hawrami",
         "کارۆ": "Karo", "نووسەر": "Nusar", "هێمن": "Hemin", "باریش": "Baris", "ز-دهۆک": "Duhok University",
         "ڕێنوێ": "Renwe", "ئەزمڕ": "Azmar", "سیڤا": "Siva", "پانیز": "Paniz", "هاوسەر": "Hawsar"}

def _press(p):
    return PRESS.get(re.sub(r"[\s\d.؟]", "", p), "")

def _year(y):
    """-> (sort year, display date, confident?)"""
    y = y.strip()
    m = re.search(r"\((\d{4})\)", y)
    if m:
        return m.group(1), "%s (%s in the Iranian calendar)" % (m.group(1), y.split()[0]), True
    m = re.fullmatch(r"\d?(\d{4})(؟?)", y)
    if m:
        return m.group(1), m.group(1) + ("?" if m.group(2) else ""), not m.group(2)
    return UNDATED, "undated", False

def _place(e, pages=True):
    bits = []
    city = CITY.get(e["city"].strip(), "")
    press = _press(e["press"])
    if city and press: bits.append("%s: %s press" % (city, press))
    elif city: bits.append(city)
    elif press: bits.append("%s press" % press)
    pp = re.sub(r"\s", "", e["pp"])
    if pages and re.fullmatch(r"[\d+\-]+", pp): bits.append(pp + " pp.")
    return ", ".join(bits)

def BB(no):
    return ("Bwar Nureddin, Bibliyografyay kitebi kurdi, vol. 1: History and Geography, books of 1925-2010 "
            "(Erbil, 2014), no. %s" % no)

def B(no, en, author, orig, frm, translator, typ="History", *, also=(), dialect=SOR, notes="", via="",
      ev="STRONG", sub="", script="Arabic", probable=False):
    """orig = language of the original; frm = language Bwar says the Kurdish was made from ('' if he gives none)."""
    e = BW[no]
    BWAR_USED.add(no); BWAR_USED.update(also)
    year, date, sure = _year(e["yr"])
    if not frm:
        route, relay, why = UNK, "", "Bwar gives no source language for the Kurdish translation."
    elif orig and frm.lower() in orig.lower():
        route, relay, why = "Direct", "", "Bwar: translated from %s." % frm
    else:
        route = "Indirect - intermediary probable" if probable else "Indirect - intermediary stated"
        relay = frm
        if orig and orig != "not stated":
            why = "Bwar: translated from %s; the original is in %s." % (frm, orig)
        elif probable:
            why = "Bwar: translated from %s; whether that is the original language is not established." % frm
        else:
            why = "Bwar: translated from %s, which is itself a translation." % frm
        if via:
            why += " The %s version is by %s." % (frm, via)
    form = "Book, " + _place(e)
    dep = re.sub(r"\s", "", e["dep"])
    if re.fullmatch(r"\d+", dep):
        form += ", deposit no. %s" % dep
    extra = []
    for a in also:
        ay, ad, _ = _year(BW[a]["yr"])
        extra.append("no. %s (%s%s)" % (a, ad, (", " + _place(BW[a], pages=False)) if _place(BW[a], pages=False) else ""))
    if extra:
        notes = (notes + " " if notes else "") + "Further volumes or later editions in the same bibliography: " + "; ".join(extra) + "."
    R("B-%03d" % no, "into", year, date, "firm" if sure else ("approximate" if year != UNDATED else "weak"),
      en, translator, orig or UNK, ku=e["title"], src=author, relay=relay, route=route, routewhy=why, sub=sub,
      script=script, form=form, typ=typ, ev=ev, best=BB(no), notes=notes, dialect=dialect,
      basis="printing, as listed by Bwar Nureddin")

P, A, T, RU, EN, FR, DE = "Persian", "Arabic", "Turkish", "Russian", "English", "French", "German"
OT = "Ottoman Turkish"
NS = "not stated"
GEO, TRV, CHR, DOC = "Geography", "Travel account", "Chronicle", "Documents"

B(14, "Elementary Geography, for the fourth primary class", "Aziz Sami and Ibrahim Shawkat", "", "", "A. W. Nuri", "School textbook",
  notes="Approved by the Iraqi Ministry of Education. Bwar marks the source language with a question mark; an Arabic school textbook is the likely source.")
B(15, "Elementary Geography, for the third primary class", "Aziz Sami", "", "", "A. W. Nuri", "School textbook",
  notes="Approved by the Iraqi Ministry of Education. Bwar marks the source language with a question mark.")
B(18, "A Tomb in Kurdistan (on the rock tombs and monuments around Sulaimani)", "C. J. Edmonds", EN, EN, "Tawfiq Wahby", "Archaeology",
  ev="MEDIUM", notes="Published by the bulletin Dengi Geti Taze. The English title is identified from Bwar's summary of the contents (Qizqapan and other sites near Pira Magrun); the first word of the Kurdish title is given as printed.")
B(19, "The Cave of Gunduk", "Tawfiq Wahby", EN, EN, "Bakir Diler", "Archaeology", notes="In the series Xwendewari be Kurdi; foreword by Seton Lloyd.")
B(20, "An Introduction to the History of the Kurdish Nation, part 1", "Ayatollah Mardukh", P, P, "Muhammad Tofiq Wirdi")
B(22, "History of the Kurds and Kurdistan (two parts)", "Sheikh Muhammad Mardukh", P, P, "Muhammad Fida", also=(23, 566))
B(28, "History of the Kurds and Kurdistan", "Arshak Safrastian, Kurds and Kurdistan", EN, EN, "Abdullah Shali")
B(29, "Kurdistan: the Retreat of the Ten Thousand Greeks, 401 BC", "Xenophon, Anabasis", "Greek", P, "Hasan Fahmi Jaf")
B(33, "The Castle of Dimdim and the Khan of the Golden Hand", "Author given by Bwar as Oskar Mann (name in Latin letters)", P, P, "Aziz Ibrahimi", "Folk epic (bayt)",
  ev="MEDIUM", sub="Mukri (Mahabad press)", notes="Bwar: 'translated from Persian and prepared by' Aziz Ibrahimi; published by the Seyedian bookshop. Bwar does not explain how a Persian text relates to Mann's own Kurdish recording of the Dimdim bayt.")
B(37, "The Kurds: their Racial and Historical Ties", "Rashid Yasami", P, P, "Qani' (the poet) and Karim Zand", also=(458,),
  notes="Bwar words the 1969 edition as 'translated, with adaptation' and names the language, Persian, only for the 2009 reissue.")
B(42, "Kurds and Kurdistan", "Muhammad Salih Qaradaghi", EN, EN, "Anwar Nasir Qaradaghi")
B(45, "The Wars of Alexander of Macedon", "Plutarch", "Greek", RU, "Jalal Taqi")
B(46, "Some Views", "Qanate Kurdo (K. K. Kurdoev)", "", "", "Awrahmani Haji Marif", "Kurdology",
  notes="Bwar: 'translation and introduction'; no source language given. Published by the Kurdish Academy.")
B(48, "Media (History of Media)", "I. M. Diakonoff", RU, P, "Burhan Qani", also=(292, 424))
B(49, "The Kurds in the History of Their Neighbours: the Seyahatname of Evliya Celebi", "Evliya Celebi", OT, OT, "Said Nakam", TRV, also=(67,))
B(51, "Geography of Iranian Kurdistan", "Ali Asghar Shamim Hamadani", P, P, "Abdulrahman Muhammad Amin Zabihi", GEO, notes="Published by the Kurdish Academy.")
B(52, "The Riddles of Ancient History", "A. Gorbovsky", RU, RU, "Jalal Taqi")
B(54, "Kurds and Kurdistan in the Eyes of Some Western Travellers", "Western travellers; authors not named", "various European languages", T, "Shukur Mustafa", TRV, also=(530,),
  notes="First printed as pp. 121-158 of vol. 8 of the Journal of the Iraqi Academy (Kurdish section).")
B(55, "The Conquest of the Black Lands of Iraq (Futuh Sawad al-Iraq)", "Attributed to al-Waqidi", A, "", "Mala Jamil Rozhbayani", CHR, also=(101, 300),
  notes="Bwar: 'translation and annotation'; the source is an Arabic text.")
B(56, "The Origin of the Kurds and the Basis of the Kurdish Language", "Tawfiq Wahby", EN, EN, "Taha Fayzizada", sub="Iranian Sorani (Mahabad)")
B(58, "The Dimdim Uprising: its most authentic folk bayt, with some history from the Alam-ara-yi Abbasi", "Ali Dehqan (uncertain in Bwar)", P, P,
  "Jamil Ahmad Zero Herki", "Folk epic and history", dialect=KMJ, sub="Badini", notes="Bwar: 'translated from Persian and prepared'.")
B(63, "The Kurdish Uprising of 1880", "Jalile Jalil", RU, RU, "Kawis Qaftan")
B(65, "The Kurds of the Ottoman Empire", "Jalile Jalil", RU, RU, "Kawis Qaftan", notes="With the translator's introduction and notes.")
B(69, "Some Kurdological Articles", "A group of Russian writers", RU, RU, "Anwar Qadir Muhammad", "Kurdology", also=(162, 233, 390))
B(70, "The History of Ardalan", "Mastura Kurdistani (Mah Sharaf Khanim)", P, P, "Hasan Jaf and Shukur Mustafa", CHR, also=(296,))
B(73, "History of the Kurds and Kurdistan", "Sheikh Muhammad Mardukh Kurdistani", P, P, "Abdulkarim Muhammad Saeed", also=(375,))
B(77, "Rich's Journey to Kurdistan, 1820", "Claudius James Rich, Narrative of a Residence in Koordistan", EN, A, "Muhammad Hama Baqi", TRV, also=(197,))
B(80, "Saladin the Ayyubid", "Muhsin Muhammad Husayn", A, A, "Abdulrazzaq Bimar")
B(83, "The Kurds: the Historical Course of the Formation of the Kurdish People", "O. L. Vilchevsky", RU, RU, "Rashad Miran", also=(157,))
B(85, "History of Kurdistan: the Race and Origins of Kurdish Civilisation", "J. Kurdo", "", "", "Rebwar Rashid",
  notes="Bwar notes that the book nowhere says which language it was translated from, only that it appeared in English, Italian, Turkish and Kurdish.")
B(86, "A Journey to Arzrum", "Alexander Pushkin", RU, RU, "Marif Khaznadar", TRV, also=(538,), notes="With the translator's notes.")
B(87, "Luristan: its Historical Monuments (Pishkuh and Pushtkuh)", "Bahman Karimi", P, P, "Khalid Rasul")
B(90, "Fraser's Journey to Kurdistan and Mesopotamia, 1834", "James Baillie Fraser", EN, A, "Umed Ashna", TRV, also=(111,), via="Ja'far al-Khayyat")
B(98, "South-Eastern Kurdistan from the 17th to the Early 19th Century", "E. I. Vasilyeva", RU, RU, "Rashad Miran", also=(463,))
B(99, "The Kurds in the Encyclopaedia of Islam", "Encyclopaedia of Islam", "English and French", P, "Hama Karim Arif", also=(465,),
  notes="The 2009 edition names Ismail Fattah Qazi, apparently the maker of the Persian version.")
B(104, "Geography of the Kurdistan Region of Iraq", "A group of university teachers", "", "", "Brayeti Centre; revised by Aso Karim", GEO, also=(123,),
  notes="Bwar marks the source language with a question mark.")
B(105, "The Shemshara Tablets: a Preliminary Report", "Jorgen Laessoe", EN, EN, "Aziz Gardi", "Archaeology", also=(121,))
B(106, "The Dostaki State in Central Kurdistan", "Abdulraqib Yusuf", A, A, "Abubakr Ali", notes="Translated and abridged.")
B(112, "The Clash of Civilizations", "Samuel Huntington", EN, P, "Himdad Husen", "Political thought", notes="Translated and abridged, 50 pages.")
B(113, "Mosul in the Eighteenth Century, from the Memoirs of Father Domenico Lanza", "Domenico Lanza", "Italian", A, "Hama Ali", via="Fr Raphael Bidawid")
B(116, "History of the Origin of the Kurds", "Ihsan Nuri Pasha", P, P, "Hama Karim Arif", also=(419,))
B(117, "Kurdish History in the 16th Century: the Sharafnama as a Source", "Shamsi Muhammad Iskandar", "Azerbaijani", "Azerbaijani", "Shukur Mustafa", also=(488,))
B(119, "Idris Bitlisi", "Mehmet Bayrakdar", T, T, "Shukur Mustafa", "Biography", also=(433,))
B(120, "The Memoirs of Tamerlane", "Marcel Brion", FR, P, "Hamay Hama Saeed")
B(124, "The Story of an Imaginary Government, with part of From Amman to Amadiya", "Ali Sido Gorani", A, A, "Zewar (Abdullah Muhammad Mala Rasul)")
B(128, "The Book of the Deeds of Ardashir son of Babak", "Karnamag-i Ardashir, in Qasim Hashimi-Nezhad's Persian version", "Middle Persian", P, "Shaswar Kh. Harshami", CHR)
B(129, "Kurdology", "M. Awrang", P, P, "Burhan Qani", "Kurdology", notes="Bwar lists the second edition; the date of the first is not given.")
B(131, "From Darkness to Light: Documents of the Revolt of 1880", "Documents; compiler not named", EN, EN, "Jamal Mirza Aziz", DOC)
B(132, "Mir Bedirkhan", "Lutfi", T, A, "Jamal Girdasori", "Biography", via="Ali Sido Gorani")
B(143, "Zoroaster and the Western World", "J. Duchesne-Guillemin", NS, P, "Jamal Ahmadzada", via="Masud Rajabnia")
B(146, "Kurds and Kurdistan in Italian Writings, 13th-19th Centuries", "Mirella Galletti", "Italian", "Italian", "Jasim Tofiq")
B(147, "The Kurds: a Short Scholarly Study", "Fuad Hama Khurshid", A, A, "Salih Saeed Dalloyi")
B(148, "The Kurds in Arabic Sources", "Arshak Poladian", NS, A, "Azad Ubed Salih", via="Khachadur Kasparian and Abdulkarim Abazayd")
B(150, "The Kurds and Their Homeland", "Colonel Abdulwahid", NS, P, "Ako Gharib", via="Salahaddin Abbasi")
B(151, "The Kurds and Their Homeland", "Colonel Abdulwahid", NS, P, "Hama Salih Haji Mala", notes="A second Kurdish translation of the same book in the same year.")
B(154, "From Amman to Amadiya: a Journey through Southern Kurdistan", "Ali Sido Gorani", A, A, "Talib Barzinji", TRV)
B(155, "Kurdish Notables in the Qamus al-A'lam", "Semseddin Sami", OT, T, "Jalil Muhammad Sharif", "Biographical dictionary (extracts)", notes="Bwar: 'translated from Turkish and prepared'.")
B(156, "The Kurdish Race", "Muhammad Abdullah Omar", A, A, "Umed Kamil")
B(159, "Ancient Religious Thought in Mesopotamia", "Taqi al-Dabbagh", "", "", "Yasin Omar")
B(161, "Relations between Iraq and Iran: a Study in the Diplomacy of Congresses; the Erzurum Congress, 1843-1844", "Abdulaziz Sulayman Nawwar", A, A,
  "Masum Anwar Mayi", dialect=KMJ, sub="Badini")
B(163, "The Mountain Dwellers of the Zagros", "Hormoz Beglari", P, P, "Hamay Hama Saeed")
B(165, "Dersim in the History of Kurdistan", "Nuri Dersimi", T, T, "Ahmad Fattah Dizayi")
B(167, "The Lords of the Golden Horn: from Suleiman the Magnificent to Ataturk", "Noel Barber", EN, P, "Rebwar Karim Wali")
B(170, "Kurdistan in History: the Ancient Ages, part 1", "Khasro Goran", A, A, "Aso Karim")
B(172, "Lur and Luristan", "Ali Sido Gorani", "", "", "Bilal Ghazi Kak Amin", notes="Bwar: 'translation, introduction and notes'; no source language given.")
B(173, "The Bloody History of Iraq", "Baqir Yasin", A, A, "Hama Salih Gallali")
B(181, "The 641-Year History of Ardalan Rule", "Ali Naqi al-Husayni", P, P, "Asos Hardi", CHR)
B(184, "The Memoirs of Ma'mun Beg son of Bega Beg, Ruler of Shahrazur", "Ma'mun Beg", OT, A, "Salah Naqshbandi", "Memoir",
  via="Muhammad Jamil Rozhbayani and Shukur Mustafa")
B(190, "Shah Ismail I and the Battle of Chaldiran", "Hashim Hijazifar", P, P, "Kamal Rashid Sharif", notes="Published by the Directorate of the Translation House.")
B(193, "The Caravanserais of the East", "Karl Muller", DE, DE, "Abdulmumin Dashti")
B(194, "The Kurds", "Tawfiq Wahby", EN, EN, "Aziz Gardi")
B(196, "The Importance of the Kurds and Kurdistan in the Historical Periods of Iran down to the Afsharids", "Mansur Makhdum", P, P, "Rafat Muradi", also=(370,),
  notes="Published by the Directorate of the Translation House.")
B(200, "The History of Ardalan", "Mastura Kurdistani (Mah Sharaf Khanim)", P, P, "Hejar (Abdurrahman Sharafkandi)", CHR, also=(204, 253),
  notes="Published after Hejar's death; a Tehran edition came out the same year.")
B(201, "A Modern History of the Kurds", "David McDowall", EN, P, "Abubakr Khoshnaw", also=(207,), via="Ibrahim Yunisi")
B(202, "History of the Zoroastrian Religion", "Abdullah Mobaleghi Abadani", P, P, "Wirya Qani", also=(203, 541))
B(208, "Minorsky and the Kurds: Six Articles", "Vladimir Minorsky", EN, EN, "Anwar Soltani", "Kurdology", also=(330,),
  notes="Bwar: translated 'from English and some other languages'.")
B(209, "Kurdish Notables (A'lam al-Kurd)", "Mir Basri", A, A, "Abdulkhaliq Alaaddin", "Biographical dictionary", also=(493,))
B(210, "The Aryans and the Medes", "Ardashir Khodadadian", P, P, "Ala Nuri Baba Ali", notes="Published by the Directorate of the Translation House.")
B(214, "The Rising of the Alevis of the Zagros, or a Historical Study of the Ahl-i Haqq", "Muhammad Ali Soltani", P, P, "Hasan Abdulkarim and Kamal Rashid",
  notes="Published by the Directorate of the Translation House, Ministry of Culture.")
B(217, "The Kurds in Russia's Wars with Persia and Turkey", "P. I. Averyanov", RU, RU, "Afrasiaw Hawrami")
B(219, "A Return to the Beginnings of Islam", "Kurt Frischler", DE, P, "Hamay Hama Saeed")
B(221, "History of the Racial Origin of the Kurds", "Ihsan Nuri Pasha", P, P, "Wirya Qani", notes="A second Kurdish translation; the first is Hama Karim Arif's of 1998.")
B(223, "A History of Civilisation", "Isaac Asimov and Frank White", EN, P, "Hamid Gawhari", notes="Bwar: translated from Persian and compared with the English.")
B(225, "Basile Nikitine and Kurdology, vol. 1", "Basile Nikitine", FR, FR, "Najati Abdullah", "Kurdology", notes="With the translator's introduction and notes.")
B(227, "The Meeting of the Kurds and the Alans in the Land of Bab and Sharwan", "Jamal Rashid Ahmad", A, A, "Asos Muhammad Rashid Mala Qadir")
B(231, "Social Glimpses of the Modern History of Iraq, vol. 1", "Ali al-Wardi", A, A, "Diler Mirza", notes="Published by the Directorate of the Translation House.")
B(232, "Some Kurdish History", "Compiled by Muhammad Salih Faris", "", "", "Nihad Sadullah", dialect=KMJ, sub="Badini", notes="Bwar marks the source language with a question mark.")
B(235, "Twelve Centuries of Silence: a Note on the Foundations of Iranian History", "Naser Pourpirar", P, P, "Hama Sidiq Mirza")
B(236, "The Unknown Kurdish Heroes", "Habibullah Tabani", P, P, "Wirya Qani")
B(238, "Tyrants of History: Tamerlane", "Cothburn O'Neal (name read from the Kurdish spelling)", EN, A, "Sheikh Ali Sheikh Muhammad Banna", ev="MEDIUM")
B(239, "The Emirate System in Kurdistan: its Rise and Fall", "Saad Bashir Iskandar", A, A, "Jawhar Kirmanj", also=(451,))
B(240, "The Revolt of Sheikh Ubeydullah of Nehri in French Documents, 1879-1882", "French diplomatic documents", FR, FR, "Najati Abdullah", DOC,
  notes="Compiled and translated by Najati Abdullah.")
B(241, "Kurds, Turks and Arabs", "C. J. Edmonds", EN, P, "Hamid Gawhari")
B(242, "Kurdistan in Ottoman Publications", "Ottoman printed sources", OT, T, "Faysal Dabbagh", DOC)
B(244, "The Kurds of Iran and the Ottoman Invasion", "Author given as 'Gilan'", FR, FR, "Najati Abdullah", ev="MEDIUM")
B(246, "Kurds and Kurdistan", "Arshak Safrastian", EN, EN, "Amin Shwan", also=(561,))
B(248, "The Travels of Marco Polo", "Mary Hull", EN, "", "Rebaz Mustafa")
B(249, "A Journey through Arabia, Kurdistan and Armenia, part 2", "Baron Eduard Nolde", DE, DE, "Hamid Aziz", TRV)
B(250, "From the Sumerian Priest State towards a Democratic Civilisation", "Abdullah Ocalan", T, T, "Luqman Abdullah", "Political thought",
  notes="Bwar lists the second edition.")
B(259, "The Shared Nationhood of the Kurds and the Medes (two volumes)", "Habibullah Tabani", P, P, "Jalil Gadani", also=(260, 519),
  notes="Published by the Directorate of the Translation House.")
B(265, "The Clash of Civilizations", "Samuel P. Huntington", EN, "", "Mamand Rozha", "Political thought", notes="Bwar marks the source language with a question mark.")
B(268, "Studies on the Contemporary Kurdish Movement", "Othman Ali", A, A, "Kamaran Jamal Babanzada", also=(440,))
B(269, "Philological Studies on the Kurdish Language (the Sulaimani Dialect)", "Alexander Chodzko", FR, FR, "Najati Abdullah", "Linguistics",
  notes="Language revision and preface by Farhad Shakely.")
B(270, "Driver and the Kurds", "G. R. Driver", EN, EN, "Anwar Soltani", "Kurdology")
B(271, "Two Supplements to the Sharafnama: History of Egil and Palu; History of Ardalan (Persian and Turkish texts with Kurdish translation)",
  "Continuations of Sharaf Khan Bidlisi's Sharafnama", "Persian and Turkish", "", "Anwar Soltani", CHR,
  notes="Bwar: 'translation and preparation'; the source languages are those named in the title.")
B(275, "Shall We Question Saladin, or Hold Ourselves Responsible?", "Badran Ahmad Habib", A, A, "Awaz Fatih")
B(279, "The Book of the Deeds of Ardashir son of Babak", "Karnamag-i Ardashir, in Sadeq Hedayat's Persian version", "Middle Persian", P, "Omar Faruqi", CHR)
B(282, "The Kurds from the Seventh to the Tenth Century", "Arshak Poladian", NS, A, "Jalil Kakaways", also=(406,), via="Khalil Abdulrahman")
B(285, "The Kurds of Old Istanbul", "Rohat Alakom", T, T, "Ahmad Taqana")
B(287, "The Historical Migration of the Kurds to Khorasan (three parts)", "Kalimullah Tavahodi", P, P, "Adnan Barzinji", also=(288, 462))
B(289, "Karim Khan Zand: a History of Iran, 1747-1779", "John R. Perry", EN, P, "Salahaddin Ashti")
B(291, "Prehistoric Investigations in Iraqi Kurdistan, part 1", "Robert J. Braidwood, Bruce Howe and others", EN, EN, "Asos Muhammad Mala Qadir", "Archaeology")
B(295, "History of the Baloch and Balochistan, vol. 1", "Mir Nasir Khan Ahmadzai Baloch", NS, P, "Hiwa Muhammad Zandi", probable=True,
  notes="Bwar says only that the Kurdish was made from Persian. The author is a Baloch writer, so the Persian may itself be a translation; not checked.")
B(301, "The Coming of Sultan Suleiman the Lawgiver to Take Baghdad", "Karacelebizade", OT, T, "Ahmad Taqana", CHR)
B(302, "Iran in the Sasanian Period", "Arthur Christensen, L'Iran sous les Sassanides", FR, P, "Salahaddin Ashti")
B(305, "The Value of History", "Joseph Hours", FR, "", "Othman Aziz Allaf", notes="Bwar marks the source language with a question mark.")
B(308, "A Brief Account of the Kurds", "Mehrdad Izady", EN, EN, "Amin Shwan")
B(309, "Hasan Sabbah, Lord of Alamut (two volumes)", "Paul Amir", NS, P, "Hamay Hama Saeed", also=(345,), via="Zabihollah Mansouri")
B(312, "The Travels of Henry Binder (Kurdistan, Mesopotamia, Persia)", "Henry Binder", FR, P, "Abubakr Khoshnaw", TRV)
B(318, "Cyrus the Great", "Albert Champdor", FR, P, "Dilawar Abdullah", via="Muhammad Qazi")
B(320, "The Kurds and the Seljuks: a Study in Political Relations, 1029-1127", "Nishtiman Bashir Muhammad", A, A, "Idris Abdullah Mustafa")
B(324, "Xenophon's Expedition", "Xenophon, Anabasis", "Greek", EN, "Muhammad Masud Muhammad Jalizada", via="Rex Warner")
B(325, "On the Kurdish Question: the Law on the Deportation and Dispersal of the Kurds", "Celadet Ali Bedirxan", T, T, "Zryan Rozhhalati")
B(326, "The Emirate of Botan in the Time of Bedirkhan, 1821-1847: a Political History", "Salah Muhammad Salim Hirori", "", "", "Salah Muhammad Salim Hirori",
  dialect=KMJ, sub="Badini", notes="Bwar: 'written and translated by' the author; a self-translation, source language not given.")
B(327, "History of Russian-Kurdish Relations: Studies and Documents", "Khalid Murad Chatoev", RU, A, "Najati Abdullah", via="Ismail Hasaf", probable=True,
  notes="Bwar names the Russian-to-Arabic translator and then the Kurdish translator, without saying outright that the Kurdish was made from the Arabic.")
B(332, "The Story of Civilization, vol. 1 of the Kurdish edition", "Will Durant", EN, "", "Azad Barzinji, Nabaz Kamal Nuri and Dana Ahmad Mustafa",
  notes="Bwar marks the source language with a question mark.")
B(334, "Intelligence in the Age of Saladin the Ayyubid", "Nabaz Majid Amin", A, A, "Kamal Ghambar")
B(338, "The Assyrian Empire", "Don Nardo", EN, P, "Yadgar Hama Gharib")
B(341, "The Origins of the Kurds and Some Kurdological Articles, vol. 1", "Vladimir Minorsky", FR, FR, "Najati Abdullah", "Kurdology")
B(346, "The Ottoman State: the Causes of its Rise and Fall", "Ali Muhammad al-Sallabi", A, A, "Ahmad Abdulrahman Ahmad and Nihad Jalal")
B(347, "Two Centuries of Silence", "Abdolhossein Zarrinkoub", P, P, "Musay Mamadarash and Rebaz Mustafa")
B(349, "The Ayyubid Army in the Age of Saladin", "Muhsin Muhammad Husayn", A, A, "Othman Ali Qadir")
B(354, "The Civilisations of Asia and the Middle East", "Jaroslav Krejci", EN, P, "Yusuf Khizir Choyan")
B(355, "The Revolt of Sheikh Ubeydullah of Nehri in Documents (six volumes: Qajar, Iranian Foreign Ministry, American and British, and Armenian documents)",
  "Ali Akbar Sarhang, Ali Khan Gunakhan Afshar, Hasan Ali Khan Garrusi, Wadie Jwaideh, Iskandar Ghoriyans", P, P, "Muhammad Hama Baqi", DOC,
  also=(356, 357, 358, 359, 360), notes="A series published by the Kurdistan Academy; every volume is given as translated from Persian.")
B(361, "Sharafnama, the second part: History of the Ottoman House and the Kings of Iran and Turan", "Sharaf Khan Bidlisi", P, P, "Salahaddin Ashti", CHR)
B(363, "The Ottomans: from Osman son of Ertugrul to Sultan Abdulmecid II", "A group of writers", "", "", "Salam Abdulkarim", also=(401,))
B(364, "The Fairy Castle: from Karim Khan to Lotf Ali Khan", "Bahram Afrasiabi", P, P, "Saman Abdullah")
B(365, "Kitab-i Diyarbakriyya: History of Hasan Beg Aq Qoyunlu and his Forebears", "Abu Bakr Tihrani", P, P, "Salahaddin Ashti", CHR)
B(373, "History of the Sans of Hawraman after Islam", "Qazi Abdullah Shayda (Mardukhi)", P, P, "Saryas Muhammad (Shapol)")
B(374, "The History of Mayyafariqin and Amid", "Ibn al-Azraq al-Fariqi; edited by Badawi Abd al-Latif Awad", A, A, "Qadir Muhammad Pishdari and Ako Burhan Muhammad", CHR,
  notes="Published by the Directorate of the Translation House.")
B(377, "History of Kurdistan", "Ekrem Cemil Pasa", T, T, "Fayzullah Brayim Khan and Barzan Wahab")
B(381, "Mankind and Mother Earth", "Arnold Toynbee", EN, "", "Diler Mirza", notes="Bwar marks the source language with a question mark.")
B(382, "Alexander of Macedon in the Depths of History, part 2", "L. Voronkova", RU, RU, "Sabir Ali Hariri")
B(384, "The Complete History (al-Kamil fi al-Tarikh), vols 1-10", "Izz al-Din Ibn al-Athir", A, P, "Zahir Muhammad Rashid", CHR,
  also=(385, 386, 387, 438, 439, 505, 506, 507, 508), via="Sayyid Muhammad Husayn Rohani",
  notes="Ten volumes, 2008-2010; an Arabic chronicle put into Kurdish through its Persian translation. Revised by Yasin Sardashti.")
B(395, "The Tanzimat Period, 1839-1878", "Paul Dumont", FR, FR, "Najati Abdullah")
B(396, "Saladin the Ayyubid", "Ali Muhammad al-Sallabi", A, A, "Jamil Qadir")
B(397, "Shahrazur and Northern Luristan in the Middle Ages", "Husamaddin Ali Ghalib Naqshbandi", A, A, "Ranj Abubakr Muhammad")
B(399, "Shah Ismail Safavi and the Founding of the Safavid State: a Critical Reading", "Amir Husayn Khunji", P, P, "Nizar Ayyub Guli", dialect=KMJ, sub="Badini")
B(400, "Sharaf Khan Bidlisi: his Age, Life and Lasting Fame", "E. I. Vasilyeva", RU, RU, "Aram Ali")
B(402, "The Philology of the Kurdish Language and the History of Kurdistan", "Behzad Khoshhali", P, P, "Mustafa Ghafur", "Linguistics and history")
B(403, "The Orientalist Vladimir F. Minorsky: his Writings on the Kurds", "Tariq Muhammad Abdulrahim", A, A, "Azad Ubed Salih")
B(407, "Kurds and Kurdistan: from Ancient Times to the End of the First World War", "Kemal Burkay", T, "Greek", "Ali Fathi", ev="MEDIUM",
  notes="Greek is the source language as printed in Bwar; it is unexpected for a book written in Turkish and has not been checked against the book.")
B(411, "Kurds and Kurdistan in the First Turkish Encyclopaedia (Qamus al-A'lam)", "Semseddin Sami; put into modern Turkish by M. Emin", OT, T, "Ahmad Taqana", also=(535,))
B(413, "Kirkuk in Ancient Times", "Jamal Rashid Ahmad", A, A, "Hasan Jaf")
B(415, "A Missionary's Travel Account of the Kirkuk and Sulaimani Regions, 1878", "Jacques Rhetore", FR, FR, "Najati Abdullah", TRV, notes="With the translator's introduction and notes.")
B(417, "History of the Afshars", "Mirza Rashid Adib al-Shu'ara", P, P, "Salahaddin Ashti", CHR)
B(418, "History of the Abbasid State", "Muhammad Suhayl Taqqush", A, A, "Nihad Jalal")
B(420, "History of Kurdistan", "M. S. Lazarev, M. A. Hasratyan, Shakro Mhoyan, E. I. Vasilyeva and Olga Zhigalina", RU, A, "Hoshyar Abdullah Sangawi",
  also=(547, 567, 568, 569, 570), via="Abdi Haji", notes="Also issued in four volumes in Lebanon, undated.")
B(425, "The Mongols", "al-Sayyid al-Baz al-Arini", A, A, "Shakhawan Muhammad", also=(552,))
B(435, "For History: Kirkuk in the Light of History (historical, cultural and literary texts)", "Various texts", "", "", "Azad Abdulwahid Karim",
  notes="Bwar marks the source language with a question mark.")
B(441, "The Seljuk State and the Rise of the Islamic Project", "Ali Muhammad al-Sallabi", A, A, "Nihad Jalal and Shaho Omar")
B(442, "Archaeology and Art of the Historical Periods: Median and Achaemenid; Parthian and Sasanian (two volumes)", "Ali Akbar Sarfaraz and Bahman Firuzmandi", P, P,
  "Wirya Qani", "Archaeology", also=(443,))
B(444, "Orientalists through the Centuries", "Abdulhamid Salih Hamdan", A, A, "Imad Jalal Habibullah")
B(445, "The Origins of British Influence in Mesopotamia", "Zaki Saleh", EN, EN, "Kamil Muhammad Qaradaghi")
B(452, "The Civilisation of the Hurrians", "Gernot Wilhelm", DE, A, "Aram Jalal Hasan Hamawandi", via="Faruq Ismail")
B(453, "The Ottomans: from the Founding of the State to the Coup against the Caliphate", "Muhammad Suhayl Taqqush", A, A, "Nariman Khoshnaw and Mustafa Sayid Mina", also=(454,))
B(464, "Kurdistan in the Mongol Age, 1220-1335", "Abdullah Alyaway", A, A, "Sattar Shekhani")
B(469, "A Short History of the Chaldean Church", "Louis Sako", A, A, "Jamil Isa")
B(471, "Isfahani's Travel Account of Ushnu, Urmia and Rawanduz", "Abd al-Razzaq Isfahani", P, P, "Zahir Muhammad Rashid", TRV,
  notes="Bwar also names a German translation by Maximilian Bittner. Preface and revision by Mamosta Jafar. The entry number is not readable in the PDF text layer and is taken from its place between nos 470 and 472.")
B(472, "Poujoulat's Travels to Kurdistan, 1837", "Baptistin Poujoulat", FR, FR, "Najati Abdullah", TRV)
B(474, "Manifesto of the Democratic Civilisation, book one", "Abdullah Ocalan", T, T, "Luqman Abdullah", "Political thought", also=(564,))
B(478, "History of the Ayyubids and Mamluks", "Ahmad Mukhtar al-Abbadi", A, A, "Nihad Jalal Habibullah")
B(479, "The History of al-Tabari, vols 2-8", "Muhammad ibn Jarir al-Tabari", A, A, "Zanar Muhammad", CHR, also=(480, 481, 482, 483, 484, 485),
  notes="Bwar lists volumes two to eight, all dated 2009.")
B(486, "History of the Sasanian State: the Age of the Khosrows, 226-651", "Mufid Ra'if Mahmud al-Abid", A, A, "Abdullah Garmiyani", also=(487,))
B(490, "History of the Kurds of the Jazira, 447-656 AH", "Umed Bahrami-Niya", "", "", "Abdulrahim Marifati", notes="Bwar marks the source language with a question mark.")
B(491, "History and Civilisation of the Kurds", "Muhammad Mahmud Mandalawi", A, A, "Muhammad Wasman")
B(494, "The Image of the Kurds in Islamic Historical Knowledge", "Haydar Lashkri", A, A, "Muhammad Tatani")
B(495, "Aryans and Non-Aryans in the Ancient View of History", "Ruqayya Behzadi", "", "", "Farhad Khoshnaw", notes="Bwar marks the source language with a question mark.")
B(497, "The Zoroastrian Religion: Three Thousand Years of Faith", "Mary Boyce", EN, P, "Farshid Sharifi")
B(498, "The Assyrian Empire", "Don Nardo", EN, P, "Farhad Aziz Khoshnaw", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(499, "The Byzantine Empire", "James A. Corrick", EN, P, "Rasul Soltani", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(500, "The Persian Empire", "Don Nardo", EN, P, "Farhad Aziz Khoshnaw", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(501, "The Mongol Empire", "Mary Hull", EN, P, "Pakhshan Omar Hama Murad", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(503, "The Parthians", "Malcolm Colledge", EN, P, "Salahaddin Ashti")
B(504, "The Remnants of Mithraism in Hatra and Iraqi Kurdistan, and its Traces in Yazidism", "Tawfiq Wahby", EN, EN, "Sheikh Burhan Barzinji")
B(509, "Geography of Mukriyan Kurdistan", "Saeed Khizri", "", "", "Aso Abdulrahman", GEO, notes="Bwar marks the source language with a question mark.")
B(511, "The Crusades", "Timothy Levi Biel", EN, P, "Tahsin Taha Bahaaddin", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(512, "A Glimpse of the History of Iran, from the Aryan Migrations to the End of the Pahlavi Dynasty", "Hasan Naraqi", P, P, "Rebwar Sartip Zandi")
B(517, "The Ancient Near East", "Clarice Swisher", EN, P, "Abdulrahim Marifati", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(518, "The Language of the Kurds", "Masud Muhammad", A, A, "Hakim Kakaways", "Linguistics")
B(521, "The Early Middle Ages", "James A. Corrick", EN, P, "Ali Budaghi", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(524, "The Abbasids: History of the Age of the Caliphate", "Yusuf al-Ishsh", A, A, "Rupak Kakhidr Hamad")
B(527, "Kurds and Kurdistan: the Dispute of Myth, History and Religion", "Farsat Mar'i Ismail", "", "", "Amanj Nimat Shawkat", notes="Bwar marks the source language with a question mark.")
B(528, "Kurdistan and the Kurds", "Arshak Safrastian, Kurds and Kurdistan", EN, A, "Khalid Harki", via="Ahmad Mahmud al-Khalil",
  notes="The third Kurdish translation of Safrastian, this one through Arabic.")
B(531, "The Kurds of Fars and Kerman, vol. 1", "Jamshid Sadaqat-Kish", P, P, "Kamaran Hasan")
B(536, "A Short History of the World's Religions", "Golmorad Moradi", P, P, "Nasir Razazi")
B(539, "The Travels of Marco Polo", "Mary Hull", EN, P, "Ismail Shakir Hamza", notes="One of a series of short world-history books put into Kurdish from Persian.")
B(540, "Nobles and Poor: History of the Crusader Wars, 1095-1291", "Ismail Nuri al-Rubay'i", A, A, "Zhehat Muhammad Muhammad Tahir", dialect=KMJ, sub="Badini")
B(545, "History of the Safavid State", "Muhammad Suhayl Taqqush", A, A, "Shakhawan Muhammad")
B(546, "History of the Kurds in Islamic Civilisation", "Ahmad Mahmud al-Khalil", A, A, "Zirar Ali")
B(549, "The Story of Civilization, vol. 1: Our Oriental Heritage", "Will Durant", EN, P, "Abdullah Rasuli", notes="The Persian version is by a group of translators.")
B(550, "History of Kurdish Notables: Mystics, Scholars, Writers and Poets (vols 1 and 2)", "Baba Mardukh Rohani (Shiwa)", "", "", "Majid Mardukh Rohani",
  "Biographical dictionary", also=(551,), notes="Published by the Kurdish Academy. Bwar gives no source language.")
B(554, "The Land of Hakkari, 945-1336: a Political and Cultural Study", "Darwish Yusuf Hasan Hirori", A, A, "Musaddaq Tovi", dialect=KMJ, sub="Badini")
B(555, "Erbil in the Atabeg Period", "Muhsin Muhammad Husayn", A, A, "Othman Ali Qadir")
B(556, "Kurdish Tribes and Tribal Powers in the Middle Ages", "Zirar Siddiq Tofiq", "", "", "Idris Abdullah Mustafa", notes="Bwar gives no source language.")
B(562, "A Page from the History of Mukri Kurdistan", "Mirza Mahmud Banayi and Mirza Ismail son of Mala Ali Shiwazuri", P, P, "Sayid Husen Huzni Mukriyani",
  notes="Undated in Bwar, 36 pages. The translator died in 1947.")

# Two entries repeat translations the chronology already has: no. 44/53/522 (Hejar's Sharafnama,
# row 64) and no. 362 (Bayezidi's Kurmanji Sharafnama, row 14). They are added to those rows' notes
# in overrides.json instead of becoming new rows.
BWAR_USED.update((44, 53, 522, 362))
_left = sorted(set(BW) - BWAR_USED)
print("Bwar: %d translated entries, %d rows made, %d entries left over: %s" % (
    len(BW), sum(1 for r in ROWS if r["n"].startswith("B-")), len(_left), _left))
