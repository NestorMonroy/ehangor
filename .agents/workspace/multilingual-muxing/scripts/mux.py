import json, hashlib, sys
log_path, run_sh, pp = sys.argv[1:4]
log = open(log_path, encoding="utf-8").read()
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def section(name):
    i = log.index("## " + name); j = log.find("\n## ", i + 3)
    return log[i:j if j > 0 else None]
assert "burn_seconds=0.149" in log and "copy_seconds=0.043" in log
out = {
 "experiment": {
  "id": "multilingual-muxing-experiment",
  "nature": "isolated research experiment (ehangor 1.4.2, section 117); synthetic material, no network; not product code",
  "question": "Which multiplexing operations keep packets, timestamps, styles and existing tracks when subtitles, dubbed audio and revisions are combined, and what does yt-dlp --embed-subs do to tracks already embedded?",
  "finding": "multimedia playback analysis, section 14.6 (trials E1 to E9); basis of D141-02 and D141-03 in the continuity plan, section 15.1",
  "date_utc": "2026-11-29 (log file time 20:58)",
  "evidence_level": "Ejecutado",
  "persisted_by": "corrections front of the 1.4.2 run (QA142-S-06), transcribed from the disposable log listed in provenance; nothing was re-executed"
 },
 "environment": {
  "host": "Linux x86_64 VM (same shared VM as the other 1.4.2 experiments)",
  "ffmpeg": "ffmpeg and ffprobe 6.1.1-3ubuntu5 from the system (--enable-gpl, --enable-libass, --enable-libx264)",
  "managed_ffmpeg_not_run": "n9.0.2-39-g7adfbe40dc-win64-lgpl-shared is a Windows executable and was not executed: results show operations, not the behaviour of the product build",
  "yt_dlp": "2026.11.23 from the project environment (E8 only)"
 },
 "provenance": {
  "script": {"path": "/tmp/exp142/playback-scripts/run.sh", "sha256": h(run_sh)},
  "helper": {"path": "/tmp/exp142/playback-scripts/embed_subs_pp.py", "sha256": h(pp)},
  "log": {"path": "/tmp/exp142/playback/experiment.log", "copy": "/tmp/ctx142/findings/product-platform-experiment.log (identical)", "sha256": h(log_path)},
  "note": "the /tmp files are disposable; this JSON is the durable copy of the retained run"
 },
 "inputs_sha256": {
  "original.mp4": "25c3eeb7ad60d929e7c7da71e6344d37b53a177acf9d16b9673833e24a950536",
  "dub-es.m4a": "a4fe6f06610f66afc609fbe4978b117155cab9241a11534b79ba6c8c7b25d3ab",
  "dub-es-r2.m4a": "2b2f2542e1f9af7c67f217249ecc23012587fc034f5a23f6ae3dc5fc8689452f",
  "es.srt": "50dbf0bc477bb677575bb7061c4acb0c7e52ae16a1d8c49677a42c3fea145247",
  "en.srt": "a55eee6a7d9e5e0f8c251453695a4cd26b9fa13c06ca218f54df5baba781aaa8",
  "es.ass": "41a306d20072056631385fdca259282a8338c12d0608789968ff50a8cfc51604",
  "bilingual.srt": "655a3aba677943ff095aec160b07f5f3fa965a6186134108e56b090cca0f4117"
 },
 "input_packet_sha256": {
  "original.mp4 v:0": "f2a2fa54e86e92aa647d4a6711f82bbc744ec525d0aeb170e95ed75bf2fbd8ef",
  "original.mp4 a:0": "2702cac78770797e971a8193468ef7babe43c78e941a80d6466a94e00c7356c9",
  "dub-es.m4a a:0": "36dcd43e4d6c79cbc80be085e442f6fe656a18a044401f71c9cbcbb91209f49e"
 },
 "trials": [
  {"id": "E1", "operation": "regenerate the 1.4.1 synthetic material with the same commands", "exit_codes": [0, 0, 0],
   "result": "same SHA-256 of original.mp4 and dub-es.m4a and same packet hashes as 1.4.1: reproducible"},
  {"id": "E2", "operation": "SRT with <i>, <b>, <font color> muxed to MKV (stream copy) and MP4 (mov_text), extracted back to SRT", "exit_codes": [0, 0, 0, 0],
   "result": {"mkv": "tags kept; cue times shifted +21 ms (00:00:00,500 -> 00:00:00,521; 00:00:02,500 -> 00:00:02,521)",
              "mp4": "italic and bold kept, <font color> lost; cue times exact"}},
  {"id": "E3", "operation": "ASS with {\\an8}, {\\pos(160,120)} and Name 'Ponente' muxed to MKV (copy) and MP4 (mov_text)", "exit_codes": [0, 0, 0, 0],
   "result": {"mkv": "Dialogue: 0,0:00:00.52,0:00:02.02,Default,Ponente,...,{\\an8}Hola, bienvenidos (positions and name kept, +20 ms)",
              "mp4": "Dialogue: 0,0:00:00.50,0:00:02.00,Default,,...,Hola, bienvenidos (positions and name lost)"}},
  {"id": "E4", "operation": "bilingual: (a) two selectable subtitle tracks in MKV; (b) one SRT with two lines per event as a single track (language=mul); (c) burned with the subtitles filter", "exit_codes": [0, 0, 0, 0],
   "result": {"a": "subrip tracks eng (default) and spa, no re-encoding",
              "b": "one subrip track language=mul title=en+es, no re-encoding",
              "c": "video re-encoded (packet hash cb84d560439a6f044583fad3660041a404a0a15865cf5d018d6cff17029e43dc != original), audio copied (2702cac7...); uses libx264 (GPL), absent from the managed build"},
   "timing_s": {"burn": 0.149, "copy": 0.043, "nature": "indicative, 5 s clip at 320x240, not a performance measurement"},
   "discrepancy": "the analysis (section 14.6) cites 0.239 s and 0.052 s from an earlier run of the same script whose log was overwritten; the retained run gives 0.149 s and 0.043 s"},
  {"id": "E5", "operation": "external audio associated with -itsoffset 0.25", "exit_codes": [0],
   "result": "added track start_time 0.25; packets identical (36dcd43e...): offset fixed in the container without re-encoding"},
  {"id": "E6", "operation": "MKV -> MP4 remux with all tracks (subtitles to mov_text)", "exit_codes": [0, 0],
   "result": "video, original audio and dub packet hashes identical (f2a2fa54..., 2702cac7..., 36dcd43e...)"},
  {"id": "E7", "operation": "dub revision: new container from a derived one, replacing the dub track", "exit_codes": [0],
   "result": "multi-r2.mkv carries revision 2 (packets 407bc96f83cb22a685dada519607f69956cdb299b81a36fc23196550be3d3170 = input); video identical; multi.mkv unchanged (sha256sum -c OK)"},
  {"id": "E8", "operation": "yt-dlp FFmpegEmbedSubtitlePP.run() on a copy that already has an embedded subtitle (no network)", "exit_codes": [0],
   "result": {"inode_before": 2843316, "inode_after": 2843318, "sha256_prefix_before": "1ea29d34a1f9c1fe", "sha256_prefix_after": "5b850a818cc9589d",
              "tracks_before": "subrip spa", "tracks_after": "subrip eng only: the embedded spa track is dropped",
              "files_to_delete": "the external .en.srt sidecar",
              "code": "yt_dlp/postprocessor/ffmpeg.py: '-map', '-0:s' and os.replace (section 14.6 cites lines 640-656)"}},
  {"id": "E9", "operation": "first packet pts per track (ffprobe)",
   "result": {"original.mp4": {"0": 0.0, "1": -0.021333},
              "multi.mkv": {"0": 0.021, "1": 0.0, "2": 0.0, "3": 0.521, "4": 0.521},
              "multi-r2.mkv": {"0": 0.042, "1": 0.021, "2": 0.542, "3": 0.542, "4": 0.0}}}
 ],
 "originals_unchanged": "sha256sum -c of the seven inputs: all OK",
 "outputs_sha256": {
  "e2.mkv": "1ea29d34a1f9c1fe9b1aa70d7dd012c3475d1d1e9dfd26ffeca3948997a8b8e7",
  "e2.mp4": "2794fad9604014ccbb864e65d0e9cce15e37f364b1acfaab9c10052a79be7248",
  "e3.mkv": "56d6463e0e59e27e3cfbdee29c0007e423138fea0fa54c6ce330ab59ecc6e407",
  "e3.mp4": "3b0866a62ba1b27bc5dedac736bb3f5c011c8590fb8546f95675812113665a9d",
  "e4a.mkv": "44feaab647ba4644975e7266307fc9851f33ef6ad5c89859c9c959b9e300dd5c",
  "e4b.mkv": "398cfa0a3f6ad4e562854807b14064871d309be1af895e6c9500b5df2591e463",
  "e4c-burned.mp4": "5662f79b497e2f444050ce4643f16e2133178191c0346bbff2ae0b4a3eb127dc",
  "e5.mkv": "45019875ba4a81a956871ea089c36225e96830321bff2145d338a1e407221c64",
  "multi.mkv": "48c2e0b5377c2729b9dee7a18a7ac56c6ef38dbb01abdae9736077eebfc2e7e6",
  "multi-remux.mp4": "0c967f16beb78c1dc133cf1df819e0f66c863559bb435beb1192f6917e588eae",
  "multi-r2.mkv": "65c7d06bbfa01c5ced41c0d949fd58293986ba50af75e18cbf066011c6cdab55",
  "e8.mkv": "5b850a818cc9589d55e6e739a9dd521a53c26130246ab22d0689c1b03f6da8b2"
 },
 "stability_note": "MKV container SHA-256 differ between runs (e2.mkv 43f19fc4... in the earlier run, 1ea29d34... here) because of muxer metadata; packet hashes are stable and are what shows the absence of re-encoding",
 "limitations": ["System ffmpeg 6.1.1, not the managed build", "Synthetic 5 s clip; timings indicative only", "Player perception of the 21 ms offset not checked (hypothesis)", "Only the second run's log was retained"]
}
for k, v in out["outputs_sha256"].items():
    assert f"{v}  {k}" in log, k
for k, v in out["inputs_sha256"].items():
    assert f"{v}  {k}" in log, k
for k, v in out["input_packet_sha256"].items():
    assert v in log, k
print(json.dumps(out, ensure_ascii=False, indent=1))
