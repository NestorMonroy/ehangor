"""Minimal GGUF metadata reader (keys and scalar values only; arrays summarised)."""
import struct, sys, json
T = {0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'f',7:'?',10:'Q',11:'q',12:'d'}
def rd(f, fmt): return struct.unpack('<'+fmt, f.read(struct.calcsize('<'+fmt)))[0]
def rstr(f): n = rd(f,'Q'); return f.read(n).decode('utf-8','replace')
def val(f, t):
    if t in T: return rd(f, T[t])
    if t == 8: return rstr(f)
    if t == 9:
        et = rd(f,'I'); n = rd(f,'Q')
        items = [val(f, et) for _ in range(n)]
        return {'array_len': n, 'first': items[:3]}
    raise ValueError(t)
with open(sys.argv[1],'rb') as f:
    assert f.read(4) == b'GGUF'
    ver = rd(f,'I'); nt = rd(f,'Q'); nkv = rd(f,'Q')
    out = {'version': ver, 'tensor_count': nt, 'kv_count': nkv, 'kv': {}}
    for _ in range(nkv):
        k = rstr(f); t = rd(f,'I'); out['kv'][k] = val(f, t)
print(json.dumps(out, ensure_ascii=False, indent=1))
