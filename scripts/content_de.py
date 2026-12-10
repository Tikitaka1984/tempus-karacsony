"""Deutsche Inhaltsebene (content/*.de.json). Nur Texte; IDs, Lösungen und Bilder kommen aus dem ungarischen Paket."""
from overlay_common import R, write

META = {
  "subtitle": "Weihnachtsausgabe – die Geschichte von Weihnachten",
  "briefing": {
    "speaker": "Éva, Kuratorin der Ausstellung",
    "lines": [
      "Guten Abend! Schön, dass Sie helfen: Morgen eröffnet unsere Ausstellung „Die Geschichte von Weihnachten“, aber wir haben ein Problem.",
      "Jemand hat die Bildbeschriftungen abgenommen, die Zeitleiste durcheinandergebracht und eine falsche Behauptung in den Katalog geschmuggelt.",
      "Alles, was Sie brauchen, ist im Saal: Schautafeln, Vitrinen, Schaukästen, die Wanderkarte und die Tafel der Gabenbringer. Sprechen Sie auch mit Márton, Lili und Herrn Horváth!",
      "Belegen Sie jede Entscheidung mit einem Beweis. Sechs Aufgaben und ein Abschlussfall warten – in etwa einer Unterrichtsstunde sind Sie fertig. Frohe Weihnachten!"
    ]
  },
  "sources": {
    "s-forras": {
      "title": "Geprüfte Quellen: Britannica; Victoria and Albert Museum; UNESCO Österreich (Stille Nacht); National Army Museum; Imperial War Museum; Geschichtsseiten von The Coca-Cola Company; Sándor Bálint: Ünnepi kalendárium (Ungarische Elektronische Bibliothek); László Lukács: Die Verbreitung des Weihnachtsbaums (Agria 42, 2006); evangelisch.de (Wicherns Adventskranz)",
      "rights": "Fakten in eigenen Worten zusammengefasst, für den Unterricht.",
      "note": "Bilder (Wikimedia Commons; zugeschnitten, verkleinert): Dezemberblatt des Chronographen von 354 – Filocalus, gemeinfrei; Giotto: Die Krippe von Greccio (Assisi, um 1295) – gemeinfrei; John Callcott Horsley: die erste Weihnachtskarte (1843) – gemeinfrei; J. L. Williams: Der Weihnachtsbaum auf Schloss Windsor (Illustrated London News, 1848) – gemeinfrei; Thomas Nast: Merry Old Santa Claus (1881) – gemeinfrei; die Stille-Nacht-Kapelle, Oberndorf – High Contrast, CC BY 3.0 DE."
    },
    "s-terkep": {"title": "Stumme Karte: Ländergrenzen Natural Earth 1:50 m (gemeinfrei), eigene Bearbeitung", "rights": "Natural Earth – gemeinfrei."},
    "s-jatek": {
      "title": "Rekonstruktion im Spiel",
      "rights": "Eigener, fiktiver Text des Spiels; kein echtes Dokument.",
      "note": "Die Figuren und die als fiktiv gekennzeichneten Schriftstücke (Inventarliste, Notizen, Zeitungsausschnitt) sind erfunden, fassen aber Fakten aus geprüften Quellen zusammen."
    }
  }
}

