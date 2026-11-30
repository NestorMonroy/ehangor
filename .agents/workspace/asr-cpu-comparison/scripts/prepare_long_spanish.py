"""Build a ~300 s Spanish long-form stream from consecutive MLS test utterances of two speakers.

Usage: python -I prepare_long_spanish.py <parquet> <out_dir>
Takes, for speakers 10667 and 97, consecutive utterances (sorted by id) of their first chapter until each
side passes 150 s; concatenates them without inserted silence; writes the stream and manifest-long.json.
"""
import hashlib
import json
import subprocess
import sys
import wave
from pathlib import Path

import pyarrow.parquet as pq

parquet, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
rows = pq.read_table(parquet, columns=["id", "speaker_id", "chapter_id", "audio", "transcript", "audio_duration"]).to_pylist()
parts, frames = [], []
for speaker in ("10667", "97"):
    mine = sorted((r for r in rows if str(r["speaker_id"]) == speaker), key=lambda r: r["id"])
    chapter = mine[0]["chapter_id"]
    total = 0.0
    for r in (r for r in mine if r["chapter_id"] == chapter):
        pcm = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", "pipe:0", "-ac", "1", "-ar", "16000",
                              "-f", "s16le", "pipe:1"], input=r["audio"]["bytes"], check=True, capture_output=True).stdout
        frames.append(pcm)
        dur = len(pcm) / 2 / 16000
        parts.append({"id": r["id"], "speaker_id": r["speaker_id"], "chapter_id": r["chapter_id"],
                      "source_sha256": hashlib.sha256(r["audio"]["bytes"]).hexdigest(), "duration_s": round(dur, 3),
                      "start_s": round(sum(p["duration_s"] for p in parts), 3), "transcript": r["transcript"]})
        total += dur
        if total >= 150:
            break
stream = out / "mls-es-test-2spk-long.wav"
with wave.open(str(stream), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(16000)
    for f in frames:
        w.writeframes(f)
with wave.open(str(stream)) as w:
    n = w.getnframes()
manifest = {"dataset": "facebook/multilingual_librispeech", "dataset_revision": "2e83e61823b4c47dcbcb1980bb88601274127609",
            "config_split": "spanish/test", "rule": "consecutive utterances of the first chapter of speakers 10667 and 97 until each passes 150 s; no inserted silence",
            "parts": parts, "stream_file": stream.name, "stream_sha256": hashlib.sha256(stream.read_bytes()).hexdigest(),
            "stream_frames": n, "stream_duration_s": round(n / 16000, 3),
            "reference": " ".join(p["transcript"] for p in parts)}
(out / "manifest-long.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
print(len(parts), manifest["stream_duration_s"], manifest["stream_sha256"], len(manifest["reference"].split()))
