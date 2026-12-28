import json
p='overrides.json'; o=json.load(open(p)); d={r['n']:r for r in json.load(open('data.json'))}
ZH="Zheen Foundation library index of Kurdish books 1787-1975"
E1="Edmonds, 'A Bibliography of Southern Kurdish, 1920-36' (1937)"; E2="Edmonds, 'A Bibliography of Southern Kurdish, 1937-1944' (1945)"
def f(k,note,**kw):
    assert k in d,k
    o.setdefault(k,{}); n=o[k].get('notes_append','')
    if note not in n: o[k]['notes_append']=(n+' '+note).strip()
    o[k].update(kw)
def rel(orig,via,who): return dict(srclang=orig,otherlang=orig,relay=via,route='Indirect - intermediary stated',routewhy='%s: translated from %s; the original is in %s.'%(who,via,orig))
f('N-1730',"Checked: "+E2+" names the author, Ruben Pasha, and says it was translated from the Armenian; Nariman says from Turkish. The two disagree on the source language.",src='Ruben Pasha',ev='STRONG',route='Not verified',routewhy='Edmonds: from Armenian. Nariman: from Turkish. Not settled.')
f('N-1753',"Checked: author from "+E2+".",src='Ahmet Agaoglu (Aghaoghlu Ahmad)',srclang='Turkish',otherlang='Turkish',route='Direct',routewhy='Nariman: translated from Turkish; Edmonds names the Turkish author.')
f('N-2178',"Checked: author and press from "+E2+".",src='Dr Nusrat al-Shalji',form='Book, Sulaimani: Jiyan press, 24 pp.')
f('N-1378',"Checked: "+E2+" lists it under 1939 (Jiyan press), 'translated by J. SH.'; Nariman dates it 1942.")
f('N-2318',"Checked: "+ZH+", no. 444, names Stalin and Arabic.",src='J. V. Stalin',ev='STRONG',**rel('Russian','Arabic','Zheen index'))
f('N-2268',"Checked: "+ZH+", no. 439, names Mao and Arabic.",src='Mao Zedong',ev='STRONG',**rel('Chinese','Arabic','Zheen index'))
f('N-2343',"Checked: "+ZH+", no. 482, names Lenin and gives the full title, 'Some Critical Remarks on the National Question'.",src='V. I. Lenin',srclang='Russian',otherlang='Russian',ev='STRONG',en='Some Critical Remarks on the National Question')
f('N-2327',"Checked: "+ZH+", no. 829, says translated from Arabic; it names no original author, so Lenin remains probable.",relay='Arabic',route='Indirect - intermediary probable',routewhy='Zheen index: translated from Arabic; the author is probably Lenin.')
f('N-1153',"Checked: "+ZH+", no. 675, gives the poet's name and Persian as the source.",en="The Quatrains of Nakha'i",src="Husayn Qudsi-Nakha'i",ku='چوارینەکانی نەخەعی',srclang='Persian',otherlang='Persian',route='Direct',routewhy='Zheen index: translated from Persian.',ev='STRONG')
f('N-1385',"Checked: "+ZH+", no. 409, names the author and gives the translator as Jihan Omar; Nariman names Muharram Muhammad Amin. The translator is not settled.",src='Alexandru Sahia',srclang='Romanian',otherlang='Romanian')
for k,no in(('N-1851',449),('N-2271',445)): f(k,"Checked: "+ZH+", no. %d, says it is from a writing by 'Sigal'."%no,src="'Sigal' (as named in the Zheen index)")
f('N-2295',"Checked: "+ZH+", no. 751, notes that the real translators were Nawshirwan Mustafa and Ibrahim Ahmad.",translator='Dara Nuri (pen-name; really Nawshirwan Mustafa and Ibrahim Ahmad, per the Zheen index)')
f('N-1745',"Checked: Aziz Mostafaei's bibliography of Kurdish books in Iran lists it as Mahabad: Sayidiyan, 1359 (1980), two volumes, author's name garbled as 'Jones, Elkton', which fits William Eagleton Jr.",src='William Eagleton',srclang='English',otherlang='English')
for k,no in(('N-1723',289),('N-2332',447),('N-1158',323),('N-555',957),('N-84',905)): f(k,"Looked up in the "+ZH+", no. %d: listed, but with no original author named, so the attribution here is still a guess."%no)
# 1927-1930 school books: matched to Nariman by page count
NA="Matched to Nariman's bibliography by page count: "
f('33',NA+"vol. 1 = no. 2456 (59 pp., 1927) and vol. 2 = no. 2463 (90 pp., dated 1928 there), both translated by Nuri and Fattah Barzinji.",translator='Sayid Nuri Barzinji and Sayid Fattah Barzinji')
f('34',NA+"Arithmetic = 2481 (187 pp.) and Lessons in History = 2471 (113 pp.), Nuri and Fattah Barzinji; Object Lessons 1-2 = 2494 (104 pp.) and 2518 (240 pp., dated 1929 there), Abdullah Aziz; General History = 2509 (240 pp.), Muhammad Zaki Amin; Reader 3 = probably 2476 (78 pp. there, 76 here), the Barzinjis. The religious instruction book has no match.",translator='Nuri and Fattah Barzinji; Abdullah Aziz; Muhammad Zaki Amin (per Nariman)')
f('36',NA+"no. 2488 (143 pp.).",translator='Rafiq Hilmi')
f('37',"Probably Nariman's no. 2495 (111 pp., 1929), translated by A. W. Nuri; no page count to confirm it.",translator='A. W. Nuri (probable)')
f('38',"Nariman's no. 2482 (1929) is a geometry by Ahmad Bahjat, but with 41 pp. against 122 here, so it may be a different book.")
f('40',NA+"no. 2472 (88 pp.).",translator='Nuri Barzinji, Fattah Barzinji and Saeed Sidqi')
json.dump(o,open(p,'w'),ensure_ascii=False,indent=1)
s=open('nariman2_rows.py',encoding='utf-8').read()
if 'E-II-1935' not in s:
    s+='''
R("E-II-1935", "into", 1935, "1935", "firm", "The Burda Ode in Kurdish verse", "Mulla Mustafa Safwat", "Arabic", ku="Honrawey Kurdi le Durrey Burde",
  src="al-Busiri, Qasidat al-Burda", route="Direct", routewhy="Edmonds: verse translations from the Arabic.", form="Book, Sulaimani: Jiyan press", typ="Religious poetry", ev="STRONG",
  best="Edmonds, 'A Bibliography of Southern Kurdish, 1937-1944' (1945), additions to Part II", basis="printing, as listed by Edmonds",
  notes="Earlier than the three Burda versions of 1972-1973 in Nariman.")
'''
    open('nariman2_rows.py','w',encoding='utf-8').write(s)
