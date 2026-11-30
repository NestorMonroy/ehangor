"""Assemble the Model2Vec batch-order evidence JSON (research only)."""
import json, sys
from pathlib import Path
runs = [json.loads(Path(f"/tmp/exp142/experiments/runs/m2v/threads-{t}.json").read_text()) for t in (1, 2, 4)]
doc = {
 "experiment": {
  "id": "model2vec-batch-order",
  "nature": "isolated research experiment (ehangor 1.4.2, section 188); not product code, not a product dependency",
  "question": "Does StaticModel::encode of Sentence-Embeddings-Android return the embeddings of a batch in input order (finding SR-12 of the search and retrieval analysis)?",
  "date_utc": "2026-11-29T23:13:30+00:00",
  "verdict": "CONFIRMED: with 2 or 4 rayon threads the batch output order differs from the input order in some calls (non-deterministic); with 1 thread no reordering was observed in 400 calls. Values are not altered, only reordered. An empty string yields 256 NaN values."},
 "environment": {"platform": "Linux x86_64, Ubuntu 24.04.5, kernel 6.18.44", "cpu": "Intel Xeon @ 2.10GHz, 2 vCPU, shared VM", "loadavg_during_runs": "3.69 before, 3.81 after (other agents building)", "rust": "rustc 1.97.0, cargo 1.97.0"},
 "subject": {
  "repository": "https://github.com/shubham0204/Sentence-Embeddings-Android",
  "commit": "3945171c033e9369f340bed1b82aa118ac4f0dda",
  "tree": "d6cee867e799bbb62bddbbf951f5387e2c6e94f8",
  "file_under_test": "rs-model2vec/src/static_model.rs (lines 58-89, encode), compiled unmodified through #[path] from /tmp/ref142/Sentence-Embeddings-Android",
  "related": ["rs-model2vec/src/lib.rs lines 60-93 (JNI copies rows in Vec order)", "model2vec/src/main/java/com/ml/shubham0204/model2vec/Model2Vec.kt lines 20-25", "app-model2vec/src/main/java/com/projects/shubham0204/demo_model2vec/MainActivity.kt lines 52 and 183-184", "model2vec/src/androidTest/java/com/ml/shubham0204/model2vec/Model2VecTest.kt lines 24-30"],
  "license": "Apache-2.0"},
 "harness": {
  "location": "/tmp/exp142/experiments/m2v-harness (outside Git)",
  "main_rs_sha256": "d18e741e08ce59e2357689abc9d3547f3cbb93edd2805e3ed853051bcb7e964d",
  "cargo_toml_sha256": "f384368649e313882dfb9429316231988fe87682070ac9378861ea1af351f00c",
  "cargo_lock_sha256": "874f137470e1c4ea0bb79284422b9a6177a5be8aa28307843bebf90535cb55c9",
  "cargo_lock_origin": "copied from rs-model2vec/Cargo.lock at the subject commit (jni entries pruned by cargo)",
  "resolved": {"tokenizers": "0.19.1", "rayon": "1.10.0", "rayon-core": "1.12.1", "safetensors": "0.5.3", "memmap2": "0.9.5", "anyhow": "1.0.97"},
  "binary_sha256": "f49ee4335c1fa37f729e976b4af65bc7fe4799a5b02de59ad604fe29147f9d2d",
  "method": "reference vector of each sentence = encode(vec![s]) (batch of one); every row of a batched call is matched bit for bit against the reference vectors to recover the permutation; 200 calls per case; one process per thread count because StaticModel::new calls rayon build_global once",
  "inputs": "deterministic English word sequences; case two-sentences-long-first = 3931 words then 2 words (shape of MainActivity.kt:183 and Model2VecTest.kt:27); case thirty-two-mixed-lengths = 32 sentences of 1 to 3931 words"},
 "model": {
  "name": "minishlab/potion-base-8M", "revision": "bf8b056651a2c21b8d2565580b8569da283cab23", "license": "MIT",
  "source": "https://huggingface.co/minishlab/potion-base-8M/resolve/bf8b056651a2c21b8d2565580b8569da283cab23/<file> (normal TLS verification; download_models.sh of the subject was not run)",
  "files": [{"name": "model.safetensors", "size_bytes": 30236760, "sha256": "f65d0f325faadc1e121c319e2faa41170d3fa07d8c89abd48ca5358d9a223de2"},
            {"name": "tokenizer.json", "size_bytes": 683666, "sha256": "e67e803f624fb4d67dea1c730d06e1067e1b14d830e2c2202569e3ef0f70bb50"}],
  "deleted_after_run": True},
 "side_observation_bundled_weights": {
  "files": ["rs-model2vec/embeddings.safetensors", "app-model2vec/src/main/assets/embeddings.safetensors"],
  "sha256": "7b92697b5376a9416a4c761c3a193ce536b8a178ae52c5cf52b0af3266b73b3f",
  "shape": [29528, 256], "dtype": "F32",
  "compared_with": "model.safetensors of every potion-base-8M revision listed by the Hugging Face commits API (17 revisions with the file, all with LFS oid f65d0f32...)",
  "result": "no match: tensor data differ (no identical row; median row cosine 0.44); tokenizer.json is identical. The bundled table is not potion-base-8M at any published revision; its identity is not verified and the repository does not declare it."},
 "runs": runs}
Path(sys.argv[1]).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