CH = {
  "title": "Die vertauschte Ausstellung",
  "eraLabel": "Die Geschichte von Weihnachten",
  "gateText": "Vom Fest am 25. Dezember über Krippe, Weihnachtsbaum und Weihnachtskarte bis zum heutigen Weihnachtsmann",
  "finalCase": {
    "title": "Der falsche Katalogeintrag",
    "prompt": "Einer der fünf hervorgehobenen Einträge im Ausstellungskatalog ist falsch. Welcher?",
    "statements": {
      "a": "Der früheste schriftliche Beleg für die Feier von Weihnachten am 25. Dezember stammt aus Rom, aus dem Jahr 336.",
      "b": "Die erste lebende Krippe stellte der heilige Franz von Assisi 1223 im italienischen Greccio dar.",
      "c": "„Stille Nacht“ erklang zum ersten Mal am Heiligen Abend 1818 im österreichischen Oberndorf.",
      "d": "Die Figur des Weihnachtsmanns im roten Anzug mit weißem Bart wurde 1931 von einer Coca-Cola-Werbung erfunden.",
      "e": "Die erste gedruckte Weihnachtskarte erschien 1843 in London im Auftrag von Henry Cole."
    },
    "evidencePrompt": "Wähle genau zwei Beweise aus, die den falschen Eintrag widerlegen!",
    "wrongFeedback": "Dieser Eintrag wird von den Objekten und Beschriftungen der Ausstellung gestützt. Suche den, der einem davon widerspricht.",
    "evidenceWrongFeedback": "Du brauchst Lilis Notiz zu den Zeichnungen aus dem 19. Jahrhundert und dazu ein Schriftstück, das ebenfalls von der Herkunft des rot gekleideten Weihnachtsmanns handelt.",
    "hints": [
      "Welcher Eintrag behauptet etwas, das schon auf einer Zeichnung aus dem 19. Jahrhundert zu sehen ist?",
      "Thomas Nast zeichnete den Weihnachtsmann schon ab den 1860er-Jahren und kleidete ihn in Rot – lange vor Coca-Cola."
    ],
    "explanation": "Coca-Cola hat den rot gekleideten Weihnachtsmann nicht erfunden. Der amerikanische Zeichner Thomas Nast zeichnete ihn ab den 1860er-Jahren fast dreißig Jahre lang für Harper’s Weekly und änderte die Farbe seines Mantels von Braun zu Rot; auf der Zeichnung „Merry Old Santa Claus“ von 1881 trägt er bereits einen roten Anzug und einen weißen Bart. Die ab 1931 gemalten Coca-Cola-Werbebilder von Haddon Sundblom haben dieses Bild nur vereinheitlicht und weltweit verbreitet – das räumt das Unternehmen selbst ein.",
    "textbookRefs": R("Thomas Nast und der Weihnachtsmann", "Coca-Cola und der Weihnachtsmann (1931)"),
    "correctedRecord": "Das Bild des Weihnachtsmanns im roten Anzug mit weißem Bart prägten im 19. Jahrhundert die Zeichnungen von Thomas Nast; Coca-Cola hat es ab 1931 mit den Gemälden von Haddon Sundblom nur vereinheitlicht und weltweit verbreitet."
  }
}

SCENES = {
  "kiallitas": {
    "title": "Ausstellungssaal – „Die Geschichte von Weihnachten“",
    "eraLabel": "Stadtmuseum, der Abend vor der Eröffnung",
    "imageAlt": "Illustration des weihnachtlich geschmückten Ausstellungssaals: Lichterkette, römische Schautafel, Wanderkarte, mittelalterliche Vitrine mit Krippe, Weihnachtsbaum, zwei Schaukästen, die Tafel der Gabenbringer, ein Zeitungsausschnitt auf der Bank und vorn drei Figuren.",
    "intro": "Morgen eröffnet die Ausstellung „Die Geschichte von Weihnachten“, aber jemand hat die Bildbeschriftungen vertauscht und eine falsche Behauptung in den Katalog geschmuggelt. Im Saal ist alles, womit du Ordnung schaffen kannst. Sprich auch mit dem Restaurator, der Ausstellungsführerin und dem pensionierten Lehrer!",
    "hotspots": {
      "h-marton": {"label": "Márton Fekete, Restaurator"},
      "h-lili": {"label": "Lili Szabó, Ausstellungsführerin"},
      "h-gyula": {"label": "Gyula Horváth, pensionierter Geschichtslehrer"},
      "h-roma": {"label": "Römische Schautafel", "action": {"description": "Eine Tafel über das antike Rom: Winterfeste und der erste Beleg für das Datum 25. Dezember."}},
      "h-terkep": {"label": "Wanderkarte", "action": {"description": "Eine große Karte über die „Reise“ der Weihnachtsbräuche, mit roten Punkten."}},
      "h-tarlo": {"label": "Mittelalterliche Vitrine", "action": {"description": "In der Vitrine eine kleine Krippe und die Kopie eines Bildes des heiligen Nikolaus."}},
      "h-fa": {"label": "Weihnachtsbaum", "action": {"description": "Die Karte neben dem Baum erzählt die Geschichte des Weihnachtsbaums."}},
      "h-xix": {"label": "Schaukasten: 19. Jahrhundert", "action": {"description": "Im Schaukasten ein Adventskranz, Noten und die Kopie einer alten Weihnachtskarte."}},
      "h-naptar": {"label": "Schaukasten: Kalender", "action": {"description": "Alte Kalender: Warum ist Weihnachten nicht überall am 25. Dezember?"}},
      "h-tablo": {"label": "Die Tafel der Gabenbringer", "action": {"description": "Sechs Bilder dazu, wer in den verschiedenen Ländern Europas die Geschenke bringt."}},
      "h-ujsag": {"label": "Zeitungsausschnitt auf der Bank", "action": {"description": "Ein ausgeschnittener Artikel über Coca-Cola und den Weihnachtsmann."}}
    }
  },
  "katalogus": {
    "title": "Das Büro der Kuratorin – Prüfung des Katalogs",
    "eraLabel": "Stadtmuseum, vor Mitternacht",
    "imageAlt": "Illustration des Büros der Kuratorin: Winternacht in den Fenstern, auf dem Schreibtisch die ausgedruckten Katalogseiten und eine Lupe.",
    "intro": "Du hast alle Aufgaben gelöst. Auf dem Schreibtisch liegen die fünf hervorgehobenen Katalogeinträge: einer davon ist falsch. Hier kannst du den Fall abschließen."
  }
}

