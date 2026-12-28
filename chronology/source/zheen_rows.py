# SWEEP 7 - titles found in the Zheen Foundation index (1787-1975) and in Edmonds 1945
# that were not already in the chronology. Read from the files Harem supplied, 27 Dec 2026.
def ZB(no): return "Zheen Foundation library index of Kurdish books 1787-1975, no. %s" % no
def Z(no, year, ku, en, tr, src, orig, frm, form, typ, **kw):
    if frm and frm != orig and orig != "not stated":
        route, relay, why = "Indirect - intermediary stated", frm, "Zheen index: translated from %s; the original is in %s." % (frm, orig)
    elif frm and frm == orig: route, relay, why = "Direct", "", "Zheen index: translated from %s." % frm
    elif frm: route, relay, why = "Not verified", "", "Zheen index: translated from %s; no original author named." % frm
    else: route, relay, why = UNK, "", "The Zheen index gives no source language."
    R("Z-%s" % no, kw.pop("dir", "into"), year, kw.pop("date", str(year)), kw.pop("conf", "firm"), en, tr, orig, ku=ku, src=src, relay=relay,
      route=kw.pop("route", route), routewhy=kw.pop("why", why), form="Book, " + form, typ=typ, ev=kw.pop("ev", "STRONG"),
      best=kw.pop("best", ZB(no)), notes=kw.pop("notes", ""), dialect=kw.pop("dialect", SOR), basis="printing, as listed in the Zheen index", **kw)
Z(96, 1938, "ڕۆحی مەولەوی", "The Spirit of Mawlawi", "Piremerd (Haji Tawfiq)", "Mawlawi (Sayyid Abdulrahim), Gorani poems", "Gorani-Hawrami", "Gorani-Hawrami",
  "Sulaimani: Jiyan press; vol. 1, vol. 2 (188 pp.); second edition 1965 (206 pp.)", "Poetry", date="1938 and 1940 (printed date 1935)", conf="disputed",
  best=ZB("96 and 524")+"; Edmonds, 'A Bibliography of Southern Kurdish, 1937-1944' (1945), sec. II.12-13",
  notes="The books carry the date 1935, which Zheen follows; Edmonds calls that a misprint for 1938 and dates volume 2 to 1940.")
Z(135, 1939, "مەناقیبی کاکئەحمەدی شێخ", "The Virtues of Kak Ahmad the Sheikh", "Piremerd (Haji Tawfiq)", "Khwaja Afandi", "Persian", "Persian", "Sulaimani: Jiyan press, 72 pp.", "Religious text",
  notes="Printed at the expense of Hapsa Khan Naqib. Edmonds lists the book (1939) without calling it a translation.")
T="School textbook"
Z(151, 1942, "سەرەتایەک لە جوغرافیای تازە بۆ پۆلی چوارەم", "An Introduction to the New Geography, 4th class", "A. W. Nuri", "Aziz Sami and Ibrahim Shawkat", "not stated", "", "Baghdad: Government press, 127 pp.", T)
Z(190, 1949, "کتێبی حساب و پێوان", "Arithmetic and Measurement (class not stated)", "Rashid Najib", "Sharif Yusuf and Ali al-Shuwayki, al-Hisab wa-l-qiyasat", "Arabic", "", "Baghdad: Najah press, first printing", T,
  route="Direct", why="The Zheen index gives the Arabic title of the original.")
Z(249, 1955, "پێویستە مەصڵەحەتی شەخصی ئەندامی حیزب بخرێتە پێناوی مەصڵەحەتی حیزبەوە", "A Party Member's Personal Interests Must Be Subordinated to the Party's", "not named", "Liu Shaoqi", "Chinese", "Arabic", "Azadi press, 10 pp.", "Politics")
Z(345, 1958, "حەیدەرنامە", "Haydarnama", "Mala Abdulrahman Salami", "not named by the Zheen index", "not stated", "Persian", "Kirkuk: Taraqqi press, 114 pp.", "Poetry", notes="Verse is assumed from the title, not stated.", ev="MEDIUM")
Z(385, 1959, "شۆڕشی بارزان", "The Barzan Revolt", "Muharram Muhammad Amin", "Hamza Abdullah", "not stated", "", "Sulaimani: Zhin press, 65 pp., Khabat bookshop", "History")
Z(735, 1970, "لێکۆڵینەوەی کۆمیتەی ناوەندی حزبی شیوعی سۆڤیەت بە بۆنەی جەژنی لەدایکبوونی لینین", "Study by the Central Committee of the Soviet Communist Party on Lenin's Birthday", "Jalal Dabbagh and Hogir Goran", "Central Committee of the Communist Party of the Soviet Union", "Russian", "", "Sulaimani: Raparin press, 110 pp.", "Politics")
Z(780, 1971, "دڵۆپێ هەنگوین", "A Drop of Honey", "Jndi (as given in the Zheen index)", "Hovhannes Tumanyan", "Armenian", "", "Yerevan, 28 pp.", "Fiction", dialect=KMJ)
Z(892, 1973, "کوردستان و کورد", "Kurdistan and the Kurds", "Abdullah Hasanzada", "Abdul Rahman Ghassemlou", "not stated", "", "Peshawa publications, 388 pp.", "History")
Z(952, 1975, "شۆڕشی 1905-1907", "The Revolution of 1905-1907", "Muhammadi Mala Karim", "not named by the Zheen index", "not stated", "Arabic", "Baghdad: Ruwwad press, 30 pp.", "History")
Z(344, 1958, "تعريب حكم وامثال كردية ومغازيها", "Kurdish Sayings and Proverbs in Arabic", "Jamil Kanna", "Kurdish proverbs", "Arabic", "", "Aleppo: al-Sharqiyya press, 68 pp.", "Folklore", dir="out", route="Direct", why="Kurdish proverbs put into Arabic.", dialect="Unknown / not stated")
R("I-147", "into", 1992, "1992", "firm", "The Gulistan of Sa'di in Kurdish", "Mustafa Safwat", "Persian", ku="گوڵستان بە کوردی", src="Sa'di, Gulistan", route="Direct",
  routewhy="The bibliography calls it the Gulistan 'in Kurdish'; the original is Persian.", form="Book, Baneh: Naji", typ="Classical literature", ev="MEDIUM",
  best="Aziz Mostafaei, bibliography of Kurdish language and literature in Iran (azrurmia.blogfa.com/post/12189), literature no. 147", basis="printing (1371 in the Iranian calendar), as listed by Mostafaei")
for _r in ROWS:
    if _r["n"] in ("Z-151", "Z-190"): _r["group"] = "School textbooks translated for Kurdish schools"
