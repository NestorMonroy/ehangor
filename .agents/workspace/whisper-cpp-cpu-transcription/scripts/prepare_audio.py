"""Verify the LibriSpeech dev-clean 1272 parts against the edge-llm-bench manifest and concatenate them."""
import hashlib, json, shutil, sys, wave
from pathlib import Path

src = Path(sys.argv[1]); out = Path(sys.argv[2])
manifest = json.loads((src / "manifest.json").read_text())
by_id = {u["utterance"]: u for u in manifest["utterances"]}
out.mkdir(parents=True, exist_ok=True)
frames = []; params = None
for uid in manifest["stream"]["order"]:
    u = by_id[uid]; f = src / u["file"]
    digest = hashlib.sha256(f.read_bytes()).hexdigest()
    if digest != u["sha256"]:
        sys.exit(f"sha256 mismatch {f}")
    shutil.copyfile(f, out / u["file"])
    with wave.open(str(f)) as w:
        p = (w.getnchannels(), w.getsampwidth(), w.getframerate())
        params = params or p
        assert p == params, (f, p)
        frames.append(w.readframes(w.getnframes()))
stream = out / "librispeech-dev-clean-1272-82s.wav"
with wave.open(str(stream), "wb") as w:
    w.setnchannels(params[0]); w.setsampwidth(params[1]); w.setframerate(params[2])
    w.writeframes(b"".join(frames))
with wave.open(str(stream)) as w:
    n = w.getnframes(); rate = w.getframerate()
print(json.dumps({"stream": str(stream), "frames": n, "expected_frames": manifest["stream"]["frames"],
                  "duration_s": n / rate, "sha256": hashlib.sha256(stream.read_bytes()).hexdigest(),
                  "params": params}))
