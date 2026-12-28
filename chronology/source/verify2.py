# Second verification pass: the Zheen index and Edmonds 1937/1945 read from the files themselves (27 Dec 2026)
import json
p='overrides.json'; o=json.load(open(p)); d={r['n']:r for r in json.load(open('data.json'))}
Z="Zheen Foundation library index of Kurdish books 1787-1975"; E="Edmonds, 'A Bibliography of Southern Kurdish, 1937-1944' (1945)"
def f(k,note,**kw):
    assert k in d,k
    o.setdefault(k,{}); n=o[k].get('notes_append','')
    if note not in n: o[k]['notes_append']=(n+' '+note).strip()
    o[k].update(kw)
f('52',"Checked: "+E+", V.4-5, dates volume 1 to 1938 (127 pp.) and volume 2 to 1942 (86 pp.), both Jiyan press, 'from a Turkish version of the German'. Zheen (nos 149, 152) and Nariman date both to 1942.",
  date='1938 (vol. 1) and 1942 (vol. 2) per Edmonds; 1942 for both per Nariman and Zheen',year='1938',conf='disputed',ev='MEDIUM')
f('N-1378',"The "+Z+", no. 137, also dates it 1939 and expands the initials J. Sh. to Jamal Khaffaf, 35 pp.",date='1939 (Edmonds, Zheen); 1942 in Nariman',year='1939',conf='disputed')
f('28',"Checked: "+Z+", no. 16, lists Fossum's catechism in Mukri, 1919, 34 pp.",date='1919',conf='firm',form='Book, 34 pp.',basis='printing, as listed in the Zheen index')
f('62',"Checked: "+Z+", no. 699, says Jalal Taqi translated it from Russian, Sulaimani: Raparin press, 1970, 224 pp.; the other source dates it 1971.",date='1970 (Zheen); 1971 in Menbari and Farahzad',year='1970',conf='disputed',relay='',route='Direct',routewhy='Zheen index: translated from Russian.')
f('B-046',"The "+Z+", no. 929, dates it 1974 (167 pp.).")
f('N-2464',"The "+Z+", no. 171, has an earlier printing (Baghdad, 1947, 195 pp.) and names the authors.",date='1947 (earliest printing found); 1950 in Nariman',year='1947',src="Muhammad Bahjat al-Athari, Abdulhamid Kazim and Rashid Salbi")
f('N-2477',"The "+Z+", no. 166, has a second printing dated 1946 (224 pp.) and names the authors, so the first is earlier still.",date='by 1946 (second printing); 1952 in Nariman',year='1946',src="Muhammad Bahjat al-Athari and Abdulhamid Nazim (as printed in the Zheen index)")
f('N-2457',"The "+Z+", no. 242 (1955 printing, 138 pp.), names the authors.",src="Matta Akrawi and Muhammad Nasir")
f('N-2474',"The "+Z+", no. 246 (second printing, 1955, 100 pp.), names the author.",src="Ahmad Abdulbaqi")
json.dump(o,open(p,'w'),ensure_ascii=False,indent=1)
