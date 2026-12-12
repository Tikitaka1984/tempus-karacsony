"""Az angol nyelvű tartalmi réteg (content/*.en.json) forrása.
A réteg csak szövegeket ír felül; azonosítók, megoldások és képek a magyar csomagból jönnek."""
import json, pathlib
from make_papercut import make_still

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = lambda *pages: [{"book": "TK", "page": p} for p in pages]

META = {
  "subtitle": "Christmas special – the history of Christmas",
  "briefing": {
    "speaker": "Éva, curator of the exhibition",
    "lines": [
      "Good evening! I’m glad you can help: our exhibition “The History of Christmas” opens tomorrow, but we have a problem.",
      "Someone has taken down the picture labels, mixed up the timeline and slipped a false statement into the catalogue.",
      "Everything you might need is in the hall: panels, display cases, cabinets, the travel map and the gift-bringers’ panel. Talk to Márton, Lili and Mr Horváth too!",
      "Back up every decision with evidence. Six tasks and a final case are waiting for you – you can finish in about one lesson. Merry Christmas!"
    ]
  },
  "sources": {
    "s-forras": {
      "title": "Verified sources: Britannica; Victoria and Albert Museum; UNESCO Austria (Silent Night); National Army Museum; Imperial War Museum; The Coca-Cola Company history pages; Sándor Bálint: Ünnepi kalendárium (Hungarian Electronic Library); László Lukács: The spread of the Christmas tree (Agria 42, 2006); evangelisch.de (Wichern’s Advent wreath)",
      "rights": "Facts summarised in our own words, for educational use.",
      "note": "Pictures (Wikimedia Commons; cropped, resized): December page of the Calendar of 354 – Filocalus, public domain; Giotto: The Crib at Greccio (Assisi, c. 1295) – public domain; John Callcott Horsley: the first Christmas card (1843) – public domain; J. L. Williams: The Christmas tree at Windsor Castle (Illustrated London News, 1848) – public domain; Thomas Nast: Merry Old Santa Claus (1881) – public domain; the Silent Night Chapel, Oberndorf – High Contrast, CC BY 3.0 DE."
    },
    "s-terkep": {
      "title": "Blank map: Natural Earth 1:50 m country borders (public domain), own design",
      "rights": "Natural Earth – public domain."
    },
    "s-jatek": {
      "title": "In-game reconstruction",
      "rights": "The game’s own fictional text; not a real document.",
      "note": "The characters and the documents marked as fictional (inventory, notes, newspaper cutting) are invented, but they summarise facts from verified sources."
    }
  }
}

CH = {
  "title": "The Mixed-up Exhibition",
  "eraLabel": "The history of Christmas",
  "gateText": "From the feast of 25 December through the nativity scene, the Christmas tree and the Christmas card to today’s Santa Claus",
  "finalCase": {
    "title": "The false catalogue entry",
    "prompt": "One of the five highlighted entries in the exhibition catalogue is false. Which one?",
    "statements": {
      "a": "The earliest written record of Christmas being celebrated on 25 December comes from Rome, from the year 336.",
      "b": "The first living nativity scene was staged by Saint Francis of Assisi in 1223, in Greccio, Italy.",
      "c": "“Silent Night” was first performed on Christmas Eve 1818 in Oberndorf, Austria.",
      "d": "The figure of Santa Claus in a red suit with a white beard was invented by a Coca-Cola advertisement in 1931.",
      "e": "The first printed Christmas card was published in London in 1843, commissioned by Henry Cole."
    },
    "evidencePrompt": "Choose exactly two pieces of evidence that disprove the false entry!",
    "wrongFeedback": "This entry is supported by the objects and labels in the exhibition. Look for the one that contradicts one of them.",
    "evidenceWrongFeedback": "You need Lili’s note on the 19th-century drawings, plus a document that is also about where the red-suited Santa came from.",
    "hints": [
      "Which entry claims something that can already be seen in a 19th-century drawing?",
      "Thomas Nast was drawing Santa Claus from the 1860s, and he dressed him in red – long before Coca-Cola."
    ],
    "explanation": "Coca-Cola did not invent the red-suited Santa Claus. The American cartoonist Thomas Nast drew him for Harper’s Weekly for nearly thirty years from the 1860s and changed his coat from brown to red; in the 1881 drawing “Merry Old Santa Claus” he already wears a red suit and has a white beard. Haddon Sundblom’s Coca-Cola advertisements, painted from 1931, only standardised this image and spread it around the world – as the company itself acknowledges.",
    "textbookRefs": R("Thomas Nast and Santa Claus", "Coca-Cola and Santa Claus (1931)"),
    "correctedRecord": "The image of Santa Claus in a red suit with a white beard was shaped in the 19th century by the drawings of Thomas Nast; from 1931 Coca-Cola, with Haddon Sundblom’s paintings, only standardised it and spread it around the world."
  }
}

