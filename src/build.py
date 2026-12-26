# -*- coding: utf-8 -*-
import os, json, importlib, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib, layout, maps, vref, rcuv
OUT = os.path.join(os.path.dirname(__file__), "..", "docs")
MAPS = maps.build(os.path.join(OUT, "assets", "maps"), lib.VER)
lib.MAPS = MAPS
lib.MAP = lambda k: (lib.addnote("maps"), maps.html(k, MAPS, lib.VER))[1]
DESC = {"index": "旧约先知书（以赛亚书—玛拉基书，十七卷）欧陆改革宗深读：时间线、故事线、地图、圣经神学与圣约神学、三项联合信条与三大信经"}
TITLES = {"index": "圣经", "guide": "使用导览", "history": "史地与古近东文化", "atlas": "地图集 · 情景图 · 视频", "themes": "主题追踪 · 文体 · 新约中的先知", "isaiah": "以赛亚书", "jeremiah": "耶利米书 · 耶利米哀歌", "ezekiel": "以西结书", "daniel": "但以理书",
          "minor1": "亚述时期小先知：何西阿—弥迦", "minor2": "巴比伦时期小先知：那鸿—西番雅", "minor3": "波斯时期小先知：哈该—玛拉基", "confessions": "三项联合信条对照", "creeds": "三大普世信经 · 阅读背诵版",
          "compare": "三大信经深度对比", "memory": "速记与自测", "sources": "来源与核对"}
import mm, mmpages
MMX = {"index": lambda: mm.corpus_map("mmx-index", "index"), "guide": lambda: mm.corpus_map("mmx-guide"), "history": mmpages.history, "atlas": mmpages.atlas,
       "themes": mmpages.themes, "creeds": mmpages.creeds, "compare": mmpages.compare, "confessions": mmpages.confessions,
       "memory": lambda: mmpages.memory() + mm.corpus_map("mmx-memory")}
def inject_mmx(slug, bd):
    h = MMX[slug]() if slug in MMX else mm.for_page(slug)
    if not h: return bd
    blk = lib.H2("mmx", "🧠", "图标记忆地图", "var(--pink)") + h
    k = bd.find("</section>")
    return bd[:k + 10] + blk + bd[k + 10:] if k >= 0 else blk + bd
only = sys.argv[1:]
for slug, _ in layout.PAGES:
    if only and slug not in only: continue
    try: m = importlib.import_module("c_" + slug)
    except ModuleNotFoundError: print("skip", slug); continue
    lib.NOTES.clear(); bd = m.body(); bd = inject_mmx(slug, bd); layout.NOTES = lib.notes_html(getattr(m, "NOTES_EXTRA", ""))
    html = layout.page(slug, TITLES[slug], bd, DESC.get(slug, TITLES[slug] + " · 旧约先知书 欧陆改革宗深读"))
    n0 = vref.STATS['refs']; html = vref.wrap(html); vref.STATS['pages'][slug] = vref.STATS['refs'] - n0
    open(os.path.join(OUT, slug + ".html"), "w").write(html); print("wrote", slug, len(html))
os.makedirs(os.path.join(os.path.dirname(__file__), "data"), exist_ok=True)
if not only:
    rcuv.build_json(OUT, os.path.join(os.path.dirname(__file__), "data", "vstats.json"))
    rd = os.path.join(OUT, "assets", "data", "rcuv")
    json.dump(sorted(f[:-5] for f in os.listdir(rd) if f.endswith(".json") and not f.startswith("_")), open(os.path.join(rd, "_list.json"), "w"))
    json.dump(dict(confessions=lib.USED, bible=sorted(set(lib.VUSED))), open(os.path.join(os.path.dirname(__file__), "data", "quotes_used.json"), "w"), ensure_ascii=False, indent=1)

    # v6: build lightweight client-side search index (assets/data/search.json)
    import re as _re, html as _H
    sidx = []
    _strip = lambda x: _H.unescape(_re.sub(r"<[^>]+>", "", x)).strip()
    for slug, _ in layout.PAGES:
        hp = os.path.join(OUT, slug + ".html")
        if not os.path.exists(hp): continue
        ht = open(hp, encoding="utf-8").read()
        pt = TITLES.get(slug, slug)
        sidx.append({"t": pt, "p": pt, "u": slug + ".html", "k": "页面", "s": DESC.get(slug, "")[:80]})
        for m in _re.finditer(r'<h([234])\s[^>]*id="([^"]+)"[^>]*>(.*?)</h[234]>', ht, flags=_re.S):
            txt = _strip(m.group(3))
            if txt: sidx.append({"t": txt, "p": pt, "u": f"{slug}.html#{m.group(2)}", "k": "小节"})
        for m in _re.finditer(r'<article class="ch-item" id="([^"]+)"[^>]*>.*?<span class="ch-n">(.*?)</span><strong class="ch-t">(.*?)</strong><span class="ch-hk">(.*?)</span></header><p class="ch-p">(.*?)</p>', ht, flags=_re.S):
            cid, cn, ct, hk, cp = m.group(1), _strip(m.group(2)), _strip(m.group(3)), _strip(m.group(4)), _strip(m.group(5))
            sidx.append({"t": f"{pt.split('·')[0].strip()} {cn} · {ct}", "p": pt, "u": f"{slug}.html#{cid}", "k": "逐章", "s": f"{hk}｜{cp[:70]}"})
    import v6_discuss
    for heb, tr, mean, desc, refs in v6_discuss.GLOSSARY:
        sidx.append({"t": f"{heb} ({tr}) {mean}", "p": "主题追踪 · 原文关键词", "u": "themes.html#glossary", "k": "原文", "s": f"{refs}｜{desc[:65]}"})
    json.dump(sidx, open(os.path.join(OUT, "assets", "data", "search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("SEARCH INDEX:", len(sidx), "entries")

    # v7: keep bible.html as clean instant-redirect alias to index.html so no old bookmarks break
    open(os.path.join(OUT, "bible.html"), "w", encoding="utf-8").write(
        '<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=index.html"><link rel="canonical" href="index.html">'
        '<title>圣经 · 先知书 · 欧陆改革宗深读</title></head>'
        '<body><p>正在前往 <a href="index.html">圣经</a>…</p><script>location.replace("index.html"+location.hash)</script></body></html>'
    )
