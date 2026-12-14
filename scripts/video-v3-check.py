import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
out = []
from faster_whisper import WhisperModel
m = WhisperModel("base", device="cpu", compute_type="int8")
for n in ["nam", "nu"]:
    p = ROOT / "video" / "_build3" / "voice" / f"test-{n}.mp3"
    segs, info = m.transcribe(str(p), language="vi")
    out.append(f"WHISPER {n} lang={info.language} prob={info.language_probability:.2f} text={' '.join(s.text for s in segs)}")
prods = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))
items = prods if isinstance(prods, list) else prods.get("products", [])
out.append(f"PRODUCT_COUNT {len(items)}")
out.append("FIRST " + json.dumps([(p.get("id"), p.get("name"), p.get("price"), p.get("sale_price") or p.get("promo_price")) for p in items[:5]], ensure_ascii=False))
cats = json.loads((ROOT / "data" / "categories.json").read_text(encoding="utf-8")) if (ROOT / "data" / "categories.json").exists() else []
out.append("CATS " + json.dumps(cats, ensure_ascii=False)[:800])
(ROOT / "video" / "_build3" / "check.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
