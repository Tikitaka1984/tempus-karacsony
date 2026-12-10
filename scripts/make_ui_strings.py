"""A felületi szótárak (src/i18n.<nyelv>.ts) előállítása a scripts/ui_<nyelv>.py forrásokból."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from ui_en import EN
from ui_de import DE
from ui_it import IT
ph = lambda s: sorted(re.findall(r"\{\w+\}", s))
for code, d in [("en", EN), ("de", DE), ("it", IT)]:
    assert set(d) == set(EN), (code, set(EN) ^ set(d))
    assert all(ph(k) == ph(v) for k, v in d.items()), code
    (ROOT / f"src/i18n.{code}.ts").write_text(
        f"/** Felületi szövegek ({code}); kulcs a magyar eredeti. Forrás: scripts/ui_{code}.py */\n"
        f"export const {code.upper()}: Record<string, string> = " + json.dumps(d, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
print("ok")
