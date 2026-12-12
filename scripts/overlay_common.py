"""Közös segéd a fordítási rétegekhez: JSON-rétegek és lefordított feliratú jelenetképek írása."""
import json, pathlib
from make_papercut import make_still
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = lambda *pages: [{"book": "TK", "page": p} for p in pages]
SVG_HU = {
  "kiallitas": ["VÁROSI MÚZEUM · „A KARÁCSONY TÖRTÉNETE” · MEGNYITÓ ELŐTT", ">XIX. SZ.<", ">NAPTÁRAK<"],
  "katalogus": ["A KURÁTOR IRODÁJA · A KATALÓGUS VÉGSŐ ELLENŐRZÉSE", ">KATALÓGUS<"],
}

def write(code, meta, ch, scenes, witnesses, evidence, puzzles, svg_text):
    for sid, olds in SVG_HU.items():
        svg = (ROOT / f"src/assets/scenes/{sid}.svg").read_text(encoding="utf-8")
        for i, (old, new) in enumerate(zip(olds, svg_text[sid])):
            assert i > 0 or old in svg, (sid, old)  # a felirat kötelező; a tárgycímkék csak a papírkivágásos rajzon vannak
            svg = svg.replace(old, new if not old.startswith(">") else f">{new}<")
        (ROOT / f"src/assets/scenes/{sid}.{code}.svg").write_text(svg, encoding="utf-8")
        (ROOT / f"src/assets/scenes/{sid}.{code}.still.svg").write_text(make_still(svg), encoding="utf-8")
        scenes[sid]["image"] = f"assets/scenes/{sid}.{code}.svg"
    pack = {"chapter": ch, "scenes": scenes, "witnesses": witnesses, "evidence": evidence, "puzzles": puzzles}
    (ROOT / f"content/campaign.{code}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / f"content/karacsony/karacsony.{code}.json").write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(code, "ok")
