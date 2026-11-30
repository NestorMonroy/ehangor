"""Paired word-level comparison of the two preserved 1.4.1 transcripts (no re-run).

Usage: python3 -I wer_paired.py <experiment.json> <manifest.json>
"""
import json, math, re, sys, random

exp = json.load(open(sys.argv[1])); man = json.load(open(sys.argv[2]))
ref = man["stream"]["reference"]

def norm(t):
    t = t.lower().replace("-", " ")
    return re.sub(r"[^a-z0-9' ]", " ", t).split()

def align(r, h):
    n, m = len(r), len(h)
    d = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): d[i][0] = i
    for j in range(m+1): d[0][j] = j
    for i in range(1, n+1):
        for j in range(1, m+1):
            d[i][j] = min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+(r[i-1] != h[j-1]))
    i, j = n, m; correct = [False]*n; ins = 0
    while i > 0 or j > 0:
        if i > 0 and j > 0 and d[i][j] == d[i-1][j-1] + (r[i-1] != h[j-1]):
            correct[i-1] = r[i-1] == h[j-1]; i -= 1; j -= 1
        elif i > 0 and d[i][j] == d[i-1][j] + 1:
            i -= 1
        else:
            ins += 1; j -= 1
    return correct, ins

r = norm(ref)
res = {}
for m in exp["models"]:
    res[m["file"]] = align(r, norm(m["repetitions"][0]["transcript"]))
(ct, it), (cb, ib) = res["ggml-tiny.en.bin"], res["ggml-base.en.bin"]
n = len(r)
only_tiny_wrong = [r[k] for k in range(n) if not ct[k] and cb[k]]
only_base_wrong = [r[k] for k in range(n) if ct[k] and not cb[k]]
both_wrong = [r[k] for k in range(n) if not ct[k] and not cb[k]]
b, c = len(only_tiny_wrong), len(only_base_wrong)
# exact two-sided McNemar (binomial on discordant pairs)
k = min(b, c); N = b + c
p = min(1.0, 2*sum(math.comb(N, i) for i in range(k+1)) / 2**N) if N else 1.0
def wilson(x, n, z=1.96):
    ph = x/n; den = 1+z*z/n; cen = (ph+z*z/(2*n))/den; half = z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/den
    return round(cen-half, 4), round(cen+half, 4)
et = sum(not x for x in ct) + it; eb = sum(not x for x in cb) + ib
random.seed(20261129); diffs = []
for _ in range(10000):
    idx = [random.randrange(n) for _ in range(n)]
    diffs.append(sum((not ct[i]) - (not cb[i]) for i in idx) / n)
diffs.sort()
print(json.dumps({"reference_words": n, "errors_tiny": et, "errors_base": eb,
  "wer_tiny": round(et/n, 4), "wer_base": round(eb/n, 4),
  "wilson95_tiny": wilson(et, n), "wilson95_base": wilson(eb, n),
  "discordant_only_tiny_wrong": b, "discordant_only_base_wrong": c, "both_wrong": len(both_wrong),
  "mcnemar_exact_p": round(p, 4),
  "bootstrap_word_level_95ci_wer_diff_tiny_minus_base": [round(diffs[250], 4), round(diffs[9749], 4)],
  "only_tiny_wrong": only_tiny_wrong, "only_base_wrong": only_base_wrong, "both_wrong_words": both_wrong}, indent=1))