SCENES = {
  "kiallitas": {
    "title": "Exhibition hall – “The History of Christmas”",
    "eraLabel": "City Museum, the evening before the opening",
    "imageAlt": "Illustration of the exhibition hall decorated for Christmas: string of fairy lights, Roman panel, travel map, medieval display case with a nativity scene, Christmas tree, two cabinets, the gift-bringers’ panel, a newspaper cutting on the bench, and three characters in front.",
    "intro": "The exhibition “The History of Christmas” opens tomorrow, but someone has mixed up the picture labels and slipped a false statement into the catalogue. Everything you need to put things right is in the hall. Talk to the restorer, the guide and the retired teacher too!",
    "hotspots": {
      "h-marton": {"label": "Márton Fekete, restorer"},
      "h-lili": {"label": "Lili Szabó, exhibition guide"},
      "h-gyula": {"label": "Gyula Horváth, retired history teacher"},
      "h-roma": {"label": "Roman panel", "action": {"description": "A panel about ancient Rome: winter festivals and the first record of the date 25 December."}},
      "h-terkep": {"label": "Travel map", "action": {"description": "A large map of the “journey” of Christmas customs, with red dots."}},
      "h-tarlo": {"label": "Medieval display case", "action": {"description": "A small nativity scene and a copy of a picture of Saint Nicholas in the case."}},
      "h-fa": {"label": "Christmas tree", "action": {"description": "The card next to the tree tells the story of the Christmas tree."}},
      "h-xix": {"label": "Cabinet: 19th century", "action": {"description": "An Advent wreath, sheet music and a copy of an old Christmas card in the cabinet."}},
      "h-naptar": {"label": "Cabinet: calendars", "action": {"description": "Old calendars: why is Christmas not on 25 December everywhere?"}},
      "h-tablo": {"label": "The gift-bringers’ panel", "action": {"description": "Six pictures of who brings the presents in different European countries."}},
      "h-ujsag": {"label": "Newspaper cutting on the bench", "action": {"description": "A cut-out article about Coca-Cola and Santa Claus."}}
    }
  },
  "katalogus": {
    "title": "The curator’s office – checking the catalogue",
    "eraLabel": "City Museum, before midnight",
    "imageAlt": "Illustration of the curator’s office: winter night in the windows, printed catalogue pages and a magnifying glass on the desk.",
    "intro": "You have solved every task. On the desk are the five highlighted entries of the catalogue: one of them is false. This is where you can close the case."
  }
}

WITNESSES = {
  "w-marton": {"name": "Márton Fekete", "role": "restorer", "lines": [
    "Last night every picture was still in its place. By morning someone had taken down the labels – now six pictures stand without a label.",
    "Here is my inventory: I described every object, only the numbers got mixed up. You can work out which picture is which from it.",
    "I’ll tell you one thing: among them there is a Roman calendar page from 354, a copy of a Giotto fresco, and an old American drawing of Santa Claus smoking a pipe."]},
  "w-lili": {"name": "Lili Szabó", "role": "exhibition guide, university student", "lines": [
    "Tomorrow I’m guiding the first group. I’ve already written the part about Santa Claus – here, have my note!",
    "Children always ask whether it’s true that Coca-Cola invented the red-suited Santa. The answer is in my note.",
    "On the map I also show where each custom was born: from Rome to London."]},
  "w-gyula": {"name": "Gyula Horváth", "role": "retired history teacher, visitor", "lines": [
    "I taught history for forty years. You know, there are plenty of legends around Christmas – sometimes it’s hard to separate them from the facts.",
    "You’d think Cromwell banned Christmas all by himself, or that Luther put up the first Christmas tree. Well, it wasn’t quite like that!",
    "I wrote down a few cases for myself. Take them, they might help."]}
}

