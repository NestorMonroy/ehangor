"""One isolated ASR run in a fresh process (research only, not product code).

Usage: python -I asr_worker.py <engine> <model_dir> <audio.wav> <language> [<silero_vad.onnx>]
Engines: baseline, moonshine-native-<arch>, sherpa-zipformer, sherpa-parakeet, sherpa-moonshine;
a "+vad" suffix on a sherpa engine splits the audio with Silero VAD and decodes each segment.
Prints one JSON object: load_s, process_s, release_s, text, segments (start, end, text) when the engine gives them.
The parent measures peak RSS with os.wait4; the baseline engine measures the interpreter, numpy and the
runtime import without any model, so the model's share can be estimated by difference.
"""
import json
import sys
import time
import wave
from pathlib import Path

import numpy as np

engine, model_dir, audio_path, language = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]

with wave.open(audio_path) as w:
    assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 16000)
    samples = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

out = {"engine": engine, "samples": int(samples.size)}

if engine == "baseline":
    import sherpa_onnx  # noqa: F401
    import moonshine_voice  # noqa: F401
    out.update(load_s=0.0, process_s=0.0, release_s=0.0, text="", segments=[])

elif engine.startswith("moonshine-native-"):
    from moonshine_voice import ModelArch, Transcriber
    arch = {"tiny": ModelArch.TINY, "base": ModelArch.BASE, "tiny-streaming": ModelArch.TINY_STREAMING}[
        engine.removeprefix("moonshine-native-")]
    t0 = time.perf_counter()
    tr = Transcriber(str(model_dir), arch, options={"return_audio_data": "false"})
    t1 = time.perf_counter()
    transcript = tr.transcribe_without_streaming(samples.tolist(), 16000)
    t2 = time.perf_counter()
    tr.close()
    t3 = time.perf_counter()
    segs = [{"start": round(l.start_time, 3), "end": round(l.start_time + l.duration, 3), "text": l.text.strip()}
            for l in transcript.lines]
    out.update(load_s=t1 - t0, process_s=t2 - t1, release_s=t3 - t2,
               text="\n".join(s["text"] for s in segs), segments=segs)

else:
    import sherpa_onnx
    use_vad = engine.endswith("+vad")
    engine = engine.removesuffix("+vad")
    t0 = time.perf_counter()
    if engine == "sherpa-zipformer":
        rec = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=str(model_dir / "encoder-epoch-99-avg-1.int8.onnx"),
            decoder=str(model_dir / "decoder-epoch-99-avg-1.int8.onnx"),
            joiner=str(model_dir / "joiner-epoch-99-avg-1.int8.onnx"),
            tokens=str(model_dir / "tokens.txt"), num_threads=2, decoding_method="greedy_search")
    elif engine == "sherpa-parakeet":
        rec = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=str(model_dir / "encoder.int8.onnx"), decoder=str(model_dir / "decoder.int8.onnx"),
            joiner=str(model_dir / "joiner.int8.onnx"), tokens=str(model_dir / "tokens.txt"),
            num_threads=2, model_type="nemo_transducer", decoding_method="greedy_search")
    elif engine == "sherpa-moonshine":
        rec = sherpa_onnx.OfflineRecognizer.from_moonshine(
            preprocessor=str(model_dir / "preprocess.onnx"), encoder=str(model_dir / "encode.int8.onnx"),
            uncached_decoder=str(model_dir / "uncached_decode.int8.onnx"),
            cached_decoder=str(model_dir / "cached_decode.int8.onnx"),
            tokens=str(model_dir / "tokens.txt"), num_threads=2)
    else:
        sys.exit(f"unknown engine {engine}")
    vad = None
    if use_vad:
        # Silero VAD (sherpa-onnx): threshold 0.5, min silence 0.25 s, min speech 0.25 s, max speech 15 s.
        vc = sherpa_onnx.VadModelConfig()
        vc.silero_vad.model = str(Path(sys.argv[5]))
        vc.silero_vad.threshold = 0.5
        vc.silero_vad.min_silence_duration = 0.25
        vc.silero_vad.min_speech_duration = 0.25
        vc.silero_vad.max_speech_duration = 15
        vc.sample_rate = 16000
        vad = sherpa_onnx.VoiceActivityDetector(vc, buffer_size_in_seconds=120)
    t1 = time.perf_counter()
    segs = []
    if vad is None:
        stream = rec.create_stream()
        stream.accept_waveform(16000, samples)
        rec.decode_stream(stream)
        result = stream.result
        text = result.text.strip()
        ts = list(getattr(result, "timestamps", []) or [])
        toks = list(getattr(result, "tokens", []) or [])
        del stream
    else:
        win = vc.silero_vad.window_size
        pieces = []
        for i in range(0, samples.size, win):
            vad.accept_waveform(samples[i:i + win])
            while not vad.empty():
                pieces.append((vad.front.start, list(vad.front.samples)))
                vad.pop()
        vad.flush()
        while not vad.empty():
            pieces.append((vad.front.start, list(vad.front.samples)))
            vad.pop()
        for start, seg in pieces:
            st = rec.create_stream()
            st.accept_waveform(16000, np.asarray(seg, dtype=np.float32))
            rec.decode_stream(st)
            segs.append({"start": round(start / 16000, 3), "end": round((start + len(seg)) / 16000, 3),
                         "text": st.result.text.strip()})
        text = "\n".join(s["text"] for s in segs)
        ts, toks = [], []
    t2 = time.perf_counter()
    del rec
    t3 = time.perf_counter()
    out.update(load_s=t1 - t0, process_s=t2 - t1, release_s=t3 - t2, text=text,
               segments=segs, token_timestamps=len(ts), tokens=len(toks),
               first_token_s=(round(ts[0], 3) if ts else None), last_token_s=(round(ts[-1], 3) if ts else None))

for k in ("load_s", "process_s", "release_s"):
    out[k] = round(out[k], 4)
print(json.dumps(out, ensure_ascii=False))
