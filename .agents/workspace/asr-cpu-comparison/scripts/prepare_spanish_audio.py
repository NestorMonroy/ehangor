"""Extract six MLS Spanish test utterances from the pinned parquet and build a 16 kHz mono stream.

Usage: python -I prepare_spanish_audio.py <parquet> <out_dir>
Reads only the parquet given; writes per-utterance WAV, the concatenated stream and manifest.json.
"""
import hashlib
import io
import json
import subprocess
import sys
import wave
from pathlib import Path

import pyarrow.parquet as pq

IDS = [
    "11266_10604_000000",
    "3471_1378_000100",
    "5691_4369_000007",
    "5691_4369_000008",
    "8306_7405_000106",
    "8306_7405_000105",
]

parquet = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
table = pq.read_table(parquet, columns=["id", "audio", "transcript", "speaker_id", "chapter_id", "original_path", "audio_duration"])
rows = {r["id"]: r for r in table.to_pylist() if r["id"] in IDS}
missing = [i for i in IDS if i not in rows]
if missing:
    sys.exit(f"missing ids {missing}")

parts = []
frames = []
for uid in IDS:
    r = rows[uid]
    src = r["audio"]["bytes"]
    src_sha = hashlib.sha256(src).hexdigest()
    wav_path = out / f"mls_es_{uid}.wav"
    # Decode the original container to 16 kHz mono s16le with ffmpeg (stdin -> file).
    subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", "pipe:0", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav_path)],
        input=src, check=True,
    )
    with wave.open(str(wav_path)) as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 16000)
        n = w.getnframes()
        frames.append(w.readframes(n))
    parts.append({
        "id": uid,
        "speaker_id": r["speaker_id"],
        "chapter_id": r["chapter_id"],
        "original_path": r["original_path"],
        "source_container_magic": src[:4].decode("latin-1"),
        "source_bytes": len(src),
        "source_sha256": src_sha,
        "file": wav_path.name,
        "wav_sha256": hashlib.sha256(wav_path.read_bytes()).hexdigest(),
        "duration_s": round(n / 16000, 3),
        "dataset_duration_s": r["audio_duration"],
        "transcript": r["transcript"],
    })

stream = out / "mls-es-test-4spk-83s.wav"
with wave.open(str(stream), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(16000)
    for f in frames:
        w.writeframes(f)
with wave.open(str(stream)) as w:
    total = w.getnframes()
manifest = {
    "dataset": "facebook/multilingual_librispeech",
    "dataset_revision": "2e83e61823b4c47dcbcb1980bb88601274127609",
    "config_split": "spanish/test",
    "parquet_sha256": hashlib.sha256(parquet.read_bytes()).hexdigest(),
    "license": "CC BY 4.0 (dataset card)",
    "parts": parts,
    "stream_file": stream.name,
    "stream_sha256": hashlib.sha256(stream.read_bytes()).hexdigest(),
    "stream_frames": total,
    "stream_duration_s": round(total / 16000, 3),
    "reference": " ".join(p["transcript"] for p in parts),
}
(out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
print(json.dumps({k: v for k, v in manifest.items() if k != "parts"}, ensure_ascii=False, indent=1))