EVIDENCE = {
  "E-roma": {"title": "Roman panel", "short": "Winter festivals and 25 December in ancient Rome",
    "text": "Saturnalia was the festival of the god Saturn on 17 December; later it grew into a celebration lasting until 23 December. In 274 Emperor Aurelian raised the cult of the Unconquered Sun (Sol Invictus) to imperial rank. The earliest written record of Christmas being celebrated on 25 December survives in a Roman collection of calendars compiled in 354 (the Calendar of Philocalus): according to it, the Church of Rome was already celebrating on this day in 336. The same calendar also marks 25 December as the birthday of the Unconquered Sun. Historians still debate how closely the two festivals are connected.",
    "textbookRefs": R("Calendar of Philocalus (Britannica)", "Saturnalia (Britannica)")},
  "E-terkep": {"title": "Key to the travel map", "short": "Where was each custom born?",
    "text": "Bethlehem – Judea, on the eastern coast of the Mediterranean, south of Jerusalem. Rome – in the middle of Italy, on the River Tiber. Myra – on the southern coast of Asia Minor, in present-day Turkey (Demre). Oberndorf – near Salzburg, on the River Salzach, in present-day Austria. Hamburg – in northern Germany, near the mouth of the Elbe. London – on the River Thames, in England.",
    "textbookRefs": R("The travel map")},
  "E-kozepkor": {"title": "Label of the medieval display case", "short": "Saint Nicholas and the first nativity scene",
    "text": "Saint Nicholas of Myra was bishop of Myra in Asia Minor in the 4th century; he is remembered on 6 December. According to legend he gave presents secretly, through the window – this is the origin of giving presents on Saint Nicholas’ Day (in Hungary: Mikulás). At Christmas 1223 Saint Francis of Assisi staged the first living nativity scene in a cave at Greccio, with a manger, an ox and a donkey. Giotto painted this scene in Assisi.",
    "textbookRefs": R("Saint Nicholas (Sándor Bálint: Ünnepi kalendárium)", "Greccio, 1223 (Britannica)")},
  "E-fa": {"title": "Card next to the Christmas tree", "short": "The journey of the Christmas tree",
    "text": "The decorated Christmas tree spread in German-speaking lands in the 16th century, mainly among Protestant families. The story that Martin Luther put up the first tree with candles is only a tradition; there is no evidence for it. In England, Queen Victoria and Prince Albert made it fashionable: in 1848 an illustrated newspaper published a drawing of the Christmas tree at Windsor Castle. In Hungary, according to tradition, Teréz Brunszvik put up the first Christmas tree in 1824; researchers say that by 1828 there was certainly a tree in the nursery school she founded in Krisztinaváros, Buda.",
    "textbookRefs": R("The spread of the Christmas tree (László Lukács, Agria 42)", "Windsor, 1848 (Illustrated London News)")},
  "E-xix": {"title": "Labels of the 19th-century cabinet", "short": "Silent Night, Advent wreath, Christmas card",
    "text": "The words of “Silent Night” were written by Joseph Mohr in 1816; Franz Xaver Gruber set them to music, and the song was first performed on 24 December 1818 in Oberndorf, Austria. The Advent wreath was invented by Johann Hinrich Wichern in 1839 in Hamburg, in the children’s home he ran: on a cartwheel, one more candle was lit every day. The first printed Christmas card was drawn by John Callcott Horsley in London in 1843, commissioned by Henry Cole; a thousand copies were printed.",
    "textbookRefs": R("Silent Night (UNESCO Austria)", "Wichern’s Advent wreath", "The first Christmas card (V&A)")},
  "E-naptar": {"title": "Label of the calendar cabinet", "short": "Why is there more than one Christmas?",
    "text": "The Western churches celebrate Christmas on 25 December according to the Gregorian calendar. Some Eastern churches – for example the Russian Orthodox Church – keep 25 December of the old Julian calendar, which today falls on 7 January in the Gregorian calendar. 6 January, Epiphany (the feast of the Three Kings), is also the day for giving presents in many countries.",
    "textbookRefs": R("Julian and Gregorian calendars")},
  "E-ajandek": {"title": "The gift-bringers’ panel", "short": "Who brings the presents?",
    "text": "Hungary: on Christmas Eve, the Little Jesus (Jézuska); on 6 December, Mikulás (Saint Nicholas). Italy: on 6 January, the Befana, the kind old woman. Spain: on the night of 5 to 6 January, the Three Kings. The Netherlands: on the evening of 5 December, Sinterklaas. Russia: on New Year’s Eve, Ded Moroz (Grandfather Frost). United States: on the night of 24 to 25 December, Santa Claus. In Austria and Bavaria the Krampus does not bring presents – he frightens naughty children.",
    "textbookRefs": R("Gift-bringers in Europe")},
  "E-ujsag": {"title": "Newspaper cutting: “Who dressed Santa in red?”", "short": "Coca-Cola and Santa Claus",
    "text": "According to the article, in 1931 Coca-Cola commissioned the painter Haddon Sundblom to paint pictures of Santa Claus for its advertisements; these appeared for decades and standardised the image of a plump, smiling, red-suited Santa around the world. The article also quotes the company’s own statement: Santa had appeared in a red coat long before Sundblom."},
  "E-leltar": {"title": "Márton’s inventory", "short": "Description of the six pictures (without numbers)",
    "text": "Items in the inventory: December page of the Roman calendar of 354 – a Latin inscription around the figure of the month. Giotto’s fresco – Saint Francis at the crib of Greccio, surrounded by monks and worshippers. The first printed Christmas card (1843) – a family raising their glasses at the table, with the words “A Merry Christmas” below. Victoria and Albert’s Christmas tree (1848) – an engraving of the tree with candles at Windsor Castle. Thomas Nast’s drawing (1881) – Santa Claus with a pipe and a white beard, in a red suit, with toys. The Silent Night Chapel – a small, round chapel with an onion dome on a hill in Oberndorf."},
  "E-nast": {"title": "Lili’s guide notes", "short": "Thomas Nast and the red-suited Santa",
    "text": "The American cartoonist Thomas Nast drew Santa Claus for Harper’s Weekly for nearly 30 years from the 1860s. He made him plump and jolly, and changed his coat from brown to red. In the 1881 drawing “Merry Old Santa Claus” he already wears a red suit and has a white beard – half a century before the Coca-Cola advertisements. This drawing is also on show in the exhibition."},
  "E-tevhit": {"title": "Mr Horváth’s notes", "short": "Myths and facts",
    "text": "In England in 1647 Parliament – not Cromwell alone – abolished the celebration of Christmas by ordinance; the ban lasted until 1660. At Christmas 1914, on some sections of the Western Front, British and German soldiers held a spontaneous truce and met in no man’s land. Saturnalia was not on 25 December; it began on 17 December. There is no evidence that Martin Luther put up the first Christmas tree."}
}

