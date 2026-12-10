"""Livello italiano dei contenuti (content/*.it.json). Solo testi; ID, soluzioni e immagini vengono dal pacchetto ungherese."""
from overlay_common import R, write

META = {
  "subtitle": "Edizione speciale di Natale – la storia del Natale",
  "briefing": {
    "speaker": "Éva, curatrice della mostra",
    "lines": [
      "Buonasera! Sono contenta che possa aiutarci: domani apre la nostra mostra «La storia del Natale», ma c’è un problema.",
      "Qualcuno ha tolto le didascalie dei quadri, ha mescolato la linea del tempo e ha infilato un’affermazione falsa nel catalogo.",
      "Nella sala c’è tutto ciò che le serve: pannelli, teche, vetrine, la mappa dei viaggi e il pannello dei portatori di doni. Parli anche con Márton, Lili e il professor Horváth!",
      "Dimostri ogni decisione con una prova. L’aspettano sei compiti e un caso finale: in circa un’ora di lezione avrà finito. Buon Natale!"
    ]
  },
  "sources": {
    "s-forras": {
      "title": "Fonti verificate: Britannica; Victoria and Albert Museum; UNESCO Austria (Stille Nacht); National Army Museum; Imperial War Museum; pagine storiche di The Coca-Cola Company; Sándor Bálint: Ünnepi kalendárium (Biblioteca elettronica ungherese); László Lukács: La diffusione dell’albero di Natale (Agria 42, 2006); evangelisch.de (la corona d’Avvento di Wichern)",
      "rights": "Fatti riassunti con parole nostre, a scopo didattico.",
      "note": "Immagini (Wikimedia Commons; ritagliate, ridimensionate): pagina di dicembre del Calendario del 354 – Filocalo, pubblico dominio; Giotto: Il presepe di Greccio (Assisi, 1295 ca.) – pubblico dominio; John Callcott Horsley: il primo biglietto di Natale (1843) – pubblico dominio; J. L. Williams: L’albero di Natale al castello di Windsor (Illustrated London News, 1848) – pubblico dominio; Thomas Nast: Merry Old Santa Claus (1881) – pubblico dominio; la cappella di Stille Nacht, Oberndorf – High Contrast, CC BY 3.0 DE."
    },
    "s-terkep": {"title": "Carta muta: confini degli Stati Natural Earth 1:50 m (pubblico dominio), elaborazione propria", "rights": "Natural Earth – pubblico dominio."},
    "s-jatek": {
      "title": "Ricostruzione di gioco",
      "rights": "Testo proprio e fittizio del gioco; non è un documento reale.",
      "note": "I personaggi e i documenti contrassegnati come fittizi (inventario, appunti, ritaglio di giornale) sono inventati, ma riassumono fatti tratti da fonti verificate."
    }
  }
}

CH = {
  "title": "La mostra sottosopra",
  "eraLabel": "La storia del Natale",
  "gateText": "Dalla festa del 25 dicembre, passando per il presepe, l’albero e il biglietto di Natale, fino al Babbo Natale di oggi",
  "finalCase": {
    "title": "La voce falsa del catalogo",
    "prompt": "Una delle cinque voci in evidenza del catalogo della mostra è falsa. Quale?",
    "statements": {
      "a": "La più antica testimonianza scritta della celebrazione del Natale il 25 dicembre viene da Roma, dall’anno 336.",
      "b": "Il primo presepe vivente fu allestito da san Francesco d’Assisi nel 1223 a Greccio, in Italia.",
      "c": "«Stille Nacht» («Astro del ciel») risuonò per la prima volta la vigilia di Natale del 1818 a Oberndorf, in Austria.",
      "d": "La figura di Babbo Natale vestito di rosso con la barba bianca fu inventata da una pubblicità della Coca-Cola nel 1931.",
      "e": "Il primo biglietto di Natale stampato fu pubblicato a Londra nel 1843 su incarico di Henry Cole."
    },
    "evidencePrompt": "Scegli esattamente due prove che smentiscono la voce falsa!",
    "wrongFeedback": "Questa voce è confermata dagli oggetti e dalle didascalie della mostra. Cerca quella che contraddice uno di essi.",
    "evidenceWrongFeedback": "Ti servono gli appunti di Lili sui disegni dell’Ottocento e, accanto, un documento che parli anch’esso dell’origine del Babbo Natale vestito di rosso.",
    "hints": [
      "Quale voce afferma qualcosa che si vede già in un disegno dell’Ottocento?",
      "Thomas Nast disegnava Babbo Natale già dagli anni Sessanta dell’Ottocento e lo vestì di rosso, molto prima della Coca-Cola."
    ],
    "explanation": "La Coca-Cola non ha inventato il Babbo Natale vestito di rosso. Il disegnatore americano Thomas Nast lo disegnò per Harper’s Weekly per quasi trent’anni a partire dagli anni Sessanta dell’Ottocento e cambiò il colore del suo cappotto da marrone a rosso; nel disegno «Merry Old Santa Claus» del 1881 ha già il vestito rosso e la barba bianca. Le pubblicità della Coca-Cola dipinte da Haddon Sundblom dal 1931 hanno solo uniformato questa immagine e l’hanno diffusa in tutto il mondo, come riconosce l’azienda stessa.",
    "textbookRefs": R("Thomas Nast e Babbo Natale", "La Coca-Cola e Babbo Natale (1931)"),
    "correctedRecord": "L’immagine di Babbo Natale vestito di rosso con la barba bianca fu creata nell’Ottocento dai disegni di Thomas Nast; dal 1931 la Coca-Cola, con i dipinti di Haddon Sundblom, l’ha solo uniformata e diffusa in tutto il mondo."
  }
}

