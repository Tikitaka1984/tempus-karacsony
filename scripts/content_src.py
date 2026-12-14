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
    'E-vterkep': R('Európa karácsonyi vásárai'),
    'E-kronika': R('Striezelmarkt, 1434 (Dresden város)', 'Christkindelsmärik, 1570 (Strasbourg város)', 'Christkindlesmarkt (Nürnberg város, 2025)', 'Gerhard Lang adventi naptára, 1908'),
    'E-kutatas': R('Bécs város: a karácsonyi vásár története', 'Nürnberg város sajtóközleménye, 2025. október 23.'),
    'E-nepszokas': R('Borbála napja (Magyar Néprajzi Lexikon)', 'Luca napja (Magyar Néprajzi Lexikon)'),
    'E-regos': R('Regösének (Magyar Néprajzi Lexikon)', 'Aprószentek-napi vesszőzés'),
    'E-sutode': R('Dresdner Christstollen (Európai Bizottság, OFJ)', 'Pulsnitzer Pfefferkuchen (Oberlausitz)'),
    'E-anna': R('Pozsonyi kifli (Hungarikumok Gyűjteménye)', 'Szaloncukor'),
    'E-testver': R('Lucia (Visit Sweden, Linköpingi Egyetem)', 'Tió de Nadal (Barcelona város)', 'Presepe, San Gregorio Armeno'),
}
def ev(i, title, short, text, src='s-forras', fictional=False, refs=None):
    e = {'id': i, 'title': title, 'short': short, 'text': text, 'sourceId': src if not fictional else 's-jatek', 'fictional': fictional}
    refs = refs or REFS.get(i)
    if refs: e['textbookRefs'] = refs
    return e
def pz(i, typ, title, prompt, topic, req_ev, req_pz, body, accepted, refs, hints, expl, wrong, ev_prompt, ev_wrong, scene='kiallitas'):
    return {'id': i, 'sceneId': scene, 'type': typ, 'title': title, 'prompt': prompt, 'topic': topic,
            'requiresEvidence': req_ev, 'requiresPuzzles': req_pz, **body, 'wrongFeedback': wrong,
            'evidencePrompt': ev_prompt, 'evidenceAccepted': accepted, 'evidenceWrongFeedback': ev_wrong,
            'hints': hints, 'explanation': expl, 'textbookRefs': refs}