PUZZLES = {
  "K1": {"title": "The timeline",
    "prompt": "The dates have fallen off the exhibition timeline. Put the events in chronological order, starting with the earliest!",
    "topic": "Chronology",
    "items": {"aurelianus": "Aurelian raises the cult of the Unconquered Sun to imperial rank",
              "roma336": "Christmas is already celebrated on 25 December in Rome",
              "greccio": "Saint Francis stages a living nativity scene at Greccio",
              "csendes": "“Silent Night” is performed for the first time",
              "koszoru": "Wichern makes the first Advent wreath",
              "kepeslap": "The first printed Christmas card appears"},
    "orderLabel": "chronological order",
    "wrongFeedback": "Compare your order with the dates on the panels and cabinets!",
    "evidencePrompt": "Which piece of evidence proves the order?",
    "evidenceWrongFeedback": "You need the label of the Roman panel, the medieval display case or the 19th-century cabinet.",
    "hints": ["Two events happened in antiquity, one in the Middle Ages and three in the 19th century.",
              "The 19th-century three: 1818 (Silent Night), 1839 (Advent wreath), 1843 (Christmas card)."],
    "explanation": "Aurelian and the Unconquered Sun (274) – the first Roman record of Christmas on 25 December (336) – Saint Francis’ nativity scene at Greccio (1223) – the first performance of “Silent Night” (1818) – Wichern’s Advent wreath (1839) – the first printed Christmas card (1843).",
    "textbookRefs": R("The history of Christmas – timeline")},
  "K2": {"title": "Which picture is which object?",
    "prompt": "The labels have come off the six pictures. Match the pictures with the objects! (Two labels are not needed.)",
    "topic": "Picture recognition",
    "left": {f"f{i}": f"Picture {i}" for i in range(1, 7)},
    "right": {"r-naptar": "December page of the Roman calendar of 354",
              "r-greccio": "Giotto’s fresco of the crib at Greccio",
              "r-kepeslap": "The first printed Christmas card (1843)",
              "r-windsor": "Victoria and Albert’s Christmas tree (1848)",
              "r-nast": "Thomas Nast’s drawing of Santa Claus (1881)",
              "r-oberndorf": "The Silent Night Chapel, Oberndorf",
              "r-koszoru": "Wichern’s Advent wreath",
              "r-truce": "Soldiers in no man’s land, 1914"},
    "wrongFeedback": "Look again at Márton’s inventory and at the typical details of the pictures!",
    "evidencePrompt": "Which piece of evidence proves the matching?",
    "evidenceWrongFeedback": "You need Márton’s inventory, the 19th-century cabinet or the card next to the Christmas tree.",
    "hints": ["Look for the typical details: Latin inscription, monks, a family raising glasses, a tree with candles and the royal family, Santa with a pipe, a chapel with an onion dome.",
              "On the picture of the family raising glasses you can read an English caption; on the engraving the royal couple stands next to the tree."],
    "explanation": "The December page of the Roman calendar (1) is a month figure with a Latin inscription; Giotto’s fresco (2) shows Saint Francis at the crib of Greccio; on the first Christmas card (3) a family raises their glasses; on the Windsor engraving (4) Victoria and Albert stand next to the tree with candles; Nast’s drawing (5) shows Santa in a red suit with a pipe; the Silent Night Chapel (6) is a round building with an onion dome. The labels for the Advent wreath and the truce were not needed.",
    "textbookRefs": R("The pictures in the exhibition")},
  "K3": {"title": "Where was the custom born?",
    "prompt": "The place names are missing from the travel map. Find the places on the blank map! (There are more points than place names.)",
    "topic": "Topography",
    "items": {"betlehem": "Bethlehem", "roma": "Rome", "myra": "Myra", "oberndorf": "Oberndorf", "hamburg": "Hamburg", "london": "London"},
    "wrongFeedback": "Compare the points with the key to the travel map!",
    "evidencePrompt": "Which piece of evidence did you use to identify the places?",
    "evidenceWrongFeedback": "You need the key to the travel map.",
    "hints": ["Bethlehem is on the eastern coast of the Mediterranean, Myra on the southern coast of Asia Minor.",
              "Oberndorf is on the northern edge of the Alps, near Salzburg; Hamburg is in northern Germany, close to the North Sea."],
    "explanation": "Bethlehem (7) on the eastern coast of the Mediterranean, Myra (1) on the southern coast of Asia Minor, Rome (5) in the middle of Italy, Oberndorf (3) near Salzburg, Hamburg (9) in northern Germany, London (4) on the Thames. The distractor points: Paris (2), Kraków (6) and Athens (8).",
    "textbookRefs": R("The travel map")},
  "K4": {"title": "Who brings the presents?",
    "prompt": "The names have fallen off the panel. Match the countries with their gift-bringer! (One description is not needed.)",
    "topic": "Customs in Europe",
    "left": {"hu": "Hungary", "it": "Italy", "es": "Spain", "nl": "The Netherlands", "ru": "Russia", "us": "United States"},
    "right": {"r-jezuska": "On Christmas Eve, the Little Jesus (Jézuska)",
              "r-befana": "On 6 January, the Befana, the kind old woman",
              "r-kiralyok": "On the night before 6 January, the Three Kings",
              "r-sinterklaas": "On the evening of 5 December, Sinterklaas",
              "r-moroz": "On New Year’s Eve, Ded Moroz (Grandfather Frost)",
              "r-santa": "On the night before 25 December, Santa Claus",
              "r-krampusz": "The Krampus, who frightens naughty children"},
    "wrongFeedback": "Read the gift-bringers’ panel again!",
    "evidencePrompt": "Which piece of evidence proves the matching?",
    "evidenceWrongFeedback": "You need the gift-bringers’ panel.",
    "hints": ["Two gift-bringers are linked to 6 January: one is an old woman, the other a group of three.",
              "The Krampus does not bring presents – he is the extra description. Sinterklaas is Dutch, Ded Moroz is Russian."],
    "explanation": "Hungary – the Little Jesus (Jézuska); Italy – the Befana (6 January); Spain – the Three Kings (5–6 January); the Netherlands – Sinterklaas (5 December); Russia – Ded Moroz (New Year’s Eve); United States – Santa Claus (24–25 December). The Krampus is not a gift-bringer.",
    "textbookRefs": R("Gift-bringers in Europe")},
  "K5": {"title": "Fact or legend?",
    "prompt": "Mr Horváth says there are many legends. Sort the statements: proven fact, or legend and myth?",
    "topic": "Source criticism",
    "items": {"parlament": "In England in 1647 Parliament abolished the celebration of Christmas.",
              "cromwell": "Cromwell banned Christmas all by himself.",
              "truce": "At Christmas 1914 British and German soldiers met in no man’s land.",
              "saturnalia": "The Roman Saturnalia was on 25 December.",
              "miklos": "Saint Nicholas was bishop of Myra in Asia Minor in the 4th century.",
              "luther": "Martin Luther put up the first Christmas tree with candles.",
              "wichern": "The first Advent wreath was made in Hamburg in 1839.",
              "brunszvik": "Teréz Brunszvik’s tree of 1824 is proven to be the first Christmas tree in Hungary."},
    "categories": {"teny": "Proven fact", "legenda": "Legend or myth"},
    "wrongFeedback": "Compare the statements with Mr Horváth’s notes and the labels – watch out for exaggerating words!",
    "evidencePrompt": "Which piece of evidence proves your sorting?",
    "evidenceWrongFeedback": "You need Mr Horváth’s notes or one of the labels (Christmas tree, Roman panel, medieval display case, 19th-century cabinet).",
    "hints": ["Four statements are facts and four are legends. Watch out for exaggerating words: “all by himself”, “proven”.",
              "Teréz Brunszvik’s tree of 1824 is only a tradition; the reliable record is from 1828. The ban was passed by Parliament, not by Cromwell alone."],
    "explanation": "Facts: the English parliamentary ban of 1647, the Christmas truce of 1914, Saint Nicholas being bishop of Myra, and Wichern’s wreath of 1839. Legend or myth: that Cromwell banned Christmas all by himself, that Saturnalia was on 25 December, that Luther put up the first tree with candles, and that Teréz Brunszvik’s tree of 1824 was proven to be the first (this is only a tradition; the reliable record is from 1828).",
    "textbookRefs": R("Myths and facts")},
  "K6": {"title": "Why 7 January?",
    "prompt": "A Russian family celebrates Christmas only on 7 January. What is the reason?",
    "topic": "Calendars",
    "choices": {"julian": "Their church celebrates 25 December of the old Julian calendar, which today falls on 7 January.",
                "vizkereszt": "They combine Christmas with Epiphany on 6 January and celebrate it the next day.",
                "moroz": "Ded Moroz brings the presents on New Year’s Eve, so they celebrate a week later.",
                "saturnalia": "They follow the last day of the Roman Saturnalia, which fell at the beginning of January."},
    "wrongFeedback": "Look again at the label of the calendar cabinet!",
    "evidencePrompt": "Which piece of evidence proves your decision?",
    "evidenceWrongFeedback": "You need the label of the calendar cabinet.",
    "hints": ["Look at the calendar cabinet: it shows two different calendars.",
              "Today the Julian and Gregorian calendars are 13 days apart: 25 December + 13 days = 7 January."],
    "explanation": "The Russian Orthodox Church keeps Christmas on 25 December of the old Julian calendar; today the Julian calendar is 13 days behind the Gregorian calendar, so this day falls on 7 January in our calendar. Epiphany (6 January) is a separate feast, and Saturnalia was in December.",
    "textbookRefs": R("Calendars and feasts")}
}