SCENES = {
  "kiallitas": {
    "title": "Sala espositiva – «La storia del Natale»",
    "eraLabel": "Museo civico, la sera prima dell’inaugurazione",
    "imageAlt": "Illustrazione della sala espositiva addobbata per Natale: filo di luci, pannello romano, mappa dei viaggi, teca medievale con presepe, albero di Natale, due vetrine, il pannello dei portatori di doni, un ritaglio di giornale sulla panca e, davanti, tre personaggi.",
    "intro": "Domani apre la mostra «La storia del Natale», ma qualcuno ha mescolato le didascalie dei quadri e ha infilato un’affermazione falsa nel catalogo. Nella sala c’è tutto ciò che ti serve per rimettere ordine. Parla anche con il restauratore, la guida e il professore in pensione!",
    "hotspots": {
      "h-marton": {"label": "Márton Fekete, restauratore"},
      "h-lili": {"label": "Lili Szabó, guida della mostra"},
      "h-gyula": {"label": "Gyula Horváth, professore di storia in pensione"},
      "h-roma": {"label": "Pannello romano", "action": {"description": "Un pannello sull’antica Roma: le feste invernali e la prima testimonianza della data del 25 dicembre."}},
      "h-terkep": {"label": "Mappa dei viaggi", "action": {"description": "Una grande mappa del «viaggio» delle usanze natalizie, con punti rossi."}},
      "h-tarlo": {"label": "Teca medievale", "action": {"description": "Nella teca un piccolo presepe e la copia di un’immagine di san Nicola."}},
      "h-fa": {"label": "Albero di Natale", "action": {"description": "Il cartellino accanto all’albero racconta la storia dell’albero di Natale."}},
      "h-xix": {"label": "Vetrina: Ottocento", "action": {"description": "Nella vetrina una corona d’Avvento, uno spartito e la copia di un vecchio biglietto di Natale."}},
      "h-naptar": {"label": "Vetrina: calendari", "action": {"description": "Vecchi calendari: perché il Natale non è ovunque il 25 dicembre?"}},
      "h-tablo": {"label": "Il pannello dei portatori di doni", "action": {"description": "Sei immagini su chi porta i regali nei diversi paesi d’Europa."}},
      "h-ujsag": {"label": "Ritaglio di giornale sulla panca", "action": {"description": "Un articolo ritagliato sulla Coca-Cola e Babbo Natale."}}
    }
  },
  "katalogus": {
    "title": "L’ufficio della curatrice – controllo del catalogo",
    "eraLabel": "Museo civico, prima di mezzanotte",
    "imageAlt": "Illustrazione dell’ufficio della curatrice: notte d’inverno alle finestre, sulla scrivania le pagine stampate del catalogo e una lente d’ingrandimento.",
    "intro": "Hai risolto tutti i compiti. Sulla scrivania ci sono le cinque voci in evidenza del catalogo: una è falsa. Qui puoi chiudere il caso."
  }
}

