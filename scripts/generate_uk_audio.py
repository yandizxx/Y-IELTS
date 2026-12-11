#!/usr/bin/env python3
"""Batch-generate British English (<word>.mp3 & <word>_ex.mp3) for Y-IELTS AudioVault."""
import asyncio, csv, json, os, sys

try:
    import edge_tts
except ImportError:
    print("请先安装依赖: pip install edge-tts")
    sys.exit(1)

VOICE = "en-GB-SoniaNeural"  # 或 "en-GB-RyanNeural"
OUT_DIR = "audio_pack_out"


async def synth(text: str, out_path: str):
    if not text or os.path.exists(out_path):
        return
    comm = edge_tts.Communicate(text.strip(), VOICE)
    await comm.save(out_path)
    print(f"[OK] {out_path}")


async def main():
    if len(sys.argv) < 2:
        print("用法: python3 generate_uk_audio.py <snapshot.json 或 vocab.csv>")
        sys.exit(1)
    src = sys.argv[1]
    os.makedirs(OUT_DIR, exist_ok=True)
    items = []
    if src.endswith(".json"):
        with open(src, "r", encoding="utf-8") as f:
            data = json.load(f)
            items = data.get("words", data) if isinstance(data, dict) else data
    else:
        with open(src, "r", encoding="utf-8") as f:
            items = list(csv.DictReader(f))

    for row in items:
        word = (row.get("word") or "").strip()
        ex = (row.get("example") or "").strip()
        if not word:
            continue
        safe = word.lower().replace(" ", "_")
        await synth(word, os.path.join(OUT_DIR, f"{safe}.mp3"))
        if ex:
            await synth(ex, os.path.join(OUT_DIR, f"{safe}_ex.mp3"))


if __name__ == "__main__":
    asyncio.run(main())