WITNESSES = {
  "w-marton": {"name": "Márton Fekete", "role": "Restaurator", "lines": [
    "Gestern Abend hing noch jedes Bild an seinem Platz. Am Morgen hatte jemand die Beschriftungen abgenommen – jetzt hängen sechs Bilder ohne Beschriftung da.",
    "Hier ist meine Inventarliste: Ich habe jedes Objekt beschrieben, nur die Nummern sind durcheinandergeraten. Daraus kann man herausfinden, welches Bild welches ist.",
    "Eins verrate ich dir: Darunter sind ein römisches Kalenderblatt von 354, die Kopie eines Giotto-Freskos und eine alte amerikanische Zeichnung eines Pfeife rauchenden Weihnachtsmanns."]},
  "w-lili": {"name": "Lili Szabó", "role": "Ausstellungsführerin, Studentin", "lines": [
    "Morgen führe ich die erste Gruppe. Den Teil über den Weihnachtsmann habe ich schon geschrieben – hier, meine Notiz!",
    "Die Kinder fragen immer, ob es stimmt, dass Coca-Cola den rot gekleideten Weihnachtsmann erfunden hat. Die Antwort steht in meiner Notiz.",
    "Auf der Karte zeige ich auch, wo die einzelnen Bräuche entstanden sind: von Rom bis London."]},
  "w-gyula": {"name": "Gyula Horváth", "role": "pensionierter Geschichtslehrer, Besucher", "lines": [
    "Ich habe vierzig Jahre lang Geschichte unterrichtet. Wissen Sie, rund um Weihnachten gibt es unzählige Legenden – manchmal ist es schwer, sie von den Fakten zu trennen.",
    "Man könnte meinen, Cromwell hätte Weihnachten ganz allein verboten oder Luther hätte den ersten Weihnachtsbaum aufgestellt. Ganz so war es aber nicht!",
    "Ich habe mir ein paar Fälle notiert. Nehmen Sie sie ruhig mit, vielleicht helfen sie."]}
}