WITNESSES = {
  "w-marton": {"name": "Márton Fekete", "role": "restauratore", "lines": [
    "Ieri sera ogni quadro era ancora al suo posto. Al mattino qualcuno aveva tolto le didascalie: ora ci sono sei quadri senza didascalia.",
    "Ecco il mio inventario: ho descritto ogni oggetto, solo i numeri si sono mescolati. Da qui si può capire quale quadro è quale.",
    "Te ne svelo una: tra questi c’è una pagina di calendario romano del 354, la copia di un affresco di Giotto e un vecchio disegno americano di Babbo Natale con la pipa."]},
  "w-lili": {"name": "Lili Szabó", "role": "guida della mostra, studentessa universitaria", "lines": [
    "Domani guido io il primo gruppo. La parte su Babbo Natale l’ho già scritta: ecco i miei appunti!",
    "I bambini chiedono sempre se è vero che la Coca-Cola ha inventato il Babbo Natale vestito di rosso. La risposta è nei miei appunti.",
    "Sulla mappa mostro anche dove è nata ogni usanza: da Roma a Londra."]},
  "w-gyula": {"name": "Gyula Horváth", "role": "professore di storia in pensione, visitatore", "lines": [
    "Ho insegnato storia per quarant’anni. Sa, intorno al Natale ci sono tantissime leggende: a volte è difficile separarle dai fatti.",
    "Si potrebbe pensare che Cromwell abbia vietato il Natale da solo, o che Lutero abbia allestito il primo albero di Natale. Beh, non è andata proprio così!",
    "Mi sono annotato alcuni casi. Li prenda pure, magari le saranno utili."]}
}

