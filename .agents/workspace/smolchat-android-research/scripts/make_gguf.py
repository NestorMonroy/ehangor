"""Genera archivos GGUF mínimos (sin tensores) para el experimento ehangor 1.4.2 smolchat-native.

Escritor propio basado en la especificación pública de GGUF v3 (magic, versión, n_tensors, n_kv, pares clave-valor).
No usa gguf-py ni código del repositorio de referencia.
"""
import struct
import sys
from pathlib import Path

T_UINT32, T_STRING, T_UINT64 = 4, 8, 10


def s(text: str) -> bytes:
    raw = text.encode("utf-8")
    return struct.pack("<Q", len(raw)) + raw


def kv(key: str, typ: int, value) -> bytes:
    out = s(key) + struct.pack("<I", typ)
    if typ == T_UINT32:
        out += struct.pack("<I", value)
    elif typ == T_UINT64:
        out += struct.pack("<Q", value)
    elif typ == T_STRING:
        out += s(value)
    return out


def gguf(pairs) -> bytes:
    body = b"".join(kv(*p) for p in pairs)
    return b"GGUF" + struct.pack("<IQQ", 3, 0, len(pairs)) + body


def main(out_dir: Path) -> None:
    tpl = "{% for m in messages %}{{ m['role'] }}: {{ m['content'] }}\n{% endfor %}"
    cases = {
        "valid-u32.gguf": [("general.architecture", T_STRING, "llama"),
                           ("llama.context_length", T_UINT32, 131072),
                           ("tokenizer.chat_template", T_STRING, tpl)],
        "ctx-u64.gguf": [("general.architecture", T_STRING, "llama"),
                         ("llama.context_length", T_UINT64, 8192)],
        "no-arch.gguf": [("tokenizer.chat_template", T_STRING, tpl)],
        "emoji-template.gguf": [("general.architecture", T_STRING, "llama"),
                                ("tokenizer.chat_template", T_STRING, "\U0001F600 {{ x }}")],
    }
    for name, pairs in cases.items():
        (out_dir / name).write_bytes(gguf(pairs))
    (out_dir / "not-gguf.bin").write_bytes(b"NOTGGUF" * 16)
    full = gguf(cases["valid-u32.gguf"])
    (out_dir / "truncated.gguf").write_bytes(full[: len(full) // 2])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