# A jelenetképek angol felirata: a magyar SVG másolata, csak a feliratok cseréjével.
SVG_TEXT = {
  "kiallitas": [("VÁROSI MÚZEUM · „A KARÁCSONY TÖRTÉNETE” · MEGNYITÓ ELŐTT", "CITY MUSEUM · “THE HISTORY OF CHRISTMAS” · BEFORE THE OPENING"),
                (">XIX. SZ.<", ">19TH C.<"), (">NAPTÁRAK<", ">CALENDARS<")],
  "katalogus": [("A KURÁTOR IRODÁJA · A KATALÓGUS VÉGSŐ ELLENŐRZÉSE", "THE CURATOR’S OFFICE · FINAL CHECK OF THE CATALOGUE"),
                (">KATALÓGUS<", ">CATALOGUE<")],
}
for sid, pairs in SVG_TEXT.items():
    svg = (ROOT / f"src/assets/scenes/{sid}.svg").read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in svg or a.startswith('>'), (sid, a)  # a tárgycímkék csak a papírkivágásos rajzon vannak
        svg = svg.replace(a, b)
    (ROOT / f"src/assets/scenes/{sid}.en.svg").write_text(svg, encoding="utf-8")
    (ROOT / f"src/assets/scenes/{sid}.en.still.svg").write_text(make_still(svg), encoding="utf-8")
    SCENES[sid]["image"] = f"assets/scenes/{sid}.en.svg"

pack = {"chapter": CH, "scenes": SCENES, "witnesses": WITNESSES, "evidence": EVIDENCE, "puzzles": PUZZLES}
(ROOT / "content/campaign.en.json").write_text(json.dumps(META, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(ROOT / "content/karacsony/karacsony.en.json").write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok")