EVIDENCE = {
  "E-roma": {"title": "Pannello romano", "short": "Feste invernali e 25 dicembre nell’antica Roma",
    "text": "I Saturnali erano la festa del dio Saturno il 17 dicembre; in seguito si allungarono fino a diventare una celebrazione che durava fino al 23 dicembre. Nel 274 l’imperatore Aureliano elevò a culto ufficiale dell’impero il Sole Invitto (Sol Invictus). La più antica testimonianza scritta del Natale celebrato il 25 dicembre si conserva in una raccolta romana di calendari compilata nel 354 (Cronografo di Filocalo): secondo questa, la Chiesa di Roma festeggiava già in quel giorno nel 336. Lo stesso calendario segna il 25 dicembre anche come compleanno del Sole Invitto. Gli studiosi discutono ancora quanto le due feste siano collegate.",
    "textbookRefs": R("Cronografo di Filocalo (Britannica)", "Saturnali (Britannica)")},
  "E-terkep": {"title": "Legenda della mappa dei viaggi", "short": "Dove è nata ogni usanza?",
    "text": "Betlemme – in Giudea, sulla costa orientale del Mediterraneo, a sud di Gerusalemme. Roma – al centro dell’Italia, sul Tevere. Mira – sulla costa meridionale dell’Asia Minore, nell’attuale Turchia (Demre). Oberndorf – vicino a Salisburgo, sul fiume Salzach, nell’attuale Austria. Amburgo – nella Germania settentrionale, presso la foce dell’Elba. Londra – sul Tamigi, in Inghilterra.",
    "textbookRefs": R("La mappa dei viaggi")},
  "E-kozepkor": {"title": "Didascalia della teca medievale", "short": "San Nicola e il primo presepe",
    "text": "San Nicola di Mira fu vescovo di Mira, in Asia Minore, nel IV secolo; si festeggia il 6 dicembre. Secondo la leggenda faceva doni di nascosto, attraverso la finestra: da qui l’usanza dei regali nel giorno di San Nicola. Nel Natale del 1223 san Francesco d’Assisi allestì in una grotta a Greccio il primo presepe vivente, con la mangiatoia, il bue e l’asino. Giotto dipinse questa scena ad Assisi.",
    "textbookRefs": R("San Nicola (Sándor Bálint: Ünnepi kalendárium)", "Greccio, 1223 (Britannica)")},
  "E-fa": {"title": "Cartellino accanto all’albero di Natale", "short": "Il viaggio dell’albero di Natale",
    "text": "L’albero di Natale decorato si diffuse nel Cinquecento nei paesi di lingua tedesca, soprattutto nelle famiglie protestanti. La storia secondo cui Martin Lutero avrebbe allestito il primo albero con le candele è solo una tradizione: non ci sono prove. In Inghilterra lo resero di moda la regina Vittoria e il principe Alberto: nel 1848 un giornale illustrato pubblicò un disegno dell’albero di Natale del castello di Windsor. In Ungheria, secondo la tradizione, il primo albero di Natale fu allestito da Teréz Brunszvik nel 1824; secondo gli studi, nel 1828 un albero c’era di sicuro nella scuola materna da lei fondata a Krisztinaváros (Buda).",
    "textbookRefs": R("La diffusione dell’albero di Natale (László Lukács, Agria 42)", "Windsor, 1848 (Illustrated London News)")},
  "E-xix": {"title": "Didascalie della vetrina dell’Ottocento", "short": "Stille Nacht, corona d’Avvento, biglietto di Natale",
    "text": "Il testo di «Stille Nacht» («Astro del ciel») fu scritto da Joseph Mohr nel 1816; Franz Xaver Gruber lo mise in musica e il canto risuonò per la prima volta il 24 dicembre 1818 a Oberndorf, in Austria. La corona d’Avvento fu inventata da Johann Hinrich Wichern nel 1839 ad Amburgo, nell’istituto per ragazzi che dirigeva: su una ruota di carro si accendeva ogni giorno una candela in più. Il primo biglietto di Natale stampato fu disegnato da John Callcott Horsley a Londra nel 1843 su incarico di Henry Cole; ne furono stampate mille copie.",
    "textbookRefs": R("Stille Nacht (UNESCO Austria)", "La corona d’Avvento di Wichern", "Il primo biglietto di Natale (V&A)")},
  "E-naptar": {"title": "Didascalia della vetrina dei calendari", "short": "Perché ci sono più Natali?",
    "text": "Le Chiese occidentali celebrano il Natale il 25 dicembre secondo il calendario gregoriano. Una parte delle Chiese orientali, per esempio la Chiesa ortodossa russa, segue il 25 dicembre del vecchio calendario giuliano, che oggi cade il 7 gennaio del calendario gregoriano. Il 6 gennaio, l’Epifania (la festa dei Re Magi), in molti paesi è anche il giorno dei regali.",
    "textbookRefs": R("Calendario giuliano e gregoriano")},
  "E-ajandek": {"title": "Il pannello dei portatori di doni", "short": "Chi porta i regali?",
    "text": "Ungheria: la vigilia di Natale Gesù Bambino (Jézuska); il 6 dicembre San Nicola (Mikulás). Italia: il 6 gennaio la Befana, la vecchina buona. Spagna: nella notte tra il 5 e il 6 gennaio i Re Magi. Paesi Bassi: la sera del 5 dicembre Sinterklaas. Russia: a Capodanno Ded Moroz (Nonno Gelo). Stati Uniti: nella notte tra il 24 e il 25 dicembre Santa Claus. In Austria e in Baviera il Krampus non porta regali, ma spaventa i bambini cattivi.",
    "textbookRefs": R("Portatori di doni in Europa")},
  "E-ujsag": {"title": "Ritaglio di giornale: «Chi ha vestito di rosso Babbo Natale?»", "short": "La Coca-Cola e Babbo Natale",
    "text": "Secondo l’articolo, nel 1931 la Coca-Cola incaricò il pittore Haddon Sundblom di dipingere immagini di Babbo Natale per le sue pubblicità; furono pubblicate per decenni e uniformarono in tutto il mondo l’immagine del Babbo Natale paffuto, sorridente e vestito di rosso. L’articolo cita anche una dichiarazione dell’azienda stessa: Babbo Natale era già apparso con il cappotto rosso molto prima di Sundblom."},
  "E-leltar": {"title": "L’inventario di Márton", "short": "Descrizione dei sei quadri (senza numeri)",
    "text": "Le voci dell’inventario: pagina di dicembre del calendario romano del 354 – iscrizione latina intorno alla figura del mese. L’affresco di Giotto – san Francesco presso il presepe di Greccio, tra frati e fedeli. Il primo biglietto di Natale stampato (1843) – una famiglia brinda a tavola, sotto la scritta «A Merry Christmas». L’albero di Natale di Vittoria e Alberto (1848) – incisione dell’albero con le candele al castello di Windsor. Il disegno di Thomas Nast (1881) – Babbo Natale con la pipa e la barba bianca, vestito di rosso, con i giocattoli. La cappella di Stille Nacht – una piccola cappella rotonda con cupola a cipolla su una collina a Oberndorf."},
  "E-nast": {"title": "Gli appunti di Lili per la visita guidata", "short": "Thomas Nast e il Babbo Natale vestito di rosso",
    "text": "Il disegnatore americano Thomas Nast disegnò Babbo Natale per Harper’s Weekly per quasi 30 anni a partire dagli anni Sessanta dell’Ottocento. Lo rese paffuto e allegro e cambiò il colore del suo cappotto da marrone a rosso. Nel disegno «Merry Old Santa Claus» del 1881 ha già il vestito rosso e la barba bianca, mezzo secolo prima delle pubblicità della Coca-Cola. Anche questo disegno è esposto nella mostra."},
  "E-tevhit": {"title": "Gli appunti del professor Horváth", "short": "Falsi miti e fatti",
    "text": "In Inghilterra, nel 1647, il Parlamento – non Cromwell da solo – abolì per decreto la celebrazione del Natale; il divieto durò fino al 1660. Nel Natale del 1914, in alcuni tratti del fronte occidentale, soldati britannici e tedeschi fecero una tregua spontanea e si incontrarono nella terra di nessuno. I Saturnali non erano il 25 dicembre, ma iniziavano il 17 dicembre. Non c’è alcuna prova che Martin Lutero abbia allestito il primo albero di Natale."}
}

