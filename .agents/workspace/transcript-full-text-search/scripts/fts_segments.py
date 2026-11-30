"""Experimento aislado (§126): ¿se localiza un segmento con su instante sin LLM?
Corpus sintético propio de segmentos temporizados en es/ru/zh/en. SQLite FTS5 de la biblioteca estándar."""
import json, sqlite3, sys
SEGMENTS = [
    # (transcript_id, language, start_s, end_s, text)
    ("t-es", "es", 12.0, 17.5, "Primero calentamos el horno a doscientos grados."),
    ("t-es", "es", 17.5, 24.0, "La masa debe reposar una hora antes de hornear."),
    ("t-es", "es", 24.0, 30.0, "Añadimos azúcar y canela; la canela da el aroma."),
    ("t-ru", "ru", 5.0, 9.0, "Сначала разогреем духовку до двухсот градусов."),
    ("t-ru", "ru", 9.0, 14.0, "Тесто должно отдохнуть один час."),
    ("t-ru", "ru", 14.0, 20.0, "Это рецепт моей бабушки."),
    ("t-zh", "zh", 3.0, 6.0, "首先把烤箱预热到两百度。"),
    ("t-zh", "zh", 6.0, 10.0, "面团需要醒发一个小时。"),
    ("t-en", "en", 40.0, 46.0, "Gradient descent minimizes the loss function."),
    ("t-en", "en", 46.0, 52.0, "The learning rate controls the step size."),
]
QUERIES = [
    ("exact-es", "canela", None),
    ("accent-es-without", "anadimos", None),
    ("accent-es-with", "añadimos", None),
    ("phrase-en", '"learning rate"', None),
    ("ru-inflected-query", "рецепта", None),   # genitivo; el texto tiene «рецепт»
    ("ru-exact", "рецепт", None),
    ("ru-prefix", "рецеп*", None),
    ("zh-word", "烤箱", None),
    ("zh-full-clause", "首先把烤箱预热到两百度", None),
    ("zh-3chars", "预热到", None),
    ("lang-filter-ru", "градусов", "ru"),
    ("cross-lingual-semantic", "oven", None),   # concepto en inglés; ningún segmento inglés lo dice
]
def run(tokenizer):
    db = sqlite3.connect(":memory:")
    db.execute(f"CREATE VIRTUAL TABLE seg USING fts5(text, transcript_id UNINDEXED, language UNINDEXED, start_s UNINDEXED, end_s UNINDEXED, tokenize = \"{tokenizer}\")")
    db.executemany("INSERT INTO seg VALUES (?,?,?,?,?)", [(t, i, l, s, e) for (i, l, s, e, t) in SEGMENTS])
    out = {}
    for name, q, lang in QUERIES:
        sql = "SELECT transcript_id, language, start_s, end_s, text, bm25(seg) FROM seg WHERE seg MATCH ?"
        params = [q]
        if lang:
            sql += " AND language = ?"; params.append(lang)
        sql += " ORDER BY bm25(seg) LIMIT 3"
        try:
            rows = db.execute(sql, params).fetchall()
            out[name] = [{"transcript": r[0], "lang": r[1], "start_s": r[2], "end_s": r[3], "text": r[4]} for r in rows]
        except sqlite3.OperationalError as e:
            out[name] = {"error": str(e)}
    return out
result = {"sqlite_version": sqlite3.sqlite_version, "python": sys.version.split()[0], "runs": {}}
for tok in ["unicode61 remove_diacritics 0", "unicode61 remove_diacritics 2", "trigram"]:
    try:
        result["runs"][tok] = run(tok)
    except sqlite3.OperationalError as e:
        result["runs"][tok] = {"error": str(e)}
print(json.dumps(result, ensure_ascii=False, indent=1))