EVIDENCE = {
  "E-roma": {"title": "Römische Schautafel", "short": "Winterfeste und der 25. Dezember im antiken Rom",
    "text": "Die Saturnalien waren das Fest des Gottes Saturn am 17. Dezember; später wurden sie zu einer Feier ausgedehnt, die bis zum 23. Dezember dauerte. Kaiser Aurelian erhob 274 den Kult des Unbesiegten Sonnengottes (Sol Invictus) in den Rang eines Reichskults. Der früheste schriftliche Beleg für die Feier von Weihnachten am 25. Dezember ist in einer 354 zusammengestellten römischen Kalendersammlung (Chronograph des Filocalus) erhalten: Demnach feierte die römische Kirche bereits 336 an diesem Tag. Derselbe Kalender verzeichnet den 25. Dezember auch als Geburtstag des Unbesiegten Sonnengottes. Wie eng die beiden Feste zusammenhängen, ist in der Forschung bis heute umstritten.",
    "textbookRefs": R("Chronograph des Filocalus (Britannica)", "Saturnalien (Britannica)")},
  "E-terkep": {"title": "Legende der Wanderkarte", "short": "Wo ist welcher Brauch entstanden?",
    "text": "Bethlehem – Judäa, an der Ostküste des Mittelmeers, südlich von Jerusalem. Rom – in der Mitte Italiens, am Tiber. Myra – an der Südküste Kleinasiens, in der heutigen Türkei (Demre). Oberndorf – bei Salzburg, an der Salzach, im heutigen Österreich. Hamburg – in Norddeutschland, nahe der Elbmündung. London – an der Themse, in England.",
    "textbookRefs": R("Die Wanderkarte")},
  "E-kozepkor": {"title": "Beschriftung der mittelalterlichen Vitrine", "short": "Der heilige Nikolaus und die erste Krippe",
    "text": "Der heilige Nikolaus von Myra war im 4. Jahrhundert Bischof von Myra in Kleinasien; sein Gedenktag ist der 6. Dezember. Der Legende nach beschenkte er Menschen heimlich, durch das Fenster – daher kommt das Schenken am Nikolaustag. An Weihnachten 1223 stellte der heilige Franz von Assisi in einer Höhle bei Greccio die erste lebende Krippe dar, mit Futterkrippe, Ochs und Esel. Giotto hat diese Szene in Assisi gemalt.",
    "textbookRefs": R("Der heilige Nikolaus (Sándor Bálint: Ünnepi kalendárium)", "Greccio, 1223 (Britannica)")},
  "E-fa": {"title": "Karte neben dem Weihnachtsbaum", "short": "Der Weg des Weihnachtsbaums",
    "text": "Der geschmückte Weihnachtsbaum verbreitete sich im 16. Jahrhundert im deutschen Sprachraum, vor allem in protestantischen Familien. Die Geschichte, dass Martin Luther den ersten Baum mit Kerzen aufgestellt habe, ist nur Überlieferung; Belege gibt es dafür nicht. In England machten ihn Königin Victoria und Prinz Albert populär: 1848 veröffentlichte eine illustrierte Zeitung eine Zeichnung des Weihnachtsbaums auf Schloss Windsor. In Ungarn stellte der Überlieferung nach Teréz Brunszvik 1824 den ersten Weihnachtsbaum auf; laut Forschung stand 1828 sicher ein Baum in dem von ihr gegründeten Kindergarten in Krisztinaváros (Buda).",
    "textbookRefs": R("Die Verbreitung des Weihnachtsbaums (László Lukács, Agria 42)", "Windsor, 1848 (Illustrated London News)")},
  "E-xix": {"title": "Beschriftungen des Schaukastens zum 19. Jahrhundert", "short": "Stille Nacht, Adventskranz, Weihnachtskarte",
    "text": "Den Text von „Stille Nacht“ schrieb Joseph Mohr 1816; Franz Xaver Gruber vertonte ihn, und das Lied erklang zum ersten Mal am 24. Dezember 1818 im österreichischen Oberndorf. Den Adventskranz erfand Johann Hinrich Wichern 1839 in Hamburg, in dem von ihm geleiteten Kinderheim: Auf einem Wagenrad wurde jeden Tag eine weitere Kerze angezündet. Die erste gedruckte Weihnachtskarte zeichnete John Callcott Horsley 1843 in London im Auftrag von Henry Cole; sie erschien in tausend Exemplaren.",
    "textbookRefs": R("Stille Nacht (UNESCO Österreich)", "Wicherns Adventskranz", "Die erste Weihnachtskarte (V&A)")},
  "E-naptar": {"title": "Beschriftung des Kalenderschaukastens", "short": "Warum gibt es mehrere Weihnachten?",
    "text": "Die westlichen Kirchen feiern Weihnachten nach dem Gregorianischen Kalender am 25. Dezember. Ein Teil der östlichen Kirchen – etwa die russisch-orthodoxe Kirche – hält am 25. Dezember des alten Julianischen Kalenders fest; dieser Tag fällt heute nach dem Gregorianischen Kalender auf den 7. Januar. Der 6. Januar, Epiphanias (das Fest der Heiligen Drei Könige), ist in vielen Ländern auch der Tag der Bescherung.",
    "textbookRefs": R("Julianischer und Gregorianischer Kalender")},
  "E-ajandek": {"title": "Die Tafel der Gabenbringer", "short": "Wer bringt die Geschenke?",
    "text": "Ungarn: am Heiligen Abend das Christkind (Jézuska); am 6. Dezember der Nikolaus (Mikulás). Italien: am 6. Januar die Befana, die gütige alte Frau. Spanien: in der Nacht vom 5. auf den 6. Januar die Heiligen Drei Könige. Niederlande: am Abend des 5. Dezember Sinterklaas. Russland: an Silvester Ded Moros (Väterchen Frost). Vereinigte Staaten: in der Nacht vom 24. auf den 25. Dezember Santa Claus. In Österreich und Bayern bringt der Krampus keine Geschenke, sondern erschreckt die unartigen Kinder.",
    "textbookRefs": R("Gabenbringer in Europa")},
  "E-ujsag": {"title": "Zeitungsausschnitt: „Wer hat den Weihnachtsmann rot angezogen?“", "short": "Coca-Cola und der Weihnachtsmann",
    "text": "Laut dem Artikel beauftragte Coca-Cola 1931 den Maler Haddon Sundblom, Bilder des Weihnachtsmanns für seine Werbung zu malen; sie erschienen jahrzehntelang und vereinheitlichten weltweit das Bild des rundlichen, lächelnden, rot gekleideten Weihnachtsmanns. Der Artikel zitiert auch die Mitteilung des Unternehmens selbst: Der Weihnachtsmann sei schon lange vor Sundblom im roten Mantel aufgetreten."},
  "E-leltar": {"title": "Mártons Inventarliste", "short": "Beschreibung der sechs Bilder (ohne Nummern)",
    "text": "Die Einträge der Liste: Dezemberblatt des römischen Kalenders von 354 – lateinische Inschrift um die Monatsfigur. Giottos Fresko – der heilige Franziskus an der Krippe von Greccio, umgeben von Mönchen und Gläubigen. Die erste gedruckte Weihnachtskarte (1843) – eine Familie stößt am Tisch an, darunter die Aufschrift „A Merry Christmas“. Der Weihnachtsbaum von Victoria und Albert (1848) – ein Stich des Baums mit Kerzen auf Schloss Windsor. Thomas Nasts Zeichnung (1881) – Pfeife rauchender Weihnachtsmann mit weißem Bart im roten Anzug, mit Spielzeug. Die Stille-Nacht-Kapelle – eine kleine, runde Kapelle mit Zwiebelturm auf einem Hügel in Oberndorf."},
  "E-nast": {"title": "Lilis Notiz für die Führung", "short": "Thomas Nast und der rot gekleidete Weihnachtsmann",
    "text": "Der amerikanische Zeichner Thomas Nast zeichnete den Weihnachtsmann ab den 1860er-Jahren fast 30 Jahre lang für Harper’s Weekly. Er machte ihn rundlich und fröhlich und änderte die Farbe seines Mantels von Braun zu Rot. Auf der Zeichnung „Merry Old Santa Claus“ von 1881 trägt er bereits einen roten Anzug und einen weißen Bart – ein halbes Jahrhundert vor der Coca-Cola-Werbung. Auch diese Zeichnung ist in der Ausstellung zu sehen."},
  "E-tevhit": {"title": "Notizen von Herrn Horváth", "short": "Irrtümer und Fakten",
    "text": "In England schaffte 1647 das Parlament – nicht Cromwell allein – die Feier von Weihnachten per Verordnung ab; das Verbot galt bis 1660. An Weihnachten 1914 hielten an einigen Abschnitten der Westfront britische und deutsche Soldaten einen spontanen Waffenstillstand und trafen sich im Niemandsland. Die Saturnalien fanden nicht am 25. Dezember statt, sondern begannen am 17. Dezember. Dafür, dass Martin Luther den ersten Weihnachtsbaum aufgestellt habe, gibt es keinen Beleg."}
}

