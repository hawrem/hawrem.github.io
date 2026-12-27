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

(HERE / "research.json").write_text(json.dumps(ROWS, ensure_ascii=False, indent=1))
dated = sum(r["year"] != UNDATED for r in ROWS)
print(len(ROWS), "research rows;", dated, "dated,", len(ROWS) - dated, "undated;",
      sum(r["dir"] == "into" for r in ROWS), "into,", sum(r["dir"] == "out" for r in ROWS), "out")
