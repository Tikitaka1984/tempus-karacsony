"""TEMPUS – Trianontól a jobbratolódásig (1920–1939): a tartalom forrása.
A játék a content/*.json fájlokat olvassa; ezeket ez a szkript állítja elő:
    python3 scripts/content_src.py
Források: Történelem 11. tankönyv (Oktatási Hivatal, 2022, OH-TOR11TA), 15. lecke (131–135.), 20–22. lecke (170–197.),
25. lecke (218–219.); Bagyinszky Marianna: Történelem közép- és emelt szintű érettségi tételek („Magyarország a két
világháború között” témakör követelményei, valamint a 130–133. és 230–236. oldal tételvázlatai).
A tankönyvi tartalmat saját szavakkal foglaljuk össze. A tanúk és a „fiktív” jelölésű iratok kitaláltak, de a tankönyvi
tényekhez igazodnak; valós személytől nem adunk a szájába kitalált idézetet."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), '..')
T = lambda *pages: [{'book': 'OH11', 'page': p} for p in pages]
KOV = lambda t: {'book': 'KOV', 'page': t}

def C(i, t): return {'id': i, 'text': t}
def hs(i, x, y, label, **action): return {'id': i, 'x': x, 'y': y, 'label': label, 'action': action}
def wit(i, name, role, portrait, lines, gives=None):
    w = {'id': i, 'name': name, 'role': role, 'portrait': f'assets/portraits/{portrait}.svg', 'fictional': True, 'lines': lines}
    if gives: w['givesEvidence'] = gives
    return w
def ev(i, title, short, text, fictional=True, refs=None, src=None):
    e = {'id': i, 'title': title, 'short': short, 'text': text, 'sourceId': src or ('s-jatek' if fictional else 's-oh11'), 'fictional': fictional}
    if refs: e['textbookRefs'] = refs
    return e
def pz(i, scene, typ, title, prompt, topic, req_ev, req_pz, body, accepted, refs, hints, expl, wrong, ev_prompt, ev_wrong, count=None, must=None):
    p = {'id': i, 'sceneId': scene, 'type': typ, 'title': title, 'prompt': prompt, 'topic': topic,
         'requiresEvidence': req_ev, 'requiresPuzzles': req_pz, **body, 'wrongFeedback': wrong,
         'evidencePrompt': ev_prompt, 'evidenceAccepted': accepted, 'evidenceWrongFeedback': ev_wrong,
         'hints': hints, 'explanation': expl, 'textbookRefs': refs}
    if count: p['evidenceCount'] = count
    if must: p['evidenceMustInclude'] = must
    return p

# =====================================================================================  I. TALPRA ÁLLÁS (1920–1931)
talpra_ch = {
    'id': 'talpra', 'title': 'Talpra állás', 'eraLabel': '1920–1931', 'seal': '1920',
    'gateText': 'Trianon, a kormányzóság és Bethlen István konszolidációja',
    'startSceneId': 'trianon',
    'finalCase': {
        'id': 'ZARO-TALPRA', 'title': 'A hamis bejegyzés',
        'prompt': 'A trianoni és a bethleni évek rekordcsomagjának öt bejegyzéséből egy hamis. Melyik?',
        'statements': [
            C('a', 'Az 1920. június 4-én aláírt trianoni békeszerződés után a magyarság mintegy 3,2 millió tagja került a szomszédos államok területére.'),
            C('b', 'A békeszerződés 100 ezer fős hadsereget engedélyezett Magyarországnak, és megtartotta az általános hadkötelezettséget.'),
            C('c', 'Horthy Miklóst 1920. március 1-jén a nemzetgyűlés kormányzóvá, vagyis a királyt ideiglenesen helyettesítő államfővé választotta.'),
            C('d', 'Az 1924-es népszövetségi kölcsön és a Magyar Nemzeti Bank megalapítása után, 1927-ben vezették be a pengőt.'),
            C('e', 'Bethlen István rendelete nyomán 1922-től vidéken nyíltan szavaztak; titkos szavazás csak a fővárosban és a törvényhatósági jogú városokban maradt.')],
        'falseStatementId': 'b',
        'evidencePrompt': 'Válassz ki pontosan két bizonyítékot, amely cáfolja a hamis bejegyzést!',
        'evidenceCount': 2, 'evidenceMustInclude': ['E-beke'], 'evidenceAlsoRelevant': ['E-tudosito'],
        'wrongFeedback': 'Ezt a bejegyzést a nyomozás bizonyítékai alátámasztják. Keresd azt, amelyik ellentmond valamelyik iratnak.',
        'evidenceWrongFeedback': 'A békeszerződés katonai rendelkezéseit rögzítő irat kell, mellé pedig egy olyan, amely ugyanezt a francia oldalról is megerősíti.',
        'hints': ['Melyik bejegyzés szól a hadsereg létszámáról?',
                  'A szerződés kivonata szerint Magyarország legfeljebb 35 ezer fős hadsereget tarthatott, és nem lehetett általános hadkötelezettség; a 100 ezres keret Németországra vonatkozott.'],
        'explanation': 'A trianoni békeszerződés Magyarországnak legfeljebb 35 ezer fős, zsoldos alapon szervezett hadsereget engedélyezett, megtiltotta az általános hadkötelezettséget, korlátozta a fegyverzetet, és jóvátétel fizetésére kötelezte az országot. A 100 ezer fős létszám a Németországgal kötött versailles-i békében szerepelt.',
        'textbookRefs': T('134–135')
    }
}

talpra_scenes = [
    {'id': 'trianon', 'chapterId': 'talpra', 'title': 'A Nagy-Trianon kastély', 'eraLabel': 'Versailles, 1920. június 4.', 'era': 'talpra',
     'image': 'assets/scenes/trianon.svg',
     'imageAlt': 'Korabeli nyomat modorú kép a Nagy-Trianon kastély oszlopos galériájáról: hosszú tárgyalóasztal iratokkal, a falon térkép, elöl három tanú.',
     'intro': 'A versailles-i park Nagy-Trianon kastélyában ma írják alá a Magyarországgal kötött békeszerződést. A magyar küldöttség hónapok óta várt erre a napra: a feltételekről érdemben nem tárgyalhattak.',
     'requires': [],
     'hotspots': [
         hs('h-titkar', 22, 64, 'Fazekas Ödön, a küldöttség titkára', type='witness', witnessId='w-titkar'),
         hs('h-tudosito', 50, 64, 'Claire Dubois, francia tudósító', type='witness', witnessId='w-tudosito'),
         hs('h-terkepesz', 78, 64, 'Szilágyi Gerő, térképész', type='witness', witnessId='w-terkepesz'),
         hs('h-szerzodes', 63, 50, 'Szerződés az asztalon', type='evidence', evidenceId='E-beke',
            description='Az asztalon a békeszerződés kivonatának másolata, a katonai és a pénzügyi rendelkezéseknél könyvjelzővel.'),
         hs('h-tabla', 13, 30, 'Táblázat a falon', type='evidence', evidenceId='E-adatok',
            description='Bekeretezett táblázat: a történelmi Magyarország és a békeszerződés utáni ország adatai.')]},
    {'id': 'nemzetgyules', 'chapterId': 'talpra', 'title': 'A nemzetgyűlés ülésterme', 'eraLabel': 'Budapest, 1920–1921', 'era': 'talpra',
     'image': 'assets/scenes/nemzetgyules.svg',
     'imageAlt': 'Korabeli nyomat modorú kép az Országház üléstermének részletéről: patkó alakú padsorok, gótikus ablakok, elöl a gyorsírók asztala és három tanú.',
     'intro': 'Az Országházban a nemzetgyűlés ülésezik. Az ország államformája ismét királyság, de a trón üres. A folyosókon a kormányzó jogköréről, a király visszatéréséről és a földreformról vitatkoznak.',
     'requires': ['T01-1', 'T01-2', 'T01-3'],
     'hotspots': [
         hs('h-gyorsiro', 22, 64, 'Bodnár Klára, gyorsíró', type='witness', witnessId='w-gyorsiro'),
         hs('h-kisgazda', 50, 64, 'Varga Imre, kisgazda képviselő', type='witness', witnessId='w-kisgazda'),
         hs('h-tiszt', 78, 64, 'Kelemen Ákos, nemzeti hadseregbeli főhadnagy', type='witness', witnessId='w-tiszt'),
         hs('h-torveny', 13, 30, 'Törvénykötet a padon', type='evidence', evidenceId='E-kormanyzo',
            description='Bekötött törvénygyűjtemény: az államfői hatalom ideiglenes rendezéséről szóló 1920. évi törvény, a kormányzó jogköréről szóló résznél kinyitva.'),
         hs('h-naptar', 87, 30, 'Faliújság a folyosón', type='evidence', evidenceId='E-naptar',
            description='Kitűzött faliújság a folyosón: a nemzetgyűlés jegyzőjének időrendi feljegyzései 1920 elejétől 1921 végéig.')]},
    {'id': 'szabadsagter', 'chapterId': 'talpra', 'title': 'A Szabadság tér', 'eraLabel': 'Budapest, 1927', 'era': 'talpra',
     'image': 'assets/scenes/szabadsagter.svg',
     'imageAlt': 'Korabeli nyomat modorú kép a budapesti Szabadság térről: a háttérben a Nemzeti Bank homlokzata, elöl hirdetőoszlop plakátokkal és három tanú.',
     'intro': 'Budapest, 1927. Az új pénz, a pengő ma a beszédtéma. A Nemzeti Bank előtt hirdetőoszlop áll plakátokkal; a téren sokan a választásokról és az új iskolákról beszélgetnek.',
     'requires': ['T02-1', 'T02-2', 'T02-3'],
     'hotspots': [
         hs('h-banktiszt', 22, 64, 'Rosta Endre, banktisztviselő', type='witness', witnessId='w-banktiszt'),
         hs('h-tanito', 50, 64, 'Juhász Ilona, tanyasi tanítónő', type='witness', witnessId='w-tanito'),
         hs('h-jegyzo', 78, 64, 'Pintér Lajos, községi jegyző', type='witness', witnessId='w-jegyzo'),
         hs('h-hirdeto', 36, 38, 'Hirdetőoszlop', type='evidence', evidenceId='E-pengo',
            description='A hirdetőoszlopon a Nemzeti Bank közleménye a korona pengőre váltásáról.'),
         hs('h-ujsag', 91, 52, 'Napilap a padon', type='evidence', evidenceId='E-kulpol',
            description='Egy napilap, amelynek külpolitikai rovata a kormány külföldi lépéseit foglalja össze.')]},
    {'id': 'archive-talpra', 'chapterId': 'talpra', 'title': 'Chronos Archívum – 1920-as csomag', 'eraLabel': 'Időarchívum – jelen', 'era': 'archive',
     'image': 'assets/scenes/archive.svg',
     'imageAlt': 'A Chronos Archívum terme: polcok tekercsekkel, középen az időkapu fogaskerekes gyűrűje.',
     'intro': 'Visszatértél az archívumba. Az adatpulton ott az öt bejegyzés a trianoni és a bethleni évekről. Itt zárhatod le az ügyet.',
     'requires': ['T01-1', 'T01-2', 'T01-3', 'T02-1', 'T02-2', 'T02-3', 'T03-1', 'T03-2', 'T03-3'], 'closesChapter': True, 'hotspots': []}
]

talpra_witnesses = [
    wit('w-titkar', 'Fazekas Ödön', 'a magyar békeküldöttség titkára', 'titkar', [
        'A küldöttséget Apponyi Albert gróf vezette, Teleki Pál és Bethlen István gróf is tagja volt. Akkor hívtak meg minket, amikor a feltételek már készen álltak.',
        'Apponyi nagy beszédet mondott a nagyhatalmak előtt, Teleki pedig egy etnikai térképet mutatott be. Érdemi változtatást nem értünk el.',
        'A határok kijelölésénél a győztesek és új szövetségeseik stratégiai és gazdasági érdekei döntöttek, a népszavazás elve alig érvényesült.',
        'Ma a két megbízott írja alá a szerződést. Itt a jegyzőkönyv arról, melyik terület hová kerül.'], gives='E-utodallam'),
    wit('w-tudosito', 'Claire Dubois', 'francia újságíró', 'tudosito', [
        'A párizsi lapomnak tudósítok. A németekkel tavaly a versailles-i palota tükörtermében írták alá a békét.',
        'Nálunk sokan úgy gondolják: a vesztesek legyenek olyan gyengék, hogy ne tudjanak visszavágni.',
        'A németek 100 ezer, az osztrákok 30 ezer, a magyarok 35 ezer katonát tarthatnak – mindenütt hadkötelezettség nélkül. Felírtam a jegyzetfüzetembe.'], gives='E-tudosito'),
    wit('w-terkepesz', 'Szilágyi Gerő', 'térképész, a küldöttség szakértője', 'terkepesz', [
        'A „vörös térképet” Teleki Pál készíttette: a magyar lakosságú területeket pirossal jelölte, a sűrűséggel arányos színezéssel.',
        'A határ sok helyen magyar többségű városokat választott el az országtól: a Csallóköz, Kassa, Szabadka vagy Nagyvárad környéke is így került át.',
        'Csak egy helyen lesz népszavazás: Sopronban és környékén, 1921-ben. A város Magyarország mellett döntött.',
        'Itt egy vázlattérkép a fontosabb városokkal, nézd meg.'], gives='E-vazlat'),
    wit('w-gyorsiro', 'Bodnár Klára', 'a nemzetgyűlés gyorsírója', 'gyorsiro', [
        'Az 1920 januári választáson a férfiak általános választójogot kaptak, és az írni-olvasni tudó nők is szavazhattak.',
        'A képviselők minden, 1918 novembere és 1919 augusztusa között hozott törvényt semmisnek nyilvánítottak: az ország ismét királyság lett.',
        'Csakhogy a trónról vita lett: a legitimisták IV. Károlyt tartják királynak, a szabad királyválasztók új királyt akarnak. A kompromisszum a kormányzóság lett.']),
    wit('w-kisgazda', 'Varga Imre', 'kisgazdapárti képviselő', 'kisgazda', [
        'A Kisgazdapárt a falvak pártja, a KNEP inkább a városiaké. A választást a mi pártunk nyerte, koalícióban kormányzunk.',
        'Nagyatádi Szabó István földreformja megindult, de a parcellák kicsik: egy-két hold nem elég a modern gazdálkodáshoz.',
        'A nagybirtok szinte érintetlen maradt. Bethlen gróf szerint ahol a magántulajdon szent, ott senkinek sincs „igénye” a földre.'], gives='E-foldreform'),
    wit('w-tiszt', 'Kelemen Ákos', 'főhadnagy a Nemzeti Hadseregben', 'tiszt', [
        'Horthy Miklós a Nemzeti Hadsereg fővezéreként vonult be Budapestre. Mögötte állt a hadsereg, és az antant, főleg a britek is elfogadták.',
        '1921-ben IV. Károly kétszer is megpróbált visszatérni. Másodszor már fegyverrel kellett megállítani Budaörsnél.',
        'Az antant és a szomszéd államok fenyegettek: ha Habsburg ül a trónra, bevonulnak. Ezután mondta ki a nemzetgyűlés a Habsburg-ház trónfosztását.']),
    wit('w-banktiszt', 'Rosta Endre', 'a Magyar Nemzeti Bank tisztviselője', 'banktiszt', [
        'A háború után a korona rohamosan vesztette az értékét: hiperinfláció volt. A jóvátétel és a menekültek ellátása is nyomta a költségvetést.',
        '1924-ben a Népszövetségtől kölcsönt kaptunk, és megalakult a kormánytól független jegybank, a Magyar Nemzeti Bank.',
        'Az idei év nagy eseménye a pengő: 12 500 koronáért adnak egy pengőt. Nézd meg a közleményt a hirdetőoszlopon!']),
    wit('w-tanito', 'Juhász Ilona', 'tanyasi tanítónő', 'tanito', [
        'Klebelsberg Kunó kultuszminiszter programja szerint a magyar kultúrának és tudománynak kell fölényt szereznie a szomszédokkal szemben. Ezt hívják kultúrfölénynek.',
        'Az 1926-os népiskolai törvény után sorra épülnek a tanyasi iskolák. Az én iskolám is ilyen: egy tanterem, egy tanítói lakás.',
        'Klebelsberg szerint egymilliónyi analfabéta választóval nem lehet titkosan szavaztatni. Előbb iskola kell – ezt nevezte kultúrdemokráciának.'], gives='E-iskola'),
    wit('w-jegyzo', 'Pintér Lajos', 'községi jegyző', 'jegyzo', [
        'Az 1922-es választás előtt a miniszterelnök rendelettel módosította a választójogot: szűkült a választók köre.',
        'A faluban nyíltan szavaznak: mindenki előtt kell bemondani, kire voksol. Ilyen Európában már sehol sem volt.',
        'Bethlen a két kormánypártból Egységes Pártot csinált, és a szociáldemokratákkal is megegyezett. Itt a választási hirdetmény.'], gives='E-valasztas'),
]

talpra_evidence = [
    ev('E-beke', 'A trianoni békeszerződés (kivonat)', 'Területi, katonai és pénzügyi rendelkezések',
       'Aláírva: Nagy-Trianon kastély, 1920. június 4. – Az új határok kijelölése; kisebbségvédelmi kötelezettségek az új államoknak. '
       'Katonai rendelkezések: a magyar haderő legfeljebb 35 ezer fő; általános hadkötelezettség nem lehet; a fegyverzet korlátozva. '
       'Pénzügyi rendelkezések: jóvátétel fizetése a győzteseknek, összegét később állapítják meg.',
       fictional=False, refs=T('134–135')),
    ev('E-adatok', 'A békeszerződés következményei számokban', 'A falon függő összehasonlító táblázat',
       'A történelmi Magyarország elvesztette területének 71,4%-át és népességének 63,5%-át. A mintegy 10 milliós magyarságból 3,2 millió fő került a szomszédos államokhoz. '
       'A megmaradt ország nemzetállam lett: lakóinak több mint 90%-a magyar anyanyelvű, a legnagyobb kisebbség a mintegy félmilliós német. '
       'Az elcsatolt területekről mintegy 400 ezer menekült érkezett; sokan közülük vasúti kocsikban laktak.',
       fictional=False, refs=T('182') + [KOV('9.1 Trianon')], src='s-ert'),
    ev('E-tudosito', 'Claire Dubois jegyzetfüzete', 'A vesztes államok hadseregéről',
       'A Párizs környéki békék a vesztes államok haderejét a győztesekéhez képest töredékére csökkentették. A megengedett létszám: Németország 100 ezer, Ausztria 30 ezer, '
       'Magyarország 35 ezer, Bulgária 20 ezer fő. Általános hadkötelezettség sehol sem lehet. „Céljuk, hogy a vesztesek ne legyenek képesek visszavágni.”', refs=T('134–135')),
    ev('E-vazlat', 'Szilágyi Gerő vázlata', 'Városok az új határ két oldalán',
       'Pozsony a Duna mellett, Bécstől keletre – Csehszlovákiához került. Kassa a Hernád völgyében, a Felvidék keleti részén – Csehszlovákia. '
       'Kolozsvár Erdély szívében, a Szamos mentén – Románia. Temesvár a Bánságban – Románia. Szabadka a Duna–Tisza közének déli részén, Szegedtől délnyugatra – Szerb–Horvát–Szlovén Királyság. '
       'Sopron a Fertő tótól délnyugatra: Ausztriának ítélték, de 1921-ben a népszavazás után Magyarországé maradt.'),
    ev('E-utodallam', 'Jegyzőkönyv a megszállt területekről', 'Melyik terület hová került?',
       'A Felvidéket és Kárpátalját (Ruszinszkót) Csehszlovákia kapta. Erdély, a Partium és a Bánság keleti része Romániához került. '
       'A Bácska, a Bánság nyugati része és a Muraköz a Szerb–Horvát–Szlovén Királyságé lett. Nyugat-Magyarország egy sávja (Burgenland) Ausztriához került.',
       fictional=False, refs=T('170', '180')),
    ev('E-kormanyzo', 'Az 1920. évi I. törvény (kivonat)', 'A kormányzó jogköre',
       'Amíg az államfői hatalom gyakorlását véglegesen nem rendezik, a nemzetgyűlés kormányzót választ. A kormányzó a törvényt legkésőbb hatvan napon belül kihirdeti; '
       'előtte egyszer visszaküldheti újabb megfontolásra, de ha a nemzetgyűlés változatlanul fenntartja, ki kell hirdetnie. A kormányzó nemesi címet nem adományozhat. '
       'Kinevezi a miniszterelnököt; az országgyűlést elnapolhatja vagy berekesztheti, utóbbi esetben új választást kell kiírni.',
       fictional=False, refs=T('171', '179', '192')),
    ev('E-naptar', 'A nemzetgyűlés jegyzőjének időrendje', 'Események 1920 elejétől 1921 végéig',
       '1920. január vége: nemzetgyűlési választás. – 1920. március 1.: Horthy Miklós kormányzóvá választása. – 1920. június 4.: a békeszerződés aláírása. '
       '– 1921. április: Bethlen István miniszterelnök lesz. – 1921. október: IV. Károly második visszatérési kísérlete, harc Budaörsnél. '
       '– 1921. november: a Habsburg-ház trónfosztása. – 1921. december: megállapodás a kormány és a szociáldemokraták között (Bethlen–Peyer-paktum).', refs=T('170–174')),
    ev('E-foldreform', 'Varga Imre jegyzetei a földreformról', 'A Nagyatádi-féle földreform',
       'Az 1920-as földreform révén több százezer szegényparaszt kapott kisebb földterületet – a családtagokkal együtt mintegy másfél millió embert érintett. '
       'A juttatott parcellák többnyire 1–2 holdasok voltak: családi kiegészítésre elegendők, modern gazdálkodásra nem. A nagybirtokrendszer megmaradt.', refs=T('172–173')),
    ev('E-pengo', 'A Nemzeti Bank közleménye', 'A korona pengőre váltása, 1927',
       'A Népszövetség kölcsönével 1924-ben stabilizálták az államháztartást, és megalakult a kormánytól független Magyar Nemzeti Bank. '
       '1927. január 1-jétől az ország pénzneme a pengő. Átváltás: 12 500 korona = 1 pengő (az egymillió koronás bankjegy 80 pengőt ér).',
       fictional=False, refs=T('176')),
    ev('E-iskola', 'Meghívó a tanyasi iskola átadására', 'Klebelsberg Kunó kultúrpolitikája',
       'Az 1926. évi népiskolai törvény alapján épült tanyasi iskola átadására hívjuk a lakosságot. A kultuszminisztérium programja: népiskolai hálózat a tanyavilágban, '
       'új egyetemek vidéken, ösztöndíjak és magyar intézetek (Collegium Hungaricum) külföldön. „A magyar kultúrfölény a nemzet jövőjének záloga.”', refs=T('175', '180–181')),
    ev('E-valasztas', 'Választási hirdetmény, 1922', 'A szavazás módja',
       'A miniszterelnöki rendelet szerint a szavazás titkos Budapesten és a törvényhatósági jogú városokban; minden más választókerületben nyilvános (nyílt), '
       'a választó szóban nyilatkozik a választási bizottság előtt. A választójogot életkorhoz, helyben lakáshoz és iskolai végzettséghez kötötték, ezért a választók köre szűkült.', refs=T('174–175') + [KOV('9.1 nyílt és titkos szavazás')]),
    ev('E-kulpol', 'Napilap: külpolitikai rovat', 'A Bethlen-kormány külpolitikája',
       'A kormány vállalta a békeszerződés teljesítését, és Magyarország belépett a Népszövetségbe. 1927-ben barátsági szerződést kötöttünk Olaszországgal, amely kiemelt minket az elszigeteltségből. '
       'A miniszterelnök a békés revízió híve. A szomszédos Csehszlovákia, Románia és a Szerb–Horvát–Szlovén Királyság szövetsége, a kisantant a revízió ellen jött létre.', refs=T('196') + [KOV('9.1 revízió')]),
]

def talpra_puzzles():
    P = []
    P.append(pz('T01-1', 'trianon', 'choice', 'Mit veszített az ország?', 'Egy kávéházi vitában valaki azt állítja: „Trianon után az ország nagyjából fele maradt meg, és a magyarság negyede került külföldre.” Mi az igazság?', 'A trianoni béke',
        ['E-adatok'], [],
        {'choices': [C('ketharmad', 'A terület 71,4%-a és a népesség 63,5%-a veszett el; a magyarságból 3,2 millió fő került a határokon túlra.'),
                     C('fele', 'A területnek és a népességnek is körülbelül a fele veszett el; a magyarságból 2,5 millió fő került a határokon túlra.'),
                     C('harmad', 'A területnek a harmada veszett el, de a népesség kétharmada megmaradt, mert az elcsatolt vidékek ritkán lakottak voltak.'),
                     C('nemzetiseg', 'Csak a nemzetiségek lakta peremvidékek kerültek át; a határokon túl rekedt magyarok száma 300 ezer alatt maradt.')],
         'solution': 'ketharmad'},
        ['E-adatok', 'E-vazlat'], T('182') + [KOV('9.1 Trianon')],
        ['Nézd meg a táblázatot a falon: hány százalék veszett el a területből és a népességből?',
         'A veszteség jóval több mint a fele volt; a magyarság csaknem harmada került a szomszéd államokba.'],
        'A trianoni békeszerződés után a történelmi Magyarország elvesztette területének 71,4%-át és népességének 63,5%-át. A mintegy 10 milliós magyarságból 3,2 millió fő került a szomszédos államokhoz, sok helyen az új határ mentén, összefüggő tömbben. A megmaradt ország nemzetállam lett.',
        'Nézd meg még egyszer a falon függő táblázatot!',
        'Melyik bizonyíték támasztja alá a döntésedet?', 'Olyan iratot válassz, amely a veszteségek arányát számokkal rögzíti.'))
    P.append(pz('T01-2', 'trianon', 'classify', 'Hová került?', 'Sorold be a területeket aszerint, melyik államhoz kerültek a békeszerződés után!', 'A trianoni béke',
        ['E-utodallam'], ['T01-1'],
        {'items': [C('felvidek', 'Felvidék'), C('karpatalja', 'Kárpátalja (Ruszinszkó)'), C('erdely', 'Erdély'), C('partium', 'Partium'),
                   C('bacska', 'Bácska'), C('murakoz', 'Muraköz'), C('burgenland', 'Nyugat-Magyarország egy sávja (Burgenland)')],
         'categories': [C('cs', 'Csehszlovákia'), C('ro', 'Románia'), C('szhsz', 'Szerb–Horvát–Szlovén Királyság'), C('at', 'Ausztria')],
         'solution': {'felvidek': 'cs', 'karpatalja': 'cs', 'erdely': 'ro', 'partium': 'ro', 'bacska': 'szhsz', 'murakoz': 'szhsz', 'burgenland': 'at'}},
        ['E-utodallam', 'E-vazlat'], T('170', '180'),
        ['Kárpátalja a két világháború között ugyanannak az államnak a része lett, mint a Felvidék.',
         'A Partium Erdély nyugati előtere; a Bácska és a Muraköz délre, a délszláv államhoz került.'],
        'A Felvidék és Kárpátalja Csehszlovákiához, Erdély, a Partium és a Bánság keleti része Romániához, a Bácska, a Bánság nyugati része és a Muraköz a Szerb–Horvát–Szlovén Királysághoz került. Nyugat-Magyarország egy sávját Ausztria kapta (Burgenland), de Sopron és környéke 1921-ben népszavazással Magyarországé maradt.',
        'Vesd össze a besorolást a megszállt területekről szóló jegyzőkönyvvel!',
        'Melyik bizonyítékkal igazolod a besorolást?', 'Olyan iratot válassz, amely a területek új hovatartozását rögzíti.'))
    P.append(pz('T01-3', 'trianon', 'map', 'Az új határ térképe', 'Keresd meg a városokat a vaktérképen! A vastag vonal a trianoni határ. (Több pont van, mint helynév.)', 'Topográfia',
        ['E-vazlat'], [],
        {'map': 'assets/maps/kozepeuropa1938.svg', 'mapId': 'kozepeuropa1938',
         'markers': [
             {'id': 'm1', 'label': '1', 'lon': 23.59, 'lat': 46.77}, {'id': 'm2', 'label': '2', 'lon': 17.11, 'lat': 48.14},
             {'id': 'm3', 'label': '3', 'lon': 20.15, 'lat': 46.25}, {'id': 'm4', 'label': '4', 'lon': 21.26, 'lat': 48.72},
             {'id': 'm5', 'label': '5', 'lon': 19.04, 'lat': 47.50}, {'id': 'm6', 'label': '6', 'lon': 21.23, 'lat': 45.76},
             {'id': 'm7', 'label': '7', 'lon': 21.63, 'lat': 47.53}, {'id': 'm8', 'label': '8', 'lon': 16.59, 'lat': 47.68},
             {'id': 'm9', 'label': '9', 'lon': 19.67, 'lat': 46.10}, {'id': 'm10', 'label': '10', 'lon': 21.92, 'lat': 47.07},
             {'id': 'm11', 'label': '11', 'lon': 18.23, 'lat': 46.07}, {'id': 'm12', 'label': '12', 'lon': 22.30, 'lat': 48.62}],
         'items': [C('pozsony', 'Pozsony'), C('kassa', 'Kassa'), C('kolozsvar', 'Kolozsvár'), C('temesvar', 'Temesvár'),
                   C('szabadka', 'Szabadka'), C('sopron', 'Sopron'), C('budapest', 'Budapest')],
         'solution': {'pozsony': 'm2', 'kassa': 'm4', 'kolozsvar': 'm1', 'temesvar': 'm6', 'szabadka': 'm9', 'sopron': 'm8', 'budapest': 'm5'}},
        ['E-vazlat'], T('170', '218') + [KOV('9.1 topográfia')],
        ['Kezdd a fővárossal a Duna-kanyar alatt; Pozsony a Duna mentén, a térkép északnyugati részén, a határon túl van.',
         'Sopron a határon belül, a Fertő tó mellett; Szabadka Szegedtől délnyugatra, Temesvár Szegedtől keletre, a Bánságban; Kolozsvár a térkép keleti részén, a Szamos mentén.'],
        'Budapest a Duna mentén; Pozsony a Duna mellett, az új határon túl (Csehszlovákia); Kassa a Felvidék keleti részén (Csehszlovákia); Kolozsvár Erdélyben, a Szamos mentén (Románia); Temesvár a Bánságban (Románia); Szabadka Szegedtől délnyugatra (Szerb–Horvát–Szlovén Királyság); Sopron a Fertő tó mellett, népszavazással Magyarországé maradt. Az elterelő pontok: Szeged, Debrecen, Nagyvárad, Pécs és Ungvár.',
        'Ellenőrizd a vázlat leírásait: melyik város melyik folyó mentén, milyen irányban fekszik?',
        'Melyik bizonyíték alapján azonosítottad a városokat?', 'A térképész vázlata kell.'))
    P.append(pz('T02-1', 'nemzetgyules', 'choice', 'Miért kormányzó?', 'Miért nem királyt választott a nemzetgyűlés 1920-ban, hanem kormányzót?', 'Az államforma',
        ['E-kormanyzo', 'E-naptar'], [],
        {'choices': [C('kompromisszum', 'A trónkérdésben nem volt egyetértés, és a győztesek tiltották a Habsburg-restaurációt: ideiglenes államfőt választottak.'),
                     C('koztarsasag', 'Az 1920-as választás után az ország köztársaság lett, és a köztársasági elnök hivatalos címe a kormányzó volt.'),
                     C('lemondas', 'IV. Károly 1920-ban lemondott a trónról Horthy Miklós javára, aki a koronázásig a kormányzó címet használta.'),
                     C('antant', 'Az antant az új királyt a békeszerződésben jelölte ki, és a kormányzó csak a koronázásig vitte az ügyeket.')],
         'solution': 'kompromisszum'},
        ['E-kormanyzo', 'E-naptar'], T('171', '173'),
        ['Mit mondtak a legitimisták, és mit a szabad királyválasztók?',
         'Az 1920. évi törvény szerint a kormányzó a királyt „ideiglenesen” helyettesíti; IV. Károly nem mondott le.'],
        'A nemzetgyűlés az 1918–1919-es törvényeket semmisnek nyilvánította, így az ország ismét királyság lett. A legitimisták IV. Károlyt tartották királynak, a szabad királyválasztók új királyt akartak, a győztes hatalmak pedig nem engedték a Habsburgok visszatérését. Kompromisszumként a trónt nem töltötték be: 1920. március 1-jén Horthy Miklóst a királyt ideiglenesen helyettesítő kormányzóvá választották („király nélküli királyság”).',
        'Olvasd el, mit ír a törvény a kormányzó „ideiglenes” feladatáról!',
        'Melyik két bizonyítékkal igazolod a döntésedet?', 'A kormányzóválasztásról szóló törvény és a jegyző időrendje kell.', count=2, must=['E-kormanyzo', 'E-naptar']))
    P.append(pz('T02-2', 'nemzetgyules', 'classify', 'Mit tehet a kormányzó?', 'Döntsd el, mire volt joga a kormányzónak az 1920. évi törvény szerint!', 'Az államforma',
        ['E-kormanyzo'], ['T02-1'],
        {'items': [C('visszakuld', 'A törvényt kihirdetés előtt egyszer visszaküldheti megfontolásra.'),
                   C('miniszterelnok', 'Kinevezi a miniszterelnököt.'),
                   C('berekeszt', 'Berekesztheti az országgyűlést, de akkor új választást kell kiírnia.'),
                   C('nemesi', 'Nemesi címet adományozhat.'),
                   C('veto', 'Végleg megakadályozhatja, hogy egy elfogadott törvény hatályba lépjen.'),
                   C('koronaz', 'Megkoronáztathatja magát, ha az országgyűlés kétharmada támogatja.')],
         'categories': [C('igen', 'Joga volt hozzá'), C('nem', 'Nem volt joga hozzá')],
         'solution': {'visszakuld': 'igen', 'miniszterelnok': 'igen', 'berekeszt': 'igen', 'nemesi': 'nem', 'veto': 'nem', 'koronaz': 'nem'}},
        ['E-kormanyzo'], T('171', '179', '192'),
        ['A kormányzó a király helyettese volt, de jogköre korlátozott: a törvényt végül ki kellett hirdetnie.',
         'A nemesi cím helyett Horthy a Vitézi Rend tagságát adományozhatta.'],
        'A kormányzó kinevezte a miniszterelnököt, a törvényt egyszer (1937-től kétszer) visszaküldhette megfontolásra, az országgyűlést elnapolhatta vagy berekeszthette – utóbbi esetben új választást kellett kiírni. Vétójoga nem volt: ha a nemzetgyűlés a törvényt fenntartotta, ki kellett hirdetnie. Nemesi címet nem adományozhatott (ezt pótolta a Vitézi Rend), és a királyi hatalom egészét sem gyakorolta.',
        'Olvasd el a törvényben, mit tehet a kormányzó egy elfogadott törvénnyel!',
        'Melyik bizonyíték alapján döntöttél?', 'A kormányzó jogkörét rögzítő törvény kell.'))
    P.append(pz('T02-3', 'nemzetgyules', 'order', 'A forrongó két év', 'Állítsd időrendbe az 1920–1921-es eseményeket!', 'Kronológia',
        ['E-naptar'], ['T02-1'],
        {'items': [C('valasztas', 'Nemzetgyűlési választás'), C('horthy', 'Horthy Miklós kormányzóvá választása'),
                   C('trianon', 'A trianoni békeszerződés aláírása'), C('bethlen', 'Bethlen István miniszterelnök lesz'),
                   C('karoly', 'IV. Károly második visszatérési kísérlete'), C('tronfosztas', 'A Habsburg-ház trónfosztása'),
                   C('paktum', 'A Bethlen–Peyer-paktum')],
         'solution': ['valasztas', 'horthy', 'trianon', 'bethlen', 'karoly', 'tronfosztas', 'paktum'], 'orderLabel': 'időrend'},
        ['E-naptar'], T('170–174') + [KOV('9.1 kronológia')],
        ['A kormányzót a januári választáson létrejött nemzetgyűlés választotta – még a béke aláírása előtt.',
         'A trónfosztás a második királypuccs következménye; a szociáldemokratákkal kötött megállapodás az év legvégén jött létre.'],
        '1920. január: választás; 1920. március 1.: Horthy kormányzó; 1920. június 4.: Trianon; 1921. április: Bethlen István miniszterelnök; 1921. október: IV. Károly második visszatérési kísérlete; 1921. november: a Habsburg-ház trónfosztása; 1921. december: Bethlen–Peyer-paktum.',
        'Nézd meg újra a jegyző időrendjét a faliújságon!',
        'Melyik bizonyíték alapján állítottad fel a sorrendet?', 'Az időrendi feljegyzés kell.'))
    P.append(pz('T03-1', 'szabadsagter', 'match', 'A konszolidáció fogalmai', 'Párosítsd a fogalmakat a jelentésükkel! (Két meghatározás felesleges.)', 'Fogalmak',
        ['E-pengo', 'E-iskola'], [],
        {'left': [C('konszolidacio', 'Konszolidáció'), C('numerus', 'Numerus clausus'), C('kulturfoleny', 'Kultúrfölény'), C('revizio', 'Revízió'), C('kolcson', 'Népszövetségi kölcsön')],
         'right': [C('r-konszolidacio', 'A háború és a forradalmak utáni rend, a politikai és gazdasági élet megszilárdítása.'),
                   C('r-numerus', 'Az 1920-as törvény, amely a felsőoktatásba felvehetők számát vallási-származási alapon is korlátozta.'),
                   C('r-kulturfoleny', 'Klebelsberg célja: a kultúra és a tudomány terén kell fölényt szerezni a szomszédokkal szemben.'),
                   C('r-revizio', 'A békeszerződés felülvizsgálata, az elcsatolt területek visszaszerzése.'),
                   C('r-kolcson', 'Az 1924-es nemzetközi hitel, amely az államháztartás rendbetételét segítette.'),
                   C('r-irredenta', 'A „meg nem váltott” területek visszaszerzését követelő, érzelmi alapú mozgalom.'),
                   C('r-foldreform', 'A földbirtokok újraosztása, amely 1920-ban 1–2 holdas parcellákat juttatott.')],
         'solution': {'konszolidacio': 'r-konszolidacio', 'numerus': 'r-numerus', 'kulturfoleny': 'r-kulturfoleny', 'revizio': 'r-revizio', 'kolcson': 'r-kolcson'}},
        ['E-pengo', 'E-iskola', 'E-kulpol', 'E-foldreform'], T('173', '175–176', '196') + [KOV('9.1 fogalmak')],
        ['A felesleges meghatározások is a korszak fogalmait írják le (irredentizmus, földreform) – csak nem ezekét.',
         'A revízió a békeszerződés felülvizsgálata; a kultúrfölény Klebelsberg kultúrpolitikájának jelszava.'],
        'A konszolidáció a rend és a gazdaság megszilárdítása volt. A numerus clausus (1920) vallási-származási alapon is korlátozta az egyetemi felvételt, ami főként a zsidó fiatalokat sújtotta: ez volt a háború utáni antiszemitizmus első törvényi megjelenése. A kultúrfölény Klebelsberg kultúrpolitikájának célja volt. A revízió a békeszerződés felülvizsgálatát jelentette, a népszövetségi kölcsön (1924) pedig az államháztartás rendbetételét segítette. Az irredentizmus és a földreform meghatározása felesleges volt.',
        'Nézd meg újra a bizonyítékokat: melyik melyik fogalmat magyarázza?',
        'Melyik bizonyíték segített a párosításban?', 'Olyan bizonyítékot válassz, amely e fogalmak valamelyikét magyarázza.'))
    P.append(pz('T03-2', 'szabadsagter', 'classify', 'A konszolidáció területei', 'Sorold be Bethlen István kormányának lépéseit aszerint, melyik területet szilárdították meg!', 'Bethlen konszolidációja',
        ['E-pengo', 'E-valasztas', 'E-iskola', 'E-kulpol'], ['T03-1'],
        {'items': [C('egyseges', 'Az Egységes Párt létrehozása'), C('nyilt', 'A nyílt szavazás vidéken (1922)'),
                   C('mnb', 'A Magyar Nemzeti Bank megalapítása'), C('pengo', 'A pengő bevezetése (1927)'),
                   C('tanyasi', 'Tanyasi iskolák építése (1926-tól)'), C('collegium', 'Magyar intézetek (Collegium Hungaricum) külföldön'),
                   C('olasz', 'Barátsági szerződés Olaszországgal (1927)'), C('nepszov', 'Belépés a Népszövetségbe')],
         'categories': [C('pol', 'Belpolitika'), C('gazd', 'Gazdaság'), C('kult', 'Kultúra és oktatás'), C('kul', 'Külpolitika')],
         'solution': {'egyseges': 'pol', 'nyilt': 'pol', 'mnb': 'gazd', 'pengo': 'gazd', 'tanyasi': 'kult', 'collegium': 'kult', 'olasz': 'kul', 'nepszov': 'kul'}},
        ['E-pengo', 'E-valasztas', 'E-iskola', 'E-kulpol'], T('174–177', '196') + [KOV('9.1 konszolidáció')],
        ['Négy irat négy terület: választási hirdetmény, bankközlemény, iskolai meghívó, újság külpolitikai rovata.',
         'A Collegium Hungaricum külföldön működött, mégis Klebelsberg kultúrpolitikájának része volt.'],
        'Bethlen a politikai életet az Egységes Párttal és a vidéki nyílt szavazással stabilizálta. A gazdaságot a népszövetségi kölcsön, a független Magyar Nemzeti Bank és az 1927-es pengő szilárdította meg. Klebelsberg kultúrpolitikája tanyasi iskolákat és külföldi magyar intézeteket hozott. A külpolitikában az ország belépett a Népszövetségbe, és 1927-ben barátsági szerződést kötött Olaszországgal.',
        'Nézd meg a négy iratot: melyik melyik területről szól?',
        'Melyik két bizonyíték segített a legtöbbet?', 'Válassz kettőt a négy irat közül, amelyek a besorolt lépéseket leírják.', count=2))
    P.append(pz('T03-3', 'szabadsagter', 'choice', 'Kire szavaz a falu?', 'Pintér Lajos jegyző szerint a faluban „mindenki előtt kell bemondani, kire voksol”. Mi volt ennek a következménye?', 'Bethlen konszolidációja',
        ['E-valasztas'], ['T03-1'],
        {'choices': [C('kormanypart', 'A vidéki nyílt szavazás a kormánypárt győzelmét biztosította, és háttérbe szorította az ellenzéket.'),
                     C('ellenzek', 'Az ellenzéki pártok nyertek, mert a nyílt szavazás miatt a választók bátrabban kiálltak a véleményükért.'),
                     C('nok', 'A nők elvesztették a választójogukat, mert nyílt szavazáson csak a családfő nyilatkozhatott a háztartás nevében.'),
                     C('europai', 'Semmilyen, mert ekkor Európa legtöbb országában szintén nyíltan szavaztak a vidéki kerületekben.')],
         'solution': 'kormanypart'},
        ['E-valasztas'], T('174–175') + [KOV('9.1 nyílt és titkos szavazás')],
        ['Ki ellenőrizhette, kire szavaz egy bérlő vagy egy községi alkalmazott?',
         'A jegyző szerint Európában máshol ekkor már nem volt nyílt szavazás.'],
        'Bethlen 1922-ben rendelettel szűkítette a választójogot, és vidéken visszaállította a nyílt szavazást; titkos szavazás csak Budapesten és a törvényhatósági jogú városokban maradt. A nyílt szavazás a helyi hatóságok és a munkaadók nyomása miatt biztosította a kormánypárt nagy többségét, az ellenzék pedig háttérbe szorult. Európában ekkor már sehol nem szavaztak nyíltan.',
        'Olvasd el a választási hirdetményt!',
        'Melyik bizonyítékkal igazolod a választ?', 'A választási hirdetmény kell.'))
    return P

# =====================================================================================  II. JOBBRATOLÓDÁS (1931–1939)
jobbra_ch = {
    'id': 'jobbra', 'title': 'Jobbratolódás', 'eraLabel': '1931–1939', 'seal': '1938',
    'gateText': 'A világválságtól Gömbösön és a győri programon át a bécsi döntésig és a zsidótörvényekig',
    'startSceneId': 'piac',
    'finalCase': {
        'id': 'ZARO-JOBBRA', 'title': 'A hamis bejegyzés',
        'prompt': 'Az 1930-as évek rekordcsomagjának öt bejegyzéséből egy hamis. Melyik?',
        'statements': [
            C('a', 'Gömbös Gyula 1932 és 1936 között volt miniszterelnök; Nemzeti Munkaterve az „öncélú nemzeti állam” kiépítését hirdette.'),
            C('b', 'Darányi Kálmán kormánya 1938-ban hirdette meg a győri programot, amely egymilliárd pengőt fordított főként honvédelmi célokra.'),
            C('c', 'Az 1938. november 2-i első bécsi döntés Pozsonyt és Nyitrát is visszajuttatta Magyarországnak.'),
            C('d', 'A második zsidótörvény (1939) már nemcsak az izraelita vallásúakra, hanem a kikeresztelkedett zsidó származásúakra is vonatkozott.'),
            C('e', '1939 márciusában a magyar honvédség önálló katonai akcióval vette birtokba Kárpátalja jelentős részét.')],
        'falseStatementId': 'c',
        'evidencePrompt': 'Válassz ki pontosan két bizonyítékot, amely cáfolja a hamis bejegyzést!',
        'evidenceCount': 2, 'evidenceMustInclude': ['E-becsi'], 'evidenceAlsoRelevant': ['E-kassa'],
        'wrongFeedback': 'Ezt a bejegyzést a nyomozás bizonyítékai alátámasztják. Keresd azt, amelyik ellentmond valamelyik iratnak.',
        'evidenceWrongFeedback': 'A döntőbírósági határozat mellé az a feljegyzés kell, amely helyben rögzítette, mely városok tértek vissza.',
        'hints': ['Melyik bejegyzés szól a visszacsatolt városokról?',
                  'A határozat kivonata és a kassai feljegyzés szerint Pozsony és Nyitra Szlovákiánál maradt.'],
        'explanation': 'Az 1938. november 2-i első bécsi döntés (német–olasz döntőbíráskodás) a Felvidék déli, magyar többségű sávját juttatta vissza Magyarországnak – köztük Kassát, Komáromot, Érsekújvárt, Losoncot, Rimaszombatot, Ungvárt és Munkácsot. Pozsony és Nyitra Szlovákia része maradt.',
        'textbookRefs': T('197', '218')
    }
}

jobbra_scenes = [
    {'id': 'piac', 'chapterId': 'jobbra', 'title': 'Vásártér egy alföldi mezővárosban', 'eraLabel': 'Kecskemét környéke, 1932', 'era': 'jobbra',
     'image': 'assets/scenes/piac.svg',
     'imageAlt': 'Korabeli nyomat modorú kép egy alföldi vásártérről: gabonászsákok, árakat mutató tábla, a háttérben templomtorony. Elöl három tanú.',
     'intro': 'Vásárnap egy alföldi mezővárosban. A gabona alig kel el, az árak a fele sem a néhány évvel korábbinak. A gazdák adósságokról, árverésekről és a bezárt bankokról beszélnek.',
     'requires': [],
     'hotspots': [
         hs('h-gazda', 22, 64, 'Kis Bálint, középparaszt', type='witness', witnessId='w-gazda'),
         hs('h-munkanelk', 50, 64, 'Horváth Jenő, munkanélküli lakatos', type='witness', witnessId='w-munkanelk'),
         hs('h-penztaros', 78, 64, 'Szőke Margit, takarékpénztári pénztáros', type='witness', witnessId='w-penztaros'),
         hs('h-artabla', 13, 30, 'Ártábla a piacon', type='evidence', evidenceId='E-arak',
            description='Krétával írt ártábla: a búza és a vasáru ára néhány év alatt.'),
         hs('h-plakat', 63, 50, 'Kifüggesztett hirdetmény', type='evidence', evidenceId='E-bankzarlat',
            description='Hatósági hirdetmény a takarékpénztár ajtaján az 1931. júliusi bankzárlatról.')]},
    {'id': 'kavehaz', 'chapterId': 'jobbra', 'title': 'Egy pesti kávéház', 'eraLabel': 'Budapest, 1932–1938', 'era': 'jobbra',
     'image': 'assets/scenes/kavehaz.svg',
     'imageAlt': 'Korabeli nyomat modorú kép egy budapesti kávéházról: márványasztalok, újságtartó, a falon újságkivágások. Elöl három tanú.',
     'intro': 'A kávéházban mindenki újságot olvas: új miniszterelnök, új program, Németországban Hitler került hatalomra. Az asztaloknál a kormány irányváltásairól és a szélsőjobboldal erősödéséről vitatkoznak.',
     'requires': ['J01-1', 'J01-2', 'J01-3'],
     'hotspots': [
         hs('h-ujsagiro', 22, 64, 'Dénes Pál, újságíró', type='witness', witnessId='w-ujsagiro'),
         hs('h-szaksz', 50, 64, 'Major Teréz, szakszervezeti titkár', type='witness', witnessId='w-szaksz'),
         hs('h-mernok', 78, 64, 'Lukács Béla, győri gépészmérnök', type='witness', witnessId='w-mernok'),
         hs('h-ujsagtarto', 13, 30, 'Újságtartó', type='evidence', evidenceId='E-munkaterv',
            description='Fapálcás újságtartó egy 1932-es napilappal: a címlapon az új kormány programja.'),
         hs('h-kivagas', 87, 30, 'Újságkivágások a falon', type='evidence', evidenceId='E-kormanyok',
            description='A pincér a falra tűzte a miniszterelnökökről szóló újságcikkeket, évszámokkal.')]},
    {'id': 'kassa', 'chapterId': 'jobbra', 'title': 'Kassa, a Fő utca', 'eraLabel': 'Kassa, 1938. november', 'era': 'jobbra',
     'image': 'assets/scenes/kassa.svg',
     'imageAlt': 'Korabeli nyomat modorú kép Kassa főteréről: a háttérben a gótikus Szent Erzsébet-dóm, zászlók, virágokkal ünneplő tömeg. Elöl három tanú.',
     'intro': 'Kassa, 1938 novembere. A bécsi döntés után a magyar honvédség bevonult a városba, a lakosság virágesővel fogadta. Közben otthon az országgyűlés a zsidóságot korlátozó törvényekről vitatkozik.',
     'requires': ['J02-1', 'J02-2', 'J02-3'],
     'hotspots': [
         hs('h-polgar', 22, 64, 'Nagy Ilona, kassai tanítónő', type='witness', witnessId='w-polgar'),
         hs('h-honved', 50, 64, 'Takács Gyula, honvéd hadnagy', type='witness', witnessId='w-honved'),
         hs('h-ugyved', 78, 64, 'Dr. Kertész Pál, ügyvéd', type='witness', witnessId='w-ugyved'),
         hs('h-hatarozat', 13, 30, 'Kifüggesztett határozat', type='evidence', evidenceId='E-becsi',
            description='A városháza falán a bécsi döntőbírósági határozat magyar nyelvű kivonata.'),
         hs('h-torvenyek', 91, 52, 'Törvénylap az ügyvéd táskájában', type='evidence', evidenceId='E-zsidotorvenyek',
            description='A ládán hagyott aktatáskából kilógó Országos Törvénytár-szám a két zsidótörvény szövegével.')]},
    {'id': 'archive-jobbra', 'chapterId': 'jobbra', 'title': 'Chronos Archívum – 1930-as csomag', 'eraLabel': 'Időarchívum – jelen', 'era': 'archive',
     'image': 'assets/scenes/archive.svg',
     'imageAlt': 'A Chronos Archívum terme: polcok tekercsekkel, középen az időkapu fogaskerekes gyűrűje.',
     'intro': 'Visszatértél az archívumba. Az adatpulton ott az öt bejegyzés az 1930-as évekről. Itt zárhatod le az ügyet.',
     'requires': ['J01-1', 'J01-2', 'J01-3', 'J02-1', 'J02-2', 'J02-3', 'J03-1', 'J03-2', 'J03-3'], 'closesChapter': True, 'hotspots': []}
]

jobbra_witnesses = [
    wit('w-gazda', 'Kis Bálint', 'középparaszt, 30 holdas gazda', 'gazda', [
        'A búza ára néhány év alatt a felére sem esett. Amit eladok, egyre kevesebbet ér, amit veszek – ekét, csizmát, petróleumot –, az alig olcsóbb.',
        'Ezt hívják agrárollónak: szétnyílik a mezőgazdasági és az ipari árak ollója. A kivitelünk 60–70%-a mezőgazdasági termék, ezért minket ért a legjobban.',
        'Sok szomszédom eladósodott, a kisbirtokosok földjét elárverezik. Nézd meg az ártáblát!']),
    wit('w-munkanelk', 'Horváth Jenő', 'munkanélküli lakatos', 'munkanelk', [
        'A gyárban, ahol dolgoztam, a termelés a felére esett: az építőiparban, a gépgyártásban, a vas- és a faiparban volt a legnagyobb a visszaesés.',
        'Ha a parasztnak nincs pénze, nem vesz ekét, kályhát, ruhát. Így az ipar is megáll, és mi az utcára kerülünk.',
        'Közmunkára járok, de abból nem lehet megélni.']),
    wit('w-penztaros', 'Szőke Margit', 'takarékpénztári pénztáros', 'penztaros', [
        'A nemzetközi hitelezés megszűnt, a külföldi betétesek kivették a pénzüket. 1931 júliusában néhány napra minden bankot bezártak: bankzárlat volt.',
        'A Nemzeti Bank devizatartaléka elfogyott, ezért kötelezték a lakosságot, hogy a külföldi pénzét adja be, és pénzt csak engedéllyel lehetett kivinni az országból.',
        'Bethlen István gróf nem sokkal ezután lemondott. A kormány megszorításokkal, fizetéscsökkentéssel és elbocsátásokkal próbálkozik.'], gives='E-lanc'),
    wit('w-ujsagiro', 'Dénes Pál', 'belpolitikai újságíró', 'ujsagiro', [
        '1932 őszén Gömbös Gyula lett a miniszterelnök. Nemzeti Munkatervében „öncélú nemzeti államot” hirdetett, és sok társadalmi problémát beemelt a programjába.',
        'Kormánypártját Nemzeti Egység Pártjának nevezte el. Nyíltan rokonszenvezett az olasz fasiszta mintával, és Olaszország, Ausztria és Németország felé keresett piacot.',
        'Utódai közül Darányi Kálmán kezdetben megegyezést keresett a nyilasokkal, Imrédy Béla pedig előbb fellépett ellenük, aztán maga is jobbra fordult.'], gives='E-portrek'),
    wit('w-szaksz', 'Major Teréz', 'a textilmunkások szakszervezetének titkára', 'szaksz', [
        'A munkásság érdekeit a szakszervezetek és a Szociáldemokrata Párt képviselik. A kommunistákat a rendőrség üldözi.',
        'A falun a népi írók és a falukutatók mutatják meg a szegényparasztság nyomorát – ez a népi mozgalom.',
        'A szélsőjobboldalon Szálasi Ferenc nyilaskeresztes mozgalma egyre nő. Szálasit 1938-ban börtönre ítélték, ettől csak még népszerűbb lett.']),
    wit('w-mernok', 'Lukács Béla', 'gépészmérnök egy győri gyárban', 'mernok', [
        '1938 márciusában Darányi Kálmán miniszterelnök Győrben hirdette meg az új programot: ötéves fejlesztés, egymilliárd pengőből.',
        'A pénz nagyobbik része közvetlenül vagy közvetve honvédelmi célokat szolgál, a többi a közlekedésre és a mezőgazdaságra jut.',
        'Nálunk is fegyverkezési megrendelések jöttek. A munkanélküliség gyorsan csökkent – a gazdaság a hadiipar felé fordult.'], gives='E-gyor'),
    wit('w-polgar', 'Nagy Ilona', 'kassai tanítónő', 'polgar', [
        'Húsz évig Csehszlovákiában éltünk. Az iskolánkban egyre kevesebb órán lehetett magyarul tanítani.',
        'A bécsi döntés után a honvédség novemberben vonult be. Virágesővel fogadtuk őket, sokan sírtak az utcán.',
        'Pozsonyban és Nyitrán élő rokonaink viszont Szlovákiában maradtak. Itt a városházi feljegyzés a visszatért városokról.'], gives='E-kassa'),
    wit('w-honved', 'Takács Gyula', 'honvéd hadnagy', 'honved', [
        'A bécsi döntést Németország és Olaszország külügyminiszterei hozták meg, döntőbíróként. A kisantant ugyanabban az évben szétesett.',
        '1939 márciusában, amikor Szlovákia kikiáltotta függetlenségét és a németek bevonultak a cseh területekre, mi önálló katonai akcióval birtokba vettük Kárpátalját.',
        'Ezzel ismét közös határunk lett Lengyelországgal. Nézd meg a hadi vázlatot!'], gives='E-vazlat38'),
    wit('w-ugyved', 'Dr. Kertész Pál', 'budapesti ügyvéd', 'ugyved', [
        'Az ügyvédi kamarában az első zsidótörvény után legfeljebb húsz százalék lehet a zsidók aránya. A második még tovább ment.',
        'Már nem a vallás számít, hanem a származás: a kikeresztelkedettekre is vonatkozik. Állami hivatalban egyáltalán nem dolgozhatunk.',
        'A két törvény együtt mintegy 90 ezer embert fosztott meg az állásától. Itt a törvénylap, olvasd el.']),
]

jobbra_evidence = [
    ev('E-arak', 'A vásártéri ártábla', 'Búza és vasáru ára néhány év alatt',
       'Búza mázsája: 1928 – 26 pengő; 1932 – 12 pengő. Vaseke: 1928 – 64 pengő; 1932 – 58 pengő. '
       'Megjegyzés krétával: „Egy ekéért ma kétszer annyi búzát kell adni.” (Az adatok szemléltető, kerekített értékek.)', refs=T('188') + [KOV('9.1 agrárolló')]),
    ev('E-bankzarlat', 'Hatósági hirdetmény, 1931. július', 'Bankzárlat és devizarendelkezések',
       'A pénzintézetek kifizetései néhány napra szünetelnek. A lakosság köteles birtokában lévő külföldi fizetőeszközeit a Magyar Nemzeti Banknak beszolgáltatni, amely azokat pengőre váltja. '
       'Pénzt az országból csak a jegybank engedélyével szabad kivinni.', fictional=False, refs=T('188–189')),
    ev('E-lanc', 'Szőke Margit feljegyzése', 'Hogyan gyűrűzött be a válság?',
       'A pénztárosnő füzetéből: „Zuhannak a gabonaárak a világpiacon → a gazdák bevétele csökken, eladósodnak → nem vásárolnak ipari terméket → '
       'az ipar termelése visszaesik, nő a munkanélküliség → megszűnnek a külföldi hitelek, kiürül a jegybank → bankzárlat → a kormány megszorít, Bethlen lemond.”', refs=T('188–189')),
    ev('E-munkaterv', 'Napilap, 1932. október', 'A Nemzeti Munkaterv',
       'Az új miniszterelnök, Gömbös Gyula programja: „öncélú nemzeti állam” kiépítése; a békeszerződés revíziója minden békés eszközzel; a választójog reformja a titkosság elvén; '
       'a pengő értékállóságának védelme; a gazdaság a magántulajdon alapján, a kapitalizmus „káros kinövéseit” lenyesve.', fictional=False, refs=T('190–191')),
    ev('E-kormanyok', 'Újságkivágások a falon', 'Miniszterelnökök 1931–1939',
       'Bethlen István lemondása (1931. augusztus) – Károlyi Gyula gróf (1931–1932) – Gömbös Gyula (1932–1936, hivatalában halt meg) – Darányi Kálmán (1936–1938) – '
       'Imrédy Béla (1938–1939) – Teleki Pál gróf (1939-től, másodszor). Egy kivágás: „Szent-Györgyi Albert Nobel-díjat kapott a C-vitamin kutatásáért (1937).”', refs=T('189–195') + [KOV('9.1 személyek')]),
    ev('E-portrek', 'Dénes Pál jegyzetei a politikusokról', 'Ki kicsoda a harmincas években?',
       'Gömbös Gyula: a Nemzeti Munkaterv, a „vezérelvű” kormányzás híve. Darányi Kálmán: a győri program meghirdetője. Imrédy Béla: pénzügyi szakember, korábban a Nemzeti Bank elnöke; '
       'kormánya alatt fogadták el az első zsidótörvényt. Teleki Pál: földrajztudós, a nyilasmozgalom ellen keményen fellépett, alatta fogadták el a második zsidótörvényt. '
       'Szálasi Ferenc: a nyilaskeresztes (hungarista) mozgalom vezetője.', refs=T('190–195')),
    ev('E-gyor', 'A győri program bejelentése, 1938', 'Darányi Kálmán beszédének kivonata',
       '„A program főösszege egyezermillió, azaz kereken egymilliárd. Ennek nagyobbik része közvetlenül és részben közvetve honvédelmi célokat fog szolgálni, a többi a közlekedés, '
       'a mezőgazdaság és a szociális célok javára.” – Győr, 1938. március. (A program felgyorsította a fegyverkezést és csökkentette a munkanélküliséget.)', fictional=False, refs=T('193') + [KOV('9.1 győri program')]),
    ev('E-becsi', 'Az első bécsi döntés (kivonat)', 'Német–olasz döntőbíróság, 1938. november 2.',
       'A döntőbíróság Magyarországnak ítéli a Felvidék déli, magyar többségű sávját és Kárpátalja délnyugati részét, köztük Komáromot, Érsekújvárt, Léva, Losonc, Rimaszombat és Kassa városát, '
       'valamint Ungvárt és Munkácsot. Pozsony és Nyitra Szlovákia területén marad. A visszacsatolt terület lakossága mintegy egymillió fő.',
       fictional=False, refs=T('197', '218')),
    ev('E-kassa', 'Városházi feljegyzés, Kassa', 'Mely városok tértek vissza?',
       '„1938 novemberében a honvédség bevonult Komáromba, Érsekújvárra, Losoncra, Rimaszombatra, Kassára, Ungvárra és Munkácsra. '
       'Pozsonyban, Nyitrán és a Vág völgyében élő magyar rokonaink Szlovákiában maradtak.”'),
    ev('E-vazlat38', 'Takács hadnagy hadi vázlata', 'Városok a Felvidéken és Kárpátalján',
       'Pozsony a Duna mellett, a térkép északnyugati részén. Nyitra Pozsonytól keletre, a Nyitra folyó mentén. Komárom a Duna és a Vág találkozásánál. '
       'Losonc a Felvidék középső, déli részén, Miskolctól nyugatra. Kassa a Hernád völgyében. Ungvár az Ung mentén, Munkácstól nyugatra. '
       'Huszt a Tisza felső szakasza mellett, Kárpátalja keleti részén – 1939 márciusában került magyar kézre.'),
    ev('E-zsidotorvenyek', 'Országos Törvénytár (kivonat)', 'Az első (1938) és a második (1939) zsidótörvény',
       'Első zsidótörvény (1938): a sajtó-, a színművészeti és filmművészeti, valamint az ügyvédi, mérnöki és orvosi kamarákba, továbbá a vállalatoknál a zsidók aránya legfeljebb 20% lehet; '
       'a törvény a vallási hovatartozást vette alapul. – Második zsidótörvény (1939): származási alapon határozza meg, ki számít zsidónak, így a kikeresztelkedettekre is vonatkozik; '
       'az iparban 12%, az értelmiségi pályákon 6% a felső határ; állami alkalmazott nem lehet. A két törvény együtt mintegy 90 ezer embert fosztott meg az állásától.',
       fictional=False, refs=T('194–195') + [KOV('9.1 zsidótörvény')]),
]

def jobbra_puzzles():
    P = []
    P.append(pz('J01-1', 'piac', 'choice', 'Mi az agrárolló?', 'Kis Bálint gazda szerint „szétnyílt az olló”. Mit jelent ez?', 'A világválság hatásai',
        ['E-arak'], [],
        {'choices': [C('ollo', 'A mezőgazdasági termékek ára sokkal gyorsabban esett, mint az iparcikkeké, így a gazda bevétele kevesebbet ért.'),
                     C('vamok', 'A kormány magas vámokat vetett ki a behozott gabonára, ezért a hazai búza ára a világpiaci ár fölé emelkedett.'),
                     C('ipar', 'Az iparcikkek ára gyorsabban zuhant, mint a gabonáé, ezért a válság a gyárakat sújtotta, a gazdákat alig érintette.'),
                     C('fold', 'A nagybirtokok és a kisbirtokok közötti különbség a válság alatt eltűnt, mert a földek ára mindenütt egyformán esett.')],
         'solution': 'ollo'},
        ['E-arak'], T('188') + [KOV('9.1 agrárolló')],
        ['Hasonlítsd össze a búza és a vaseke árát 1928-ban és 1932-ben!',
         'A búza ára a felére esett, az ekéé alig változott: ugyanazért az ekéért kétszer annyi búzát kell adni.'],
        'Az agrárolló azt jelenti, hogy a mezőgazdasági termékek ára jóval gyorsabban esett, mint az iparcikkeké. Mivel Magyarország kivitelének 60–70%-át mezőgazdasági termékek adták, a válság elsősorban a parasztságot sújtotta: eladósodás és csődök következtek, és ez az ipar keresletét is visszavetette.',
        'Vesd össze a két termék árát a táblán!',
        'Melyik bizonyítékkal igazolod a választ?', 'Az ártábla kell.'))
    P.append(pz('J01-2', 'piac', 'order', 'A válság láncreakciója', 'Állítsd sorrendbe, hogyan gyűrűzött be a gazdasági világválság Magyarországra!', 'A világválság hatásai',
        ['E-lanc'], ['J01-1'],
        {'items': [C('arak', 'Zuhannak a gabonaárak a világpiacon.'), C('adossag', 'A gazdák bevétele csökken, eladósodnak.'),
                   C('kereslet', 'Visszaesik az ipari termékek iránti kereslet.'), C('munkanelk', 'Az ipar termelése visszaesik, nő a munkanélküliség.'),
                   C('bankzar', 'Megszűnnek a külföldi hitelek, bankzárlat.'), C('lemond', 'Megszorítások; Bethlen István lemond.')],
         'solution': ['arak', 'adossag', 'kereslet', 'munkanelk', 'bankzar', 'lemond'], 'orderLabel': 'ok-okozati sorrend'},
        ['E-lanc'], T('188–189'),
        ['A válság a mezőgazdaságból indult, mert az ország kivitelének nagy része mezőgazdasági termék volt.',
         'A pénzügyi összeomlás (bankzárlat) és a kormányváltás a lánc végén áll.'],
        'A világpiaci gabonaárak zuhanása a gazdák eladósodásához vezetett. Mivel a lakosság több mint fele a mezőgazdaságból élt, visszaesett az iparcikkek iránti kereslet, az ipari termelés csökkent, nőtt a munkanélküliség. A külföldi hitelek megszűntek, a jegybank tartalékai elfogytak: 1931 júliusában bankzárlat jött, a kormány megszorításokba kezdett, és Bethlen István augusztusban lemondott.',
        'Kövesd a pénztárosnő füzetében a nyilakat!',
        'Melyik bizonyíték alapján állítottad fel a sorrendet?', 'A pénztárosnő feljegyzése kell.'))
    P.append(pz('J01-3', 'piac', 'choice', 'Miért kellett beadni a dollárt?', 'Szőke Margit szerint 1931-ben a lakosságnak be kellett szolgáltatnia a külföldi pénzét. Miért?', 'A világválság hatásai',
        ['E-bankzarlat'], ['J01-1'],
        {'choices': [C('deviza', 'Elfogyott a jegybank devizatartaléka, pedig az ország külföldi adósságait és a jóvátételt ebből kellett fizetni.'),
                     C('penz', 'A kormány új pénzt akart bevezetni a pengő helyett, és ehhez minden külföldi bankjegyet be kellett vonnia.'),
                     C('haboru', 'A honvédség fegyvervásárlásra gyűjtött, mert a békeszerződés tilalma ellenére fegyverkezni kezdett.'),
                     C('nepszov', 'A Népszövetség elrendelte, hogy minden tagállam szolgáltassa be a lakosság külföldi pénzét Genfbe.')],
         'solution': 'deviza'},
        ['E-bankzarlat', 'E-lanc'], T('188–189'),
        ['Mit írt a hirdetmény a Nemzeti Banknak beszolgáltatandó pénzről?', 'A nemzetközi adósságokat csak a jegybank arany- és devizatartalékából lehetett fizetni.'],
        'A világválság idején megszűnt a nemzetközi hitelezés, a külföldiek kivonták a pénzüket. Az ország adósságait (a hitelek törlesztését és a jóvátételt) csak a Magyar Nemzeti Bank deviza- és aranytartalékából lehetett fizetni, amely 1931-re annyira lecsökkent, hogy a lakosságnak be kellett szolgáltatnia a külföldi pénzét, és korlátozták a pénz kivitelét. Ezzel egy időben néhány napos bankzárlatot rendeltek el.',
        'Olvasd el a takarékpénztár ajtaján lógó hirdetményt!',
        'Melyik bizonyítékkal igazolod a választ?', 'A hatósági hirdetmény vagy a pénztárosnő feljegyzése kell.'))
    P.append(pz('J02-1', 'kavehaz', 'classify', 'Bethlen vagy Gömbös?', 'Kinek a politikájára jellemző? Sorold be!', 'Kormánypolitika az 1930-as években',
        ['E-munkaterv', 'E-kormanyok'], [],
        {'items': [C('egyseges', 'Egységes Párt'), C('paktum', 'Megállapodás a szociáldemokratákkal (1921)'), C('olasz27', 'Barátsági szerződés Olaszországgal (1927)'),
                   C('munkaterv', 'Nemzeti Munkaterv (1932)'), C('nep', 'Nemzeti Egység Pártja'), C('oncelu', '„Öncélú nemzeti állam” jelszava')],
         'categories': [C('b', 'Bethlen István (1921–1931)'), C('g', 'Gömbös Gyula (1932–1936)')],
         'solution': {'egyseges': 'b', 'paktum': 'b', 'olasz27': 'b', 'munkaterv': 'g', 'nep': 'g', 'oncelu': 'g'}},
        ['E-munkaterv', 'E-kormanyok', 'E-portrek'], T('174', '190–191', '196'),
        ['Nézd meg az évszámokat: melyik lépés történt 1931 előtt?', 'Gömbös programja 1932 őszén jelent meg a lapokban.'],
        'Bethlen István konszolidációjához tartozott az Egységes Párt, a szociáldemokratákkal kötött 1921-es megállapodás és az 1927-es olasz barátsági szerződés. Gömbös Gyula 1932-ben hirdette meg a Nemzeti Munkatervet az „öncélú nemzeti állam” jelszavával, és a kormánypártot Nemzeti Egység Pártjává alakította.',
        'Vesd össze a lépések évszámait a miniszterelnökök hivatali idejével!',
        'Melyik két bizonyítékkal igazolod a besorolást?', 'Gömbös programja és a miniszterelnökök időrendje kell.', count=2, must=['E-munkaterv', 'E-kormanyok']))
    P.append(pz('J02-2', 'kavehaz', 'match', 'Ki kicsoda a harmincas években?', 'Párosítsd a személyeket a hozzájuk kapcsolódó eseménnyel vagy szereppel! (Két leírás felesleges.)', 'Személyek',
        ['E-portrek', 'E-kormanyok'], ['J02-1'],
        {'left': [C('gombos', 'Gömbös Gyula'), C('daranyi', 'Darányi Kálmán'), C('imredy', 'Imrédy Béla'), C('szalasi', 'Szálasi Ferenc'), C('szentgyorgyi', 'Szent-Györgyi Albert')],
         'right': [C('r-gombos', 'Meghirdette a Nemzeti Munkatervet.'), C('r-daranyi', 'Győrben bejelentette az egymilliárd pengős fejlesztési programot.'),
                   C('r-imredy', 'A Nemzeti Bank korábbi elnökeként lett miniszterelnök; kormánya alatt fogadták el az első zsidótörvényt.'),
                   C('r-szalasi', 'A nyilaskeresztes (hungarista) mozgalom vezetője.'),
                   C('r-szentgyorgyi', 'A C-vitamin kutatásáért Nobel-díjat kapott (1937).'),
                   C('r-bethlen', 'Tíz évig volt miniszterelnök, és a pengő bevezetése is az ő kormányához kötődik.'),
                   C('r-klebelsberg', 'Kultuszminiszterként tanyasi iskolákat építtetett.')],
         'solution': {'gombos': 'r-gombos', 'daranyi': 'r-daranyi', 'imredy': 'r-imredy', 'szalasi': 'r-szalasi', 'szentgyorgyi': 'r-szentgyorgyi'}},
        ['E-portrek', 'E-kormanyok', 'E-gyor'], T('177', '190–195') + [KOV('9.1 személyek')],
        ['A felesleges leírások is valódi személyekről szólnak (Bethlen, Klebelsberg) – csak ők nincsenek a bal oldali listában.',
         'Szent-Györgyi Albert neve a falra tűzött újságkivágások egyikén szerepel.'],
        'Gömbös Gyula 1932-ben hirdette meg a Nemzeti Munkatervet. Darányi Kálmán 1938-ban Győrben jelentette be az egymilliárd pengős programot. Imrédy Béla korábban a Nemzeti Bank elnöke volt; kormánya alatt fogadták el az első zsidótörvényt. Szálasi Ferenc a nyilaskeresztes mozgalom vezetője volt. Szent-Györgyi Albert 1937-ben kapott Nobel-díjat. A felesleges leírások Bethlen Istvánról és Klebelsberg Kunóról szóltak.',
        'Nézd meg újra az újságíró jegyzeteit és a falon lévő kivágásokat!',
        'Melyik bizonyíték segített a párosításban?', 'Olyan bizonyítékot válassz, amely a korszak politikusairól szól.'))
    P.append(pz('J02-3', 'kavehaz', 'choice', 'Mi volt a győri program?', 'Lukács Béla mérnök szerint Győrben „egymilliárdot” jelentettek be. Mi volt a győri program lényege?', 'Kormánypolitika az 1930-as években',
        ['E-gyor'], ['J02-1'],
        {'choices': [C('fegyver', 'Ötéves, egymilliárd pengős fejlesztési terv, amelynek nagyobbik része a honvédséget, a többi a közlekedést és a mezőgazdaságot szolgálta.'),
                     C('foldreform', 'Egymilliárd pengős földreform, amely a nagybirtokok felosztásával minden földnélküli családnak legalább tíz holdat juttatott.'),
                     C('kolcson', 'Egymilliárd pengős népszövetségi kölcsön, amelyből a világválság idején felhalmozott állami adósságokat fizették vissza.'),
                     C('iskola', 'Egymilliárd pengős iskolaépítési program, amely Klebelsberg halála után folytatta a tanyasi iskolák építését.')],
         'solution': 'fegyver'},
        ['E-gyor'], T('193') + [KOV('9.1 győri program')],
        ['Olvasd el Darányi beszédének kivonatát: mire megy a pénz nagyobbik része?', 'A programot 1938 márciusában jelentették be, Győrben.'],
        'A győri programot Darányi Kálmán miniszterelnök 1938 márciusában jelentette be. Az ötéves, egymilliárd pengős beruházási terv nagyobbik része közvetlenül vagy közvetve a honvédség fejlesztését szolgálta, a többi a közlekedést és a mezőgazdaságot. A fegyverkezés felpörgette a gazdaságot és csökkentette a munkanélküliséget, de a hadiipar felé fordította az országot.',
        'Olvasd el újra a beszéd kivonatát!',
        'Melyik bizonyítékkal igazolod a választ?', 'A győri program bejelentése kell.'))
    P.append(pz('J03-1', 'kassa', 'map', 'Visszatért városok', 'Keresd meg a városokat a vaktérképen! (Több pont van, mint helynév.)', 'Topográfia',
        ['E-vazlat38'], [],
        {'map': 'assets/maps/kozepeuropa1938.svg', 'mapId': 'kozepeuropa1938',
         'markers': [
             {'id': 'k1', 'label': '1', 'lon': 21.26, 'lat': 48.72}, {'id': 'k2', 'label': '2', 'lon': 18.09, 'lat': 48.31},
             {'id': 'k3', 'label': '3', 'lon': 22.30, 'lat': 48.62}, {'id': 'k4', 'label': '4', 'lon': 18.12, 'lat': 47.76},
             {'id': 'k5', 'label': '5', 'lon': 19.67, 'lat': 48.33}, {'id': 'k6', 'label': '6', 'lon': 17.11, 'lat': 48.14},
             {'id': 'k7', 'label': '7', 'lon': 23.29, 'lat': 48.17}, {'id': 'k8', 'label': '8', 'lon': 20.78, 'lat': 48.10},
             {'id': 'k9', 'label': '9', 'lon': 22.72, 'lat': 48.44}, {'id': 'k10', 'label': '10', 'lon': 19.04, 'lat': 47.50}],
         'items': [C('kassa', 'Kassa'), C('komarom', 'Komárom'), C('ungvar', 'Ungvár'), C('losonc', 'Losonc'), C('pozsony', 'Pozsony'), C('huszt', 'Huszt')],
         'solution': {'kassa': 'k1', 'komarom': 'k4', 'ungvar': 'k3', 'losonc': 'k5', 'pozsony': 'k6', 'huszt': 'k7'}},
        ['E-vazlat38'], T('218') + [KOV('9.1 topográfia: Felvidék, Kárpátalja')],
        ['Pozsony és Komárom a Duna mentén van; Komárom ott, ahol a Vág a Dunába ömlik.',
         'Kassa a Hernád völgyében; Ungvár Munkácstól nyugatra; Huszt a Tisza felső szakasza mellett, a térkép keleti részén.'],
        'Kassa a Hernád völgyében; Komárom a Duna és a Vág találkozásánál; Ungvár Kárpátalja nyugati részén, Munkácstól nyugatra; Losonc a Felvidék középső, déli részén – ezek 1938-ban tértek vissza. Huszt Kárpátalja keleti részén 1939 márciusában került magyar kézre. Pozsony a Duna mellett Szlovákiánál maradt. Az elterelő pontok: Nyitra, Miskolc, Munkács és Budapest.',
        'Ellenőrizd a hadi vázlat leírásait!',
        'Melyik bizonyíték alapján azonosítottad a városokat?', 'A hadnagy vázlata kell.'))
    P.append(pz('J03-2', 'kassa', 'classify', 'Melyik törvény?', 'Döntsd el, melyik zsidótörvényre jellemző az állítás!', 'A zsidótörvények',
        ['E-zsidotorvenyek'], ['J03-1'],
        {'items': [C('vallas', 'A vallási hovatartozást vette alapul.'), C('husz', 'A kamarákban és a vállalatoknál legfeljebb 20% lehetett a zsidók aránya.'),
                   C('imredy', 'Imrédy Béla kormánya idején fogadták el (1938).'), C('szarmazas', 'Származási alapon határozta meg, ki számít zsidónak.'),
                   C('kikereszt', 'A kikeresztelkedett zsidó származásúakra is vonatkozott.'), C('teleki', 'Teleki Pál kormánya idején fogadták el (1939).')],
         'categories': [C('elso', 'Első zsidótörvény'), C('masodik', 'Második zsidótörvény')],
         'solution': {'vallas': 'elso', 'husz': 'elso', 'imredy': 'elso', 'szarmazas': 'masodik', 'kikereszt': 'masodik', 'teleki': 'masodik'}},
        ['E-zsidotorvenyek', 'E-portrek'], T('194–195') + [KOV('9.1 zsidótörvény')],
        ['A második törvény szigorúbb volt: már nem a vallás, hanem a származás számított.',
         'Az újságíró jegyzetei szerint melyik miniszterelnök idején melyik törvényt fogadták el?'],
        'Az első zsidótörvény (1938, Imrédy-kormány) a vallási hovatartozás alapján a kamarákban és a vállalatoknál 20%-ban korlátozta a zsidók arányát. A második zsidótörvény (1939, Teleki-kormány) már származási alapon határozta meg, ki számít zsidónak, így a kikeresztelkedettekre is vonatkozott; az iparban 12%, az értelmiségi pályákon 6% lett a felső határ, és az állami alkalmazásból kizárta őket. A két törvény a politikai antiszemitizmus térnyerését mutatta: együtt mintegy 90 ezer embert fosztott meg az állásától, és a jogegyenlőség feladását jelentette.',
        'Olvasd el a törvénylapot és az újságíró jegyzeteit!',
        'Melyik két bizonyítékkal igazolod a besorolást?', 'A törvénytár kivonata és az újságíró jegyzetei kellenek.', count=2, must=['E-zsidotorvenyek', 'E-portrek']))
    P.append(pz('J03-3', 'kassa', 'order', 'Az évtized menete', 'Állítsd időrendbe az 1931 és 1939 közötti eseményeket!', 'Kronológia',
        ['E-kormanyok', 'E-becsi'], ['J03-1'],
        {'items': [C('bankzar', 'Bankzárlat, Bethlen István lemondása'), C('gombos', 'Gömbös Gyula miniszterelnök lesz'),
                   C('gyor', 'A győri program bejelentése'), C('becsi', 'Az első bécsi döntés'),
                   C('karpat', 'Kárpátalja birtokbavétele'), C('masodik', 'A második zsidótörvény elfogadása')],
         'solution': ['bankzar', 'gombos', 'gyor', 'becsi', 'karpat', 'masodik'], 'orderLabel': 'időrend'},
        ['E-kormanyok', 'E-becsi', 'E-gyor'], T('189–197', '218–219') + [KOV('9.1 kronológia')],
        ['1931 – 1932 – 1938 tavasza – 1938 ősze – 1939 tavasza: rendezd ehhez az eseményeket!',
         'Kárpátalját 1939 márciusában vették birtokba, a második zsidótörvényt 1939 májusában fogadták el.'],
        '1931: bankzárlat, Bethlen lemondása; 1932: Gömbös Gyula miniszterelnök; 1938. március: a győri program; 1938. november 2.: az első bécsi döntés; 1939. március: Kárpátalja birtokbavétele; 1939 tavasza: a második zsidótörvény.',
        'Vesd össze az eseményeket az újságkivágások és a határozat dátumaival!',
        'Melyik bizonyíték alapján állítottad fel a sorrendet?', 'A miniszterelnökök időrendje, a bécsi határozat vagy a győri bejelentés kell.'))
    return P

def write(path, data):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    # a térképes pontok x/y-át a make_maps.mjs írja be: ha már léteznek, megtartjuk őket
    if os.path.exists(full):
        old = json.load(open(full))
        oldm = {p['id']: {m['id']: m for m in p.get('markers', [])} for p in old.get('puzzles', [])}
        for p in data.get('puzzles', []):
            for m in p.get('markers', []):
                o = oldm.get(p['id'], {}).get(m['id'])
                if o and o.get('lon') == m['lon'] and o.get('lat') == m['lat'] and 'x' in o:
                    m['x'], m['y'] = o['x'], o['y']
    json.dump(data, open(full, 'w'), ensure_ascii=False, indent=2)

campaign = {
    'id': 'tempus-horthy', 'version': '0.1.0', 'title': 'TEMPUS',
    'subtitle': 'Trianontól a jobbratolódásig – a Horthy-korszak (1920–1939)',
    'briefing': {'speaker': 'Livia, időarchívumi koordinátor', 'portrait': 'assets/portraits/livia.svg', 'lines': [
        'Üdv újra a Chronos Archívumban, nyomozó! Ezúttal a két világháború közötti Magyarország rekordjaiba nyúlt bele valaki.',
        'Az egyik csomag a trianoni békétől Bethlen István konszolidációjáig tart, a másik a gazdasági világválságtól az 1938–39-es évekig. Mindkettőben van egy hamis bejegyzés.',
        'Két időkapu áll nyitva, bármelyikkel kezdheted. A második fejezet az elsőre épít, ezért azt javaslom, kezdd 1920-szal.',
        'Hallgasd meg a tanúkat, vizsgáld meg az iratokat, és minden döntésedet bizonyítékkal támaszd alá. Ha nehezen olvasod a szöveget, kapcsold be az olvasássegítőt.']},
    'sources': [
        {'id': 's-oh11', 'title': 'Történelem 11. tankönyv. Oktatási Hivatal, 2022 (OH-TOR11TA, TKV/2276-7/2022), VI. fejezet: A Horthy-korszak; 15. és 25. lecke',
         'rights': 'Tankönyvi tartalom saját szavakkal összefoglalva; rövid forrásrészletek oktatási célra.'},
        {'id': 's-ert', 'title': 'Bagyinszky Marianna: Történelem közép- és emelt szintű érettségi tételek, tételvázlatok – „Magyarország a két világháború között” témakör',
         'rights': 'A fogalmi, személy-, topográfiai és kronológiai minimumkövetelmények és a tételvázlatok adatai alapján.'},
        {'id': 's-jatek', 'title': 'Játékbeli rekonstrukció', 'rights': 'A játék saját, fiktív szövege; nem valódi korabeli forrás.',
         'note': 'A tanúk és a fiktív jelölésű iratok kitaláltak, de a tankönyvi tényekhez igazodnak.'}]}

json.dump(campaign, open(os.path.join(ROOT, 'content/campaign.json'), 'w'), ensure_ascii=False, indent=2)
write('content/talpra/talpra.json', {'chapter': talpra_ch, 'scenes': talpra_scenes, 'witnesses': talpra_witnesses, 'evidence': talpra_evidence, 'puzzles': talpra_puzzles()})
write('content/jobbra/jobbra.json', {'chapter': jobbra_ch, 'scenes': jobbra_scenes, 'witnesses': jobbra_witnesses, 'evidence': jobbra_evidence, 'puzzles': jobbra_puzzles()})
print('tartalom kész')
