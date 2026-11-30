"""Split a 16 kHz mono WAV with the Silero VAD settings of the 1.4.2 ASR campaign (research only).

Usage: python -I vad_segment.py <silero_vad.onnx> <audio.wav> <out_dir>
Settings copied from asr_worker.py of the campaign: threshold 0.5, min silence 0.25 s,
min speech 0.25 s, max speech 15 s, buffer 120 s. Writes seg-NNN.wav files and segments.json
(start, end in seconds, file, sha256) and prints the VAD wall and CPU time.
"""
import hashlib
import json
import sys
import time
import wave
from pathlib import Path

import numpy as np
import sherpa_onnx

vad_model, audio_path, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
out_dir.mkdir(parents=True, exist_ok=True)
with wave.open(audio_path) as w:
    assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 16000)
    pcm = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
samples = pcm.astype(np.float32) / 32768.0

t0, c0 = time.perf_counter(), time.process_time()
vc = sherpa_onnx.VadModelConfig()
vc.silero_vad.model = vad_model
vc.silero_vad.threshold = 0.5
vc.silero_vad.min_silence_duration = 0.25
vc.silero_vad.min_speech_duration = 0.25
vc.silero_vad.max_speech_duration = 15
vc.sample_rate = 16000
vad = sherpa_onnx.VoiceActivityDetector(vc, buffer_size_in_seconds=120)
win = vc.silero_vad.window_size
pieces = []
for i in range(0, samples.size, win):
    vad.accept_waveform(samples[i:i + win])
    while not vad.empty():
        pieces.append((vad.front.start, len(vad.front.samples)))
        vad.pop()
vad.flush()
while not vad.empty():
    pieces.append((vad.front.start, len(vad.front.samples)))
    vad.pop()
t1, c1 = time.perf_counter(), time.process_time()

segs = []
for k, (start, n) in enumerate(pieces):
    # Write the original int16 samples of the span (no resampling, no float round trip).
    path = out_dir / f"seg-{k:03d}.wav"
    with wave.open(str(path), "wb") as o:
        o.setnchannels(1)
        o.setsampwidth(2)
        o.setframerate(16000)
        o.writeframes(pcm[start:start + n].tobytes())
    segs.append({"index": k, "start": round(start / 16000, 3), "end": round((start + n) / 16000, 3),
                 "file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
doc = {"audio": audio_path, "audio_sha256": hashlib.sha256(Path(audio_path).read_bytes()).hexdigest(),
       "vad_model_sha256": hashlib.sha256(Path(vad_model).read_bytes()).hexdigest(),
       "settings": {"threshold": 0.5, "min_silence_s": 0.25, "min_speech_s": 0.25, "max_speech_s": 15},
       "vad_wall_s": round(t1 - t0, 3), "vad_cpu_s": round(c1 - c0, 3),
       "speech_s": round(sum(s["end"] - s["start"] for s in segs), 3), "segments": segs}
(out_dir / "segments.json").write_text(json.dumps(doc, indent=1) + "\n")
print(len(segs), doc["speech_s"], doc["vad_wall_s"], doc["vad_cpu_s"])
