#!/usr/bin/env python3
"""Rows added from the Sorani all-time research pass (27 Dec 2026).

Only rows NOT already in the Google Sheet are listed here; rows the research
merely confirmed are left to the sheet. Undated rows carry year 9999 and are
shown in an "Undated" block at the foot of the timeline.
Writes research.json, which make_data.py merges into data.json.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
ROWS = []
UNDATED = "9999"
SOR = "Sorani (Central)"
UNK = "Unknown / not stated"

def R(n, direction, year, date, conf, en, translator, lang, *, ku="", src="", relay="",
      route=UNK, routewhy="", sub="", script="Arabic", pub="Book", form="", typ="",
      ev="MEDIUM", best="", notes="", dialect=SOR, basis="", link="", linktext=""):
    row = {
        "dir": direction, "n": n, "date": date, "year": str(year), "conf": conf, "basis": basis,
        "subvar": sub, "routewhy": routewhy, "ku": ku, "en": en, "src": src, "srclang": lang,
        "otherlang": lang, "relay": relay, "route": route, "translator": translator,
        "dialect": dialect, "script": script, "form": form, "type": typ, "ev": ev,
        "bestsrc": best, "notes": notes, "pub": pub, "origin": "research-2026-12",
    }
    if link:
        row["link"] = link
        row["linktext"] = linktext or link
    ROWS.append(row)

GARDI = "Wikipedia 'Aziz Gardi' (drawing on Dastan Galali, 'Aziz Gardi: Jewel of Kurdish Literary Translation', NYKCC 2023)"
MF = "Menbari & Farahzad 2024, Iranian Journal of Translation Studies 22(85)"
UV = "Ute Cantera-Lang and Rawezh Salim"

# ------------------------------------------------------------------ INTO SORANI
R("R-I09", "into", 1970, "1970s (exact year uncertain)", "approximate", "The Little Black Fish",
  "Farhad Pahlevan", "Persian", ku="Masiye Rese Bickole",
  src="Samad Behrangi, Mahi-ye siyah-e kuchulu (1968)", route="Direct",
  routewhy="Persian children's classic translated by an Iranian Kurdish translator for a Mahabad press.",
  sub="Mukri (probable; Mahabad press)", form="Book, Mahabad: Seyedian", typ="Children's book",
  best=MF + ", Table 4.5", notes="The source itself says the exact date is uncertain; placed at 1970 as the start of the decade.")

R("R-I12", "into", UNDATED, "undated", "weak", "The Kurdish Women (chapter of The Women of Turkey and Their Folk-Lore)",
  "Aziz Gardi", "English", src="Lucy Garnett, The Women of Turkey and Their Folk-Lore (1890-91), Kurdish chapter",
  sub="Hewleri", form="Book; place and press not stated", typ="Folklore / ethnography", best=GARDI,
  notes="Gardi was reportedly targeted over this book. No date or press found.")

R("R-I13", "into", UNDATED, "undated", "weak", "The Divine Comedy (all three canticles)", "Aziz Gardi", "Italian",
  src="Dante Alighieri, Commedia", relay="probable relay, language unconfirmed",
  route="Indirect - intermediary probable",
  routewhy="Gardi is reported to have read English, French, Arabic and Persian, not Italian.",
  sub="Hewleri", form="Book; place and press not stated", typ="Epic poetry",
  best=GARDI + "; Shafaq News on the Gardi legacy",
  notes="Possibly the first complete Dante in Sorani. Needs a catalogue date.")

R("R-I14", "into", UNDATED, "undated (before 2009)", "weak", "Romeo and Juliet", "Aziz Gardi", "English",
  src="William Shakespeare, Romeo and Juliet", sub="Hewleri", form="Book; place and press not stated",
  typ="Play", best=GARDI, notes="Gardi's 2009 Koya doctoral thesis compared Romeo and Juliet with Mem u Zin.")

R("R-I15", "into", UNDATED, "undated", "weak", "My Dagestan", "Aziz Gardi", "Russian / Avar",
  src="Rasul Gamzatov, Moy Dagestan", relay="probable relay, unconfirmed", route="Indirect - intermediary probable",
  routewhy="No evidence that Gardi worked from Russian or Avar.", sub="Hewleri",
  form="Book; place and press not stated", typ="Memoir / essay", best=GARDI,
  notes="Reportedly revised more than ten times.")

R("R-I16", "into", UNDATED, "undated", "weak", "Poetics", "Aziz Gardi", "Greek", src="Aristotle, Poetics",
  relay="relay almost certain, language unknown", route="Indirect - intermediary probable", sub="Hewleri",
  form="Book; place and press not stated", typ="Philosophy / literary theory", best=GARDI)

R("R-I17", "into", UNDATED, "undated", "weak", "Kurdish Mythology", "Aziz Gardi", "Russian",
  src="M. B. Rudenko (Russian-language study)", sub="Hewleri", form="Book; place and press not stated",
  typ="Scholarship / folklore", best=GARDI)

R("R-I18", "into", UNDATED, "undated", "weak", "Grimms' Fairy Tales", "Aziz Gardi", "German",
  src="Brothers Grimm, Kinder- und Hausmaerchen", sub="Hewleri", form="Book; place and press not stated",
  typ="Children's / folk tales", best=GARDI)

R("R-I19", "into", UNDATED, "undated", "weak", "Works of Oriana Fallaci (eight works reported; titles not given)",
  "Aziz Gardi", "Italian", src="Oriana Fallaci", sub="Hewleri", form="Book series; place and press not stated",
  typ="Journalism / novel", ev="WEAK", best="ekurd.net obituary, 6 June 2022; Kurdistan24 report reposted on Kurdipedia (2022)",
  notes="Semi-aggregate: the sources give a count of eight but no titles.")

R("R-I20", "into", UNDATED, "undated (Hejar d. 1991)", "weak", "Translation of the Qur'an into Kurdish",
  "Hejar (Abdurrahman Sharafkandi)", "Arabic", src="The Qur'an", route="Direct", sub="Mukri",
  form="Book; place and press not stated", typ="Scripture",
  best="Wikipedia 'Abdurrahman Sharafkandi'; Kurdish Academy of Language profile of Hejar",
  notes="Existence is well attested; no date or publisher was found. A candidate for the first complete Qur'an translation in Sorani - not established.")

R("R-I21", "into", UNDATED, "undated", "weak", "The Endless Journey [title translated here]",
  "Hejar (Abdurrahman Sharafkandi)", "Persian", ku="Sifire Bebiranewe", src="A work by Ali Shariati",
  route="Direct", sub="Mukri", form="Book; place and press not stated", typ="Religious / political essay",
  ev="WEAK", best="Wikipedia 'Abdurrahman Sharafkandi'", notes="The source identifies the original only as a work by Shariati.")

R("R-I23", "into", UNDATED, "undated", "weak", "Prince Ehtejab", "Ata Nahai", "Persian",
  src="Houshang Golshiri, Shazdeh Ehtejab (1969)", route="Direct",
  routewhy="Presumed: an Iranian Kurdish translator working from Persian.", sub="Iranian Sorani (Baneh)",
  form="Book; place and press not stated", typ="Novel", ev="WEAK", best="Wikipedia 'Ata Nahai'")

R("R-I24", "into", UNDATED, "undated", "weak", "The Kafkaesque World (essay)", "Ata Nahai", "French / Czech",
  src="Milan Kundera, essay", relay="probably via Persian, unconfirmed", route="Indirect - intermediary probable",
  sub="Iranian Sorani (Baneh)", pub="In a collection", form="In a collection or periodical; venue not stated",
  typ="Literary essay", ev="WEAK", best="Wikipedia 'Ata Nahai'")

R("R-I25", "into", UNDATED, "undated", "weak", "Walt Whitman translations (titles not stated)", "Abdulla Pashew",
  "English", src="Walt Whitman", sub="Hewleri", form="Venue not stated", pub="Unknown", typ="Poetry", ev="WEAK",
  best="Deep Vellum and Literary Hub author biographies (2019)",
  notes="Attested only in publishers' biographical notes, which credit Pashew with bringing Whitman and Pushkin into Kurdish.")

R("R-I26", "into", UNDATED, "undated", "weak", "Alexander Pushkin translations (titles not stated)", "Abdulla Pashew",
  "Russian", src="Alexander Pushkin", route=UNK, routewhy="Probably direct - Pashew studied in the USSR - but unconfirmed.",
  sub="Hewleri", form="Venue not stated", pub="Unknown", typ="Poetry", ev="WEAK", best="Deep Vellum author biography")

R("R-I27", "into", UNDATED, "undated (before 2026)", "weak", "The Boy in the Striped Pyjamas", "Mardin Ibrahim",
  "English", src="John Boyne, The Boy in the Striped Pyjamas (2006)", sub="Sulaimani",
  form="Book; place and press not stated", typ="Novel (young adult)", ev="WEAK",
  best="ArabLit, 'On Globalizing the Kurdish Library', 17 Nov 2026",
  link="https://arablit.org/2026/11/17/on-globalizing-the-kurdish-library/", linktext="ArabLit, 17 Nov 2026")

R("R-I28", "into", 2017, "completed 2016; launched Erbil 3 Apr 2017; print edition Sept 2017", "firm",
  "Kurdish Sorani Standard Bible (KSS)", "Biblica, with Church Mission Society and partner language services",
  "Hebrew and Greek presumed; not stated", src="Old and New Testaments", sub="Standard Sorani (Iraq)",
  form="Book, Biblica Europe hardback, ISBN 9781563208690; also digital (YouVersion, BibleGateway)",
  typ="Scripture", ev="STRONG",
  best="PR Newswire, 18 Apr 2017; Anglican News, 19 Apr 2017; Bible Society product record 9781563208690",
  notes="The first complete Bible in Sorani, the outcome of a project reported as lasting 28 years. Biblica's team is reported to have begun in the early 1990s.",
  basis="first publication")

R("R-I29", "into", 2020, "2020", "firm", "Biblica Open Kurdi Sorani Standard Version", "Biblica", "n/a (re-release)",
  src="Kurdish Sorani Standard Bible", route="Not interlingual", sub="Standard Sorani", pub="Online",
  form="Online, Creative Commons licence (find.bible, CKBOSK)", typ="Scripture (open-licence edition)",
  best="find.bible entry CKBOSK, citing the Global Bible Catalogue", link="https://find.bible/bibles/CKBOSK/",
  linktext="find.bible CKBOSK", notes="Open-licence reissue of the 2017 Bible, not a new translation.")

R("R-I30", "into", UNDATED, "undated", "weak", "Kurdish (Sorani) New Testament: Traditional Translation", "not stated",
  "not stated", src="New Testament", form="Book, sold by the Bible Society (UK)", typ="Scripture", ev="WEAK",
  best="Bible Society UK shop, Kurdish listing",
  notes="Possibly the earlier New Testament version that preceded the 2017 Bible; identity unconfirmed.")

R("R-I31", "into", UNDATED, "undated", "weak", "Qur'an translation of Muhammad Saleh Bamoki", "Muhammad Saleh Bamoki",
  "Arabic", src="The Qur'an", route="Direct", routewhy="Presumed.", pub="Online", form="Online: qurankurdish.com",
  typ="Scripture", ev="WEAK", best="qurankurdish.com", link="https://qurankurdish.com/", linktext="qurankurdish.com",
  notes="No print edition or date found.")

R("R-I32", "into", UNDATED, "undated", "weak", "Kurdish translation of the Abridged Commentary on the Qur'an [title translated here]",
  "not stated", "Arabic", ku="وەرگێڕاوی کوردی بۆ پوختەی تەفسیری قورئانی پیرۆز",
  src="al-Mukhtasar fi tafsir al-Qur'an", route="Direct", sub="Standard Sorani", pub="Online",
  form="Online: quranenc.com (kurdish_mokhtasar)", typ="Tafsir", best="quranenc.com, Kurdish Mukhtasar pages",
  link="https://quranenc.com/ku/browse/kurdish_mokhtasar/20", linktext="quranenc.com")

# ---------------------------------------------------------------- OUT OF SORANI
R("R-O16", "out", 1980, "1980", "firm", "Dard-e mellat (The Suffering of the People)", "not identified", "Persian",
  ku="ژانی گەل / Jani Gel", src="Ibrahim Ahmad, Jani Gel (written 1956; published Sulaimani 1972)", sub="Sulaimani",
  script="Persian", form="Book, Iran; publisher not stated", typ="Novel",
  best="Wikipedia 'Ibrahim Ahmad'; Wikidata Q5703975",
  notes="The earliest translation of a Sorani novel into Persian found. Translator still unidentified.",
  basis="per secondary source")

R("R-O17", "out", 1994, "1994 (another source gives 1973)", "disputed", "Mal du peuple", "Ismael Darwish", "French",
  ku="ژانی گەل / Jani Gel", src="Ibrahim Ahmad, Jani Gel", sub="Sulaimani", script="Latin",
  form="Book, Paris: L'Harmattan", typ="Novel",
  best="Wikipedia 'Ibrahim Ahmad' (1994); The Modern Novel (1973)",
  notes="Probably the first Sorani novel in French. The two sources disagree on the year; 1973 is hard to square with the publisher and with the original's own 1972 printing, so the row sits at 1994. Check the BnF catalogue.")

R("R-O18", "out", 1994, "1994", "approximate", "Jani Gel (Turkish translation; title not recorded)", "not stated",
  "Turkish", ku="ژانی گەل / Jani Gel", src="Ibrahim Ahmad, Jani Gel", sub="Sulaimani", script="Latin",
  form="Book; place and press not stated", typ="Novel", ev="WEAK", best="Wikipedia 'Ibrahim Ahmad'",
  notes="Probably the first Sorani novel in Turkish. Rests on one source; needs a catalogue check.")

R("R-O19", "out", 1993, "1993", "firm", "Geheimnisse der Nacht pfluecken: Gedichte",
  "Reingard Mirza, Shirwan Mirza, Renate Saljoghi", "German", src="Sherko Bekas, selected poems", route="Direct",
  routewhy="Described as translated from the Kurdish.", sub="Sulaimani", script="Latin",
  form="Book, Zurich: Unionsverlag, 95 pp.", typ="Poetry", best="Wikipedia 'Sherko Bekas'",
  notes="The earliest Sorani poetry book in German found. The ISBN reported for it carries a Swedish prefix, which does not fit a Zurich publisher - check.")

R("R-O20", "out", 1995, "1995", "firm", "Les petits miroirs: poemes", "Kamal Maarof; preface by Guillevic", "French",
  src="Sherko Bekas, poems", sub="Sulaimani", script="Latin", form="Book, Paris: L'Harmattan, 95 pp.", typ="Poetry",
  best="Wikipedia 'Sherko Bekas'", notes="The earliest Sorani poetry book in French found.")

R("R-O21", "out", 1997, "1997 (Henar database gives 1998)", "disputed",
  "The Secret Diary of a Rose: A Journey through Poetic Kurdistan",
  "Reingard and Shirwan Mirza; revised by Luise von Flotow", "English", src="Sherko Bekas, poems", sub="Sulaimani",
  script="Latin", form="Book, Sweden: Ashti Bibani, ISBN 91-89014-20-0", typ="Poetry",
  best="Wikipedia 'Sherko Bekas'; Henar Press Kurdish Literary Database",
  notes="The earliest book-length Sorani poetry collection in English found. Made by the same translators as the 1993 German volume.")

R("R-O22", "out", UNDATED, "undated (Persian edition)", "weak", "Darreh-ye Parvaneh (Butterfly Valley)",
  "Mohammad Raouf Moradi", "Persian", ku="Doli Perpule", src="Sherko Bekas, long poem", route="Direct",
  sub="Sulaimani", script="Persian", form="Book, Iran, 211 pp.; publisher not stated", typ="Poetry", ev="WEAK",
  best="Goodreads record of the Persian edition",
  notes="The one date attached to the record probably belongs to the Kurdish original, not the translation.")

R("R-O23", "out", 2008, "2008", "firm", "Kajal Ahmad: Poems", "Mimi Khalvati and Choman Hardi", "English",
  src="Kajal Ahmad, selected poems", route="Direct", sub="Sulaimani / Kirkuk", script="Latin",
  form="Book (chapbook), London: Enitharmon Press / Poetry Translation Centre", typ="Poetry",
  best="Wikipedia 'Kajal Ahmad'")

R("R-O24", "out", 2008, "2008", "firm", "Qasa'id tumtir narjisan (Poems Raining Narcissi) [title translated here]",
  "not stated", "Arabic", src="Kajal Ahmad, poems", sub="Sulaimani / Kirkuk", script="Arabic",
  form="Book, Damascus: Dar al-Mada", typ="Poetry", ev="WEAK", best="Wikipedia 'Kajal Ahmad'")

R("R-O25", "out", 2011, "2011", "firm", "The Day I'll Be Dying", "Mohammed Husein Rassul", "English",
  src="Tayyib Jabbar, poems", route="Direct", sub="Sulaimani", script="Latin",
  form="Book, Sulaimani: Sardam Printing", typ="Poetry", best="Henar Press Kurdish Literary Database",
  link="https://henarpress.org/database", linktext="Henar Press database",
  notes="Shows that Sardam also published translation out of Kurdish.")

R("R-O26", "out", 2016, "June 2016", "firm", "Handful of Salt",
  "Alana Marie Levinson-LaBrosse, Mewan Nahro Said Sofi, Darya Abdul-Karim Ali Najm, with Barbara Goldberg",
  "English", src="Kajal Ahmad, selected poems", route="Direct", sub="Sulaimani / Kirkuk", script="Latin",
  form="Book, The Word Works (International Editions), 112 pp., ISBN 9781944585037", typ="Poetry", ev="STRONG",
  best="The Word Works product page; Barnes & Noble ISBN record",
  link="https://wordworksbooks.org/product/handful-of-salt/", linktext="The Word Works",
  notes="An early product of the co-translation method developed at the American University of Iraq, Sulaimani.")

R("R-O27", "out", 2016, "2016 (announced Sept 2016; UK listing Jan 2017)", "firm", "I Stared at the Night of the City",
  "Kareem Abdulrahman", "English", ku="غەزەلنووس و باغەکانی خەیاڵ / Xezelnus u Baxekani Xeyal",
  src="Bakhtiyar Ali, Ghazalnus and the Gardens of Imagination (2007 or 2008)", route="Direct", sub="Sulaimani",
  script="Latin", form="Book, Reading: Periscope (Garnet), 545 pp., ISBN 978-1859641286", typ="Novel", ev="STRONG",
  best="Publishing Perspectives, Sept 2016; Slate, Dec 2016; ISBN record",
  link="https://publishingperspectives.com/2016/09/kurdish-novel-english-translation/", linktext="Publishing Perspectives",
  notes="Widely reported as the first Kurdish novel published in English. Sources differ on the year of the original (2007 or 2008).")

R("R-O28", "out", 2016, "15 May 2016", "firm", "Der letzte Granatapfel", UV, "German",
  ku="دواهەمین هەناری دونیا / Dwahemin Henari Dunya", src="Bakhtiyar Ali, The Last Pomegranate of the World (2002)",
  route="Direct", routewhy="The publisher states it was translated from the Kurdish (Sorani).", sub="Sulaimani",
  script="Latin", form="Book, Zurich: Unionsverlag, ISBN 978-3-293-20769-1", typ="Novel", ev="STRONG",
  best="Unionsverlag title record; German Wikipedia 'Der letzte Granatapfel'",
  link="https://www.unionsverlag.com/info/title.asp?title_id=6415", linktext="Unionsverlag",
  notes="Described as the first novel translated from Sorani into German. French, Italian, English and Arabic versions followed; the English one (2023) is a direct translation, not made from the German.")

R("R-O29", "out", 2016, "between 2016 and 2019", "approximate", "Die Stadt der weissen Musiker", UV, "German",
  ku="Sari Mosiqare Spiyekan", src="Bakhtiyar Ali, The City of the White Musicians (2006)", route="Direct",
  sub="Sulaimani", script="Latin", form="Book, Zurich: Unionsverlag", typ="Novel",
  best="Unionsverlag list of the author's other works; buecher.de",
  notes="The second title in the Unionsverlag series. Exact year not seen - it falls after Der letzte Granatapfel (2016) and before Perwanas Abend (2019); placed at the earliest year.")

R("R-O30", "out", 2018, "Dec 2018 (Phoneme Media); Dec 2019 (Deep Vellum)", "disputed", "Dictionary of Midnight",
  "Alana Marie Levinson-LaBrosse", "English", src="Abdulla Pashew, selected poems", route="Direct", sub="Hewleri",
  script="Latin", form="Book, Phoneme Media / Deep Vellum, 385 pp., ISBN 9781944700805", typ="Poetry", ev="STRONG",
  best="Deep Vellum store page; Open Library", link="https://store.deepvellum.org/products/dictionary-of-midnight",
  linktext="Deep Vellum", notes="The first book-length selection of Pashew's poetry in English. Two publication dates circulate.")

R("R-O31", "out", 2018, "July 2018", "firm", "Three Poems (Sherko Bekas)", "not stated in the material seen", "English",
  src="Sherko Bekas", route="Direct", sub="Sulaimani", script="Latin", pub="Journal or magazine",
  form="Periodical: World Literature Today, July 2018, Kurdish poetry section", typ="Poetry",
  best="World Literature Today, July 2018",
  link="https://worldliteraturetoday.org/2018/july/three-poems-sherko-bekas", linktext="World Literature Today")

R("R-O32", "out", 2019, "26 Aug 2019 (hardback); 14 Feb 2022 (paperback)", "firm", "Perwanas Abend", UV, "German",
  ku="ئێوارەی پەروانە / Ewarey Perwane", src="Bakhtiyar Ali, Parwana's Evening (written 1998)", route="Direct",
  sub="Sulaimani", script="Latin", form="Book, Zurich: Unionsverlag, 288 pp.", typ="Novel", ev="STRONG",
  best="Unionsverlag title records", link="https://unionsverlag.com/info/title.asp?title_id=8130", linktext="Unionsverlag")

R("R-O33", "out", 2021, "23 Aug 2021 (hardback); 13 Mar 2023 (paperback)", "firm", "Mein Onkel, den der Wind mitnahm",
  UV, "German", ku="Cemsid Xani Mamim ke Hemise Ba Legel Xoyda Deybird", src="Bakhtiyar Ali", route="Direct",
  sub="Sulaimani", script="Latin", form="Book, Zurich: Unionsverlag, 160 pp., ISBN 978-3-293-00571-6", typ="Novel",
  ev="STRONG", best="Unionsverlag title records",
  link="https://www.unionsverlag.com/info/title.asp?title_id=8615", linktext="Unionsverlag")

R("R-O34", "out", 2021, "30 Sept 2021", "firm", "Nali (English translation of the classical poet)",
  "Alana Marie Levinson-LaBrosse, Shene Mohammed, Tyler Fisher, Haidar Khezri; revision supervised by Jiyar Homer",
  "English", src="Nali (c. 1800-1856), classical Sorani poems", route="Direct", sub="Classical Babani",
  script="Latin", form="Book, Sulaimani: Kashkul (American University of Iraq, Sulaimani)", typ="Classical poetry",
  best="Kurdpress, 'New translation of Kurdish poet Nali published in Sulaimani'",
  link="https://en.kurdpress.com/news/1516/New-translation-of-Kurdish-poet-Nali-published-in-Sulaimani",
  linktext="Kurdpress", notes="First in a Kashkul series on the classical poets; probably the first book-length Nali in English.")

R("R-O35", "out", 2021, "2021", "firm", "'Forever a Kurd' (poem by Hejar)", "Tyler Fisher and Haidar Khezri", "English",
  src="Hejar, poem", route="Direct", sub="Mukri", script="Latin", pub="In a collection",
  form="In Essential Voices: Poetry of Iran and Its Diaspora, Green Linden Press", typ="Poetry",
  best="Wikipedia 'Abdurrahman Sharafkandi'")

R("R-O36", "out", 2021, "12 Apr 2021", "firm", "Women's Voices from Kurdistan: A Selection of Kurdish Poetry",
  "eds Farangis Ghaderi, Clemence Scalbert Yucel, Yaser Hassan Ali; workshop co-translators", "English",
  src="Kurdish women poets, incl. Mesture Erdelan, Hemin Fayeq Bekes, Jila Huseyni", route="Direct",
  sub="Mixed anthology: Sorani, Gorani and Kurmanji", script="Latin, with the originals", pub="In a collection",
  form="In an anthology, London: Transnational Press London, 99 pp., ISBN 978-1-912997-81-7", typ="Poetry",
  ev="STRONG", best="Google Books record; kurdishscholar.com",
  notes="Not all the poems are Sorani - the anthology mixes varieties.")

R("R-O37", "out", 2021, "2021", "firm", "My Body is Not Yours", "various", "English", src="various poets",
  script="Latin", pub="In a collection", form="In a collection, Manchester City of Literature", typ="Poetry",
  ev="WEAK", best="Henar Press Kurdish Literary Database", link="https://henarpress.org/database",
  linktext="Henar Press database")

R("R-O38", "out", 2023, "2023", "firm", "The Last Pomegranate Tree", "Kareem Abdulrahman", "English",
  ku="دواهەمین هەناری دونیا", src="Bakhtiyar Ali, The Last Pomegranate of the World (2002)", route="Direct",
  routewhy="Translated from the Kurdish, not from the 2016 German version.", sub="Sulaimani", script="Latin",
  form="Book, Brooklyn: Archipelago Books", typ="Novel", ev="STRONG",
  best="The National, 25 Feb 2023; NYKCC profile of Kareem Abdulrahman")

R("R-O39", "out", 2024, "9 July 2024", "firm", "The Potato Eaters: Stories",
  "Jiyar Homer and Alana Marie Levinson-LaBrosse", "English", src="Farhad Pirbal, short stories", route="Direct",
  sub="Hewleri", script="Latin", form="Book, Dallas: Deep Vellum, 200 pp., ISBN 978-1646052707", typ="Short stories",
  ev="STRONG", best="ISBN record; Chicago Review of Books, 22 July 2024",
  link="https://chireviewofbooks.com/2024/07/22/the-potato-eaters/", linktext="Chicago Review of Books",
  notes="Pirbal's first book in English.")

R("R-O40", "out", 2024, "2024 (as announced)", "firm", "Refugee Number 33,333", "Pshtiwan Babakr and Shook", "English",
  src="Farhad Pirbal, poems from six collections", route="Direct", sub="Hewleri", script="Latin",
  form="Book, Dallas: Deep Vellum", typ="Poetry", best="The Markaz Review",
  notes="Dated from the publisher's announcement.")

R("R-O41", "out", UNDATED, "undated (before 2023)", "weak", "Refugiado numero 33333", "Jiyar Homer", "Spanish",
  src="Farhad Pirbal, poems", route="Direct", sub="Hewleri", script="Latin", form="Book, Mexico: Gato Negro",
  typ="Poetry", ev="WEAK", best="Wikipedia 'Jiyar Homer'",
  notes="Possibly the first Sorani poetry book in Spanish; needs confirmation.")

R("R-O42", "out", 2024, "19 Aug 2024", "firm", "Die Herrin der Voegel", UV, "German", ku="Koski Balinde Xemginekan",
  src="Bakhtiyar Ali, The Castle of the Sad Birds", route="Direct", sub="Sulaimani", script="Latin",
  form="Book, Zurich: Unionsverlag, c. 336 pp.", typ="Novel", ev="STRONG", best="Unionsverlag title record",
  link="https://www.unionsverlag.com/info/title.asp?title_id=8376", linktext="Unionsverlag")

R("R-O43", "out", UNDATED, "announced; no date given", "weak", "Das Laecheln des Diktators", UV, "German",
  src="Bakhtiyar Ali", route="Direct", sub="Sulaimani", script="Latin", form="Book, Zurich: Unionsverlag (pre-order)",
  typ="Novel", best="AK-Bibliotheken Kaernten catalogue (pre-order listing)")

R("R-O44", "out", 2025, "2025", "firm", "Sisyphus: The Boy with Two Hearts", "not stated", "English",
  src="Aram Kakay Falah, novel (Kurdish 2015)", route="Direct", sub="Sulaimani", script="Latin",
  form="Book, Sulaimani: Agora Vision", typ="Novel", best="ArabLit, 17 Nov 2026",
  link="https://arablit.org/2026/11/17/on-globalizing-the-kurdish-library/", linktext="ArabLit, 17 Nov 2026")

R("R-O45", "out", UNDATED, "undated (2020s)", "weak",
  "Sleeping in the Courtyard: Contemporary Kurdish Writers in Diaspora",
  "ed. Holly Mason Badra; translators incl. Arash Saleh, Farangis Ghaderi, Rinat Harel, Shene Mohammed", "English",
  src="Anthology, mostly from Sorani", route="Direct", sub="Mixed anthology, mostly Sorani",
  script="Latin, with Sorani originals", pub="In a collection", form="In an anthology (Project MUSE book 136519)",
  typ="Poetry / prose", best="Project MUSE; Jadaliyya interview", link="https://muse.jhu.edu/book/136519",
  linktext="Project MUSE", notes="Year not captured in the research pass - read it off the MUSE record.")

R("R-O46", "out", UNDATED, "undated", "weak", "Birds in a Gale", "Chiya Parvizpur", "English",
  ku="Ballendekani Dem Ba", src="Ata Nahai, novel", route="Direct", sub="Iranian Sorani (Baneh)", script="Latin",
  form="Book, Henar Press; publication not confirmed", typ="Novel", ev="WEAK", best="Henar Press, translator note")

R("R-O47", "out", UNDATED, "undated", "weak", "Dealing Helaleh's Destiny", "Chiya Parvizpur", "English",
  ku="Girewi Bexti Helale", src="Ata Nahai, novel", route="Direct", sub="Iranian Sorani (Baneh)", script="Latin",
  form="Book, Henar Press; publication not confirmed", typ="Novel", ev="WEAK", best="Henar Press, translator note")

R("R-O48", "out", 2026, "25 Aug 2026", "firm", "Gabor", "Chiya Parvizpur and Hourieh Maleki Qouzloo", "English",
  src="Seyed Qader Hedayati, novella", route="Direct", script="Latin", form="Book, Columbus OH: Henar Press",
  typ="Novella", best="Center for the Art of Translation, Fall 2026 preview", dialect=UNK,
  notes="Henar Press's first title. The Kurdish variety of the original is not confirmed, so it is not filed under Sorani.")

R("R-O49", "out", UNDATED, "undated", "weak", "My Father's Dogs and the Compound", "Jiyar Homer",
  "not stated (English or Spanish)", src="Sherzad Hassan, fiction", sub="Sulaimani", script="Latin",
  form="Book; place and press not stated", typ="Short fiction", ev="WEAK", best="Wikipedia 'Jiyar Homer'")

# ------------------------------------------------------------------- AGGREGATES
R("R-A01", "into", 1976, "1976-2022", "approximate", "Aziz Gardi's translations (about 200 books reported)",
  "Aziz Gardi", "English, French, Arabic, Persian and others",
  src="Tolstoy, Lorca, Dante, Fallaci and others; Armenian, African, Slavic and Turkish folk tales", sub="Hewleri",
  form="Book: many titles, various presses", typ="AGGREGATE: one translator's output", best="Dastan Galali, NYKCC (2023); ekurd.net, 6 June 2022",
  notes="The count comes from biographical writing, not from a bibliography: one source gives about 200 books, another more than 150. Individual titles with a known date are entered separately.",
  basis="span of the translator's career")

R("R-A03", "out", 1997, "1997-2021", "firm", "Kurdish literary works translated into Persian in Iran (160 titles)",
  "various", "Persian", src="Kurdish literary works, all varieties", script="Persian", dialect=UNK,
  form="Book: 160 titles, various Iranian presses", typ="AGGREGATE: bibliography count", ev="STRONG",
  best="Miraki & Noushmand 2022, Iranian Journal of Translation Studies 20(78): 13-28",
  link="https://journal.translationstudies.ir/ts/article/view/991", linktext="Miraki & Noushmand 2022",
  notes="Built from the National Library of Iran and translators' own channels. Poetry dominates. The figure covers every Kurdish variety, so the Sorani share is unknown - hence not filed under Sorani.")

R("R-A05", "into", 1962, "1962-1979", "firm", "Seyedian press, Mahabad: 4 translations among 34 Kurdish books",
  "various", "Persian and others", sub="Mukri", form="Book: Mahabad, Seyedian",
  typ="AGGREGATE: publisher's output", ev="STRONG", best=MF + ", citing Hassanpour 1992")

R("R-A06", "into", UNDATED, "c. 1920s-2010s", "approximate",
  "Qur'an translations, translation-commentaries and tafsirs in Kurdish (more than 50 works)", "various", "Arabic",
  src="The Qur'an", route="Direct", form="Book: more than 50 works, mostly Sorani", typ="AGGREGATE: survey count",
  best="Karimi, Jafari & Saffar, Journal of Kurdish Literature (University of Kurdistan), article 61181",
  notes="The survey puts the oldest Kurdish Qur'an translation about a century back but gives no start year, so the row is left undated.")

R("R-A07", "out", 1997, "1997-2025", "approximate", "Bakhtiyar Ali's novels in Persian (count not established)",
  "various Iranian Kurdish translators", "Persian", src="Bakhtiyar Ali, novels", route="Direct", sub="Sulaimani",
  script="Persian", form="Book: several titles, Iranian presses", typ="AGGREGATE: one author in one language",
  best="Critical Literary Studies (University of Kurdistan), article 64365",
  link="https://cls.uok.ac.ir/article_64365.html", linktext="Critical Literary Studies")

R("R-A08", "out", 2022, "2022-2026", "firm", "Agora Vision, Sulaimani: seven Kurdish novels in English", "various",
  "English", src="Contemporary Sorani novels", route="Direct", sub="Sulaimani", script="Latin",
  form="Book: seven titles, Sulaimani: Agora Vision", typ="AGGREGATE: publisher's series",
  best="ArabLit, 17 Nov 2026", link="https://arablit.org/2026/11/17/on-globalizing-the-kurdish-library/",
  linktext="ArabLit, 17 Nov 2026")

R("R-A09", "into", 2003, "2003-2021", "firm", "English fiction translated into Kurdish: a 20-title study corpus",
  "20 different translators", "English", src="20 works of English-language fiction",
  form="Book: 20 titles, various presses", typ="AGGREGATE: study corpus",
  best="Mahmood & Ahmed, 'Word Equivalence: An Investigation of Fiction Translation from English to Kurdish between 2003 and 2021'",
  notes="The study's appendix lists the 20 titles; they have not been entered individually yet.")


# ============================================================================
# SWEEP 2 (27 Dec 2026): catalogue pass for the post-1991 period
# ============================================================================
HENAR = "Henar Press Kurdish Literary Database (henarpress.org/database), entry tagged Kurdish Sorani"
HL = dict(link="https://henarpress.org/database", linktext="Henar Press database")

def E(n, year, en, author, translator, form, typ, *, ev="MEDIUM", notes="", sub="", pub="Book",
      route="Direct", conf="firm", date=None, dialect=SOR):
    R(n, "out", year, date or str(year), conf, en, translator, "English", src=author, route=route,
      sub=sub, script="Latin", pub=pub, form=form, typ=typ, ev=ev, best=HENAR, notes=notes,
      dialect=dialect, **HL)

MIX = "Mixed anthology; the Sorani share is not stated"
E("S-O01", 1991, "Voices from Kurdistan", "ed. Rachel Warner; various authors", "Sami Shoresh and others",
  "In an anthology, London: Minority Rights Group, ISBN 0-946690-81-2", "Anthology", pub="In a collection",
  sub=MIX, route=UNK, notes="Originals in English, Kurmanji, Sorani and Turkish.")
E("S-O02", 1993, "Kurdish Folktales", "Mam and Aferyn (folktales)", "Najia Kader and Edward Korel",
  "Book, London: Hackney PACT", "Folk tales")
E("S-O03", 1994, "Anthology of Contemporary Kurdish Poetry",
  "Sherko Bekas, Latif Halmat, Abdulla Pashew, Rafiq Sabir, Kamal Mirawdeli, Ferhad Shakely and others",
  "Andrew Penny, Baran Rizgar, Kamal Mirawdeli, Mohammed Khaki, Sara Macdonald",
  "In an anthology, London: Kurdistan Solidarity Committee and Yashar Ismail, ISBN 978-0952499107", "Poetry",
  pub="In a collection", sub=MIX, notes="Originals in Sorani, Kurmanji and Arabic. An early English anthology of living Sorani poets.")
E("S-O04", 1997, "The Rainstone", "Traditional folktale", "Edward Korel, Saman Jeff, Kagan Guner, Roger Hancock",
  "Book, London: Hackney PACT, ISBN 978-1873928103", "Folk tale")
E("S-O05", 1999, "Kurdish Folktales", "Collected and transcribed by Mohammed Tofiq", "Wheeler Thackston",
  "Book, The Kurdish Library", "Folk tales", notes="A full text is held by Kurdipedia.")
E("S-O06", 2005, "Kurdish Poems of Love and Liberty",
  "Classical and modern poets incl. Nali, Salim, Piremerd, Goran, Hejar, Hemin, Sherko Bekas, Pashew",
  "Desmond O'Grady", "In an anthology, London: Agenda Editions, ISBN 978-0902400757", "Poetry",
  pub="In a collection", sub=MIX, route=UNK,
  notes="Described as an English verse rendering; also holds Kurmanji and older poets (Baba Tahir, Jaziri, Khani). How O'Grady worked from the Kurdish is not recorded.")
E("S-O07", 2006, "The Fleeing Garden: Kurdish Exiled Voices", "ed. Choman Hardi; various poets", "various",
  "In an anthology, London: Exiled Writers Ink", "Poetry", pub="In a collection")
E("S-O08", 2006, "Modern Kurdish Poetry: An Anthology and Introduction",
  "eds Refiq Sabir, Kemal Mirawdeli, Stephen Watts", "various",
  "In an anthology, Uppsala University, Centre for Multiethnic Research, ISBN 978-9186624842", "Poetry",
  pub="In a collection")
E("S-O09", 2011, "The Man in Blue Pyjamas: A Prison Memoir", "Jalal Barzanji", "Sabah A. Salih",
  "Book, University of Alberta Press, ISBN 978-0888645364", "Memoir", sub="Hewleri",
  notes="The database names the publisher as University of Calgary Press; the ISBN prefix is the University of Alberta Press's, which is followed here.")
E("S-O10", 2017, "Trying Again to Stop Time", "Jalal Barzanji, selected poems", "Sabah A. Salih",
  "Book, University of Alberta Press, ISBN 978-1772120431", "Poetry", sub="Hewleri",
  notes="Publisher given as Calgary in the database; the ISBN prefix is Alberta's.")
E("S-O11", 2018, "Butterfly Valley", "Sherko Bekas, long poem", "Choman Hardi",
  "Book, Todmorden: Arc Publications, ISBN 978-1911469070", "Poetry", sub="Sulaimani", ev="STRONG")
E("S-O12", 2021, "'Jamshid Khan', in Elemental", "Bachtyar Ali", "Basir Borhani and Shirzad Alipour",
  "In an anthology, San Francisco: Two Lines Press, ISBN 978-1949641110", "Fiction (excerpt)",
  pub="In a collection", sub="Sulaimani")
E("S-O13", 2021, "Songs at a Suitable Frequency from a 53Hz Whale", "Anwar Abasi", "Tara Korkmaz",
  "Book, Sweden: Lagrange Edition, ISBN 979-8740319018", "Poetry")
E("S-O14", 2021, "Chords in Tembur (Diwan): Notation of Ten Kurdish Songs with Their Chords", "Yade Shakeri",
  "Chiya Parvizpur", "Book, London: Transnational Press London, ISBN 978-1801350389", "Music book")
E("S-O15", 2022, "Bleeding Rose: Modern Kurdish Poetry", "Abdulla Goran", "Feryad Fazil Omar and Mitch Cohen",
  "Book, Berlin: Institut fuer Kurdische Studien, ISBN 978-3932574337", "Poetry", sub="Sulaimani",
  notes="A book-length Goran in English.")
E("S-O16", 2022, "Sijin", "Anwar Abasi", "Tara Korkmaz", "Book, independently published, ISBN 979-8844446054", "Novel")
E("S-O17", 2023, "Kurdistan +100: Stories from a Future State", "eds Orsola Casagrande and Mustafa Gundogdu",
  "various", "In an anthology, Manchester: Comma Press, ISBN 978-1912697366", "Short stories",
  pub="In a collection", sub=MIX, notes="Originals in Sorani, Kurmanji, Turkish and English.")
E("S-O18", 2024, "My Country's Hair Turned White", "Dilawar Karadaghi", "Jiyar Homer and Mike Baynham",
  "Book, Todmorden: Arc Publications, ISBN 978-1911469742", "Poetry", sub="Sulaimani", ev="STRONG")
E("S-O19", 2024, "Rojava: A Novel of Kurdish Freedom", "Sharam Qawami", "Kiyoumars Zamani",
  "Book, New York: Common Notions, ISBN 978-1945335105", "Novel", sub="Iranian Sorani")
E("S-O20", 2024, "The Food of the Mosque Servant", "Hejar (Abdurrahman Sharafkandi), memoir", "Shene Muhammed",
  "Book, Kurdistan Center for Arts and Culture", "Memoir", sub="Mukri",
  notes="Hejar's autobiography in English.")
E("S-O21", 2024, "Love and War: Contemporary Kurdish Women Poets", "eds Maram al-Masri and Alan Dent",
  "Maram al-Masri and Alan Dent", "In an anthology, Ripon: Smokestack Books, ISBN 978-1739473426", "Poetry",
  pub="In a collection", sub=MIX, route=UNK,
  notes="Originals in Kurmanji, Sorani, Arabic, Turkish, Persian and French; whether the Sorani poems were translated directly is not recorded.")
E("S-O22", 2026, "Hero of the Kurdistan Republic", "Hamad Mawludi and Wirya Mamle",
  "Hewa S. Khalid and Nasim T. Stone", "Book, Jefferson NC: McFarland, ISBN 9781476659565", "Memoir",
  sub="Mukri (probable)")

R("S-O23", "out", 2022, "announced for autumn 2022", "approximate",
  "German edition of Dwa Shewi Dabezini Isa (German title not recorded)", UV, "German",
  ku="Dwa Sewi Dabezini Isa", src="Sherzad Hassan, The Last Night of Jesus's Descent (2016)", route="Direct",
  sub="Hewleri", script="Latin", form="Book, Austria: Klingenberg Verlag", typ="Novel",
  best="Rudaw (Sorani), 10 May 2022", link="https://rudaw.net/sorani/culture/100520225", linktext="Rudaw, 10 May 2022",
  notes="Reported as forthcoming by the author; publication itself not confirmed here.")

R("S-O24", "out", 2010, "27 Feb 2010 (8 Esfand 1388)", "firm", "Akharin anar-e donya (The Last Pomegranate of the World)",
  "Arash Sanjabi", "Persian", ku="دواهەمین هەناری دونیا", src="Bakhtiyar Ali, The Last Pomegranate of the World (2002)",
  route="Direct", sub="Sulaimani", script="Persian", form="Book, Tehran: Afraz", typ="Novel",
  best="Taaghche catalogue record (print publication date); Miraki, Moinzadeh & Ketabi, Critical Literary Studies",
  notes="One of two Persian translations of this novel; the other is Marivan Halabchayee's for Sales. Dated from the print date in the bookseller's record.")

R("S-I01", "into", 2016, "mid-2016", "firm", "Manuscripts Don't Burn", "Behzad Kurdistani", "Russian",
  ku="دەستنووسەکان ناسووتێن / Destnusekan Nasuten",
  src="Mikhail Bulgakov: diaries, letters and manuscripts, c. 1917-1940", sub="Sulaimani",
  routewhy="The review does not say whether the translation was made from Russian or through another language.",
  form="Book, Sulaimani: Sardam Printing and Publishing, 660 pp.", typ="Diaries and letters",
  best="Kamaran Subhan, Rudaw (Sorani), 4 Oct 2016",
  link="https://rudaw.net/sorani/opinion/culture_and_literature/04102016", linktext="Rudaw, 4 Oct 2016")

R("S-I02", "into", 2016, "2016 (first printing)", "firm", "The Bells of Rome", "Sebah Ismail",
  "not stated (the author writes in Kurmanji and Arabic)", ku="زەنگەکانی ڕۆما / Zengekani Roma",
  src="Jan Dost, novel", form="Book, Sulaimani: Ghazalnus", typ="Novel", ev="WEAK",
  best="Goodreads record of the Kurdish edition",
  notes="A Kurdish author from Syria brought into Sorani; whether from his Kurmanji or his Arabic is not recorded.")

R("S-A01", "into", UNDATED, "undated (count reported 2022)", "approximate",
  "Sherzad Hassan's translations from English (more than 20 books)", "Sherzad Hassan", "English",
  src="Poetry, fiction, drama, psychology, art, media, sociology and politics", route="Direct", sub="Hewleri",
  form="Book: more than 20 titles, presses not stated", typ="AGGREGATE: one translator's output",
  best="Rudaw (Sorani), 10 May 2022", link="https://rudaw.net/sorani/culture/100520225", linktext="Rudaw, 10 May 2022",
  notes="No titles are named in the source.")


# ============================================================================
# SWEEP 3 (27 Dec 2026): Libris, the Swedish national library catalogue.
# Query: Kurdish-language books flagged as translations (212 records). Kept here:
# Central Kurdish titles by non-Kurdish authors. Left out: Kurmanji titles,
# Kurdish originals, dictionaries, and rows already in the chronology.
# The catalogue fields used give author, title, year, publisher - not translator
# or source language, so those are left open unless the record states them.
# ============================================================================
LIBRIS = "Libris (Swedish national library catalogue), Kurdish-language translations"
LL = dict(link="http://libris.kb.se/hitlist?d=libris&q=spr%3Akur+mat%3Abok+%C3%B6vers%C3%A4ttning",
          linktext="Libris search")
NOTR = "not stated in the catalogue record"

def L(n, year, ku, en, author, lang, form, typ="", *, translator=NOTR, notes="", sub="", route=UNK,
      relay="", ev="STRONG"):
    R(n, "into", year, str(year), "firm", en, translator, lang, ku=ku, src=author, route=route, relay=relay,
      sub=sub, form="Book, " + form, typ=typ, ev=ev, best=LIBRIS, basis="catalogue record",
      notes=("English title identified from the author and the Kurdish title. " + notes).strip(), **LL)

# --- before 1991
L("L-001", 1982, "Chirokakan-i Ayzop: yan la-naw giyandaran-da", "Aesop's Fables", "Aesop", "Greek",
  "Baghdad: al-Hawarith", "Fables", relay="relay certain, language not stated", route="Indirect - intermediary probable")
L("L-002", 1988, "Quring", "A tale by Hans Christian Andersen (title not identified)", "Hans Christian Andersen", "Danish",
  "Stockholm: Sara, ISBN 9187662035", "Children's book")
# --- 1991-2000
L("L-003", 1991, "Pipi, Kicha-y Gorawidirezh", "Pippi Longstocking", "Astrid Lindgren", "Swedish",
  "Stockholm: Kurdiska kulturforlaget, ISBN 918614636X", "Children's book")
L("L-004", 1991, "Mejuy Siwed", "The History of Sweden", "Swedish schoolbook (Svensk historia)", "Swedish",
  "Stockholm: Invandrartidningen, ISBN 9197158925", "History", translator="Hamasaeid Hassan", route="Direct",
  notes="The record states it was put into Kurdish from Swedish.")
L("L-005", 1992, "Cugrafyay Swed", "The Geography of Sweden", "Swedish schoolbook (Svenskgeografi)", "Swedish",
  "Katrineholm: Apec, ISBN 9163010208", "Geography", translator="Karim Hamsaeid Hassan", route="Direct",
  notes="Labelled in the record as South Kurdish (Sorani).")
L("L-006", 1993, "Tolstoy-u chirok bo mindalan", "Tolstoy: Stories for Children", "Leo Tolstoy", "Russian",
  "Sweden: R. Ahmed, ISBN 9163021994", "Children's stories", translator="Riwas Ahmed")
L("L-007", 1994, "Dan piyananek-i piyawana", "A story by Nawal El Saadawi (title not identified)", "Nawal El Saadawi", "Arabic",
  "Skinnskatteberg: M. Qaradaghi, ISBN 9163024802", "Fiction")
L("L-008", 1994, "", "Waiting for Godot", "Samuel Beckett", "French / English",
  "Spanga: Kurdiska konstforeningen / Baran, ISBN 9197220744", "Play",
  notes="Catalogued under its Swedish title, I vantan pa Godot, as a Kurdish-language book.")
L("L-009", 1995, "Filipok", "Filipok", "Leo Tolstoy", "Russian", "Falkoping: Nawroz, ISBN 9197249165", "Children's story")
L("L-010", 1995, "Ashayar-i kurdi Eran: khel-u tayafakani", "The Kurdish Tribes of Iran", "Sayyid Ali Mirniya", "Persian",
  "place not stated: Haftanama-y Gulan", "History / ethnography", route="Direct", ev="MEDIUM")
L("L-011", 1996, "Gogol", "Gogol", "Mohamed Youns", "not stated", "Stockholm: M. Youns", "Literary study",
  translator="Abdullah Hamalau")
L("L-012", 1999, "Sad sal tanyayi", "One Hundred Years of Solitude", "Gabriel Garcia Marquez", "Spanish",
  "Stockholm: Kawa, ISBN 9163089157", "Novel",
  notes="A 1999 diaspora edition - the earliest dated Sorani Garcia Marquez found so far.")
L("L-013", 1999, "Chak-u chiya", "Mountains and Arms", "James Aldridge", "English", "Erbil: Govar-i Raman", "Novel")
L("L-014", 1999, "Miyo jigargushakam", "Mio, My Son", "Astrid Lindgren", "Swedish",
  "Stockholm: Kurdiska konstforeningen, ISBN 9197220787", "Children's novel")
L("L-015", 2000, "Manga Sur gisikdadat", "Mamma Moo Cleans Up", "Jujja Wieslander", "Swedish",
  "Spanga: Apec, ISBN 9189014669", "Children's book")
L("L-016", 2000, "Afsana kurdiyakan", "Kurdish Tales, collected by M. B. Rudenko", "M. B. Rudenko (ed.)", "Russian",
  "Stockholm, ISBN 9789163092176", "Folk tales",
  notes="Kurdish tales coming back into Kurdish from a Russian collection.")
L("L-017", 2000, "Gundu sharochka kurdiyakani Iraqi esta", "Kurdish villages and small towns of Iraq today", "Leszek Dziegiel", "Polish / English",
  "Erbil: Bizav-i Roshinbirani Niwekhwaz", "Ethnography")
L("L-018", 2000, "Pariya", "Pariah", "August Strindberg", "Swedish", "Malmo: Rosengard, ISBN 918948911X", "Play")
# --- 2001-2005
L("L-019", 2001, "Manga Sur dilane dakat", "Mamma Moo on a Swing", "Jujja Wieslander", "Swedish",
  "Spanga: Apec, ISBN 9189014685", "Children's book")
L("L-020", 2001, "Galawezh-i Kurdistan: Kalila-w Dimna ba-kurdi", "Kalila and Dimna in Kurdish", "Kalila wa Dimna", "Arabic / Persian",
  "Erbil: Aras", "Fables")
L("L-021", 2001, "Damamka sama-y marg-i sur", "The Masque of the Red Death: a collection of translated world stories", "various",
  "various", "Erbil", "Short stories")
L("L-022", 2001, "Biri rakhnayi hawcharkh", "Contemporary Critical Thought: translated essays", "various", "various",
  "Erbil: Mukriyani", "Essays")
L("L-023", 2001, "Gulbizherek la-sherakan-i Sohrab-i Sipehri", "Selected Poems of Sohrab Sepehri", "Sohrab Sepehri", "Persian",
  "Tehran: Tavakkoli, ISBN 9789645821072", "Poetry", route="Direct", sub="Iranian Sorani")
L("L-024", 2002, "Pekanin-u birchunawa", "Laughter and Forgetting: essays and interviews of Milan Kundera", "Milan Kundera", "French / Czech",
  "Sulaimani: Sardam", "Essays")
L("L-025", 2002, "Balamaka-y Bonadeya", "A Bonadea book (title not identified)", "Irmelin Sandman Lilius", "Swedish",
  "Orebro: Sirwan Karvani, ISBN 919716187X", "Children's book")
L("L-026", 2002, "Rakhna-y adabi-w qutabkhanakani", "Literary Criticism: An Introduction to Theory and Practice", "Charles E. Bressler", "English",
  "Erbil: Aras", "Literary theory")
L("L-027", 2002, "Balganamakani Ingliz la-bara-y kesha-y kurdi Turkyawa (1924-1938)", "British Documents on the Kurdish Question in Turkey, 1924-1938", "Bilal N. Simsir", "Turkish / English",
  "Sulaimani: Ministry of Culture, Translation House", "Documents",
  notes="An early title of the Ministry of Culture's Translation House (Khana-y Wergeran).")
L("L-028", 2002, "Mamlakat-i tishkakan", "A story collection by Jalil al-Qaysi (title not identified)", "Jalil al-Qaysi", "Arabic",
  "Sulaimani: Sardam", "Short stories", route="Direct")
L("L-029", 2002, "Nusin-u pakhshan-u wargerawakani Goran", "Goran's Writings, Prose and Translations", "Abdulla Goran (as translator)", "various",
  "Erbil: Aras", "Collected edition", translator="Abdulla Goran",
  notes="A collected edition that gathers Goran's own translations.")
L("L-030", 2003, "Alber Kamo: roman-i Namo", "Albert Camus: The Stranger, with The Misunderstanding and The Just Assassins", "Albert Camus", "French",
  "Erbil: Aras", "Novel and plays", notes="The Stranger with a study, plus two plays.")
L("L-031", 2003, "Sendrela", "Cinderella", "Charles Perrault", "French", "Erbil: Ministry of Culture", "Children's book")
L("L-032", 2003, "Pippi Langstrump", "Pippi Longstocking (2003 edition)", "Astrid Lindgren", "Swedish",
  "Spanga: Apec, ISBN 9189675169", "Children's book", notes="Labelled South Kurdish in the record.")
L("L-033", 2003, "Wasta Mulla firokayak dirust dakat", "Mulle Meck Builds an Aeroplane", "George Johansson", "Swedish",
  "Spanga: Apec, ISBN 9189675134", "Children's book")
L("L-034", 2003, "Giyanlabaran chon dabinin", "How Animals See", "Vitus B. Droscher", "German",
  "Erbil: Ministry of Culture", "Popular science")
L("L-035", 2003, "Mondo-w chirokakani tir", "Mondo and Other Stories", "J. M. G. Le Clezio", "French", "Sulaimani: Sardam", "Short stories")
L("L-036", 2004, "Gul-i Jakaranda", "The Jacaranda Flower: Norwegian short stories", "various", "Norwegian", "Sulaimani: Sardam", "Short stories")
L("L-037", 2004, "Chirokakani Samad-i Bihrangi", "The Stories of Samad Behrangi", "Samad Behrangi", "Persian",
  "Sulaimani: Soran bookshop", "Children's stories", route="Direct")
L("L-038", 2004, "Kaseti taki Iraqi", "The Personality of the Iraqi Individual", "Ali al-Wardi", "Arabic", "Erbil: Kitebkhana-y Zanko",
  "Sociology", route="Direct")
L("L-039", 2004, "Balakani frishta", "Angels' Wings: a selection of foreign poetry", "various", "various", "Sulaimani: Sardam", "Poetry")
L("L-040", 2004, "Mirov la-newan riwalat-u jawharda", "To Have or to Be?", "Erich Fromm", "German / English",
  "Sulaimani: Kitebkhana-y Soran", "Psychology")
L("L-041", 2004, "Basarhati daykek", "The Story of a Mother", "Hans Christian Andersen", "Danish", "Erbil: Ministry of Culture", "Children's story")
L("L-042", 2004, "Shikirdinawa-y daruni", "Psychoanalysis (from Literary Theory)", "Terry Eagleton", "English", "Sulaimani: Sardam", "Literary theory")
L("L-043", 2004, "Mal-i runakan", "The House of Lights: new Persian short stories", "various", "Persian", "Erbil: Aras", "Short stories", route="Direct")
L("L-044", 2004, "Akhlaqi rozhnamanusi", "The Messenger's Motives: Ethical Problems of the News Media", "John L. Hulteng", "English",
  "Sulaimani", "Journalism")
L("L-045", 2005, "Falsafay kochari", "Nomadic Philosophy: currents in French thought", "Esbern Krause-Jensen", "Danish",
  "Stockholm, ISBN 9789197741934", "Philosophy")
L("L-046", 2005, "Mindali akhirzaman", "A book by Aziz Nesin (title not identified)", "Aziz Nesin", "Turkish", "Erbil: Mukriyani", "Fiction")
L("L-047", 2005, "Du bewazhanaka", "A book by Aziz Nesin (title not identified)", "Aziz Nesin", "Turkish", "Erbil: Soran", "Fiction")
L("L-048", 2005, "Mishk-u pishila: se chiroki Izop", "The Mouse and the Cat: three fables of Aesop", "Aesop", "Greek", "Sulaimani: Sardam", "Fables")
L("L-049", 2005, "Giftugoyak lagal Haydigar da", "A Conversation with Heidegger", "Martin Heidegger", "German", "Sulaimani: Sardam", "Philosophy")
L("L-050", 2005, "Rawchi", "A novel by Yasar Kemal (title not identified)", "Yasar Kemal", "Turkish",
  "Sulaimani: Ministry of Culture, Translation House", "Fiction")
L("L-051", 2005, "Dastnuseki kon", "An Old Manuscript: foreign short stories", "various", "various", "Sulaimani: Sardam", "Short stories")
L("L-052", 2005, "Tomari shetek", "Diary of a Madman", "Nikolai Gogol", "Russian", "Sulaimani: Ministry of Culture, Translation House", "Short story")
L("L-053", 2005, "Regawban", "A book by Nikolai Haitov (title not identified)", "Nikolai Haitov", "Bulgarian", "Erbil: Mukriyani", "Fiction")
# --- 2006-2010
L("L-054", 2006, "Zhan", "La Douleur", "Marguerite Duras", "French", "Erbil: Mukriyani", "Novel")
L("L-055", 2006, "Gishti amaya", "That's All (C'est tout)", "Marguerite Duras", "French", "Aras / Hanar, ISBN 9789197741965", "Prose")
L("L-056", 2006, "Taplî awir", "A collection of foreign short stories", "various", "various", "Erbil: Aras", "Short stories",
  translator="Fakhradin Amedyan (named on the record)")
L("L-057", 2006, "Raparini Kurdan sali 1925", "The Kurdish Uprising of 1925", "M. A. Gasratyan", "Russian",
  "Lund: Kurdiska demokratiska foreningen, ISBN 9197343773", "History")
L("L-058", 2006, "Bargirikirdin la-mafakani zhin", "A Vindication of the Rights of Woman", "Mary Wollstonecraft", "English", "Sulaimani: Sardam", "Political philosophy")
L("L-059", 2006, "Diwan leser mir Emgiyun", "Diwan over the Prince of Emgion", "Gunnar Ekelof", "Swedish",
  "Stockholm: Ruin, ISBN 9185191183", "Poetry")
L("L-060", 2006, "Hawre nigarkeshakam", "My Friend the Painter", "Lygia Bojunga", "Portuguese", "Skarholmen: Rahand, ISBN 9163172097", "Children's novel")
L("L-061", 2006, "Karma", "Karma", "Sergey N. Lazarev", "Russian", "Lund: Kurdiska demokratiska foreningen, ISBN 9197343765", "Popular psychology")
L("L-062", 2006, "Wanawsha-y shazhin", "Contemporary Persian short stories", "various", "Persian", "Erbil: Aras", "Short stories", route="Direct")
L("L-063", 2006, "Dwa waswasay Kirist", "The Last Temptation of Christ", "Nikos Kazantzakis", "Greek", "Erbil: Mukriyani", "Novel",
  relay="relay almost certain, language not stated", route="Indirect - intermediary probable")
L("L-064", 2006, "Chirokakan-i Don", "Tales of the Don", "Mikhail Sholokhov", "Russian", "Sulaimani: Ministry of Culture", "Short stories")
L("L-065", 2007, "Mosiqa-y bedang", "A play by Lars Noren (title not identified)", "Lars Noren", "Swedish", "Erbil: Aras", "Play")
L("L-066", 2008, "Kiltur-i kurdi la-danrawi italiyakanda", "Kurdish Culture in Italian Writings, 13th-19th centuries", "Mirella Galletti", "Italian",
  "Erbil: Mukriyani", "History")
L("L-067", 2008, "Roman chiya?", "What Is the Novel?", "M. H. Abrams", "English", "Erbil: Mukriyani", "Literary theory")
L("L-068", 2008, "Afsana-y aspi ashiq", "The Tale of the Horse in Love: from Turkish folk tales", "Turkish folk tales", "Turkish", "Erbil: Mukriyani", "Folk tales")
L("L-069", 2008, "Masako u Diyana", "Princess Masako", "Ben Hills", "English", "Erbil: Aras", "Biography")
L("L-070", 2009, "Dastani piyanojani zarya", "Novecento (The Legend of the Pianist on the Ocean)", "Alessandro Baricco", "Italian", "Spanga: Apec", "Monologue")
L("L-071", 2009, "Danpedanekani haci Pawlo", "Paulo Coelho: Confessions of a Pilgrim", "Juan Arias", "Spanish", "Erbil: Awer", "Interview")
L("L-072", 2009, "Min casus nim, min rojnamenusim", "Camelia: Save Yourself by Telling the Truth", "Camelia Entekhabifard", "English",
  "Sulaimani: Translation House", "Memoir")
L("L-073", 2009, "Biradere ciwaneke", "A book by Michael Darmon (title not identified)", "Michael Darmon", "French", "Erbil: Aras", "Non-fiction")
L("L-074", 2010, "Renimayi khabati nafarmani madani", "Path of Resistance: The Practice of Civil Disobedience", "Per Herngren", "Swedish",
  "Spanga: Apec, ISBN 9789186139438", "Political handbook")
L("L-075", 2010, "", "The Diwan Trilogy", "Gunnar Ekelof", "Swedish", "Erbil: Aras", "Poetry",
  notes="The full trilogy, four years after the first volume appeared in Stockholm.")
L("L-076", 2010, "Hemu stek leser piyaw", "A book on men by Allan Pease (title not identified)", "Allan Pease", "English",
  "Kurdiska demokratiska foreningen / Translation House, ISBN 9789197893107", "Popular psychology")
L("L-077", 2010, "Gestek berew Ewrupay nwe", "A book by Francois Hutter (title not identified)", "Francois Hutter", "French", "Erbil: Aras", "Non-fiction")
# --- 2011-2020
L("L-078", 2011, "Segekan le Riga", "The Dogs of Riga", "Henning Mankell", "Swedish", "Erbil: Awer", "Crime novel")
L("L-079", 2011, "La sar sharafi Fadima", "In Honor of Fadime: Murder and Shame", "Unni Wikan", "Norwegian",
  "Skarholmen: Ahmad Eskandari, ISBN 9789163392887", "Anthropology")
L("L-080", 2011, "Derbazbun", "Escape", "Carolyn Jessop", "English", "Erbil: Aras", "Memoir")
L("L-081", 2012, "Nusini sanaryo bo film", "Writing for Film", "Kjell Sundstedt", "Swedish", "Goteborg: Bokarthus, ISBN 9789185995240", "Handbook")
L("L-082", 2015, "Entolojiyay shi'ri swedi, bergi yekem", "Anthology of Swedish Poetry, vol. 1", "Swedish poets", "Swedish",
  "Erbil (?): Mali Wefayi", "Poetry", translator="Rizgar Shekhani", route="Direct")
L("L-083", 2015, "Bizutnewey jinan: feminizm", "Feminism", "Andree Michel", "French", "Sulaimani: Govari Koch", "Social science")
L("L-084", 2015, "Nexoshiy merg", "The Malady of Death", "Marguerite Duras", "French", "Sulaimani: Ghazalnus", "Novella")
L("L-085", 2015, "Hafiz-i Herish", "The Ghazals of Hafez in Kurdish", "Hafez", "Persian", "Kista: Kitab-i Arzan, ISBN 9789188005113", "Poetry", route="Direct")
L("L-086", 2015, "Hewt xani wergeran", "Seven Lectures on Translation", "Kourosh Safavi", "Persian", "Sanandaj: Kani Kitab, ISBN 9786009477302",
  "Translation studies", route="Direct", sub="Iranian Sorani",
  notes="A Persian textbook of translation theory in Sorani - relevant to the history of translation studies in Kurdish.")
L("L-087", 2016, "Name bo Milina", "Letters to Milena", "Franz Kafka", "German", "Sulaimani: Ghazalnus", "Letters",
  translator="Rauf Bigerd", notes="The translator is named in the title statement.")
L("L-088", 2016, "Bafir", "Snow", "Orhan Pamuk", "Turkish", "Erbil: Endeshe", "Novel")
L("L-089", 2016, "Mergi min rojek", "My Death, One Day: poems", "Forugh Farrokhzad", "Persian", "Sulaimani: Ghazalnus", "Poetry", route="Direct")
L("L-090", 2016, "Pasayetiy mad", "The Median Kingdom", "Igrar Aliyev", "Russian / Azerbaijani", "Sulaimani", "History",
  notes="The record carries a deposit number from the General Directorate of Public Libraries.")
L("L-091", 2017, "Piyawi naw hewrekan", "The Man in the Clouds", "Koos Meinderts", "Dutch", "Erbil: Ghazalnus", "Children's book")
L("L-092", 2017, "Pinokyo", "Pinocchio", "Carlo Collodi", "Italian", "Sanandaj: Amyar, ISBN 9786008147190", "Children's novel", sub="Iranian Sorani")
L("L-093", 2018, "99 muruy pershublaw", "99 Scattered Beads", "Helim Yusiv", "Kurmanji", "Sulaimani: Endeshe", "Novel",
  route="Not interlingual", notes="Intra-Kurdish: a Kurmanji novel brought into Sorani.")
L("L-094", 2018, "Ferdinand", "The Story of Ferdinand", "Munro Leaf", "English", "Karaj: Mang, ISBN 9786008912354", "Children's book", sub="Iranian Sorani")
L("L-095", 2019, "Hic dostek cige le ciyakan", "No Friend but the Mountains", "Behrouz Boochani", "Persian",
  "Kista: Kitab-i Arzan, ISBN 9789198561852", "Memoir",
  notes="A Kurdish author who wrote in Persian, here in Sorani.")
L("L-096", 2019, "Ciwar hawre", "The Four Friends (a Grimm tale)", "Brothers Grimm", "German", "Baneh: Mang, ISBN 9786008912187", "Children's book", sub="Iranian Sorani")
# --- 2021-2023
L("L-097", 2021, "Shewish be chirche guti Anabel Li", "And the Night Whispered Annabel Lee", "Bruno K. Oijer", "Swedish",
  "Goteborg: Xaney kitebi Jwan, ISBN 9789198668506", "Poetry")
L("L-098", 2021, "Hezardalani cindokan", "Labyrinth of the Jinn", "Hesene Mete", "Kurmanji", "Saqqez: Xani, ISBN 9786226274739", "Novel",
  route="Not interlingual", sub="Iranian Sorani", notes="Intra-Kurdish: a Kurmanji novel brought into Sorani.")
L("L-099", 2021, "Mirishke resheke", "The Black Hen", "Antony Pogorelsky", "Russian", "Sulaimani, ISBN 9789198300383", "Children's story")
L("L-100", 2021, "Dari bireweri", "The Memory Tree", "Britta Teckentrup", "English / German", "Sanandaj: Madyar, ISBN 9786226525985", "Children's book", sub="Iranian Sorani")
L("L-101", 2022, "Zerdexeney ebedi", "The Eternal Smile", "Par Lagerkvist", "Swedish", "Stockholm: Kepir, ISBN 9789198708837", "Novella")
L("L-102", 2023, "Lafawe behariyekan", "Torrents of Spring", "Ivan Turgenev", "Russian", "Alingsas: 49 Books, ISBN 9789189734746", "Novel")
L("L-103", 2023, "Xwawendekan tinun", "The Gods Are Athirst", "Anatole France", "French", "Sulaimani: Sardam, ISBN 9789922689845", "Novel")
L("L-104", 2023, "Xoshewistiy piroz u napak le jiyani Frida Kaloda", "Sacred and Profane Love in the Life of Frida Kahlo", "Claudia Schaefer", "English",
  "Sulaimani: Sardam, ISBN 9789922714103", "Biography")
L("L-105", 2023, "Chepkek chiroki ciwan", "A Bunch of Lovely Stories", "Vladimir Suteev", "Russian", "Alingsas, ISBN 9789189734579", "Children's stories")
L("L-106", 2023, "Wilateki taze le ber pencerekemda", "A New Land Outside My Window", "Theodor Kallifatides", "Swedish",
  "Stockholm: Kepir, ISBN 9789198708820", "Essay")
L("L-107", 2023, "Ew wilatey ke niye", "The Land That Is Not", "Edith Sodergran", "Swedish", "Stockholm: Kepir, ISBN 9789198708806", "Poetry")

# --- out of Sorani, also from Libris
R("L-O01", "out", 1986, "1986", "firm", "Tarar och konst: dikter (Tears and Art: poems)", NOTR, "Swedish",
  src="Abdulla Goran, poems", sub="Sulaimani", script="Latin", form="Book, Spanga: Azad, ISBN 9178105854", typ="Poetry",
  ev="STRONG", best=LIBRIS, basis="catalogue record",
  notes="A Goran selection in Swedish, three years before Sherko Bekas's Sma speglar (1989) - so the earliest Sorani poetry book in Swedish found so far.", **LL)
R("L-O02", "out", 1985, "1985", "firm", "Amsal va hikam-i kurdi (Kurdish Proverbs and Sayings)", "Qader Fattahi Qazi", "Persian",
  src="Kurdish proverbs", sub="Mukri", script="Persian", form="Book, Tabriz: University of Tabriz", typ="Proverbs",
  ev="STRONG", best=LIBRIS, basis="catalogue record", route="Direct",
  notes="By the compiler of the Tabriz ballad editions of 1966-1976.", **LL)

# --- leads from Sorani-language press reports
R("S-A02", "into", 2016, "2016-2019", "approximate", "Jan Dost's novels in Sorani, translated by Sebah Ismail (five by 2019)",
  "Sebah Ismail", "Arabic", src="Jan Dost, novels", route=UNK,
  routewhy="The report describes Sebah Ismail as a translator from Arabic, and Jan Dost writes in Arabic as well as Kurmanji; which text each translation follows is not stated.",
  form="Book: five titles by 2019, Sulaimani presses", typ="AGGREGATE: one author, one translator",
  best="Rudaw (Sorani), 24 May 2019", link="https://rudaw.net/sorani/opinion/culture_and_literature/24052019", linktext="Rudaw, 24 May 2019",
  notes="In May 2019 he was at work on The Petersburg Manuscript, his fifth; six of Jan Dost's ten novels were then in Sorani.")
R("S-A03", "into", 1988, "1988 onward", "firm", "Rizgar Shekhani's translations of Swedish literature", "Rizgar Shekhani", "Swedish",
  src="Swedish literature", route="Direct", sub="Hewleri", form="Book: many titles over thirty years",
  typ="AGGREGATE: one translator's output", best="Rudaw English, 27 June 2018",
  link="https://www.rudaw.net/english/culture/270620181-amp", linktext="Rudaw, 27 June 2018",
  notes="He began in 1988 and received a Swedish Academy award in 2018 for thirty years of translating Swedish literature into Kurdish.")
R("S-O25", "out", UNDATED, "undated", "weak", "Niha Kecek Nistimana Min e (Now a Girl Is My Homeland), Kurmanji version", "Mesud Zilan",
  "Kurmanji", src="Sherko Bekas", route="Not interlingual", sub="Sulaimani", script="Latin", form="Book, Sulaimani",
  typ="Poetry", best="Bianet (Kurdish)", notes="Intra-Kurdish: Sorani into Kurmanji. The report gives no year.")


# ============================================================================
# SWEEP 4 (27 Dec 2026): Mustafa Nariman, Bibliyografyay du sed sali kitebi kurdi
# 1787-1986 (Baghdad, 1988) - the two sections given over to translation:
# "Translated poetry" (nos 1143-1178) and "Translated stories" (nos 1346-1408).
# Read from a scan supplied by the compiler. Nariman marks each with /w/ (werger),
# often with the language translated FROM - which is the relay, not always the original.
# ============================================================================
KMJ = "Kurmanji (Northern)"
def NB(no): return ("Nariman, Bibliyografyay du sed sali kitebi kurdi 1787-1986 (Baghdad, 1988), no. %s" % no)

def N(no, year, ku, en, src, orig, frm, translator, form, typ, *, dialect=SOR, notes="", ev="STRONG",
      conf="firm", date=None, sub="", script="Arabic"):
    # frm = the language Nariman says it was translated from ("" if he does not say)
    if not frm:
        route, relay, why = UNK, "", "Nariman gives no source language."
    elif frm.lower() in orig.lower():
        route, relay, why = "Direct", "", "Nariman: translated from %s." % frm
    else:
        route, relay, why = "Indirect - intermediary stated", frm, "Nariman: translated from %s; the original is %s." % (frm, orig)
    R("N-%s" % no, "into", year, date or str(year), conf, en, translator, orig, ku=ku, src=src, relay=relay,
      route=route, routewhy=why, sub=sub, script=script, form="Book, " + form, typ=typ, ev=ev, best=NB(no),
      notes=notes, dialect=dialect, basis="printing, as listed by Nariman")

# ---- translated poetry, nos 1143-1178
N(1143, 1934, "Anus", "Anush", "Hovhannes Tumanyan (probable; author not named)", "Armenian", "Armenian", "R. Drambyan",
  "Yerevan, 64 pp.", "Poetry", dialect=KMJ, script="Latin (Soviet)", notes="Author supplied from the title; Nariman names only the source language.", ev="MEDIUM")
N(1144, 1958, "Ersalan be kurdi", "Arsalan in Kurdish", "Amir Arsalan (Persian romance)", "Persian", "", "Faqi Muhammadi Zhazhleyi",
  "Baghdad: Salman al-A'zami press, 140 pp.", "Verse romance")
N(1145, 1983, "Elyadey Odise", "The Iliad and the Odyssey", "Homer", "Greek", "Arabic", "Shakir Fattah", "Baghdad, 74 pp.", "Epic (abridged)")
N(1146, 1956, "Emir Ersalan", "Amir Arsalan", "Amir Arsalan (Persian romance)", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 88 pp.", "Verse romance", notes="Second edition Erbil 1968.")
N(1147, 1979, "Besek le diwani Firdewsi", "Part of the Divan of Ferdowsi", "Ferdowsi", "Persian", "Persian", "Sabir Gird-Azabani",
  "Sulaimani: Raparin press, 124 pp.", "Poetry")
N(1148, 1979, "Celaledin Romi u sirudi ney", "Jalal al-Din Rumi and the Song of the Reed", "Rumi", "Persian", "", "Ahmad Taqana",
  "Baghdad: Ala' press, 54 pp.", "Poetry")
N(1149, 1953, "Xursidi Xawer", "Khurshid-i Khawar", "Persian romance", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 54 pp.", "Verse romance", notes="Later editions Kirkuk 1973 and Baghdad 1984.")
N(1151, 1939, "Carinen Xeyam", "The Quatrains of Khayyam", "Omar Khayyam", "Persian", "", "Kamuran Bedirxan",
  "Damascus: Taraqqi press, 23 pp.", "Poetry", dialect=KMJ, script="Latin", notes="A separate booklet, after the quatrains printed in Hawar in 1933.")
N(1152, 1979, "Cwar xistiyekani Xeyam", "The Quatrains of Khayyam", "Omar Khayyam", "Persian", "", "Sidiq Borekeyi",
  "Tehran, 64 pp.", "Poetry", sub="Iranian Sorani")
N(1153, 1969, "Cwarinekani ...", "Quatrains (poet's name not legible in the scan)", "not legible", "not stated", "", "Sheikh Salam",
  "Baghdad: Salman al-A'zami press, 44 pp.", "Poetry", ev="MEDIUM", notes="The poet's name could not be read with confidence.")
N(1154, 1969, "Rubaiyati Baba Tahir", "The Quatrains of Baba Tahir", "Baba Tahir", "Luri", "Luri", "Muhammad Badri",
  "Baghdad, 76 pp., with the Teachers' Union", "Poetry", notes="Nariman gives the source as Luri.")
N(1155, 1955, "Rostem u Birzo", "Rustam and Burzu", "Shahnama cycle", "Persian", "", "Fatih Fattah Dolan",
  "Baghdad: al-Ma'rifa press, 123 pp.", "Verse romance")
N(1156, 1958, "Rostem u Cihangir", "Rustam and Jahangir", "Shahnama cycle", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 120 pp.", "Verse romance")
N(1157, 1955, "Rostem u Zorab", "Rustam and Sohrab", "Ferdowsi, Shahnama", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 120 pp.", "Verse romance", notes="Reprinted Sulaimani 1977 and Baghdad 1979.")
N(1158, 1958, "Seri pisile u misk", "The War of the Cat and the Mouse", "Obeid Zakani (probable; not named)", "Persian", "", "Ahmad Shukri",
  "Kirkuk: Shimal press, 20 pp.", "Verse satire", ev="MEDIUM", notes="An earlier Sorani version than Ahmad Qazi's of 1982.")
N(1159, 1956, "Sexi Sen'an", "Sheikh San'an", "Attar, Mantiq al-Tayr (story)", "Persian", "", "Abdulsalam Haydari",
  "Kirkuk: Taraqi press, 36 pp.", "Verse tale", notes="Reprinted Baghdad 1973 and 1986.")
N(1160, 1957, "Sirin u Xesrew", "Shirin and Khusraw", "Nizami tradition", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 176 pp.", "Verse romance", notes="Second edition Erbil 1963.")
N(1161, 1956, "Sirin u Ferhad", "Shirin and Farhad", "Persian romance", "Persian", "", "Ali Bapir Agha",
  "Kirkuk: Taraqi press, 80 pp.", "Verse romance", notes="Reprinted Baghdad 1972 and 1979.")
N(1162, 1951, "Umer Xeyam be kurdi", "Omar Khayyam in Kurdish", "Omar Khayyam", "Persian", "", "Sheikh Salam",
  "Baghdad: Ma'arif press, 231 pp.", "Poetry", notes="The earliest book-length Sorani Khayyam found; reprinted Sulaimani 1967 and 1981.")
N(1163, 1957, "Kogay huner", "The Store of Art, from Sa'di's Karima", "Sa'di (attrib.), Karima", "Persian", "Persian", "Abdulrahman Salami",
  "Kirkuk: Taraqi press, 31 pp.", "Didactic verse")
N(1164, 1969, "Gulistan", "The Gulistan", "Sa'di", "Persian", "", "Mustafa Haji Mala Rasul",
  "Baghdad: Nujum press, 202 pp., for the Teachers' Union", "Prose and verse")
N(1165, 1957, "Gulistani Sexi Se'di", "The Gulistan of Sa'di", "Sa'di", "Persian", "", "Muhammad Fida",
  "Kirkuk: Taraqi press, 200 pp.", "Prose and verse", notes="The first of four Sorani Gulistans listed by Nariman (1957, 1968, 1969, 1978).")
N(1166, 1968, "Gulistani Se'di", "The Gulistan of Sa'di", "Sa'di", "Persian", "", "Zaki Ahmad Henari",
  "Baghdad: Salman al-A'zami press, 303 pp.", "Prose and verse")
N(1167, 1978, "Guli Gulistan", "Flowers of the Gulistan", "Sa'di", "Persian", "", "Ata Muhammad",
  "Sulaimani: Kamaran press, 48 pp.", "Selections")
N(1168, 1969, "Giyani Se'di", "The Spirit of Sa'di", "Sa'di", "Persian", "", "Ali Bapir Agha", "Sulaimani: Kamaran press, 46 pp.", "Selections")
N(1169, 1960, "Gencine", "Treasure, from the quatrains of Baba Tahir", "Baba Tahir", "Luri", "", "Ahmad Dilzar",
  "Baghdad: Wafa' press", "Poetry", notes="Second edition 1979.")
N(1170, 1950, "Leyle u Mecnun", "Layla and Majnun", "Nizami tradition", "Persian", "", "Ali Bapir Agha",
  "Baghdad: Ma'arif press, 52 pp.", "Verse romance", notes="Reprinted Kirkuk 1978.")
N(1171, 1969, "Leyle u Mecnun", "Layla and Majnun", "Nizami tradition", "Persian", "", "Kani", "Erbil: Kurdistan press, 65 pp.", "Verse romance")
N(1172, 1969, "Leyl u Mecnun", "Layla and Majnun", "Nizami tradition", "Persian", "", "Mala Faraj Salih Shakib",
  "Sulaimani: Raparin press, 138 pp.", "Verse romance")
N(1173, 1952, "Menice u Bejen", "Manija and Bizhan", "Ferdowsi, Shahnama", "Persian", "", "Fatih Fattah Dolan",
  "Baghdad: Ma'arif press, 97 pp.", "Verse romance")
N(1174, 1936, "Nivisikare siwri Ermeniya", "Writers of Soviet Armenia", "Soviet Armenian writers", "Armenian", "", "Haji Jndi",
  "Yerevan, 144 pp.", "Anthology", dialect=KMJ, script="Latin (Soviet)")
N(1175, 1980, "Nustuy beryaran (reading uncertain)", "A verse work from Persian (title not read with confidence)", "not named", "Persian", "Persian",
  "Nizhad Aziz Surme", "Baghdad: Dar al-Risala, 108 pp.", "Poetry", ev="MEDIUM")
N(1176, 1959, "Hisyar bun", "Awakening", "not named", "Azerbaijani", "Azerbaijani", "Ali Abdulrahman (Memedov)",
  "Yerevan, 221 pp.", "Poetry", dialect=KMJ, script="Cyrillic")
N(1177, 1986, "Helbesten bijarte", "Selected Poems", "not named", "Russian", "Russian", "Husen Rehber (reading uncertain)",
  "Baghdad: Ala' press, 80 pp.", "Poetry", dialect=KMJ, ev="MEDIUM", notes="A Kurmanji (Badini) title printed in Baghdad.")
N(1178, 1955, "Yusif u Zilexa", "Yusuf and Zulaykha", "Jami tradition", "Persian", "", "Muhammad Baha (Dana)",
  "Kirkuk: Taraqi press, 124 pp.", "Verse romance", notes="Second edition 1980.")

# ---- translated stories, nos 1346-1408
N(1346, 1980, "Ax.. ax.. Eferiqa", "Oh, Africa", "not named", "not stated", "Arabic", "Najm Abdullah", "Sulaimani, 92 pp.", "Fiction")
N(1347, 1960, "Afreteki cawsin", "A Blue-Eyed Woman", "not named", "not stated", "Arabic", "Karim Barawi",
  "Baghdad: Irshad press, 40 pp., with the Teachers' Union", "Fiction")
N(1348, 1979, "Awene", "The Mirror", "Rumi", "Persian", "", "Muhammadi Shilmashi", "Baghdad: As'ad press, 174 pp.", "Tales", notes="Second edition 1981.")
N(1349, 1984, "Odisey Homiros", "Homer's Odyssey", "Homer", "Greek", "Arabic", "signed with initials only", "Sulaimani: Newres press, 73 pp.", "Epic (retelling)")
N(1350, 1985, "Oldoz", "Ulduz", "Samad Behrangi", "Persian", "Arabic", "Gharib Pishdari", "Baghdad: Dar al-Jahiz, 158 pp.", "Children's fiction",
  notes="A Persian book reaching Sorani through Arabic.")
N(1351, 1984, "Efsaney xosewisti", "The Legend of Love", "Samad Behrangi (probable; not named)", "Persian", "", "Rebwar Siwayli", "Baghdad, 32 pp.", "Children's fiction",
  ev="MEDIUM", notes="Nariman also lists a 1983 Sulaimani printing of 30 pp. in the children's section (no. 1416).")
N(1352, 1973, "Ew piyawey werey bipirse", "The Man Who Dared to Ask (title translated here)", "not named", "not stated", "Arabic", "Jalal Taqi",
  "Sulaimani: Raparin press, 196 pp.", "Fiction")
N(1353, 1985, "Brayim Zebok", "Zubuk", "Aziz Nesin", "Turkish", "", "Sa'id Yahya Khattat", "Baghdad: Dar Afaq, 223 pp.", "Novel")
N(1354, 1979, "Berazewan", "The Swineherd", "Hans Christian Andersen (probable; not named)", "Danish", "", "Aziz Gardi", "Baghdad: Hawadith press, 72 pp.", "Children's story", ev="MEDIUM")
N(1355, 1979, "Bireweriyekani durxraweyek", "Memoirs of an Exile", "Aziz Nesin", "Turkish", "", "Abdullah Hasanzadeh", "Baghdad: As'ad press, 170 pp.", "Memoir")
N(1356, 1986, "Tole", "Revenge", "not named", "not stated", "English", "name given in abbreviated form", "Baghdad: Dar al-Hurriya, 134 pp.", "Fiction")
N(1357, 1984, "Tunel", "The Tunnel", "Maxim Gorky", "Russian", "English", "Hiwa Omar Ahmad", "Sarkawtin press, 140 pp.", "Fiction")
N(1358, 1979, "Padasti kotayi sal", "The Year-End Bonus", "Aziz Nesin", "Turkish", "Turkish", "Muhammad Hasan Rozhbayani", "Erbil: Sharawani press, 96 pp.", "Short stories")
N(1360, 1937, "Pilene Kafkasi", "A Prisoner in the Caucasus", "Leo Tolstoy", "Russian", "Russian", "Qacaxe Mirad", "Yerevan, 58 pp.", "Story",
  dialect=KMJ, script="Latin (Soviet)")
N(1361, 1984, "Petaseke", "A story (title not identified)", "not named", "not stated", "", "Mustafa Salih Karim", "Baghdad: Dar al-Hurriya, 127 pp.", "Fiction")
N(1362, 1982, "Piremerd u zerya", "The Old Man and the Sea", "Ernest Hemingway", "English", "Arabic", "Sherko Bekas",
  "Baghdad: al-Mu'assasa press, 135 pp.", "Novella",
  notes="Settles what the earlier research could only report from biographical notes: Bekas's Hemingway was printed in 1982, and from the Arabic.")
N(1363, 1985, "Piyawi carenus", "The Man of Destiny", "George Bernard Shaw", "English", "Arabic", "Shakir Fattah", "Baghdad: As'ad press, 32 pp.", "Play")
N(1364, 1981, "Cemile", "Jamila", "Chingiz Aitmatov", "Russian / Kyrgyz", "Arabic", "Jawhar Kirmanj", "Erbil: Sharawani press, 80 pp.", "Novella")
N(1365, 1986, "Haci Axa", "Haji Agha", "Sadeq Hedayat", "Persian", "", "Abdulqadir Dabbaghi", "Baghdad: Hawadith press, 224 pp.", "Novel")
N(1366, 1953, "Hekayeti diz u qazi", "The Tale of the Thief and the Judge", "not named", "not stated", "", "none named", "Baghdad: Zahra' press, 40 pp.", "Tale",
  notes="Nariman notes that no translator is given. Reprinted 1985.")
N(1367, 1954, "Hekayeti Zadic", "Zadig", "Voltaire", "French", "Arabic", "Muhammad Ali Kurdi", "Baghdad: Ma'arif press, 188 pp.", "Philosophical tale",
  notes="The earliest Voltaire in Sorani found.")
N(1368, 1984, "Xosewisti jiyan", "Love of Life", "not named", "not stated", "", "Muhammad Badri", "Baghdad: Hawadith press, 72 pp.", "Fiction")
N(1369, 1971, "Xewi tirsnak", "A Frightening Dream", "not named", "not stated", "Arabic", "Faraydun Kaka", "Sulaimani: Raparin press, 76 pp.", "Fiction")
N(1370, 1980, "Carenusi ademizad", "The Fate of a Man", "Mikhail Sholokhov", "Russian", "Russian", "Awrahmani Haji Marif", "Baghdad: Hawadith press, 78 pp.", "Story",
  notes="One of the few pre-1990 Sorani translations Nariman marks as made straight from Russian.")
N(1371, 1979, "Carenusi laweki herzekar u serek", "The Fate of a Youth and a Lion (title translated here)", "not named", "not stated", "", "Sabir Gird-Azabani", "Sulaimani: Raparin press, 16 pp.", "Tale", ev="MEDIUM")
N(1372, 1961, "Cira u kesti Nuh", "The Lamp and Noah's Ark (title translated here)", "not named", "not stated", "Arabic", "Ahmad Aziz Ali", "Baghdad: Wafa' press, 160 pp.", "Fiction", ev="MEDIUM")
N(1373, 1985, "Cirokekani Entoni Cexof", "The Stories of Anton Chekhov", "Anton Chekhov", "Russian", "Arabic", "Rauf Bigerd", "Baghdad: Dar al-Jamahir, 140 pp.", "Short stories")
N(1374, 1985, "Cirokekani Behreng", "The Stories of Behrangi", "Samad Behrangi", "Persian", "", "Gushad Hama Sa'id", "Baghdad: Dar al-Hurriya, 116 pp.", "Children's stories")
N(1377, 1984, "Ciroki Markopolo", "The Story of Marco Polo", "not named", "not stated", "", "Baba Ali Barzinji", "Sulaimani: Newres press, 30 pp.", "Children's book")
N(1378, 1942, "Dildarani Vinsiya", "The Lovers of Venice", "not named", "not stated", "", "Jamali Brayim Agha", "Sulaimani: Zhiyan press, 30 pp.", "Fiction",
  notes="Printed at Piremerd's press in the same year as Kemancejen.")
N(1379, 1981, "Rasputin", "Rasputin", "not named", "not stated", "", "Omar Muhammad Ahmad", "Baghdad: Hawadith press, 231 pp.", "Biography / fiction")
N(1380, 1973, "Rega u ban", "Road and Roof (title translated here)", "not named", "not stated", "", "Nizhad Aziz Surme", "Baghdad, 144 pp.", "Fiction", ev="MEDIUM")
N(1381, 1936, "Simanto Xece Zere", "a tale (title as printed)", "not named", "not stated", "", "Casime Celil and R. Drambyan", "Yerevan, 32 pp.", "Tale", dialect=KMJ, script="Latin (Soviet)", ev="MEDIUM")
N(1382, 1985, "Sinuqi poste", "The Post Box", "not named", "not stated", "Arabic", "Muhammad Abdulrahman Zangana", "Baghdad: Dar al-Jahiz, 32 pp.", "Fiction")
N(1383, 1934, "Sura seferete", "a tale (title as printed)", "not named", "not stated", "", "Casime Celil", "Yerevan, 24 pp.", "Tale", dialect=KMJ, script="Latin (Soviet)", ev="MEDIUM")
N(1385, 1959, "Sorisi gwey bendereke", "The Revolt at the Harbour (title translated here)", "not named", "not stated", "Arabic", "Muharram Muhammad Amin", "Sulaimani: Kamaran press, 40 pp.", "Fiction", ev="MEDIUM")
N(1386, 1937, "Tales of Pushkin (Kurdish title not read with confidence)", "Tales by Pushkin", "Alexander Pushkin", "Russian", "Russian", "R. Drambyan", "Yerevan, 138 pp.", "Tales",
  dialect=KMJ, script="Latin (Soviet)", ev="MEDIUM", conf="approximate", date="1930s (the year is not clear in the scan)")
N(1387, 1955, "Emoye Kurmanc", "a tale (title as printed)", "not named", "not stated", "", "Haji Jndi", "Yerevan, 68 pp.", "Tale", dialect=KMJ, script="Cyrillic", ev="MEDIUM")
N(1388, 1979, "Quring", "A tale by Hans Christian Andersen (Kurdish title: Quring)", "Hans Christian Andersen", "Danish", "English", "Aziz Gardi", "Baghdad: Hawadith press, 58 pp.", "Children's story",
  notes="The Stockholm printing of 1988 held by the Swedish national library is a reissue of this.")
N(1389, 1985, "Kilik brawekan", "The Ones with Cut Tails (title translated here)", "Aziz Nesin", "Turkish", "", "Himdadi Husen", "Baghdad: Hawadith press, 224 pp.", "Fiction")
N(1390, 1954, "Koroxli", "Koroghlu", "Azerbaijani epic", "Azerbaijani", "Azerbaijani", "Haji Jndi", "Yerevan, 24 pp.", "Epic tale", dialect=KMJ, script="Cyrillic")
N(1391, 1970, "Kelile u Dimne", "Kalila and Dimna", "Ibn al-Muqaffa'", "Arabic", "Arabic", "Omar Tawfiq", "Sulaimani: Kamaran press, 208 pp., with the Teachers' Union", "Fables",
  notes="Second edition Baghdad 1979. Thirty-one years before the Aras edition of 2001.")
N(1394, 1979, "Gulbijerek le ciroki begane", "A Selection of Foreign Stories", "various", "various", "Arabic", "Najm Abdullah", "Sulaimani: Kamaran press, 196 pp.", "Short stories")
N(1396, 1983, "Lut u Kirewe", "The Nose and The Blizzard (as titled; attributed to Pushkin)", "Alexander Pushkin (as given by Nariman)", "Russian", "Russian", "Awrahmani Haji Marif", "Baghdad: Ala' press, 72 pp.", "Stories",
  notes="Nariman attributes both to Pushkin; The Nose is Gogol's.")
N(1397, 1958, "Le rey xebat", "On the Path of Struggle", "not named", "not stated", "Arabic", "Jalal Betushi", "Baghdad: Liwa' press, 55 pp.", "Fiction")
N(1398, 1958, "Le regay wilatda", "For the Sake of the Homeland", "Mustafa Lutfi al-Manfaluti", "Arabic", "Arabic", "Najmaddin Haji Mala Rasul", "Kirkuk: Shimal press, 92 pp.", "Fiction")
N(1399, 1982, "Le naw giyandaranda", "Among the Animals", "not named", "not stated", "English", "Aziz Gardi", "Baghdad: Hawadith press, 420 pp.", "Non-fiction / stories")
N(1400, 1980, "Mirov wirya debetewe", "Man Awakens (title translated here)", "Aziz Nesin", "Turkish", "", "Abdullah Babakr", "Sulaimani: Raparin press, 114 pp.", "Fiction")
N(1401, 1982, "Mirwari", "The Pearl", "John Steinbeck", "English", "English", "Haji Ahmad", "Baghdad, 124 pp.", "Novella")
N(1402, 1981, "Mirove tirsnakekan", "The Frightening People (title translated here)", "Yasin Rifa'iyya", "Arabic", "Arabic", "Ahmad Muhammad Ablakhi and Tanya Ghafur Daragha", "Baghdad: Hawadith press, 91 pp.", "Fiction")
N(1403, 1986, "Milwankey elmas", "The Diamond Necklace", "Guy de Maupassant", "French", "English", "Ali Fattah Dizayi", "Baghdad: Ala' press, 263 pp.", "Short stories")
N(1404, 1982, "Mir", "The Prince (as listed, under the name Kamal Mazhar)", "listed under Kamal Mazhar", "not stated", "", "Husen Arif", "Baghdad: Semiramis press, 260 pp.", "not clear", ev="MEDIUM",
  notes="The entry is ambiguous: it is not clear from Nariman whether Kamal Mazhar is the author of an Arabic original.")
N(1405, 1986, "Hoyek bo mirdin hoyek bo jiyan", "A Reason to Die, a Reason to Live", "Muhyiddin Zangana", "Arabic", "Arabic", "Ghafur Salih", "Baghdad: Dar al-Hurriya, 134 pp.", "Fiction",
  notes="A Kurdish author who wrote in Arabic, translated into Sorani.")
N(1406, 1977, "Helbijarde", "Selections", "Aziz Nesin", "Turkish", "Arabic", "Sherzad Abdulrahman", "Erbil: Sharawani press, 32 pp.", "Short stories")
N(1408, 1958, "Yadi goristaneke", "Memories of the Graveyard (probably The House of the Dead)", "Fyodor Dostoevsky", "Russian", "Arabic", "Muharram Muhammad Amin",
  "Baghdad: Liwa' press, 112 pp., for the Gelawezh bookshop, Sulaimani", "Novel",
  notes="The earliest Dostoevsky in Sorani found, made from an Arabic version.")

exec((HERE / "nariman2_rows.py").read_text(encoding="utf-8"))
exec((HERE / "zheen_rows.py").read_text(encoding="utf-8"))
exec((HERE / "bwar_rows.py").read_text(encoding="utf-8"))

(HERE / "research.json").write_text(json.dumps(ROWS, ensure_ascii=False, indent=1))
dated = sum(r["year"] != UNDATED for r in ROWS)
print(len(ROWS), "research rows;", dated, "dated,", len(ROWS) - dated, "undated;",
      sum(r["dir"] == "into" for r in ROWS), "into,", sum(r["dir"] == "out" for r in ROWS), "out")
