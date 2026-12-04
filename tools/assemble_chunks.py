import json, glob, base64, re, os, sys, hashlib
TR = "/root/.claude/projects/-home-claude-igreen-midia/e9eb1e93-5eb9-515f-9d7f-990e24d1be7e/tool-results/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes")
os.makedirs(OUT, exist_ok=True)
expected = {1: 2657685, 2: 2838302, 3: 3563732, 4: 3397605}
S = 290000
chunks = {}
for f in glob.glob(TR + "mcp-remote-devices-Claude_Browser__javascript_tool-*.txt"):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    t = d[0]["text"]
    m = re.match(r'"?TAG(\d+)_(\d+)\|', t)
    if not m:
        continue
    b64 = t[m.end():].split('"')[0]
    chunks[(int(m.group(1)), int(m.group(2)))] = base64.b64decode(b64)
for n, size in expected.items():
    nc = -(-size // S)
    have = [i for i in range(nc) if (n, i) in chunks]
    missing = [i for i in range(nc) if (n, i) not in chunks]
    if missing:
        print(f"cena {n}: faltam {missing}")
        continue
    data = b"".join(chunks[(n, i)] for i in range(nc))
    ok = len(data) == size
    p = os.path.join(OUT, f"igreen_2026-12-04_cena{n}.mp4")
    open(p, "wb").write(data)
    print(f"cena {n}: {len(data)} bytes ok={ok}")