HALL_IDS = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6']
PUZZLE_IDS = HALL_IDS + ['K7', 'K8', 'K9', 'K10', 'K11', 'K12']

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
    {'id': 'vasar', 'chapterId': 'karacsony', 'title': 'Adventi vásár a múzeum előtti téren', 'eraLabel': 'Városi Múzeum, advent harmadik vasárnapja', 'era': 'karacsony',
     'image': 'assets/scenes/vasar.svg', 'background': 'assets/scenes/vasar-bg.webp',
     'imageAlt': 'Illusztráció a múzeum előtti havas adventi vásárról: fénykapu régi Európa-térképpel, balra krónikatábla és néprajzi sátor, jobbra sütöde és a testvérvárosok zászlós sátra, középen karácsonyfa, elöl három szereplő.',
     'intro': 'A kiállítás folytatása kint, a téren van: a múzeum adventi vására. A vásári füzetbe is hibák csúsztak – a krónika, a térkép és a sátrak tablói segítenek rendet tenni. Beszélj a szervezővel, a mézeskalácsossal és a néprajzos egyetemistával is!',
     'requires': HALL_IDS,
     'hotspots': [
         hs('h-klara', 21.5, 60, 'Molnár Klára, a vásár szervezője', type='witness', witnessId='w-klara'),
         hs('h-anna', 55.0, 58, 'Kiss Anna, mézeskalácsos', type='witness', witnessId='w-anna'),
         hs('h-bence', 78.5, 60, 'Tóth Bence, néprajzos egyetemista', type='witness', witnessId='w-bence'),
         hs('h-vterkep', 50.0, 11, 'A vásár térképes plakátja', type='evidence', evidenceId='E-vterkep',
            description='Nagy plakát a fénykapu fölött: Európa híres karácsonyi vásárai.'),
         hs('h-kronika', 9.5, 45, 'A vásár krónikája', type='evidence', evidenceId='E-kronika',
            description='Faragott tábla a bejáratnál: a karácsonyi vásárok történetének évszámai.'),
         hs('h-nepszokas', 30.0, 47, 'A néprajzi sátor tablói', type='evidence', evidenceId='E-nepszokas',
            description='A sátorban magyar advent- és karácsonyi népszokásokról szóló tablók.'),
         hs('h-sutode', 67.5, 42, 'A sütöde standja', type='evidence', evidenceId='E-sutode',
            description='Kártyák a pulton: honnan erednek a vásári sütemények?'),
         hs('h-testver', 92.0, 42, 'A testvérvárosok sátra', type='evidence', evidenceId='E-testver',
            description='Európai szokások: Svédország, Katalónia, Olaszország és Németország standja.')]},
    {'id': 'katalogus', 'chapterId': 'karacsony', 'title': 'A kurátor irodája – a katalógus ellenőrzése', 'eraLabel': 'Városi Múzeum, éjfél előtt', 'era': 'karacsony',
     'image': 'assets/scenes/katalogus.svg', 'background': 'assets/scenes/katalogus-bg.webp',
     'imageAlt': 'Illusztráció a kurátori irodáról: téli éjszaka az ablakokban, az asztalon a katalógus kinyomtatott oldalai és nagyító.',
     'intro': 'Mind a tizenkét feladványt megoldottad. Az asztalon a katalógus öt kiemelt bejegyzése: egy közülük hamis. Itt zárhatod le az ügyet.',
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
    wit('w-klara', 'Molnár Klára', 'a vásár szervezője', 'klara', [
        'Isten hozta a vásáron! A füzetünkbe beírtuk, hogy Bécsben 1296 óta, Nürnbergben 1628 óta van karácsonyi vásár. Aztán jött a hír, hogy ez nem egészen így van…',
        'Kikértem a városok saját közleményeit. Kiderült: a régi évszámok egy részét maguk a városok igazították ki.',
        'Itt a jegyzetem a legfrissebb kutatásokról. Mielőtt bármit kinyomtatunk, ezzel vesse össze!'], gives='E-kutatas'),
    wit('w-anna', 'Kiss Anna', 'mézeskalácsos', 'anna', [
        'Kóstolja meg, friss mézeskalács! A szomszéd standon stollent és pozsonyi kiflit is árulnak – mindegyiknek megvan a maga története.',
        'A vevők mindig kérdezik, mióta van bejgli, honnan jött a szaloncukor. Ezért írtam egy kis jegyzetet a magyar karácsonyi süteményekről.',
        'Vigye nyugodtan, nekem fejből megy.'], gives='E-anna'),
    wit('w-bence', 'Tóth Bence', 'néprajzos egyetemista', 'bence', [
        'Szervusz! A néprajzi sátorban segítek. A tablókon Borbála-napról, Luca-napról és a betlehemezésről olvashatsz.',
        'Ami a tablókról lemaradt, azt én gyűjtöttem össze: a regölés és az aprószentek-napi vesszőzés karácsony után jön.',
        'Itt a terepjegyzetem – a népszokásokat mindig a nap és a cselekmény alapján lehet a legjobban azonosítani.'], gives='E-regos'),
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
    ev('E-vterkep', 'A vásár térképes plakátja', 'Európa híres karácsonyi vásárai',
       'Drezda – az Elba partján, Szászországban, Kelet-Németországban; itt tartják a Striezelmarktot. Strasbourg – a Rajna bal partján, Elzászban, a mai Franciaország keleti határán. '
       'Budapest – a Duna partján, a Kárpát-medence közepén; a Bazilika és a Vörösmarty tér vására. Nápoly – Dél-Itáliában, a Tirrén-tenger partján; itt van a betlehemkészítők utcája. '
       'Barcelona – Katalónia fővárosa, a Földközi-tenger partján, Spanyolország északkeleti sarkában. Stockholm – Svédország fővárosa, a Balti-tenger partján, a Mälaren-tó kifolyásánál.'),
    ev('E-kronika', 'A vásár krónikája', 'Évszámok a bejárati táblán',
       'München: 1310-ben említenek először Szent Miklós-vásárt. Drezda: Friedrich szász választófejedelem 1434-ben engedélyezte a karácsony előtti szabad vásárt – ebből lett a Striezelmarkt, Németország egyik legrégebbi karácsonyi vására. '
       'Strasbourg: 1570-ben jött létre a Christkindelsmärik, a „Jézuska vására”. Nürnberg: a Christkindlesmarkt legrégebbi írásos nyoma egy festett fadoboz felirata; a város 2025-ös közleménye szerint ez 1678-ból való. '
       'München: Gerhard Lang 1908-ban nyomtatott először sorozatban adventi naptárt. Budapest: a Szent István-bazilika előtti adventi vásárt 2011-ben rendezték meg először.'),
    ev('E-kutatas', 'Klára jegyzete: amit a városok ma mondanak', 'Bécs és Nürnberg régi évszámai',
       'Bécs: a városi honlap szerint téves az a vélekedés, hogy már 700 éve karácsonyi vásár volt. 1296-ban I. Albert herceg megújította a város jogait, és ezek bizonyos 14 napos vásárokat engedtek – de ezek nem a karácsonyhoz kötődtek. '
       'A középkori városi számadásokban karácsonyi vásárnak nincs nyoma; 1626-ból maradt fenn adat bódékról a Stephansdom előtt. '
       'Nürnberg: a régi fadoboz feliratát sokáig 1628-ra keltezték. A város 2025. októberi közleménye szerint a felirat 1678-ból való, mert a dobozt kapó lány csak 1663-ban született. Így a vásár 2028-ban nem a 400., hanem a 350. évfordulóját ünnepli.', fictional=True),
    ev('E-nepszokas', 'A néprajzi sátor tablói', 'Advent a magyar népszokásokban',
       'Borbála napja (december 4.): a vízbe tett cseresznyeág karácsonyra kivirágzott; a hajadon lányok ebből jósoltak a férjhez menésre. '
       'Luca napja (december 13.): a régi, Julián-naptár szerint ez volt az év leghosszabb éjszakája, ezért sok hiedelem és munkatilalom kötődött hozzá. A Luca széke tizenhárom napig, apránként készült, és a hiedelem szerint az éjféli misén róla lehetett felismerni a boszorkányokat. '
       'Betlehemezés: advent végén, szenteste környékén gyerekek és legények jártak házról házra, és jelenetekben, pásztorjátékként adták elő Jézus születését.'),
    ev('E-regos', 'Bence terepjegyzete', 'Karácsony után: regölés és vesszőzés',
       'Regölés: fő ideje december 26., István napja. Legények jártak házról házra, és termékenységvarázsló regösénekekkel köszöntötték a házigazdát, főleg ahol eladó lány volt. A szokás leginkább a Nyugat-Dunántúlon maradt fenn; első regösénekét 1838-ban közölték nyomtatásban. '
       'Aprószentek napja (december 28.): vesszővel „megcsapkodták” egymást, hogy egészségesek legyenek – a vesszőzés történetileg az egyik legjobban nyomon követhető szokás. '
       'Balázsjárás: február 3-án diákok jártak köszönteni és toborozni – ez már nem a karácsonyi ünnepkör része.', fictional=True),
    ev('E-sutode', 'A sütöde kártyái', 'A vásári sütemények eredete',
       'Drezdai Christstollen: első írásos említése egy 1474-es számlán szerepel, a drezdai Szent Bertalan-kórház számláján. Advent böjti idő volt, vajat nem lehetett használni; ezt VIII. Ince pápa 1491-ben az úgynevezett Butterbrief („vajlevél”) kiadásával engedélyezte. '
       'Az EU 2010 óta oltalom alatt álló földrajzi jelzésként védi. '
       'Pulsnitzi mézeskalács (Pfefferkuchen): 1558-ban kapták meg a pulsnitzi pékek a jogot a sütésére; 1655 óta árulják a drezdai Striezelmarkton.'),
    ev('E-anna', 'Anna jegyzete', 'Magyar karácsonyi sütemények',
       'Pozsonyi kifli: diós vagy mákos töltelékű, patkó alakú péksütemény; az EU hagyományos különleges termékként jegyezte be, és 2023 óta hungarikum. A legenda szerint a bejgli kicsi, gyerekeknek szánt változata – ez nem bizonyított. '
       'Bejgli: a neve írásban csak 1932-ben bukkan fel. '
       'Szaloncukor: német polgári családok a szalonjukban álló fát fényes papírba csomagolt édességgel díszítették; a szokás a 19. század elején jutott el Magyarországra.', fictional=True),
    ev('E-testver', 'A testvérvárosok sátra', 'Európai adventi szokások',
       'Svédország: december 13-án fehér ruhás, gyertyakoszorús Lucia vezeti a felvonulást – a régi Julián-naptár szerint ez volt a leghosszabb éjszaka. Ilyenkor sáfrányos kalácsot (lussekatt) esznek. '
       'Katalónia: december 8-tól „etetik” a Tió de Nadalt, a mosolygós fatuskót; szenteste a gyerekek bottal ütögetik és énekelnek neki, hogy édességet – például torrót – „hozzon”. '
       'Olaszország: december 8-án sok család ekkor díszíti fel a fát és állítja fel a betlehemet (presepe); Nápolyban a San Gregorio Armeno utca műhelyei betlehemfigurákról híresek. '
       'Németország: a drezdai Striezelmarkt 1434 óta létezik, és innen ered a nyomtatott adventi naptár is (München, 1908).'),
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
    V = 'vasar'
    P.append(pz('K7', 'map', 'Hol tartják a híres vásárokat?', 'A vásár plakátjáról lemaradtak a városnevek. Keresd meg a híres karácsonyi vásárok városait a vaktérképen! (Több pont van, mint városnév.)', 'Topográfia',
        ['E-vterkep'], [],
        {'map': 'assets/maps/europa.svg', 'mapId': 'europa',
         'markers': [
             {'id': 'v1', 'label': '1', 'lon': 18.07, 'lat': 59.33}, {'id': 'v2', 'label': '2', 'lon': 21.01, 'lat': 52.23},
             {'id': 'v3', 'label': '3', 'lon': 13.74, 'lat': 51.05}, {'id': 'v4', 'label': '4', 'lon': 7.75, 'lat': 48.58},
             {'id': 'v5', 'label': '5', 'lon': 2.17, 'lat': 41.39}, {'id': 'v6', 'label': '6', 'lon': 12.57, 'lat': 55.68},
             {'id': 'v7', 'label': '7', 'lon': 14.25, 'lat': 40.85}, {'id': 'v8', 'label': '8', 'lon': -9.14, 'lat': 38.72},
             {'id': 'v9', 'label': '9', 'lon': 19.04, 'lat': 47.50}],
         'items': [C('drezda', 'Drezda'), C('strasbourg', 'Strasbourg'), C('budapest', 'Budapest'), C('napoly', 'Nápoly'), C('barcelona', 'Barcelona'), C('stockholm', 'Stockholm')],
         'solution': {'drezda': 'v3', 'strasbourg': 'v4', 'budapest': 'v9', 'napoly': 'v7', 'barcelona': 'v5', 'stockholm': 'v1'}},
        ['E-vterkep'], R('Európa karácsonyi vásárai'),
        ['Stockholm messze északon, a Balti-tenger partján; Barcelona és Nápoly a Földközi-tenger partján van – Barcelona nyugatabbra, az Ibériai-félszigeten.',
         'Drezda az Elba mentén, Kelet-Németországban; Strasbourg a Rajnánál, a francia–német határon; Budapest a Dunánál, a Kárpát-medence közepén.'],
        'Stockholm (1) a Balti-tenger partján, Drezda (3) az Elba mentén, Strasbourg (4) a Rajnánál, Barcelona (5) a Földközi-tenger partján, Nápoly (7) Dél-Itáliában, Budapest (9) a Dunánál. Az elterelő pontok: Varsó (2), Koppenhága (6) és Lisszabon (8).',
        'Vesd össze a pontokat a plakát leírásával: folyók, tengerek, országok!',
        'Melyik bizonyíték alapján azonosítottad a városokat?', 'A vásár térképes plakátja kell.', scene=V))
    P.append(pz('K8', 'order', 'A vásárok krónikája', 'A vásári füzet krónikájából kiestek az évszámok. Állítsd időrendbe az eseményeket, a legkorábbitól!', 'Időrend',
        ['E-kronika'], ['K7'],
        {'items': [C('munchen', 'Münchenben először említenek Szent Miklós-vásárt'), C('drezda', 'Drezdában engedélyezik a karácsony előtti szabad vásárt'),
                   C('strasbourg', 'Strasbourgban létrejön a „Jézuska vására”, a Christkindelsmärik'), C('nurnberg', 'Egy festett fadoboz felirata először említi a nürnbergi „Kindles-Marck”-ot'),
                   C('naptar', 'Münchenben először nyomtatnak sorozatban adventi naptárt'), C('bazilika', 'Budapesten, a Szent István-bazilika előtt először rendeznek adventi vásárt')],
         'solution': ['munchen', 'drezda', 'strasbourg', 'nurnberg', 'naptar', 'bazilika'], 'orderLabel': 'időrend'},
        ['E-kronika', 'E-kutatas'], R('Striezelmarkt, 1434 (Dresden város)', 'Christkindelsmärik, 1570 (Strasbourg város)', 'Christkindlesmarkt (Nürnberg város, 2025)'),
        ['Két esemény a középkorban, kettő a kora újkorban, kettő a 20–21. században történt.',
         '1310 (München) – 1434 (Drezda) – 1570 (Strasbourg) – 1678 (Nürnberg) – 1908 (adventi naptár) – 2011 (Bazilika).'],
        'München, Szent Miklós-vásár (1310) – Drezda, a Striezelmarkt engedélyezése (1434) – Strasbourg, Christkindelsmärik (1570) – Nürnberg, a fadoboz felirata (a 2025-ös kutatás szerint 1678) – Gerhard Lang nyomtatott adventi naptára (1908) – az első adventi vásár a budapesti Bazilikánál (2011).',
        'Vesd össze a sorrendet a krónika évszámaival – és nézd meg Klára jegyzetét a nürnbergi dobozról!',
        'Melyik bizonyítékkal igazolod az időrendet?', 'A vásár krónikája vagy Klára jegyzete kell.', scene=V))
    P.append(pz('K9', 'match', 'Melyik népszokás?', 'A néprajzi sátor tablóiról leestek a címek. Párosítsd a népszokásokat a leírásukkal! (Egy leírás felesleges.)', 'Magyar népszokások',
        ['E-nepszokas', 'E-regos'], [],
        {'left': [C('borbala', 'Borbála napja (december 4.)'), C('luca', 'Luca napja (december 13.)'), C('betlehem', 'Betlehemezés'),
                  C('regoles', 'Regölés'), C('aprosz', 'Aprószentek napja (december 28.)')],
         'right': [C('r-ag', 'Vízbe tett cseresznyeág, amely karácsonyra kivirágzik'),
                   C('r-szek', 'Tizenhárom napig, apránként készülő szék, amelyről a hiedelem szerint felismerhetők a boszorkányok'),
                   C('r-pasztor', 'Házról házra járva, pásztorjátékként előadják Jézus születését'),
                   C('r-regos', 'István napján legények termékenységvarázsló énekekkel köszöntik a házigazdát'),
                   C('r-vesszo', 'Vesszővel „megcsapkodják” egymást, hogy egészségesek legyenek'),
                   C('r-balazs', 'Február 3-án diákok járnak köszönteni és toborozni')],
         'solution': {'borbala': 'r-ag', 'luca': 'r-szek', 'betlehem': 'r-pasztor', 'regoles': 'r-regos', 'aprosz': 'r-vesszo'}},
        ['E-nepszokas', 'E-regos'], R('Borbála napja (Magyar Néprajzi Lexikon)', 'Luca napja (Magyar Néprajzi Lexikon)', 'Regösének (Magyar Néprajzi Lexikon)'),
        ['Három szokás adventben van, kettő karácsony után. A februári leírás nem a karácsonyi ünnepkörhöz tartozik.',
         'A kivirágzó ág Borbáláé, a szék Lucáé; a regösök István napján (december 26.) járnak, a vesszőzés aprószentek napján.'],
        'Borbála napja – a kivirágzó cseresznyeág; Luca napja – a tizenhárom napig készülő Luca széke; betlehemezés – Jézus születésének pásztorjátéka; regölés – István-napi termékenységvarázsló regösénekek; aprószentek napja – egészségvarázsló vesszőzés. A február 3-i balázsjárás leírása felesleges volt.',
        'Olvasd el újra a néprajzi tablókat és Bence terepjegyzetét!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'A néprajzi sátor tablói vagy Bence terepjegyzete kell.', scene=V))
    P.append(pz('K10', 'match', 'Honnan ered a sütemény?', 'A sütöde kártyáit összekeverték. Párosítsd a süteményeket a történetükkel! (Egy leírás felesleges.)', 'Ételek és italok',
        ['E-sutode', 'E-anna'], [],
        {'left': [C('stollen', 'Drezdai Christstollen'), C('pulsnitz', 'Pulsnitzi mézeskalács'), C('pozsonyi', 'Pozsonyi kifli'),
                  C('bejgli', 'Bejgli'), C('szalon', 'Szaloncukor')],
         'right': [C('r-1474', 'Első írásos említése egy 1474-es kórházi számla; a vajat egy 1491-es pápai levél engedte bele'),
                   C('r-1558', '1558-ban kapták meg a pékek a jogot a sütésére; a 17. század óta árulják a drezdai vásáron'),
                   C('r-hungarikum', '2023 óta hungarikum, az EU-ban hagyományos különleges termék'),
                   C('r-1932', 'A neve írásban csak 1932-ben bukkan fel'),
                   C('r-szalon', 'Német polgári szalonok fáiról, fényes papírba csomagolva jutott el hozzánk a 19. század elején'),
                   C('r-pesti', 'Az 1848-as forradalom napján egy pesti cukrász alkotta meg')],
         'solution': {'stollen': 'r-1474', 'pulsnitz': 'r-1558', 'pozsonyi': 'r-hungarikum', 'bejgli': 'r-1932', 'szalon': 'r-szalon'}},
        ['E-sutode', 'E-anna'], R('Dresdner Christstollen (Európai Bizottság, OFJ)', 'Pulsnitzer Pfefferkuchen (Oberlausitz)', 'Pozsonyi kifli (Hungarikumok Gyűjteménye)'),
        ['Két sütemény német, három magyar karácsonyi édesség. Az „1848-as” történet egyik kártyán sem szerepel.',
         'A Butterbrief a stollenhez, az 1558-as jog a pulsnitzi mézeskalácshoz, a hungarikum-cím a pozsonyi kiflihez tartozik.'],
        'Drezdai Christstollen – 1474-es számla, 1491-es Butterbrief; pulsnitzi mézeskalács – 1558-as sütési jog, 1655 óta a Striezelmarkton; pozsonyi kifli – hungarikum (2023), EU hagyományos különleges termék; bejgli – neve írásban 1932-ben bukkan fel; szaloncukor – német polgári szalonok fáiról jutott el hozzánk a 19. század elején. Az 1848-as „pesti cukrász” története kitalált, felesleges leírás volt.',
        'Vesd össze a párosítást a sütöde kártyáival és Anna jegyzetével!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'A sütöde kártyái vagy Anna jegyzete kell.', scene=V))
    P.append(pz('K11', 'classify', 'Melyik ország szokása?', 'A testvérvárosok sátrában összekeveredtek a kártyák. Sorold be őket a megfelelő ország standjához!', 'Európai szokások',
        ['E-testver'], ['K9'],
        {'items': [C('lucia', 'Fehér ruhás, gyertyakoszorús lány vezeti a december 13-i felvonulást.'), C('lussekatt', 'Lucia-napon sáfrányos kalácsot esznek.'),
                   C('tio', 'December 8-tól „etetnek” egy mosolygós fatuskót, amely szenteste édességet „hoz”.'), C('torro', 'A gyerekek dalban torrót kérnek a fatuskótól.'),
                   C('presepe', 'Egy híres utca műhelyei betlehemfigurákat készítenek.'), C('dec8', 'December 8-án sok család díszíti fel a fát és állítja fel a betlehemet.'),
                   C('naptar', 'Itt nyomtattak először sorozatban adventi naptárt.'), C('striezel', 'Itt működik 1434 óta az egyik legrégebbi karácsonyi vásár.')],
         'categories': [C('se', 'Svédország'), C('cat', 'Katalónia (Spanyolország)'), C('it', 'Olaszország'), C('de', 'Németország')],
         'solution': {'lucia': 'se', 'lussekatt': 'se', 'tio': 'cat', 'torro': 'cat', 'presepe': 'it', 'dec8': 'it', 'naptar': 'de', 'striezel': 'de'}},
        ['E-testver', 'E-kronika'], R('Lucia (Visit Sweden, Linköpingi Egyetem)', 'Tió de Nadal (Barcelona város)', 'Presepe, San Gregorio Armeno'),
        ['Minden országhoz két kártya tartozik. Két szokás is december 8-án kezdődik: az egyik Katalóniában, a másik Olaszországban.',
         'Lucia és a sáfrányos kalács svéd; a fatuskó és a torró katalán; a nápolyi betlehemes utca olasz; az adventi naptár és az 1434-es vásár német.'],
        'Svédország: Lucia-felvonulás december 13-án és a sáfrányos lussekatt. Katalónia: a Tió de Nadal, amelyet december 8-tól „etetnek”, és a torró a dalában. Olaszország: Nápoly betlehemes utcája (San Gregorio Armeno) és a december 8-i fa- és betlehemállítás. Németország: az első sorozatban nyomtatott adventi naptár (München, 1908) és a drezdai Striezelmarkt (1434).',
        'Olvasd el újra a testvérvárosok sátrának leírását!',
        'Melyik bizonyítékkal igazolod a besorolást?', 'A testvérvárosok sátra vagy a vásár krónikája kell.', scene=V))
    P.append(pz('K12', 'classify', 'Vásári legendák', 'A vásári füzetbe nyolc „érdekesség” került. Döntsd el mindegyikről: igazolt tény, vagy legenda, tévhit?', 'Forráskritika',
        ['E-kutatas'], ['K8', 'K10'],
        {'items': [C('drezda', 'Drezdában 1434-ben a szász választófejedelem engedélyezte a karácsony előtti vásárt.'),
                   C('becs', 'Bécsben már 1296-ban karácsonyi vásárt tartottak.'),
                   C('nurnberg', 'A nürnbergi vásár bizonyítottan 1628 óta létezik.'),
                   C('strasbourg', 'Strasbourg Christkindelsmärikje 1570-ben jött létre.'),
                   C('butter', 'Az 1491-es pápai „Butterbrief” megtiltotta, hogy vajat tegyenek a stollenbe.'),
                   C('stollen', 'A stollen első írásos említése egy 1474-es kórházi számla.'),
                   C('lucia', 'December 13. a régi Julián-naptár szerint az év leghosszabb éjszakája volt.'),
                   C('tio', 'A katalán Tió vízkeresztkor, január 6-án hozza az édességet.')],
         'categories': [C('teny', 'Igazolt tény'), C('legenda', 'Legenda vagy tévhit')],
         'solution': {'drezda': 'teny', 'becs': 'legenda', 'nurnberg': 'legenda', 'strasbourg': 'teny', 'butter': 'legenda', 'stollen': 'teny', 'lucia': 'teny', 'tio': 'legenda'}},
        ['E-kutatas', 'E-kronika', 'E-sutode', 'E-testver', 'E-nepszokas'], R('Bécs város: a karácsonyi vásár története', 'Nürnberg város sajtóközleménye, 2025. október 23.', 'Dresdner Christstollen (Európai Bizottság, OFJ)'),
        ['Négy állítás tény, négy tévhit. Klára jegyzete két régi évszámot is kiigazít.',
         'Bécsben 1296-ban nem karácsonyi vásár volt; a nürnbergi doboz 1678-as; a Butterbrief engedélyezte a vajat; a Tió szenteste „hoz”.'],
        'Igazolt tény: Drezda 1434, Strasbourg 1570, a stollen 1474-es kórházi számlája és az, hogy december 13. a Julián-naptár szerint a leghosszabb éjszaka volt. Tévhit: Bécs városa szerint az 1296-os vásárok nem karácsonyi vásárok voltak; a nürnbergi doboz felirata a 2025-ös kutatás szerint 1678-as, nem 1628-as; a Butterbrief engedélyezte, nem tiltotta a vajat; a Tió szenteste, nem vízkeresztkor „hozza” az édességet.',
        'Vesd össze az állításokat Klára jegyzetével, a krónikával és a standok kártyáival – figyelj az évszámokra!',
        'Melyik bizonyítékkal igazolod a döntéseidet?', 'Klára jegyzete vagy egy olyan felirat kell, amely valamelyik állítást igazolja vagy cáfolja (krónika, sütöde, testvérvárosok sátra, néprajzi tablók).', scene=V))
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
    'id': 'tempus-karacsony-plusz', 'version': '0.1.0', 'title': 'TEMPUS',
    'subtitle': 'Karácsonyi különkiadás – a kiállítás és az adventi vásár (bővített változat)',
    'briefing': {'speaker': 'Éva, a kiállítás kurátora', 'portrait': 'assets/portraits/eva.svg', 'lines': [
        'Jó estét! Örülök, hogy segít: holnap nyílik „A karácsony története” kiállításunk, de baj van.',
        'Valaki leszedte a képek feliratait, összekeverte az idővonalat, és a katalógusba is becsempészett egy hamis állítást.',
        'A teremben minden ott van, amire szüksége lehet: tablók, tárlók, vitrinek, a vándortérkép és az ajándékhozók tablója. Beszéljen Mártonnal, Lilivel és Horváth tanár úrral is!',
        'Ha a teremmel végzett, menjen ki a múzeum előtti adventi vásárra: a vásári füzetünkbe is hibák csúsztak. Klára, a szervező, mindenben segít.',
        'Minden döntését bizonyítékkal támassza alá. Tizenkét feladvány és egy záró ügy vár – nagyjából 60–80 perc. Boldog karácsonyt!']},
    'sources': [
        {'id': 's-forras', 'title': 'Ellenőrzött források: Britannica; Victoria and Albert Museum; UNESCO Ausztria (Csendes éj); National Army Museum; Imperial War Museum; The Coca-Cola Company történeti oldala; Bálint Sándor: Ünnepi kalendárium (MEK); Lukács László: A karácsonyfa elterjedése (Agria 42, 2006); evangelisch.de (Wichern adventi koszorúja); Dresden, Strasbourg, Nürnberg és Bécs városának honlapja; Európai Bizottság (Dresdner Christstollen OFJ); Oberlausitz turisztikai oldala (Pulsnitz); Hungarikumok Gyűjteménye (pozsonyi kifli); Magyar Néprajzi Lexikon (MEK); Visit Sweden, Linköpingi Egyetem (Lucia); Barcelona városa (Tió de Nadal)',
         'rights': 'A tények saját szavakkal összefoglalva, oktatási célra.', 'note': PHOTO_CREDITS},
        {'id': 's-terkep', 'title': 'Vaktérkép: Natural Earth 1:50 m országhatárai (közkincs), saját szerkesztés', 'rights': 'Natural Earth – közkincs.'},
        {'id': 's-jatek', 'title': 'Játékbeli rekonstrukció', 'rights': 'A játék saját, fiktív szövege; nem valódi dokumentum.',
         'note': 'A szereplők és a fiktív jelölésű iratok (leltár, jegyzetek, újságkivágás) kitaláltak, de az ellenőrzött források tényeit foglalják össze.'}]}

json.dump(campaign, open(os.path.join(ROOT, 'content/campaign.json'), 'w'), ensure_ascii=False, indent=2)
write('content/karacsony/karacsony.json', {'chapter': chapter, 'scenes': scenes, 'witnesses': witnesses, 'evidence': evidence, 'puzzles': puzzles()})
print('tartalom kész')
