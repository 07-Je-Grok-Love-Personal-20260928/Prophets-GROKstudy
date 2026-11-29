#!/usr/bin/env python3
"""列出 docs 正文里看起来像经文出处、却未被包成 .vr 的文字。"""
import sys, os, re, glob, json
from bs4 import BeautifulSoup
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, "src"))
import vref
names = sorted({k for k in vref.NAME} if hasattr(vref, "NAME") else [], key=len, reverse=True)
NM = "|".join(map(re.escape, names))
PAT = re.compile(rf"(?:{NM})\s*\d+(?:\s*[:：]\s*\d+)?|(?<![\d.])\d{{1,3}}[:：]\d{{1,3}}(?![\d])")
out = {}
for f in sorted(glob.glob(os.path.join(R, "docs", "*.html"))):
    s = BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser"); m = s.find("main")
    for t in m.select(".vr, svg, script, style, .creed, .gm-z, .hn, aside, a, button, nav, .vv, .lm"): t.decompose()
    hits = []
    for node in m.find_all(string=True):
        for x in PAT.finditer(str(node)):
            hits.append(str(node)[max(0, x.start()-12):x.end()+8].replace("\n", " "))
    if hits: out[os.path.basename(f)] = hits
json.dump(out, open(os.path.join(R, "src", "data", "unresolved.json"), "w"), ensure_ascii=False, indent=1)
print(sum(map(len, out.values())), {k: len(v) for k, v in out.items()})
