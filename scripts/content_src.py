"""TEMPUS – Közép-Dunántúl: A hamis kalauz – a tartalom forrása (turisztikai nyomozós feladat, 13. évfolyam).
A játék a content/*.json fájlokat olvassa; ezeket ez a szkript állítja elő:
    python3 scripts/content_src.py && node scripts/make_maps.mjs
Forrás: „7. Közép-Dunántúl régió” – tankönyvi fejezet képekkel (a tanár saját anyaga), különösen a 7.1–7.4. táblázat,
a „Jó tudni”, az „Érdekesség” és a „Szakmai párbeszéd” keretes részek. A tankönyvi tartalmat saját szavakkal foglaljuk
össze. A szereplők és a „fiktív” jelölésű iratok kitaláltak, de a fejezet tényeihez igazodnak.
A fotók a fejezet képei (Wikimedia Commons, szabad licenc), átméretezve; a szerzők listája a forrásoknál szerepel."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), '..')
TK = lambda *parts: [{'book': 'TK', 'page': p} for p in parts]

def C(i, t, img=None):
    c = {'id': i, 'text': t}
    if img: c['image'] = f'assets/photos/{img}.jpg'
    return c
def hs(i, x, y, label, **action): return {'id': i, 'x': x, 'y': y, 'label': label, 'action': action}
def wit(i, name, role, portrait, lines, gives=None):
    w = {'id': i, 'name': name, 'role': role, 'portrait': f'assets/portraits/{portrait}.svg', 'fictional': True, 'lines': lines}
    if gives: w['givesEvidence'] = gives
    return w
def ev(i, title, short, text, fictional=False, refs=None):
    e = {'id': i, 'title': title, 'short': short, 'text': text, 'sourceId': 's-jatek' if fictional else 's-tk', 'fictional': fictional}
    if refs: e['textbookRefs'] = refs
    return e
def pz(i, typ, title, prompt, topic, req_ev, req_pz, body, accepted, refs, hints, expl, wrong, ev_prompt, ev_wrong, count=None, must=None):
    p = {'id': i, 'sceneId': 'iroda', 'type': typ, 'title': title, 'prompt': prompt, 'topic': topic,
         'requiresEvidence': req_ev, 'requiresPuzzles': req_pz, **body, 'wrongFeedback': wrong,
         'evidencePrompt': ev_prompt, 'evidenceAccepted': accepted, 'evidenceWrongFeedback': ev_wrong,
         'hints': hints, 'explanation': expl, 'textbookRefs': refs}
    if count: p['evidenceCount'] = count
    if must: p['evidenceMustInclude'] = must
    return p

PUZZLE_IDS = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6']

chapter = {
    'id': 'regio', 'title': 'A hamis kalauz', 'eraLabel': 'Közép-Dunántúl', 'seal': 'KDT',
    'gateText': 'Fejér, Veszprém és Komárom-Esztergom megye látnivalói, termékei és rendezvényei',
    'startSceneId': 'iroda',
    'finalCase': {
        'id': 'ZARO-KALAUZ', 'title': 'A hamis bejegyzés',
        'prompt': 'A nyomdába készülő kalauz öt bejegyzéséből egy hamis. Melyik?',
        'statements': [
            C('a', 'Székesfehérvár a királyok városa: a középkori magyar királyok többségét itt koronázták, sokukat itt is temették el.'),
            C('b', 'A herendi porcelánmanufaktúrát 1826-ban alapították; Viktória királynő az 1867-es párizsi világkiállításon aranyérmet nyert mintából rendelt étkészletet.'),
            C('c', 'A tatai vár több mint 600 éves vízivár az Öreg-tó partján; télen vadludak ezrei pihennek a tavon.'),
            C('d', 'A vértesszőlősi előember-telepen találták meg Samu, a mintegy 300 ezer éves előember nyakszirtcsontját.'),
            C('e', 'A Bory-várat Bory Jenő szobrász-építész 1923-tól haláláig, 1959-ig építette, tervrajz nélkül.')],
        'falseStatementId': 'b',
        'evidencePrompt': 'Válassz ki pontosan két bizonyítékot, amely cáfolja a hamis bejegyzést!',
        'evidenceCount': 2, 'evidenceMustInclude': ['E-herend'], 'evidenceAlsoRelevant': ['E-parbeszed', 'E-veszprem'],
        'wrongFeedback': 'Ezt a bejegyzést az iroda anyagai alátámasztják. Keresd azt, amelyik ellentmond valamelyik iratnak.',
        'evidenceWrongFeedback': 'A herendi szórólap kell, mellé pedig egy olyan irat, amely ugyanazt a világkiállítást említi.',
        'hints': ['Nézd meg alaposan az évszámokat és a helyszíneket: melyik bejegyzésben szerepel világkiállítás?',
                  'A szórólap és az idegenvezető jegyzete szerint a herendi minta 1851-ben, Londonban nyert aranyérmet.'],
        'explanation': 'A herendi porcelánmanufaktúrát 1826-ban Stingl Vince alapította, később Fischer Mór vezette. A gyár hírnevét az 1851-es londoni világkiállítás alapozta meg: a kínai ihletésű, pillangókkal és virágzó ágakkal díszített minta aranyérmet nyert, és Viktória királynő ebből rendelt étkészletet windsori kastélyába – ezért nevezik Viktória-mintának. A párizsi 1867-es évszám hamis.',
        'correctedRecord': 'A herendi porcelánmanufaktúrát 1826-ban alapították; Viktória királynő az 1851-es londoni világkiállításon aranyérmet nyert mintából rendelt étkészletet windsori kastélyába (Viktória-minta).',
        'textbookRefs': TK('7.3. táblázat (Herend)', 'Szakmai párbeszéd (Herend)')
    }
}

scenes = [
    {'id': 'iroda', 'chapterId': 'regio', 'title': 'A székesfehérvári Tourinform-iroda', 'eraLabel': 'Székesfehérvár, napjainkban', 'era': 'talpra',
     'image': 'assets/scenes/iroda.svg',
     'imageAlt': 'Illusztráció a Tourinform-iroda belsejéről: középen falitérkép, balra rendezvénynaptár és prospektusállvány, jobbra könyvespolc és termékvitrin, elöl a pult és három szereplő.',
     'intro': 'Holnap nyomdába megy az új Közép-Dunántúl kalauz, de valaki hibás adatokat csempészett bele. Az iroda falán, polcain és a pulton minden ott van, amivel ellenőrizheted. Beszélj a kollégákkal és a betérő turistával is!',
     'requires': [],
     'hotspots': [
         hs('h-reka', 22, 64, 'Szabó Réka, a kalauz fotósa', type='witness', witnessId='w-reka'),
         hs('h-bence', 50, 64, 'Molnár Bence, idegenvezető', type='witness', witnessId='w-bence'),
         hs('h-clara', 78, 64, 'Clara Hoffmann, német turista', type='witness', witnessId='w-clara'),
         hs('h-terkep', 50, 22, 'Falitérkép', type='evidence', evidenceId='E-terkep',
            description='A régió nagy falitérképe: a három megye, a megyeszékhelyek, a hegységek és a tavak.'),
         hs('h-naptar', 22, 20, 'Rendezvénynaptár a faliújságon', type='evidence', evidenceId='E-rendezvenyek',
            description='A faliújságra tűzött lapok a régió nagy rendezvényeit mutatják be.'),
         hs('h-polc', 78, 20, 'Könyvespolc', type='evidence', evidenceId='E-tortenet',
            description='A polcon helytörténeti kötetek; egy könyvjelző a két „királyi” városról szóló résznél.'),
         hs('h-allvany', 9, 50, 'Prospektusállvány', type='evidence', evidenceId='E-fejer',
            description='A legfelső polcon a Fejér megyei látnivalók összefoglaló füzete.'),
         hs('h-mappa', 36, 52, 'Kék mappa a pulton', type='evidence', evidenceId='E-veszprem',
            description='A mappában a Veszprém megyei látnivalók táblázata, a kalauz kéziratából kinyomtatva.'),
         hs('h-laptop', 64, 52, 'Laptop a pulton', type='evidence', evidenceId='E-komarom',
            description='A laptopon nyitva a Komárom-Esztergom megyei fejezet kézirata.'),
         hs('h-vitrin', 92, 48, 'Termékvitrin', type='evidence', evidenceId='E-termekek',
            description='A vitrinben a régió termékei: borok, herendi porcelán, kékfestő anyag – mindegyik mellett kis ismertető kártya.')]},
    {'id': 'korrektura', 'chapterId': 'regio', 'title': 'Korrektúra – a kalauz végső ellenőrzése', 'eraLabel': 'Székesfehérvár, a nyomdai leadás előtt', 'era': 'jobbra',
     'image': 'assets/scenes/korrektura.svg',
     'imageAlt': 'Illusztráció a korrektúrateremről: hosszú asztalon a kalauz kinyomtatott oldalai, piros pecsét és nagyító.',
     'intro': 'Minden feladványt megoldottál. Az asztalon ott a kalauz öt kiemelt bejegyzése: egy közülük hamis. Itt zárhatod le az ügyet.',
     'requires': PUZZLE_IDS, 'closesChapter': True, 'hotspots': []}
]

witnesses = [
    wit('w-reka', 'Szabó Réka', 'fotós, a kalauz képszerkesztője', 'reka', [
        'Én fényképeztem a kalauzt. A képek megvannak, de a feliratokat valaki összekeverte – most nem tudom, melyik fotó hol készült.',
        'Néhány támpont: a Bory-vár tornyos, szobrokkal teli „szobor-vár”, Gorsiumban római kori romok és oszlopok állnak, Sümeg vára sziklacsúcson áll.',
        'A zirci apátság barokk templomhomlokzat, a tatai vár a tó partján áll, Tatabányán pedig egy hatalmas bronz madárszobor magasodik a Kő-hegy peremén.',
        'Itt a fotóarchívum listája a helyszínek leírásával. Segíts párosítani!'], gives='E-fotoarchivum'),
    wit('w-bence', 'Molnár Bence', 'idegenvezető', 'bence', [
        'Székesfehérvárt a királyok városának hívják: a középkori királyok többségét itt koronázták, sokukat itt is temették el.',
        'Veszprém a királynék városa: a veszprémi püspökök koronázták meg a királynékat, és a hagyomány Gizella királynéhoz köti a püspökséget.',
        'Herendre minden csoporttal elmegyek. Felírtam magamnak, mit mondok ott a világkiállításról – tessék, nézd meg a jegyzetemet!'], gives='E-parbeszed'),
    wit('w-clara', 'Clara Hoffmann', 'német turista, családjával utazik', 'clara', [
        'Guten Tag! A családommal egy hétig maradunk a régióban, és rendezvényekre is szeretnénk eljutni.',
        'Tegnap Herenden jártunk, a manufaktúrában. A pillangós mintájú porcelán gyönyörű volt! Hoztam onnan egy szórólapot.',
        'A szórólapon a gyár története is benne van. Odaadom, nekem már megvan a katalógus.'], gives='E-herend'),
]

evidence = [
    ev('E-terkep', 'A régió falitérképe', 'Megyék, megyeszékhelyek, tájak',
       'Közép-Dunántúl három megyéje: Fejér (székhelye Székesfehérvár), Komárom-Esztergom (székhelye Tatabánya) és Veszprém (székhelye Veszprém). '
       'A Bakony a régió nyugati részén, Veszprém megyében húzódik; Zirc a Bakony szívében, Veszprémtől északra fekszik. Pápa a Bakony nyugati előterében, a Kisalföld peremén van. '
       'Komárom a Duna partján, a régió északi határán, Tatabánya a Vértes és a Gerecse között, az M1-es autópálya mentén. Székesfehérvár a Velencei-tótól nyugatra, az M7-es mellett; Dunaújváros a Duna partján, a régió keleti szélén.',
       refs=TK('7.1. ábra', '7.1–7.4. fejezetrész')),
    ev('E-fotoarchivum', 'A kalauz fotóarchívuma', 'A fotók helyszínei leírással (felirat nélkül)',
       'Réka listája a helyszínekről: Bory-vár – tervrajz nélkül épült, tornyos, szobrokkal díszített „szobor-vár” Székesfehérváron. Gorsium – római kori város romjai Tácon (fórum, utca, oszlopok). '
       'Sümeg vára – a város fölé magasodó sziklacsúcson álló vár. Zirc – a ciszterci apátság barokk temploma. Tatai vár – vízivár az Öreg-tó partján. Turul-emlékmű – bronz madárszobor Tatabányán, a Kő-hegy peremén.',
       fictional=True, refs=TK('7.6., 7.7., 7.13., 7.17., 7.20., 7.22. ábra')),
    ev('E-fejer', 'Fejér megye látnivalói', 'A 7.2. táblázat összefoglalója',
       'Székesfehérvár: Nemzeti Emlékhely (a koronázó bazilika romjai), Országalma, barokk belváros, Bory-vár. Tác: Gorsium–Herculia római kori romjai. '
       'Velencei-tó: Agárd, Gárdony, Velence üdülőövezete; Pákozd – az 1848-as csata emlékhelye. Martonvásár: Brunszvik-kastély, Beethoven-emlékmúzeum. Mór: Móri borvidék (ezerjó), Csókakő vára. Alcsútdoboz: arborétum.',
       refs=TK('7.2. táblázat')),
    ev('E-veszprem', 'Veszprém megye látnivalói', 'A 7.3. táblázat összefoglalója',
       'Veszprém: Várnegyed a Szent Mihály-székesegyházzal és a Gizella-kápolnával. Sümeg: a sziklacsúcson álló vár. Somló: bazalt tanúhegy, a Somlói borvidék (juhfark). '
       'Pápa: Esterházy-kastély, Kékfestő Múzeum. Magyarpolány: tornácos házak, passiójáték. Herend: porcelánmanufaktúra (1826; az 1851-es londoni világkiállításon aranyérmet nyert a Viktória-minta). '
       'Zirc: ciszterci apátság. Bakonybél: Szent Mauríciusz-monostor, Pannon Csillagda.',
       refs=TK('7.3. táblázat')),
    ev('E-komarom', 'Komárom-Esztergom megye látnivalói', 'A 7.4. táblázat összefoglalója',
       'Tata: több mint 600 éves vízivár az Öreg-tó partján; télen vadludak ezrei pihennek a tavon. Komárom: Monostori Erőd, a Habsburg Birodalom erődrendszerének része; Brigetio római légióstábora Szőnyben. '
       'Tatabánya: Turul-emlékmű (Donáth Gyula, 1907), Szelim-lyuk. Vértesszőlős: előember-telep – itt találták meg Samu, a mintegy 300 ezer éves előember nyakszirtcsontját. Majk: kamalduli remeteség.',
       refs=TK('7.4. táblázat')),
    ev('E-termekek', 'A termékvitrin ismertető kártyái', 'Borvidékek és helyi hagyományok',
       'Móri borvidék – jelképe az ezerjó. Somlói borvidék – a bazalt tanúhegy lejtőin, jellegzetes fajtája a juhfark. Herend – világhírű porcelán. Pápa – kékfestés, működő kékfestő műhely. '
       'Magyarpolány – nemzetközileg ismert passiójáték a Kálvária-dombon. Bakonybél – a Pannon Csillagda, a csillagturizmus központja (a Bakony fényszennyezése csekély).',
       refs=TK('A régió turisztikai termékei', '7.3. táblázat')),
    ev('E-rendezvenyek', 'A rendezvénynaptár', 'A 7.1. táblázat rendezvényei időponttal',
       'Floralia, Tác – tavasszal, a Gorsium Régészeti Parkban. Tatai Patara Történelmi Fesztivál – nyár elején, júniusban. Királyi Napok, Székesfehérvár – augusztusban, Szent István ünnepe körül. '
       'Móri Bornapok – ősszel, októberben. Tatai Vadlúd Sokadalom – novemberben, az Öreg-tavon telelő vadludak tiszteletére. (Az időpontok évenként változhatnak.)',
       refs=TK('7.1. táblázat')),
    ev('E-tortenet', 'Helytörténeti kötet: a két „királyi” város', 'Királyok városa és királynék városa',
       'Székesfehérvár a királyok városa: koronázó- és temetkezőhely, a középkori királyok többségét itt koronázták. Veszprém a királynék városa: püspöksége Szent István idejében jött létre, '
       'a veszprémi püspökök koronázták meg a magyar királynékat; a Várnegyed a Szent Mihály-székesegyházzal és a Gizella-kápolnával áll. 2023-ban Veszprém a Balaton-felvidékkel együtt Európa Kulturális Fővárosa volt.',
       refs=TK('Jó tudni (7.1. és 7.3.)', '7.3. táblázat')),
    ev('E-herend', 'Szórólap a herendi manufaktúrából', 'A gyár rövid története',
       'Herendi Porcelánmanufaktúra – alapítva 1826-ban (Stingl Vince), később Fischer Mór vezette. Az 1851-es londoni világkiállításon aranyérmet nyert a kínai ihletésű, pillangós-virágos minta; '
       'Viktória királynő ebből rendelt étkészletet windsori kastélyába – ez a Viktória-minta. A látogatók a gyártást is megnézhetik; a Porcelánmúzeum 1964 óta működik.',
       fictional=True, refs=TK('7.3. táblázat (Herend)')),
    ev('E-parbeszed', 'Bence idegenvezetői jegyzete', 'Mit mondok Herenden?',
       'Herend: megismerjük a porcelánkészítés folyamatát, megnézzük a Porcelánmúzeumot. Alapítás: 1826. A hírnevet az 1851-es londoni világkiállítás hozta: a pillangókkal és virágzó ágakkal díszített minta aranyérmet nyert, '
       'Viktória királynő ebből rendelt étkészletet a windsori kastélyba.',
       fictional=True, refs=TK('Szakmai párbeszéd (Herend)')),
]

def puzzles():
    P = []
    P.append(pz('K1', 'map', 'Hol van a térképen?', 'A kalauz térképéről lemaradtak a helynevek. Keresd meg a településeket a vaktérképen! (Több pont van, mint helynév.)', 'Topográfia',
        ['E-terkep'], [],
        {'map': 'assets/maps/kozepdunantul.svg', 'mapId': 'kozepdunantul',
         'markers': [
             {'id': 'p1', 'label': '1', 'lon': 17.91, 'lat': 47.093}, {'id': 'p2', 'label': '2', 'lon': 18.20, 'lat': 47.373},
             {'id': 'p3', 'label': '3', 'lon': 18.41, 'lat': 47.19}, {'id': 'p4', 'label': '4', 'lon': 17.28, 'lat': 46.98},
             {'id': 'p5', 'label': '5', 'lon': 18.12, 'lat': 47.74}, {'id': 'p6', 'label': '6', 'lon': 18.94, 'lat': 46.96},
             {'id': 'p7', 'label': '7', 'lon': 17.47, 'lat': 47.33}, {'id': 'p8', 'label': '8', 'lon': 18.40, 'lat': 47.585},
             {'id': 'p9', 'label': '9', 'lon': 17.87, 'lat': 47.26}],
         'items': [C('fehervar', 'Székesfehérvár'), C('veszprem', 'Veszprém'), C('tatabanya', 'Tatabánya'), C('papa', 'Pápa'), C('komarom', 'Komárom'), C('zirc', 'Zirc')],
         'solution': {'fehervar': 'p3', 'veszprem': 'p1', 'tatabanya': 'p8', 'papa': 'p7', 'komarom': 'p5', 'zirc': 'p9'}},
        ['E-terkep'], TK('7.1. ábra', '1. feladat'),
        ['Komárom a Duna partján, a régió északi határán fekszik; Tatabánya tőle délkeletre, a hegyek között.',
         'Zirc Veszprémtől északra, a Bakony belsejében van; Pápa a régió nyugati szélén. Székesfehérvár a Velencei-tótól nyugatra.'],
        'Székesfehérvár (3) a Velencei-tótól nyugatra, Veszprém (1) a Bakony déli peremén, Zirc (9) tőle északra, a Bakony szívében; Pápa (7) a régió nyugati szélén, Komárom (5) a Duna partján, Tatabánya (8) a Vértes és a Gerecse között. Az elterelő pontok: Mór (2), Sümeg (4) és Dunaújváros (6).',
        'Vesd össze a pontokat a falitérkép leírásával!',
        'Melyik bizonyíték alapján azonosítottad a településeket?', 'A falitérkép kell.'))
    P.append(pz('K2', 'match', 'Melyik fotó, melyik helyszín?', 'Réka fotóiról lekerültek a feliratok. Párosítsd a fotókat a helyszínekkel! (Két helyszínnév felesleges.)', 'Képfelismerés',
        ['E-fotoarchivum'], [],
        {'left': [C('f1', '1. fotó', 'bory'), C('f2', '2. fotó', 'gorsium'), C('f3', '3. fotó', 'sumeg'),
                  C('f4', '4. fotó', 'zirc'), C('f5', '5. fotó', 'tata'), C('f6', '6. fotó', 'turul')],
         'right': [C('r-bory', 'Bory-vár, Székesfehérvár'), C('r-gorsium', 'Gorsium, Tác'), C('r-sumeg', 'Sümegi vár'),
                   C('r-zirc', 'Ciszterci apátság, Zirc'), C('r-tata', 'Tatai vár'), C('r-turul', 'Turul-emlékmű, Tatabánya'),
                   C('r-papa', 'Esterházy-kastély, Pápa'), C('r-monostor', 'Monostori Erőd, Komárom')],
         'solution': {'f1': 'r-bory', 'f2': 'r-gorsium', 'f3': 'r-sumeg', 'f4': 'r-zirc', 'f5': 'r-tata', 'f6': 'r-turul'}},
        ['E-fotoarchivum', 'E-fejer', 'E-veszprem', 'E-komarom'], TK('7.6., 7.7., 7.13., 7.17., 7.20., 7.22. ábra'),
        ['Keresd a feltűnő jegyeket: római romok, sziklacsúcs, tó, bronz madár, tornyos „szobor-vár”, barokk templomhomlokzat.',
         'A vízparti vár Tatán áll, a madárszobor Tatabányán; a barokk kéttornyú templom Zircen van.'],
        'A Bory-vár (1) tornyos, szobrokkal díszített „szobor-vár”; Gorsium (2) római kori romváros Tácon; Sümeg vára (3) sziklacsúcson áll; a zirci ciszterci apátság (4) barokk templom; a tatai vár (5) vízivár az Öreg-tó partján; a Turul-emlékmű (6) bronz madárszobor Tatabányán. A pápai kastély és a komáromi erőd felesleges volt.',
        'Nézd meg újra Réka listáját és a fotókon a jellegzetes részleteket!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'Réka fotóarchívuma vagy valamelyik megye látnivaló-táblázata kell.'))
    P.append(pz('K3', 'classify', 'Melyik megyében van?', 'A kalauz megyénként mutatja be a látnivalókat. Sorold be őket a megfelelő megyébe!', 'Megyék és látnivalók',
        ['E-fejer'], ['K1'],
        {'items': [C('gorsium', 'Gorsium–Herculia romjai'), C('marton', 'Brunszvik-kastély, Martonvásár'), C('csokako', 'Csókakő vára'),
                   C('herend', 'Herendi Porcelánmanufaktúra'), C('somlo', 'Somló-hegy'), C('bakonybel', 'Szent Mauríciusz-monostor, Bakonybél'),
                   C('monostor', 'Monostori Erőd'), C('majk', 'Kamalduli remeteség, Majk')],
         'categories': [C('fejer', 'Fejér megye'), C('veszprem', 'Veszprém megye'), C('komarom', 'Komárom-Esztergom megye')],
         'solution': {'gorsium': 'fejer', 'marton': 'fejer', 'csokako': 'fejer', 'herend': 'veszprem', 'somlo': 'veszprem', 'bakonybel': 'veszprem', 'monostor': 'komarom', 'majk': 'komarom'}},
        ['E-fejer', 'E-veszprem', 'E-komarom'], TK('7.2. táblázat', '7.3. táblázat', '7.4. táblázat'),
        ['A Bakonyhoz kötődő helyek Veszprém megyében vannak; a Duna-parti erőd és a Vértes északi oldala Komárom-Esztergom megye.',
         'Csókakő a Vértes nyugati oldalán, Mór közelében áll – ez még Fejér megye; Majk Oroszlány mellett, Komárom-Esztergom megyében van.'],
        'Fejér megye: Gorsium (Tác), a martonvásári Brunszvik-kastély és Csókakő vára. Veszprém megye: Herend, a Somló és Bakonybél. Komárom-Esztergom megye: a komáromi Monostori Erőd és a majki kamalduli remeteség.',
        'Vesd össze a besorolást a megyei látnivaló-táblázatokkal!',
        'Melyik bizonyítékkal igazolod a besorolást?', 'Valamelyik megye látnivaló-táblázata kell.'))
    P.append(pz('K4', 'match', 'Mi a híre?', 'Clara azt kérdezi, mi a jellegzetessége az egyes településeknek. Párosítsd a településeket a hozzájuk tartozó termékkel, hagyománnyal! (Egy leírás felesleges.)', 'Turisztikai termékek',
        ['E-termekek'], [],
        {'left': [C('mor', 'Mór'), C('somlo', 'Somló'), C('herend', 'Herend'), C('papa', 'Pápa'), C('polany', 'Magyarpolány'), C('bakonybel', 'Bakonybél')],
         'right': [C('r-ezerjo', 'Borvidék, amelynek jelképe az ezerjó'), C('r-juhfark', 'Bazalt tanúhegy borvidéke, jellegzetes fajtája a juhfark'),
                   C('r-porcelan', 'Világhírű porcelánmanufaktúra'), C('r-kekfesto', 'Kékfestő múzeum és működő műhely'),
                   C('r-passio', 'Nemzetközileg ismert passiójáték a Kálvária-dombon'), C('r-csillag', 'Csillagvizsgáló, a csillagturizmus központja'),
                   C('r-travertino', 'Fehér édesvízi mészkő (travertínó) kőbányái')],
         'solution': {'mor': 'r-ezerjo', 'somlo': 'r-juhfark', 'herend': 'r-porcelan', 'papa': 'r-kekfesto', 'polany': 'r-passio', 'bakonybel': 'r-csillag'}},
        ['E-termekek', 'E-veszprem'], TK('A régió turisztikai termékei', '7.2. és 7.3. táblázat'),
        ['A két borvidék közül az egyik vulkáni tanúhegyen van – ott a juhfark a jellegzetes fajta.',
         'Bakonybélben a sötét égbolt a vonzerő; a kékfestés Pápához kötődik. A travertínó Süttőhöz tartozik, nem szerepel a települések között.'],
        'Mór – Móri borvidék (ezerjó); Somló – bazalt tanúhegy, juhfark; Herend – porcelán; Pápa – kékfestés; Magyarpolány – passiójáték; Bakonybél – Pannon Csillagda, csillagturizmus. A travertínó a süttői kőbányákhoz tartozik.',
        'Olvasd el újra a vitrin ismertető kártyáit!',
        'Melyik bizonyítékkal igazolod a párosítást?', 'A termékvitrin kártyái vagy a Veszprém megyei táblázat kell.'))
    P.append(pz('K5', 'order', 'A rendezvénynaptár', 'Clara családja egész évben járná a régió rendezvényeit. Állítsd a rendezvényeket naptári sorrendbe, az év elejétől!', 'Rendezvényturizmus',
        ['E-rendezvenyek'], [],
        {'items': [C('floralia', 'Floralia, Tác'), C('patara', 'Tatai Patara Történelmi Fesztivál'), C('kiralyi', 'Királyi Napok, Székesfehérvár'),
                   C('bornap', 'Móri Bornapok'), C('vadlud', 'Tatai Vadlúd Sokadalom')],
         'solution': ['floralia', 'patara', 'kiralyi', 'bornap', 'vadlud'], 'orderLabel': 'naptári sorrend'},
        ['E-rendezvenyek'], TK('7.1. táblázat'),
        ['Tavasz – június – augusztus – október – november: ehhez rendeld a rendezvényeket!',
         'A Királyi Napok Szent István ünnepéhez kötődik; a vadludak télen pihennek a tatai Öreg-tavon.'],
        'Floralia (tavasszal, Gorsium) – Tatai Patara (június) – Királyi Napok (augusztus, Szent István ünnepe körül) – Móri Bornapok (október) – Tatai Vadlúd Sokadalom (november). Az időpontok évenként változhatnak, ezért a kalauz csak a hónapot vagy az évszakot közli.',
        'Vesd össze a sorrendet a faliújság lapjaival!',
        'Melyik bizonyíték alapján állítottad fel a sorrendet?', 'A rendezvénynaptár kell.'))
    P.append(pz('K6', 'choice', 'A királynék városa', 'Clara a „királynék városában” szeretne fotózni. Melyik kép készült ott?', 'Királyi városok',
        ['E-tortenet'], ['K2'],
        {'choices': [C('veszprem', 'A kép', 'veszprem'), C('emlekhely', 'B kép', 'emlekhely'), C('papa', 'C kép', 'papa'), C('monostor', 'D kép', 'monostor')],
         'solution': 'veszprem'},
        ['E-tortenet', 'E-veszprem'], TK('Jó tudni (7.1. és 7.3.)', '7.3. táblázat'),
        ['A királynék városa nem azonos a királyok városával: a királynékat egy püspökség főpapjai koronázták.',
         'A királynék városa Veszprém: keresd a Várnegyed templomát! A romkert Székesfehérváron, a királyok városában van.'],
        'A királynék városa Veszprém: a veszprémi püspökök koronázták meg a magyar királynékat, és a hagyomány Gizella királynéhoz köti a püspökség létrejöttét. Az A kép a Várnegyedet mutatja a Szent Mihály-székesegyházzal. A B kép a székesfehérvári Nemzeti Emlékhely, vagyis a koronázó bazilika romkertje – az a királyok városában van. A C kép a pápai Esterházy-kastély, a D kép a komáromi Monostori Erőd.',
        'Nézd meg újra a helytörténeti kötetet: melyik város a királyoké, és melyik a királynéké?',
        'Melyik bizonyítékkal igazolod a döntést?', 'A helytörténeti kötet vagy a Veszprém megyei táblázat kell.'))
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

PHOTO_CREDITS = ('Fotók (Wikimedia Commons, átméretezve és körbevágva): Bory-vár – Oliv0, Élisabeth Clary, CC BY-SA 3.0; Gorsium – Sunion, CC BY-SA 3.0; '
                 'Sümegi vár – Erdész Károly, CC BY-SA 3.0; Zirci apátság – Random photos 2000, CC0; Tatai vár – EtelkaCsilla, CC BY-SA 3.0; '
                 'Turul-emlékmű – Pasztilla aka Attila Terbócs, CC BY-SA 4.0; Veszprém, Szent Mihály-székesegyház – SNRTZ, CC BY-SA 4.0; '
                 'Nemzeti Emlékhely, Székesfehérvár – Globetrotter19, CC BY-SA 3.0; Pápa, Esterházy-kastély – Pasztilla aka Attila Terbócs, CC BY-SA 4.0; '
                 'Monostori Erőd – Szalay3, CC BY-SA 4.0.')

campaign = {
    'id': 'tempus-kozepdunantul', 'version': '0.1.0', 'title': 'TEMPUS',
    'subtitle': 'Közép-Dunántúl – a hamis kalauz (turisztikai nyomozás)',
    'briefing': {'speaker': 'Anna, a Tourinform-iroda vezetője', 'portrait': 'assets/portraits/anna.svg', 'lines': [
        'Szia, gyakornok! Jó, hogy itt vagy: holnap nyomdába megy az új Közép-Dunántúl kalauz, de valaki hibás adatokat csempészett bele.',
        'A térképről lemaradtak a nevek, a fotók feliratai összekeveredtek, és a szövegben is van egy hamis bejegyzés. Neked kell rendbe tenned.',
        'Minden, amire szükséged lehet, itt van az irodában: a falitérkép, a rendezvénynaptár, a könyvespolc, a prospektusok és a vitrin. Beszélj Rékával, Bencével és Clarával is!',
        'Minden döntésedet bizonyítékkal támaszd alá. Hat feladvány és egy záró ügy vár – nagyjából egy tanóra alatt végezhetsz.']},
    'sources': [
        {'id': 's-tk', 'title': '„7. Közép-Dunántúl régió” – tankönyvi fejezet (a 13. évfolyamos turisztikai tananyag része), 7.1–7.4. táblázat és keretes részek',
         'rights': 'A fejezet tartalma saját szavakkal összefoglalva, oktatási célra.', 'note': PHOTO_CREDITS},
        {'id': 's-osm', 'title': 'Vaktérkép: Natural Earth 1:10 m (közkincs) megyehatár-, tó- és folyóadatai alapján, saját szerkesztés',
         'rights': 'Natural Earth – közkincs (public domain).'},
        {'id': 's-jatek', 'title': 'Játékbeli rekonstrukció', 'rights': 'A játék saját, fiktív szövege; nem valódi dokumentum.',
         'note': 'A szereplők és a fiktív jelölésű iratok (szórólap, jegyzet, fotólista) kitaláltak, de a fejezet tényeihez igazodnak.'}]}

json.dump(campaign, open(os.path.join(ROOT, 'content/campaign.json'), 'w'), ensure_ascii=False, indent=2)
write('content/regio/regio.json', {'chapter': chapter, 'scenes': scenes, 'witnesses': witnesses, 'evidence': evidence, 'puzzles': puzzles()})
print('tartalom kész')
