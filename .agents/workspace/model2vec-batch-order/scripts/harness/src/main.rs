//! Isolated harness (research only): does `StaticModel::encode` of Sentence-Embeddings-Android
//! return the embeddings of a batch in input order?
//!
//! The module under test is compiled unmodified from the reference checkout via `#[path]`
//! (rs-model2vec/src/static_model.rs at 3945171c033e9369f340bed1b82aa118ac4f0dda).
//! For every sentence the reference vector is `encode(&vec![s])` (a batch of one, order trivial).
//! Each batched output row is then matched bit for bit against the reference vectors to recover
//! the permutation produced by the batch call.
//!
//! Usage: m2v-batch-order-harness <embeddings.safetensors> <tokenizer.json> <threads> <iterations>
//! Prints one JSON object on stdout.

#[path = "/tmp/ref142/Sentence-Embeddings-Android/rs-model2vec/src/static_model.rs"]
mod static_model;

use static_model::StaticModel;
use std::time::Instant;

fn sentences() -> Vec<String> {
    // Deterministic inputs of very different lengths so the parallel tasks finish at different times.
    let words = [
        "the", "model", "returns", "embeddings", "for", "each", "sentence", "in", "a", "batch",
        "lecture", "transcript", "search", "local", "library", "video", "audio", "segment",
    ];
    let mut out = Vec::new();
    for i in 0..32usize {
        // Lengths: alternate long and short, from 1 word to about 4000 words.
        let n = if i % 2 == 0 { 1 + (i * 131) % 4000 } else { 1 + i % 5 };
        let mut s = String::new();
        for k in 0..n {
            if k > 0 {
                s.push(' ');
            }
            s.push_str(words[(i * 7 + k * 3) % words.len()]);
        }
        out.push(s);
    }
    out
}

fn bits(v: &[f32]) -> Vec<u32> {
    v.iter().map(|x| x.to_bits()).collect()
}

fn permutation(model: &StaticModel, batch: &[String], refs: &[Vec<u32>]) -> (Vec<i64>, usize) {
    let out = model.encode(&batch.to_vec()).unwrap();
    let mut perm = Vec::with_capacity(out.len());
    for row in &out {
        let b = bits(row);
        // index of the input sentence whose single-sentence embedding equals this output row
        let found = refs.iter().position(|r| *r == b).map(|p| p as i64).unwrap_or(-1);
        perm.push(found);
    }
    let len = out.len();
    (perm, len)
}

fn summary(name: &str, model: &StaticModel, batch: &[String], iterations: usize) -> String {
    let refs: Vec<Vec<u32>> = batch
        .iter()
        .map(|s| bits(&model.encode(&vec![s.clone()]).unwrap()[0]))
        .collect();
    // distinct inputs must have distinct reference vectors for the matching to be meaningful
    let mut distinct = refs.clone();
    distinct.sort();
    distinct.dedup();
    let mut out_of_order = 0usize;
    let mut displaced_total = 0usize;
    let mut unmatched = 0usize;
    let mut first_bad: Option<Vec<i64>> = None;
    let mut distinct_perms: Vec<Vec<i64>> = Vec::new();
    let mut len_ok = true;
    let t0 = Instant::now();
    for _ in 0..iterations {
        let (perm, len) = permutation(model, batch, &refs);
        len_ok &= len == batch.len();
        let displaced = perm.iter().enumerate().filter(|(j, p)| **p != *j as i64).count();
        unmatched += perm.iter().filter(|p| **p < 0).count();
        if displaced > 0 {
            out_of_order += 1;
            displaced_total += displaced;
            if first_bad.is_none() {
                first_bad = Some(perm.clone());
            }
        }
        if !distinct_perms.contains(&perm) && distinct_perms.len() < 1000 {
            distinct_perms.push(perm);
        }
    }
    let secs = t0.elapsed().as_secs_f64();
    format!(
        "{{\"case\":\"{}\",\"batch_size\":{},\"distinct_reference_vectors\":{},\"iterations\":{},\"output_length_always_equal\":{},\"iterations_out_of_order\":{},\"mean_displaced_rows_when_out_of_order\":{:.3},\"unmatched_rows\":{},\"distinct_permutations\":{},\"first_out_of_order_permutation\":{:?},\"elapsed_s\":{:.3}}}",
        name,
        batch.len(),
        distinct.len(),
        iterations,
        len_ok,
        out_of_order,
        if out_of_order > 0 { displaced_total as f64 / out_of_order as f64 } else { 0.0 },
        unmatched,
        distinct_perms.len(),
        first_bad.unwrap_or_default(),
        secs
    )
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let threads: usize = args[3].parse().unwrap();
    let iterations: usize = args[4].parse().unwrap();
    let model = StaticModel::new(&args[1], &args[2], threads).unwrap();
    let all = sentences();
    // Case 1: the reference's own two-sentence call shape, long sentence first then short.
    let two = vec![all[30].clone(), all[1].clone()];
    // Case 2: 32 sentences of mixed lengths.
    // Case 3: an empty string (zero tokens) to observe the division by ids.len() == 0.
    let empty = model.encode(&vec![String::new()]).unwrap();
    let nan_count = empty[0].iter().filter(|x| x.is_nan()).count();
    let lens: Vec<usize> = all.iter().map(|s| s.split(' ').count()).collect();
    println!(
        "{{\"threads\":{},\"embedding_dims\":{},\"word_counts\":{:?},\"cases\":[{},{}],\"empty_string\":{{\"dims\":{},\"nan_values\":{}}}}}",
        threads,
        model.embedding_dims,
        lens,
        summary("two-sentences-long-first", &model, &two, iterations),
        summary("thirty-two-mixed-lengths", &model, &all, iterations),
        empty[0].len(),
        nan_count
    );
}
