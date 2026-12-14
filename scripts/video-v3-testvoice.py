import asyncio, json
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "video" / "_build3" / "voice"
OUT.mkdir(parents=True, exist_ok=True)

TXT = ("Nội thất HZ. Hơn một trăm năm mươi mẫu sofa, bàn ghế và giường tủ. "
       "Tìm kiếm bằng tiếng Việt, gõ không dấu cũng ra đúng món. "
       "Trợ lý trí tuệ nhân tạo phân tích nhu cầu theo loại đồ, không gian và ngân sách.")

async def main():
    for name, voice in [("nam", "vi-VN-NamMinhNeural"), ("nu", "vi-VN-HoaiMyNeural")]:
        p = OUT / f"test-{name}.mp3"
        await edge_tts.Communicate(TXT, voice, rate="-4%").save(str(p))
        print(name, "ok", p.stat().st_size)

if __name__ == "__main__":
    asyncio.run(main())

    from faster_whisper import WhisperModel
    m = WhisperModel("base", device="cpu", compute_type="int8")
    for n in ["nam", "nu"]:
        segs, info = m.transcribe(str(OUT / f"test-{n}.mp3"), language="vi")
        print("WHISPER", n, info.language, round(info.language_probability, 2),
              " ".join(s.text for s in segs))

    prods = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))
    items = prods if isinstance(prods, list) else prods.get("products", [])
    print("PRODUCT_COUNT", len(items))
    print("FIRST", [(p.get("id"), p.get("name")) for p in items[:3]])
