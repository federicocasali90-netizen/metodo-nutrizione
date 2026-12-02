"""Sottotitoli .srt da cues.json, con la stessa divisione in righe usata nel video.

Uso:  python3 srt.py out/cues.json out/sottotitoli.srt
"""
import json
import re
import sys

cues = json.load(open(sys.argv[1], encoding="utf-8"))["cues"]
subs = []
for c in cues:
    parts, cur = [], ""
    for w in c["text"].split(" "):
        nx = f"{cur} {w}" if cur else w
        if len(nx) > 44 and cur:
            parts.append(cur); cur = w
        else:
            cur = nx
        if re.search(r"[,:;.?!…]$", w) and len(cur) > 24:
            parts.append(cur); cur = ""
    if cur:
        parts.append(cur)
    total = sum(len(p) for p in parts); t = c["start"]
    for k, p in enumerate(parts):
        d = (c["end"] - c["start"]) * len(p) / total
        subs.append((t, c["end"] + 0.25 if k == len(parts) - 1 else t + d, p)); t += d

def ts(x):
    ms = round(x * 1000); h, ms = divmod(ms, 3_600_000); m, ms = divmod(ms, 60_000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i, (a, b, p) in enumerate(subs, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{p}\n\n")
print(f"{len(subs)} sottotitoli in {sys.argv[2]}")
