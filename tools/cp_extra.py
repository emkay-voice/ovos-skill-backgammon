"""Add the choice of dice to the control panel page (after meta.py)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
page = json.loads((ROOT / "controlpanel.json").read_text(encoding="utf-8"))
form = next(b for b in page["blocks"] if b["type"] == "form")
form["fields"] = [f for f in form["fields"] if f["name"] != "dice"]
form["fields"].append({"name": "dice", "label": "backgammon.dice_label", "type": "select", "default": "screen",
                       "options": [{"value": v, "label": f"backgammon.dice_{v}"} for v in ("screen", "real")]})
(ROOT / "controlpanel.json").write_text(json.dumps(page, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for folder in (ROOT / "locale").iterdir():
    f = folder / "backgammon.json"
    if not f.exists():
        continue
    w = json.loads(f.read_text(encoding="utf-8"))
    texts = json.loads((folder / "controlpanel.json").read_text(encoding="utf-8"))
    texts["backgammon.dice_label"] = w["cp_dice"]["label"]
    for v in ("screen", "real"):
        texts[f"backgammon.dice_{v}"] = w["cp_dice"][v]
    (folder / "controlpanel.json").write_text(json.dumps(texts, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("dice field added")
