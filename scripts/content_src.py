"""TEMPUS – A karácsony története: a kiállítás titka – a tartalom forrása (osztályfőnöki óra, bármely évfolyam).
A játék a content/*.json fájlokat olvassa; ezeket ez a szkript állítja elő:
    python3 scripts/content_src.py && node scripts/make_maps.mjs
Ellenőrzött források (a játék forráslistájában is): Britannica (Philocalian Calendar, Saturnalia), Victoria and Albert Museum
(az első karácsonyi képeslap), UNESCO Ausztria (Csendes éj), National Army Museum és Britannica (az 1647-es angliai tilalom),
Imperial War Museum (az 1914-es karácsonyi fegyverszünet), a Coca-Cola Company történeti oldala (Sundblom-féle Mikulás, 1931),
Bálint Sándor: Ünnepi kalendárium (Szent Miklós), Lukács László: A karácsonyfa elterjedése (Agria 42, 2006) és az evangelisch.de
cikke Wichern adventi koszorújáról. A szereplők kitaláltak; a tárgyfeliratok és jegyzetek a források tényeit foglalják össze."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), '..')
R = lambda *parts: [{'book': 'TK', 'page': p} for p in parts]

def C(i, t, img=None):
    c = {'id': i, 'text': t}
    if img: c['image'] = f'assets/photos/{img}.jpg'
    return c
def hs(i, x, y, label, **action): return {'id': i, 'x': x, 'y': y, 'label': label, 'action': action}
def wit(i, name, role, portrait, lines, gives=None):
    w = {'id': i, 'name': name, 'role': role, 'portrait': f'assets/portraits/{portrait}.svg', 'fictional': True, 'lines': lines}
    if gives: w['givesEvidence'] = gives
    return w
REFS = {
    'E-roma': R('Philocalus-naptár (Britannica)', 'Saturnalia (Britannica)'), 'E-terkep': R('A vándortérkép'),
    'E-kozepkor': R('Szent Miklós (Bálint Sándor: Ünnepi kalendárium)', 'Greccio, 1223 (Britannica)'),
    'E-fa': R('A karácsonyfa elterjedése (Lukács László, Agria 42)', 'Windsor, 1848 (Illustrated London News)'),
    'E-xix': R('Csendes éj (UNESCO Ausztria)', 'Wichern adventi koszorúja', 'Az első karácsonyi képeslap (V&A)'),
    'E-naptar': R('Julián- és Gergely-naptár'), 'E-ajandek': R('Ajándékhozók Európában'),
}
def ev(i, title, short, text, src='s-forras', fictional=False, refs=None):
    e = {'id': i, 'title': title, 'short': short, 'text': text, 'sourceId': src if not fictional else 's-jatek', 'fictional': fictional}
    refs = refs or REFS.get(i)
    if refs: e['textbookRefs'] = refs
    return e
def pz(i, typ, title, prompt, topic, req_ev, req_pz, body, accepted, refs, hints, expl, wrong, ev_prompt, ev_wrong):
    return {'id': i, 'sceneId': 'kiallitas', 'type': typ, 'title': title, 'prompt': prompt, 'topic': topic,
            'requiresEvidence': req_ev, 'requiresPuzzles': req_pz, **body, 'wrongFeedback': wrong,
            'evidencePrompt': ev_prompt, 'evidenceAccepted': accepted, 'evidenceWrongFeedback': ev_wrong,
            'hints': hints, 'explanation': expl, 'textbookRefs': refs}

PUZZLE_IDS = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6']

chapter = {
    'id': 'karacsony', 'title': 'Az összekevert kiállítás', 'eraLabel': 'A karácsony története', 'seal': '★',
    'gateText': 'A december 25-i ünneptől a betlehemen, a karácsonyfán és a képeslapon át a mai Mikulásig',
    'startSceneId': 'kiallitas',
    'finalCase': {
        'id': 'ZARO-KATALOGUS', 'title': 'A hamis katalógusbejegyzés',
        'prompt': 'A kiállítási katalógus öt kiemelt bejegyzéséből egy hamis. Melyik?',
        'statements': [
            C('a', 'A karácsony december 25-i ünneplésének legkorábbi írásos nyoma Rómából, 336-ból való.'),
            C('b', 'Az első élő betlehemet Assisi Szent Ferenc rendezte meg 1223-ban, az itáliai Greccióban.'),
            C('c', 'A „Csendes éj” először 1818 szentestéjén csendült fel az ausztriai Oberndorfban.'),
            C('d', 'A piros ruhás, fehér szakállú Mikulás alakját a Coca-Cola 1931-es reklámja találta ki.'),
            C('e', 'Az első nyomtatott karácsonyi képeslapot 1843-ban, Londonban adták ki Henry Cole megbízásából.')],
        'falseStatementId': 'd',
        'evidencePrompt': 'Válassz ki pontosan két bizonyítékot, amely cáfolja a hamis bejegyzést!',
        'evidenceCount': 2, 'evidenceMustInclude': ['E-nast'], 'evidenceAlsoRelevant': ['E-ujsag', 'E-leltar'],
        'wrongFeedback': 'Ezt a bejegyzést a kiállítás tárgyai és feliratai alátámasztják. Keresd azt, amelyik ellentmond valamelyiknek.',
        'evidenceWrongFeedback': 'Lili jegyzete kell a 19. századi rajzokról, mellé pedig egy irat, amely szintén a piros ruhás Mikulás eredetéről szól.',
        'hints': ['Melyik bejegyzés állít olyat, ami egy 19. századi rajzon már látható?',
                  'Thomas Nast már az 1860-as évektől rajzolta a Mikulást, és ő öltöztette pirosba – jóval a Coca-Cola előtt.'],
        'explanation': 'A Coca-Cola nem találta ki a piros ruhás Mikulást. Thomas Nast amerikai rajzoló az 1860-as évektől közel harminc évig rajzolta a Harper’s Weekly számára, és a kabátját barnáról pirosra változtatta; az 1881-es „Merry Old Santa Claus” rajzon már piros ruhában, fehér szakállal látható. Haddon Sundblom 1931-től festett Coca-Cola-reklámjai csak egységesítették és világszerte elterjesztették ezt a képet – ezt maga a vállalat is elismeri.',
        'correctedRecord': 'A piros ruhás, fehér szakállú Mikulás képét a 19. században Thomas Nast rajzai formálták meg; a Coca-Cola 1931-től Haddon Sundblom festményeivel csak egységesítette és világszerte elterjesztette.',
        'textbookRefs': R('Thomas Nast és a Mikulás', 'A Coca-Cola és a Mikulás (1931)')
    }
}

scenes = [
    {'id': 'kiallitas', 'chapterId': 'karacsony', 'title': 'Kiállítóterem – „A karácsony története”', 'eraLabel': 'Városi Múzeum, a megnyitó előtti este', 'era': 'karacsony',
     'image': 'assets/scenes/kiallitas.svg', 'background': 'assets/scenes/kiallitas-bg.webp',
     'imageAlt': 'Illusztráció a karácsonyi díszbe öltöztetett kiállítóteremről: fényfüzér, római tabló, vándortérkép, középkori tárló betlehemmel, karácsonyfa, két vitrin, ajándékhozók tablója, a padon újságkivágás, elöl három szereplő.',
     'intro': 'Holnap nyílik „A karácsony története” kiállítás, de valaki összekeverte a képek feliratait, és egy hamis állítást is becsempészett a katalógusba. A teremben minden ott van, amivel rendet tehetsz. Beszélj a restaurátorral, a tárlatvezetővel és a nyugdíjas tanár úrral is!',
     'requires': [],
     'hotspots': [
         hs('h-marton', 23.7, 61, 'Fekete Márton, restaurátor', type='witness', witnessId='w-marton'),
         hs('h-lili', 49.9, 62, 'Szabó Lili, tárlatvezető', type='witness', witnessId='w-lili'),
         hs('h-gyula', 76.1, 63.5, 'Horváth Gyula, nyugdíjas történelemtanár', type='witness', witnessId='w-gyula'),
         hs('h-roma', 26.4, 34, 'Római tabló', type='evidence', evidenceId='E-roma',
            description='Tabló az ókori Rómáról: téli ünnepek és a december 25-i dátum első nyoma.'),
         hs('h-terkep', 49.9, 32, 'Vándortérkép', type='evidence', evidenceId='E-terkep',
            description='Nagy térkép a karácsonyi szokások „útjáról”, piros pontokkal.'),
         hs('h-tarlo', 71.8, 35, 'Középkori tárló', type='evidence', evidenceId='E-kozepkor',
            description='A tárlóban kis betlehem és egy Szent Miklóst ábrázoló kép másolata.'),
         hs('h-fa', 10.5, 52, 'Karácsonyfa', type='evidence', evidenceId='E-fa',
            description='A fa melletti kártya a karácsonyfa történetét meséli el.'),
         hs('h-xix', 36.3, 55, 'Vitrin: XIX. század', type='evidence', evidenceId='E-xix',
            description='A vitrinben adventi koszorú, kotta és egy régi képeslap másolata.'),
         hs('h-naptar', 63.7, 56, 'Vitrin: naptárak', type='evidence', evidenceId='E-naptar',
            description='Régi naptárak: miért nem mindenhol december 25-én van karácsony?'),
         hs('h-tablo', 92.0, 38, 'Az ajándékhozók tablója', type='evidence', evidenceId='E-ajandek',
            description='Hat kép arról, ki hozza az ajándékot Európa különböző országaiban.'),
         hs('h-ujsag', 66.8, 76.5, 'Újságkivágás a padon', type='evidence', evidenceId='E-ujsag',
            description='Egy kivágott cikk a Coca-Cola és a Mikulás kapcsolatáról.')]},
    {'id': 'katalogus', 'chapterId': 'karacsony', 'title': 'A kurátor irodája – a katalógus ellenőrzése', 'eraLabel': 'Városi Múzeum, éjfél előtt', 'era': 'karacsony',
     'image': 'assets/scenes/katalogus.svg', 'background': 'assets/scenes/katalogus-bg.webp',
     'imageAlt': 'Illusztráció a kurátori irodáról: téli éjszaka az ablakokban, az asztalon a katalógus kinyomtatott oldalai és nagyító.',
     'intro': 'Minden feladványt megoldottál. Az asztalon a katalógus öt kiemelt bejegyzése: egy közülük hamis. Itt zárhatod le az ügyet.',
     'requires': PUZZLE_IDS, 'closesChapter': True, 'hotspots': []}
]

witnesses = [
    wit('w-marton', 'Fekete Márton', 'restaurátor', 'marton', [
        'Este még minden kép a helyén volt. Reggelre valaki leszedte a feliratokat – most hat kép áll felirat nélkül.',
        'Itt a leltáram: mindegyik tárgyat leírtam, csak a sorszámok keveredtek össze. Ebből ki lehet találni, melyik kép melyik.',
        'Egyet elárulok: van köztük egy 354-es római naptárlap, egy Giotto-freskó másolata, és egy régi amerikai rajz egy pipázó Mikulásról.'], gives='E-leltar'),
    wit('w-lili', 'Szabó Lili', 'tárlatvezető, egyetemista', 'lili', [
        'Holnap én vezetem az első csoportot. A Mikulásról szóló részt már meg is írtam – tessék, itt a jegyzetem!',
        'A gyerekek mindig megkérdezik, hogy igaz-e: a Coca-Cola találta ki a piros ruhás Mikulást? A jegyzetemben benne a válasz.',
        'A térképen azt is megmutatom, hol született egy-egy szokás: Rómától Londonig.'], gives='E-nast'),
    wit('w-gyula', 'Horváth Gyula', 'nyugdíjas történelemtanár, látogató', 'gyula', [
        'Negyven évig tanítottam történelmet. Tudja, a karácsony körül rengeteg a legenda – néha nehéz szétválasztani a tényektől.',
        'Az ember azt hinné, hogy Cromwell egymaga tiltotta be a karácsonyt, vagy hogy Luther állította az első karácsonyfát. Hát nem egészen így volt!',
        'Felírtam magamnak néhány esetet. Vigye csak, hátha segít.'], gives='E-tevhit'),
]

evidence = [
    ev('E-roma', 'Római tabló', 'Téli ünnepek és december 25. az ókori Rómában',
       'A Saturnalia Saturnus isten ünnepe volt december 17-én, később december 23-ig tartó ünnepséggé bővült. Aurelianus császár 274-ben emelte birodalmi rangra a Legyőzhetetlen Nap (Sol Invictus) kultuszát. '
       'A karácsony december 25-i ünneplésének legkorábbi írásos nyoma a 354-ben összeállított római naptárgyűjteményben (Philocalus-naptár) maradt fenn: eszerint a római egyház 336-ban már ezen a napon ünnepelt. '
       'Ugyanez a naptár december 25-ét a Legyőzhetetlen Nap születésnapjaként is jelöli. A kutatók ma is vitatják, mennyire függ össze a két ünnep.'),
    ev('E-terkep', 'A vándortérkép jelmagyarázata', 'Hol született egy-egy szokás?',
       'Betlehem – Júdea, a Földközi-tenger keleti partvidékén, Jeruzsálemtől délre. Róma – Itália közepén, a Tiberis partján. Myra – Kis-Ázsia déli partján, a mai Törökországban (Demre). '
       'Oberndorf – Salzburg mellett, a Salzach folyó partján, a mai Ausztriában. Hamburg – Észak-Németországban, az Elba torkolatvidékén. London – a Temze partján, Angliában.'),
    ev('E-kozepkor', 'A középkori tárló felirata', 'Szent Miklós és az első betlehem',
       'Myrai Szent Miklós a kis-ázsiai Myra püspöke volt a 4. században; december 6-án emlékezünk rá. A legenda szerint titokban, az ablakon át ajándékozott – innen ered a Mikulás-napi ajándékozás. '
       'Assisi Szent Ferenc 1223 karácsonyán Greccióban, egy barlangban rendezte meg az első élő betlehemet, jászollal, ökörrel és szamárral. Giotto ezt a jelenetet festette meg Assisiben.'),
    ev('E-fa', 'Kártya a karácsonyfa mellett', 'A karácsonyfa útja',
       'A feldíszített karácsonyfa a 16. században a német nyelvterületen, főleg protestáns családok körében terjedt el. Az a történet, hogy Luther Márton állította az első gyertyás fát, csak hagyomány, bizonyíték nincs rá. '
       'Angliában Viktória királynő és Albert herceg tette divatossá: 1848-ban egy képes újság rajzot közölt a windsori kastély karácsonyfájáról. '
       'Magyarországon a hagyomány szerint Brunszvik Teréz állított elsőként karácsonyfát 1824-ben; a kutatás szerint 1828-ban már biztosan állt fa az általa alapított krisztinavárosi óvodában.'),
    ev('E-xix', 'A XIX. századi vitrin feliratai', 'Csendes éj, adventi koszorú, képeslap',
       'A „Csendes éj” szövegét Joseph Mohr írta 1816-ban; Franz Xaver Gruber zenésítette meg, és 1818. december 24-én csendült fel először az ausztriai Oberndorfban. '
       'Az adventi koszorút Johann Hinrich Wichern találta ki 1839-ben Hamburgban, az általa vezetett gyermekotthonban: egy kocsikeréken minden nap újabb gyertyát gyújtottak. '
       'Az első nyomtatott karácsonyi képeslapot Henry Cole megbízásából John Callcott Horsley rajzolta 1843-ban, Londonban; ezer példányban adták ki.'),
    ev('E-naptar', 'A naptárvitrin felirata', 'Miért van több karácsony?',
       'A nyugati egyházak a Gergely-naptár szerint december 25-én ünneplik a karácsonyt. A keleti egyházak egy része – például az orosz ortodox egyház – a régi Julián-naptár december 25-ét tartja, '
       'ez ma a Gergely-naptár szerinti január 7-re esik. Január 6., vízkereszt (a háromkirályok ünnepe) sok országban az ajándékozás napja is.'),
    ev('E-ajandek', 'Az ajándékhozók tablója', 'Ki hozza az ajándékot?',
       'Magyarország: szenteste a Jézuska; december 6-án a Mikulás. Olaszország: január 6-án a Befana, a jóságos öregasszony. Spanyolország: január 5-ről 6-ra virradó éjjel a háromkirályok. '
       'Hollandia: december 5-én este Sinterklaas. Oroszország: szilveszterkor Gyed Moroz (Fagy apó). Egyesült Államok: december 24-ről 25-re virradó éjjel Santa Claus. '
       'Ausztriában és Bajorországban a Krampusz nem ajándékot hoz, hanem a rossz gyerekeket ijesztgeti.'),
    ev('E-ujsag', 'Újságkivágás: „Ki öltöztette pirosba a Mikulást?”', 'A Coca-Cola és a Mikulás',
       'A cikk szerint a Coca-Cola 1931-ben bízta meg Haddon Sundblom festőt, hogy Mikulás-képeket fessen a reklámjaihoz; ezek évtizedekig jelentek meg, és világszerte egységesítették a kövér, mosolygós, piros ruhás Mikulás képét. '
       'A cikk idézi a vállalat saját közlését is: a Mikulás már jóval Sundblom előtt is piros kabátban jelent meg.', fictional=True),
    ev('E-leltar', 'Márton leltára', 'A hat kép leírása (sorszám nélkül)',
       'A leltár tételei: 354-es római naptár decemberi lapja – a hónap alakja körül latin felirat. Giotto freskója – Szent Ferenc a grecciói betlehemnél, szerzetesek és hívek körében. '
       'Az első nyomtatott karácsonyi képeslap (1843) – család koccint az asztalnál, alatta „A Merry Christmas” felirat. Viktória és Albert karácsonyfája (1848) – metszet a windsori kastély gyertyás fájával. '
       'Thomas Nast rajza (1881) – pipázó, fehér szakállú Mikulás piros ruhában, játékokkal. A Csendes éj-kápolna – kicsi, kerek, hagymakupolás kápolna egy dombon, Oberndorfban.', fictional=True),
    ev('E-nast', 'Lili tárlatvezetői jegyzete', 'Thomas Nast és a piros ruhás Mikulás',
       'Thomas Nast amerikai rajzoló az 1860-as évektől közel 30 évig rajzolta a Mikulást a Harper’s Weekly számára. Ő tette kövérré és jókedvűvé, és a kabátját barnáról pirosra változtatta. '
       'Az 1881-es „Merry Old Santa Claus” rajzon már piros ruhában, fehér szakállal látható – fél évszázaddal a Coca-Cola reklámjai előtt. A kiállításon ez a rajz is szerepel.', fictional=True),
    ev('E-tevhit', 'Horváth tanár úr jegyzete', 'Tévhitek és tények',
       'Angliában 1647-ben a parlament – nem Cromwell egymaga – rendeletben eltörölte a karácsony megünneplését; a tilalom 1660-ig tartott. '
       '1914 karácsonyán a nyugati front egyes szakaszain brit és német katonák spontán fegyverszünetet tartottak, és a senki földjén találkoztak. '
       'A Saturnalia nem december 25-én volt, hanem december 17-én kezdődött. Hogy Luther Márton állította volna az első karácsonyfát, arra nincs bizonyíték.', fictional=True),
]

def puzzles():
    P = []
    P.append(pz('K1', 'order', 'Az idővonal', 'A kiállítás idővonaláról lehullottak az évszámok. Állítsd időrendbe az eseményeket, a legkorábbitól!', 'Időrend',
        ['E-roma'], [],
        {'items': [C('aurelianus', 'Aurelianus birodalmi rangra emeli a Legyőzhetetlen Nap kultuszát'), C('roma336', 'Rómában már december 25-én ünneplik a karácsonyt'),
                   C('greccio', 'Szent Ferenc élő betlehemet rendez Greccióban'), C('csendes', 'Először csendül fel a „Csendes éj”'),
                   C('koszoru', 'Wichern elkészíti az első adventi koszorút'), C('kepeslap', 'Megjelenik az első nyomtatott karácsonyi képeslap')],
         'solution': ['aurelianus', 'roma336', 'greccio', 'csendes', 'koszoru', 'kepeslap'], 'orderLabel': 'időrend'},
        ['E-roma', 'E-kozepkor', 'E-xix'], R('A karácsony története – idővonal'),
        ['Két esemény az ókorban, egy a középkorban, három a 19. században történt.',
         'A 19. századi hármas: 1818 (Csendes éj), 1839 (adventi koszorú), 1843 (képeslap).'],
        'Aurelianus és a Legyőzhetetlen Nap (274) – a december 25-i karácsony első római nyoma (336) – Szent Ferenc grecciói betlehemje (1223) – a „Csendes éj” bemutatója (1818) – Wichern adventi koszorúja (1839) – az első nyomtatott karácsonyi képeslap (1843).',
        'Vesd össze a sorrendet a tablók és vitrinek évszámaival!',
        'Melyik bizonyítékkal igazolod az időrendet?', 'A római tabló, a középkori tárló vagy a XIX. századi vitrin felirata kell.'))
    P.append(pz('K2', 'match', 'Melyik kép, melyik tárgy?', 'A hat képről lekerültek a feliratok. Párosítsd a képeket a tárgyakkal! (Két felirat felesleges.)', 'Képfelismerés',
        ['E-leltar'], [],
        {'left': [C('f1', '1. kép', 'naptar354'), C('f2', '2. kép', 'greccio'), C('f3', '3. kép', 'kepeslap'),
                  C('f4', '4. kép', 'windsor'), C('f5', '5. kép', 'nast'), C('f6', '6. kép', 'oberndorf')],
         'right': [C('r-naptar', 'A 354-es római naptár decemberi lapja'), C('r-greccio', 'Giotto freskója a grecciói betlehemről'),
                   C('r-kepeslap', 'Az első nyomtatott karácsonyi képeslap (1843)'), C('r-windsor', 'Viktória és Albert karácsonyfája (1848)'),
                   C('r-nast', 'Thomas Nast Mikulás-rajza (1881)'), C('r-oberndorf', 'A Csendes éj-kápolna, Oberndorf'),
                   C('r-koszoru', 'Wichern adventi koszorúja'), C('r-truce', 'Katonák a senki földjén, 1914')],
         'solution': {'f1': 'r-naptar', 'f2': 'r-greccio', 'f3': 'r-kepeslap', 'f4': 'r-windsor', 'f5': 'r-nast', 'f6': 'r-oberndorf'}},
        ['E-leltar', 'E-xix', 'E-fa'], R('A kiállítás képei'),
        ['Keresd a jellegzetes részleteket: latin felirat, szerzetesek, koccintó család, gyertyás fa a királyi családdal, pipázó Mikulás, hagymakupolás kápolna.',
         'A koccintó családos képen angol felirat is olvasható; a metszeten a királyi pár áll a fa mellett.'],
        'A római naptár decemberi lapja (1) latin feliratos hónapalak; Giotto freskója (2) Szent Ferencet mutatja a grecciói betlehemnél; az első képeslapon (3) család koccint; a windsori metszeten (4) Viktória és Albert áll a gyertyás fa mellett; Nast rajzán (5) pipázó, piros ruhás Mikulás látható; a Csendes éj-kápolna (6) kerek, hagymakupolás épület. Az adventi koszorú és a fegyverszünet felirata felesleges volt.',
        'Nézd meg újra Márton leltárát és a képek jellegzetes részleteit!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'Márton leltára, a XIX. századi vitrin vagy a karácsonyfa melletti kártya kell.'))
    P.append(pz('K3', 'map', 'Hol született a szokás?', 'A vándortérképről lemaradtak a helynevek. Keresd meg a helyszíneket a vaktérképen! (Több pont van, mint helynév.)', 'Topográfia',
        ['E-terkep'], [],
        {'map': 'assets/maps/europa.svg', 'mapId': 'europa',
         'markers': [
             {'id': 'p1', 'label': '1', 'lon': 30.0, 'lat': 36.26}, {'id': 'p2', 'label': '2', 'lon': 2.35, 'lat': 48.86},
             {'id': 'p3', 'label': '3', 'lon': 12.94, 'lat': 47.95}, {'id': 'p4', 'label': '4', 'lon': -0.13, 'lat': 51.51},
             {'id': 'p5', 'label': '5', 'lon': 12.5, 'lat': 41.9}, {'id': 'p6', 'label': '6', 'lon': 19.94, 'lat': 50.06},
             {'id': 'p7', 'label': '7', 'lon': 35.2, 'lat': 31.7}, {'id': 'p8', 'label': '8', 'lon': 23.73, 'lat': 37.98},
             {'id': 'p9', 'label': '9', 'lon': 9.99, 'lat': 53.55}],
         'items': [C('betlehem', 'Betlehem'), C('roma', 'Róma'), C('myra', 'Myra'), C('oberndorf', 'Oberndorf'), C('hamburg', 'Hamburg'), C('london', 'London')],
         'solution': {'betlehem': 'p7', 'roma': 'p5', 'myra': 'p1', 'oberndorf': 'p3', 'hamburg': 'p9', 'london': 'p4'}},
        ['E-terkep'], R('A vándortérkép'),
        ['Betlehem a Földközi-tenger keleti partvidékén, Myra Kis-Ázsia déli partján van.',
         'Oberndorf az Alpok északi peremén, Salzburg mellett; Hamburg Észak-Németországban, közel az Északi-tengerhez.'],
        'Betlehem (7) a Földközi-tenger keleti partvidékén, Myra (1) Kis-Ázsia déli partján, Róma (5) Itália közepén, Oberndorf (3) Salzburg mellett, Hamburg (9) Észak-Németországban, London (4) a Temze partján. Az elterelő pontok: Párizs (2), Krakkó (6) és Athén (8).',
        'Vesd össze a pontokat a vándortérkép jelmagyarázatával!',
        'Melyik bizonyíték alapján azonosítottad a helyszíneket?', 'A vándortérkép jelmagyarázata kell.'))
    P.append(pz('K4', 'match', 'Ki hozza az ajándékot?', 'A tablóról leestek a nevek. Párosítsd az országokat az ajándékhozóval! (Egy leírás felesleges.)', 'Szokások Európában',
        ['E-ajandek'], [],
        {'left': [C('hu', 'Magyarország'), C('it', 'Olaszország'), C('es', 'Spanyolország'), C('nl', 'Hollandia'), C('ru', 'Oroszország'), C('us', 'Egyesült Államok')],
         'right': [C('r-jezuska', 'Szenteste a Jézuska'), C('r-befana', 'Január 6-án a Befana, a jóságos öregasszony'),
                   C('r-kiralyok', 'Január 6-ra virradóra a háromkirályok'), C('r-sinterklaas', 'December 5-én este Sinterklaas'),
                   C('r-moroz', 'Szilveszterkor Gyed Moroz (Fagy apó)'), C('r-santa', 'December 25-re virradóra Santa Claus'),
                   C('r-krampusz', 'A Krampusz, aki a rossz gyerekeket ijesztgeti')],
         'solution': {'hu': 'r-jezuska', 'it': 'r-befana', 'es': 'r-kiralyok', 'nl': 'r-sinterklaas', 'ru': 'r-moroz', 'us': 'r-santa'}},
        ['E-ajandek'], R('Ajándékhozók Európában'),
        ['Két ajándékhozó is január 6-hoz kötődik: az egyik egy öregasszony, a másik egy hármas csoport.',
         'A Krampusz nem hoz ajándékot – ő a felesleges leírás. Sinterklaas holland, Gyed Moroz orosz.'],
        'Magyarország – Jézuska; Olaszország – Befana (január 6.); Spanyolország – a háromkirályok (január 5–6.); Hollandia – Sinterklaas (december 5.); Oroszország – Gyed Moroz (szilveszter); Egyesült Államok – Santa Claus (december 24–25.). A Krampusz nem ajándékhozó.',
        'Olvasd el újra az ajándékhozók tablóját!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'Az ajándékhozók tablója kell.'))
    P.append(pz('K5', 'classify', 'Tény vagy legenda?', 'Horváth tanár úr szerint sok a legenda. Sorold be az állításokat: igazolt tény vagy legenda, tévhit?', 'Forráskritika',
        ['E-tevhit'], ['K1'],
        {'items': [C('parlament', 'Angliában 1647-ben a parlament eltörölte a karácsony megünneplését.'), C('cromwell', 'Cromwell egymaga tiltotta be a karácsonyt.'),
                   C('truce', '1914 karácsonyán brit és német katonák a senki földjén találkoztak.'), C('saturnalia', 'A római Saturnalia december 25-én volt.'),
                   C('miklos', 'Szent Miklós a kis-ázsiai Myra püspöke volt a 4. században.'), C('luther', 'Luther Márton állította az első gyertyás karácsonyfát.'),
                   C('wichern', 'Az első adventi koszorú 1839-ben készült Hamburgban.'), C('brunszvik', 'Brunszvik Teréz 1824-es fája bizonyítottan az első magyarországi karácsonyfa.')],
         'categories': [C('teny', 'Igazolt tény'), C('legenda', 'Legenda vagy tévhit')],
         'solution': {'parlament': 'teny', 'cromwell': 'legenda', 'truce': 'teny', 'saturnalia': 'legenda', 'miklos': 'teny', 'luther': 'legenda', 'wichern': 'teny', 'brunszvik': 'legenda'}},
        ['E-tevhit', 'E-fa', 'E-roma', 'E-kozepkor', 'E-xix'], R('Tévhitek és tények'),
        ['Négy állítás tény, négy legenda. Figyelj a túlzó szavakra: „egymaga”, „bizonyítottan”.',
         'Brunszvik Teréz 1824-es fája csak hagyomány; biztos adat 1828-ból van. A tilalmat a parlament hozta, nem Cromwell egyedül.'],
        'Tény: az 1647-es angliai parlamenti tilalom, az 1914-es karácsonyi fegyverszünet, Szent Miklós myrai püspöksége és Wichern 1839-es koszorúja. Legenda vagy tévhit: hogy Cromwell egymaga tiltotta be a karácsonyt, hogy a Saturnalia december 25-én volt, hogy Luther állította az első gyertyás fát, és hogy Brunszvik Teréz 1824-es fája bizonyítottan az első volt (ez csak hagyomány; biztos adat 1828-ból van).',
        'Vesd össze az állításokat a tanár úr jegyzetével és a feliratokkal – figyelj a túlzó szavakra!',
        'Melyik bizonyítékkal igazolod a besorolást?', 'Horváth tanár úr jegyzete vagy valamelyik felirat (karácsonyfa, római tabló, középkori tárló, XIX. századi vitrin) kell.'))
    P.append(pz('K6', 'choice', 'Miért január 7.?', 'Egy orosz család csak január 7-én tartja a karácsonyt. Mi ennek az oka?', 'Naptárak',
        ['E-naptar'], ['K4'],
        {'choices': [C('julian', 'Egyházuk a régi Julián-naptár december 25-ét ünnepli, ez ma január 7-re esik.'),
                     C('vizkereszt', 'A karácsonyt összevonják a január 6-i vízkereszttel, és másnap tartják.'),
                     C('moroz', 'Gyed Moroz szilveszterkor hozza az ajándékot, ezért egy héttel később ünnepelnek.'),
                     C('saturnalia', 'A római Saturnalia befejező napjához igazodnak, ami január elejére esett.')],
         'solution': 'julian'},
        ['E-naptar'], R('Naptárak és ünnepek'),
        ['Nézd meg a naptárvitrint: két különböző naptár szerepel rajta.',
         'A Julián- és a Gergely-naptár ma 13 nap eltérésben van: december 25. + 13 nap = január 7.'],
        'Az orosz ortodox egyház a régi Julián-naptár szerint tartja a karácsonyt december 25-én; a Julián-naptár ma 13 nappal jár a Gergely-naptár mögött, ezért ez a nap a mi naptárunkban január 7-re esik. Vízkereszt (január 6.) külön ünnep, a Saturnalia pedig decemberben volt.',
        'Nézd meg újra a naptárvitrin feliratát!',
        'Melyik bizonyítékkal igazolod a döntést?', 'A naptárvitrin felirata kell.'))
    return P

def write(path, data):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if os.path.exists(full):
        old = json.load(open(full))
        oldm = {p['id']: {m['id']: m for m in p.get('markers', [])} for p in old.get('puzzles', [])}
        for p in data.get('puzzles', []):
            for m in p.get('markers', []):
                o = oldm.get(p['id'], {}).get(m['id'])
                if o and o.get('lon') == m['lon'] and o.get('lat') == m['lat'] and 'x' in o:
                    m['x'], m['y'] = o['x'], o['y']
    json.dump(data, open(full, 'w'), ensure_ascii=False, indent=2)

PHOTO_CREDITS = ('Képek (Wikimedia Commons; körbevágva, átméretezve): a 354-es naptár decemberi lapja – Filocalus, közkincs; '
                 'Giotto: A grecciói betlehem (Assisi, 1295 k.) – közkincs; John Callcott Horsley: az első karácsonyi képeslap (1843) – közkincs; '
                 'J. L. Williams: A windsori kastély karácsonyfája (Illustrated London News, 1848) – közkincs; Thomas Nast: Merry Old Santa Claus (1881) – közkincs; '
                 'A Csendes éj-kápolna, Oberndorf – High Contrast, CC BY 3.0 DE.')

campaign = {
    'id': 'tempus-karacsony', 'version': '0.1.0', 'title': 'TEMPUS',
    'subtitle': 'Karácsonyi különkiadás – a karácsony története',
    'briefing': {'speaker': 'Éva, a kiállítás kurátora', 'portrait': 'assets/portraits/eva.svg', 'lines': [
        'Jó estét! Örülök, hogy segít: holnap nyílik „A karácsony története” kiállításunk, de baj van.',
        'Valaki leszedte a képek feliratait, összekeverte az idővonalat, és a katalógusba is becsempészett egy hamis állítást.',
        'A teremben minden ott van, amire szüksége lehet: tablók, tárlók, vitrinek, a vándortérkép és az ajándékhozók tablója. Beszéljen Mártonnal, Lilivel és Horváth tanár úrral is!',
        'Minden döntését bizonyítékkal támassza alá. Hat feladvány és egy záró ügy vár – nagyjából egy tanóra alatt végezhet. Boldog karácsonyt!']},
    'sources': [
        {'id': 's-forras', 'title': 'Ellenőrzött források: Britannica; Victoria and Albert Museum; UNESCO Ausztria (Csendes éj); National Army Museum; Imperial War Museum; The Coca-Cola Company történeti oldala; Bálint Sándor: Ünnepi kalendárium (MEK); Lukács László: A karácsonyfa elterjedése (Agria 42, 2006); evangelisch.de (Wichern adventi koszorúja)',
         'rights': 'A tények saját szavakkal összefoglalva, oktatási célra.', 'note': PHOTO_CREDITS},
        {'id': 's-terkep', 'title': 'Vaktérkép: Natural Earth 1:50 m országhatárai (közkincs), saját szerkesztés', 'rights': 'Natural Earth – közkincs.'},
        {'id': 's-jatek', 'title': 'Játékbeli rekonstrukció', 'rights': 'A játék saját, fiktív szövege; nem valódi dokumentum.',
         'note': 'A szereplők és a fiktív jelölésű iratok (leltár, jegyzetek, újságkivágás) kitaláltak, de az ellenőrzött források tényeit foglalják össze.'}]}

json.dump(campaign, open(os.path.join(ROOT, 'content/campaign.json'), 'w'), ensure_ascii=False, indent=2)
write('content/karacsony/karacsony.json', {'chapter': chapter, 'scenes': scenes, 'witnesses': witnesses, 'evidence': evidence, 'puzzles': puzzles()})
print('tartalom kész')