PUZZLES = {
  "K1": {"title": "La linea del tempo",
    "prompt": "Dalla linea del tempo della mostra sono cadute le date. Metti gli eventi in ordine cronologico, dal più antico!",
    "topic": "Cronologia",
    "items": {"aurelianus": "Aureliano eleva a culto ufficiale dell’impero il Sole Invitto",
              "roma336": "A Roma il Natale si celebra già il 25 dicembre",
              "greccio": "San Francesco allestisce un presepe vivente a Greccio",
              "csendes": "«Stille Nacht» risuona per la prima volta",
              "koszoru": "Wichern realizza la prima corona d’Avvento",
              "kepeslap": "Esce il primo biglietto di Natale stampato"},
    "orderLabel": "ordine cronologico",
    "wrongFeedback": "Confronta l’ordine con le date dei pannelli e delle vetrine!",
    "evidencePrompt": "Con quale prova dimostri l’ordine cronologico?",
    "evidenceWrongFeedback": "Ti serve la didascalia del pannello romano, della teca medievale o della vetrina dell’Ottocento.",
    "hints": ["Due eventi sono avvenuti nell’antichità, uno nel Medioevo e tre nell’Ottocento.",
              "I tre dell’Ottocento: 1818 (Stille Nacht), 1839 (corona d’Avvento), 1843 (biglietto di Natale)."],
    "explanation": "Aureliano e il Sole Invitto (274) – la prima testimonianza romana del Natale il 25 dicembre (336) – il presepe di san Francesco a Greccio (1223) – la prima esecuzione di «Stille Nacht» (1818) – la corona d’Avvento di Wichern (1839) – il primo biglietto di Natale stampato (1843).",
    "textbookRefs": R("La storia del Natale – linea del tempo")},
  "K2": {"title": "Quale quadro, quale oggetto?",
    "prompt": "Le didascalie dei sei quadri sono sparite. Abbina i quadri agli oggetti! (Due didascalie avanzano.)",
    "topic": "Riconoscimento di immagini",
    "left": {f"f{i}": f"Immagine {i}" for i in range(1, 7)},
    "right": {"r-naptar": "Pagina di dicembre del calendario romano del 354",
              "r-greccio": "L’affresco di Giotto con il presepe di Greccio",
              "r-kepeslap": "Il primo biglietto di Natale stampato (1843)",
              "r-windsor": "L’albero di Natale di Vittoria e Alberto (1848)",
              "r-nast": "Il disegno di Babbo Natale di Thomas Nast (1881)",
              "r-oberndorf": "La cappella di Stille Nacht, Oberndorf",
              "r-koszoru": "La corona d’Avvento di Wichern",
              "r-truce": "Soldati nella terra di nessuno, 1914"},
    "wrongFeedback": "Riguarda l’inventario di Márton e i dettagli tipici dei quadri!",
    "evidencePrompt": "Con quale prova dimostri l’abbinamento?",
    "evidenceWrongFeedback": "Ti serve l’inventario di Márton, la vetrina dell’Ottocento o il cartellino accanto all’albero di Natale.",
    "hints": ["Cerca i dettagli tipici: iscrizione latina, frati, una famiglia che brinda, un albero con le candele e la famiglia reale, Babbo Natale con la pipa, una cappella con cupola a cipolla.",
              "Sull’immagine della famiglia che brinda si legge una scritta in inglese; sull’incisione la coppia reale è accanto all’albero."],
    "explanation": "La pagina di dicembre del calendario romano (1) è una figura del mese con iscrizione latina; l’affresco di Giotto (2) mostra san Francesco presso il presepe di Greccio; nel primo biglietto di Natale (3) una famiglia brinda; nell’incisione di Windsor (4) Vittoria e Alberto sono accanto all’albero con le candele; il disegno di Nast (5) mostra Babbo Natale vestito di rosso con la pipa; la cappella di Stille Nacht (6) è un edificio rotondo con cupola a cipolla. Le didascalie della corona d’Avvento e della tregua avanzavano.",
    "textbookRefs": R("I quadri della mostra")},
  "K3": {"title": "Dove è nata l’usanza?",
    "prompt": "Sulla mappa dei viaggi mancano i nomi dei luoghi. Trova i luoghi sulla carta muta! (Ci sono più punti che nomi.)",
    "topic": "Topografia",
    "items": {"betlehem": "Betlemme", "roma": "Roma", "myra": "Mira", "oberndorf": "Oberndorf", "hamburg": "Amburgo", "london": "Londra"},
    "wrongFeedback": "Confronta i punti con la legenda della mappa dei viaggi!",
    "evidencePrompt": "In base a quale prova hai individuato i luoghi?",
    "evidenceWrongFeedback": "Ti serve la legenda della mappa dei viaggi.",
    "hints": ["Betlemme è sulla costa orientale del Mediterraneo, Mira sulla costa meridionale dell’Asia Minore.",
              "Oberndorf è al margine settentrionale delle Alpi, vicino a Salisburgo; Amburgo è nella Germania settentrionale, vicino al Mare del Nord."],
    "explanation": "Betlemme (7) sulla costa orientale del Mediterraneo, Mira (1) sulla costa meridionale dell’Asia Minore, Roma (5) al centro dell’Italia, Oberndorf (3) vicino a Salisburgo, Amburgo (9) nella Germania settentrionale, Londra (4) sul Tamigi. I punti di disturbo: Parigi (2), Cracovia (6) e Atene (8).",
    "textbookRefs": R("La mappa dei viaggi")},
  "K4": {"title": "Chi porta i regali?",
    "prompt": "Dal pannello sono caduti i nomi. Abbina i paesi al loro portatore di doni! (Una descrizione avanza.)",
    "topic": "Usanze in Europa",
    "left": {"hu": "Ungheria", "it": "Italia", "es": "Spagna", "nl": "Paesi Bassi", "ru": "Russia", "us": "Stati Uniti"},
    "right": {"r-jezuska": "La vigilia di Natale, Gesù Bambino (Jézuska)",
              "r-befana": "Il 6 gennaio, la Befana, la vecchina buona",
              "r-kiralyok": "Nella notte prima del 6 gennaio, i Re Magi",
              "r-sinterklaas": "La sera del 5 dicembre, Sinterklaas",
              "r-moroz": "A Capodanno, Ded Moroz (Nonno Gelo)",
              "r-santa": "Nella notte prima del 25 dicembre, Santa Claus",
              "r-krampusz": "Il Krampus, che spaventa i bambini cattivi"},
    "wrongFeedback": "Rileggi il pannello dei portatori di doni!",
    "evidencePrompt": "Con quale prova dimostri l’abbinamento?",
    "evidenceWrongFeedback": "Ti serve il pannello dei portatori di doni.",
    "hints": ["Due portatori di doni sono legati al 6 gennaio: uno è una vecchina, l’altro un gruppo di tre.",
              "Il Krampus non porta regali: è la descrizione in più. Sinterklaas è olandese, Ded Moroz è russo."],
    "explanation": "Ungheria – Gesù Bambino (Jézuska); Italia – la Befana (6 gennaio); Spagna – i Re Magi (5–6 gennaio); Paesi Bassi – Sinterklaas (5 dicembre); Russia – Ded Moroz (Capodanno); Stati Uniti – Santa Claus (24–25 dicembre). Il Krampus non è un portatore di doni.",
    "textbookRefs": R("Portatori di doni in Europa")},
  "K5": {"title": "Fatto o leggenda?",
    "prompt": "Secondo il professor Horváth le leggende sono tante. Classifica le affermazioni: fatto dimostrato oppure leggenda o falso mito?",
    "topic": "Critica delle fonti",
    "items": {"parlament": "In Inghilterra, nel 1647, il Parlamento abolì la celebrazione del Natale.",
              "cromwell": "Cromwell vietò il Natale da solo.",
              "truce": "Nel Natale del 1914 soldati britannici e tedeschi si incontrarono nella terra di nessuno.",
              "saturnalia": "I Saturnali romani erano il 25 dicembre.",
              "miklos": "San Nicola fu vescovo di Mira, in Asia Minore, nel IV secolo.",
              "luther": "Martin Lutero allestì il primo albero di Natale con le candele.",
              "wichern": "La prima corona d’Avvento fu realizzata ad Amburgo nel 1839.",
              "brunszvik": "L’albero di Teréz Brunszvik del 1824 è senza dubbio il primo albero di Natale d’Ungheria."},
    "categories": {"teny": "Fatto dimostrato", "legenda": "Leggenda o falso mito"},
    "wrongFeedback": "Confronta le affermazioni con gli appunti del professore e con le didascalie: fai attenzione alle parole esagerate!",
    "evidencePrompt": "Con quale prova dimostri la classificazione?",
    "evidenceWrongFeedback": "Ti servono gli appunti del professor Horváth oppure una delle didascalie (albero di Natale, pannello romano, teca medievale, vetrina dell’Ottocento).",
    "hints": ["Quattro affermazioni sono fatti, quattro sono leggende. Fai attenzione alle parole esagerate: «da solo», «senza dubbio».",
              "L’albero di Teréz Brunszvik del 1824 è solo una tradizione; il dato sicuro è del 1828. Il divieto fu deciso dal Parlamento, non da Cromwell da solo."],
    "explanation": "Fatti: il divieto del Parlamento inglese del 1647, la tregua di Natale del 1914, il vescovato di san Nicola a Mira e la corona di Wichern del 1839. Leggenda o falso mito: che Cromwell abbia vietato il Natale da solo, che i Saturnali fossero il 25 dicembre, che Lutero abbia allestito il primo albero con le candele e che l’albero di Teréz Brunszvik del 1824 sia stato senza dubbio il primo (è solo una tradizione; il dato sicuro è del 1828).",
    "textbookRefs": R("Falsi miti e fatti")},
  "K6": {"title": "Perché il 7 gennaio?",
    "prompt": "Una famiglia russa festeggia il Natale solo il 7 gennaio. Qual è il motivo?",
    "topic": "Calendari",
    "choices": {"julian": "La loro Chiesa celebra il 25 dicembre del vecchio calendario giuliano, che oggi cade il 7 gennaio.",
                "vizkereszt": "Uniscono il Natale all’Epifania del 6 gennaio e lo festeggiano il giorno dopo.",
                "moroz": "Ded Moroz porta i regali a Capodanno, perciò festeggiano una settimana dopo.",
                "saturnalia": "Seguono l’ultimo giorno dei Saturnali romani, che cadeva all’inizio di gennaio."},
    "wrongFeedback": "Riguarda la didascalia della vetrina dei calendari!",
    "evidencePrompt": "Con quale prova dimostri la decisione?",
    "evidenceWrongFeedback": "Ti serve la didascalia della vetrina dei calendari.",
    "hints": ["Guarda la vetrina dei calendari: ci sono due calendari diversi.",
              "Oggi tra il calendario giuliano e quello gregoriano ci sono 13 giorni di differenza: 25 dicembre + 13 giorni = 7 gennaio."],
    "explanation": "La Chiesa ortodossa russa celebra il Natale il 25 dicembre del vecchio calendario giuliano; oggi il calendario giuliano è 13 giorni indietro rispetto a quello gregoriano, perciò quel giorno nel nostro calendario cade il 7 gennaio. L’Epifania (6 gennaio) è una festa a sé, e i Saturnali erano a dicembre.",
    "textbookRefs": R("Calendari e feste")}
}

write("it", META, CH, SCENES, WITNESSES, EVIDENCE, PUZZLES, {
  "kiallitas": ["MUSEO CIVICO · «LA STORIA DEL NATALE» · LA SERA PRIMA", "XIX SEC.", "CALENDARI"],
  "katalogus": ["L’UFFICIO DELLA CURATRICE · CONTROLLO FINALE DEL CATALOGO", "CATALOGO"],
})