PUZZLES = {
  "K1": {"title": "Die Zeitleiste",
    "prompt": "Von der Zeitleiste der Ausstellung sind die Jahreszahlen abgefallen. Bringe die Ereignisse in die zeitliche Reihenfolge, beginnend mit dem frühesten!",
    "topic": "Chronologie",
    "items": {"aurelianus": "Aurelian erhebt den Kult des Unbesiegten Sonnengottes zum Reichskult",
              "roma336": "In Rom wird Weihnachten bereits am 25. Dezember gefeiert",
              "greccio": "Franz von Assisi stellt in Greccio eine lebende Krippe dar",
              "csendes": "„Stille Nacht“ erklingt zum ersten Mal",
              "koszoru": "Wichern fertigt den ersten Adventskranz an",
              "kepeslap": "Die erste gedruckte Weihnachtskarte erscheint"},
    "orderLabel": "zeitliche Reihenfolge",
    "wrongFeedback": "Vergleiche die Reihenfolge mit den Jahreszahlen auf den Schautafeln und in den Vitrinen!",
    "evidencePrompt": "Mit welchem Beweis belegst du die Reihenfolge?",
    "evidenceWrongFeedback": "Du brauchst die Beschriftung der römischen Schautafel, der mittelalterlichen Vitrine oder des Schaukastens zum 19. Jahrhundert.",
    "hints": ["Zwei Ereignisse fanden in der Antike statt, eines im Mittelalter und drei im 19. Jahrhundert.",
              "Die drei aus dem 19. Jahrhundert: 1818 (Stille Nacht), 1839 (Adventskranz), 1843 (Weihnachtskarte)."],
    "explanation": "Aurelian und der Unbesiegte Sonnengott (274) – der erste römische Beleg für Weihnachten am 25. Dezember (336) – die Krippe des heiligen Franziskus in Greccio (1223) – die Uraufführung von „Stille Nacht“ (1818) – Wicherns Adventskranz (1839) – die erste gedruckte Weihnachtskarte (1843).",
    "textbookRefs": R("Die Geschichte von Weihnachten – Zeitleiste")},
  "K2": {"title": "Welches Bild, welches Objekt?",
    "prompt": "Von den sechs Bildern sind die Beschriftungen verschwunden. Ordne die Bilder den Objekten zu! (Zwei Beschriftungen bleiben übrig.)",
    "topic": "Bilderkennung",
    "left": {f"f{i}": f"Bild {i}" for i in range(1, 7)},
    "right": {"r-naptar": "Dezemberblatt des römischen Kalenders von 354",
              "r-greccio": "Giottos Fresko der Krippe von Greccio",
              "r-kepeslap": "Die erste gedruckte Weihnachtskarte (1843)",
              "r-windsor": "Der Weihnachtsbaum von Victoria und Albert (1848)",
              "r-nast": "Thomas Nasts Weihnachtsmann-Zeichnung (1881)",
              "r-oberndorf": "Die Stille-Nacht-Kapelle, Oberndorf",
              "r-koszoru": "Wicherns Adventskranz",
              "r-truce": "Soldaten im Niemandsland, 1914"},
    "wrongFeedback": "Sieh dir Mártons Inventarliste und die typischen Details der Bilder noch einmal an!",
    "evidencePrompt": "Mit welchem Beweis belegst du die Zuordnung?",
    "evidenceWrongFeedback": "Du brauchst Mártons Inventarliste, den Schaukasten zum 19. Jahrhundert oder die Karte neben dem Weihnachtsbaum.",
    "hints": ["Achte auf typische Details: lateinische Inschrift, Mönche, eine anstoßende Familie, ein Baum mit Kerzen und der Königsfamilie, ein Weihnachtsmann mit Pfeife, eine Kapelle mit Zwiebelturm.",
              "Auf dem Bild mit der anstoßenden Familie steht eine englische Aufschrift; auf dem Stich steht das Königspaar neben dem Baum."],
    "explanation": "Das Dezemberblatt des römischen Kalenders (1) ist eine Monatsfigur mit lateinischer Inschrift; Giottos Fresko (2) zeigt den heiligen Franziskus an der Krippe von Greccio; auf der ersten Weihnachtskarte (3) stößt eine Familie an; auf dem Stich aus Windsor (4) stehen Victoria und Albert neben dem Baum mit Kerzen; Nasts Zeichnung (5) zeigt einen rot gekleideten Weihnachtsmann mit Pfeife; die Stille-Nacht-Kapelle (6) ist ein runder Bau mit Zwiebelturm. Die Beschriftungen zum Adventskranz und zum Waffenstillstand blieben übrig.",
    "textbookRefs": R("Die Bilder der Ausstellung")},
  "K3": {"title": "Wo ist der Brauch entstanden?",
    "prompt": "Auf der Wanderkarte fehlen die Ortsnamen. Finde die Orte auf der stummen Karte! (Es gibt mehr Punkte als Ortsnamen.)",
    "topic": "Topografie",
    "items": {"betlehem": "Bethlehem", "roma": "Rom", "myra": "Myra", "oberndorf": "Oberndorf", "hamburg": "Hamburg", "london": "London"},
    "wrongFeedback": "Vergleiche die Punkte mit der Legende der Wanderkarte!",
    "evidencePrompt": "Anhand welches Beweises hast du die Orte bestimmt?",
    "evidenceWrongFeedback": "Du brauchst die Legende der Wanderkarte.",
    "hints": ["Bethlehem liegt an der Ostküste des Mittelmeers, Myra an der Südküste Kleinasiens.",
              "Oberndorf liegt am Nordrand der Alpen bei Salzburg; Hamburg liegt in Norddeutschland, nahe der Nordsee."],
    "explanation": "Bethlehem (7) an der Ostküste des Mittelmeers, Myra (1) an der Südküste Kleinasiens, Rom (5) in der Mitte Italiens, Oberndorf (3) bei Salzburg, Hamburg (9) in Norddeutschland, London (4) an der Themse. Die Ablenkungspunkte: Paris (2), Krakau (6) und Athen (8).",
    "textbookRefs": R("Die Wanderkarte")},
  "K4": {"title": "Wer bringt die Geschenke?",
    "prompt": "Von der Tafel sind die Namen abgefallen. Ordne den Ländern ihren Gabenbringer zu! (Eine Beschreibung bleibt übrig.)",
    "topic": "Bräuche in Europa",
    "left": {"hu": "Ungarn", "it": "Italien", "es": "Spanien", "nl": "Niederlande", "ru": "Russland", "us": "Vereinigte Staaten"},
    "right": {"r-jezuska": "Am Heiligen Abend das Christkind (Jézuska)",
              "r-befana": "Am 6. Januar die Befana, die gütige alte Frau",
              "r-kiralyok": "In der Nacht zum 6. Januar die Heiligen Drei Könige",
              "r-sinterklaas": "Am Abend des 5. Dezember Sinterklaas",
              "r-moroz": "An Silvester Ded Moros (Väterchen Frost)",
              "r-santa": "In der Nacht zum 25. Dezember Santa Claus",
              "r-krampusz": "Der Krampus, der die unartigen Kinder erschreckt"},
    "wrongFeedback": "Lies die Tafel der Gabenbringer noch einmal!",
    "evidencePrompt": "Mit welchem Beweis belegst du die Zuordnung?",
    "evidenceWrongFeedback": "Du brauchst die Tafel der Gabenbringer.",
    "hints": ["Zwei Gabenbringer gehören zum 6. Januar: der eine ist eine alte Frau, der andere eine Gruppe von drei.",
              "Der Krampus bringt keine Geschenke – er ist die überzählige Beschreibung. Sinterklaas ist niederländisch, Ded Moros russisch."],
    "explanation": "Ungarn – das Christkind (Jézuska); Italien – die Befana (6. Januar); Spanien – die Heiligen Drei Könige (5./6. Januar); Niederlande – Sinterklaas (5. Dezember); Russland – Ded Moros (Silvester); Vereinigte Staaten – Santa Claus (24./25. Dezember). Der Krampus ist kein Gabenbringer.",
    "textbookRefs": R("Gabenbringer in Europa")},
  "K5": {"title": "Fakt oder Legende?",
    "prompt": "Herr Horváth sagt, es gebe viele Legenden. Ordne die Aussagen ein: belegter Fakt oder Legende bzw. Irrtum?",
    "topic": "Quellenkritik",
    "items": {"parlament": "In England schaffte 1647 das Parlament die Feier von Weihnachten ab.",
              "cromwell": "Cromwell hat Weihnachten ganz allein verboten.",
              "truce": "An Weihnachten 1914 trafen sich britische und deutsche Soldaten im Niemandsland.",
              "saturnalia": "Die römischen Saturnalien fanden am 25. Dezember statt.",
              "miklos": "Der heilige Nikolaus war im 4. Jahrhundert Bischof von Myra in Kleinasien.",
              "luther": "Martin Luther stellte den ersten Weihnachtsbaum mit Kerzen auf.",
              "wichern": "Der erste Adventskranz entstand 1839 in Hamburg.",
              "brunszvik": "Teréz Brunszviks Baum von 1824 ist nachweislich der erste Weihnachtsbaum in Ungarn."},
    "categories": {"teny": "Belegter Fakt", "legenda": "Legende oder Irrtum"},
    "wrongFeedback": "Vergleiche die Aussagen mit den Notizen von Herrn Horváth und den Beschriftungen – achte auf übertreibende Wörter!",
    "evidencePrompt": "Mit welchem Beweis belegst du die Einordnung?",
    "evidenceWrongFeedback": "Du brauchst die Notizen von Herrn Horváth oder eine der Beschriftungen (Weihnachtsbaum, römische Schautafel, mittelalterliche Vitrine, Schaukasten zum 19. Jahrhundert).",
    "hints": ["Vier Aussagen sind Fakten, vier sind Legenden. Achte auf übertreibende Wörter: „ganz allein“, „nachweislich“.",
              "Teréz Brunszviks Baum von 1824 ist nur Überlieferung; der sichere Beleg stammt von 1828. Das Verbot erließ das Parlament, nicht Cromwell allein."],
    "explanation": "Fakten: das englische Parlamentsverbot von 1647, der Weihnachtsfrieden von 1914, das Bischofsamt des heiligen Nikolaus in Myra und Wicherns Kranz von 1839. Legende oder Irrtum: dass Cromwell Weihnachten ganz allein verboten habe, dass die Saturnalien am 25. Dezember stattfanden, dass Luther den ersten Baum mit Kerzen aufgestellt habe und dass Teréz Brunszviks Baum von 1824 nachweislich der erste gewesen sei (das ist nur Überlieferung; der sichere Beleg stammt von 1828).",
    "textbookRefs": R("Irrtümer und Fakten")},
  "K6": {"title": "Warum der 7. Januar?",
    "prompt": "Eine russische Familie feiert Weihnachten erst am 7. Januar. Was ist der Grund?",
    "topic": "Kalender",
    "choices": {"julian": "Ihre Kirche feiert den 25. Dezember des alten Julianischen Kalenders, der heute auf den 7. Januar fällt.",
                "vizkereszt": "Sie legen Weihnachten mit Epiphanias am 6. Januar zusammen und feiern am Tag danach.",
                "moroz": "Ded Moros bringt die Geschenke an Silvester, deshalb feiern sie eine Woche später.",
                "saturnalia": "Sie richten sich nach dem letzten Tag der römischen Saturnalien, der Anfang Januar lag."},
    "wrongFeedback": "Sieh dir die Beschriftung des Kalenderschaukastens noch einmal an!",
    "evidencePrompt": "Mit welchem Beweis belegst du die Entscheidung?",
    "evidenceWrongFeedback": "Du brauchst die Beschriftung des Kalenderschaukastens.",
    "hints": ["Sieh dir den Kalenderschaukasten an: Darin werden zwei verschiedene Kalender gezeigt.",
              "Der Julianische und der Gregorianische Kalender liegen heute 13 Tage auseinander: 25. Dezember + 13 Tage = 7. Januar."],
    "explanation": "Die russisch-orthodoxe Kirche feiert Weihnachten am 25. Dezember des alten Julianischen Kalenders; der Julianische Kalender liegt heute 13 Tage hinter dem Gregorianischen, deshalb fällt dieser Tag in unserem Kalender auf den 7. Januar. Epiphanias (6. Januar) ist ein eigenes Fest, und die Saturnalien lagen im Dezember.",
    "textbookRefs": R("Kalender und Feste")}
}

write("de", META, CH, SCENES, WITNESSES, EVIDENCE, PUZZLES, {
  "kiallitas": ["STADTMUSEUM · „DIE GESCHICHTE VON WEIHNACHTEN“ · VORABEND", "19. JH.", "KALENDER"],
  "katalogus": ["DAS BÜRO DER KURATORIN · ENDKONTROLLE DES KATALOGS", "KATALOG"],
})
