# -*- coding: utf-8 -*-
import os, json, importlib, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib, layout, maps, vref, rcuv
OUT = os.path.join(os.path.dirname(__file__), "..", "docs")
MAPS = maps.build(os.path.join(OUT, "assets", "maps"), lib.VER)
lib.MAPS = MAPS
lib.MAP = lambda k: (lib.addnote("maps"), maps.html(k, MAPS, lib.VER))[1]
DESC = {"index": "旧约先知书（以赛亚书—玛拉基书，十七卷）欧陆改革宗深读：时间线、故事线、地图、圣经神学与圣约神学、三项联合信条与三大信经"}
TITLES = {"index": "首页", "bible": "从整本圣经看先知书", "history": "史地与古近东文化", "atlas": "地图集 · 情景图 · 视频", "themes": "主题追踪 · 文体 · 新约中的先知", "isaiah": "以赛亚书", "jeremiah": "耶利米书 · 耶利米哀歌", "ezekiel": "以西结书", "daniel": "但以理书",
          "minor1": "亚述时期小先知：何西阿—弥迦", "minor2": "巴比伦时期小先知：那鸿—西番雅", "minor3": "波斯时期小先知：哈该—玛拉基", "confessions": "三项联合信条对照", "creeds": "三大普世信经 · 阅读背诵版",
          "compare": "三大信经深度对比", "memory": "速记与自测", "sources": "来源与核对"}
import mm, mmpages
MMX = {"index": lambda: mm.corpus_map("mmx-index", "index"), "bible": lambda: mm.corpus_map("mmx-bible"), "history": mmpages.history, "atlas": mmpages.atlas,
       "themes": mmpages.themes, "creeds": mmpages.creeds, "compare": mmpages.compare, "confessions": mmpages.confessions,
       "memory": lambda: mmpages.memory() + mm.corpus_map("mmx-memory")}
def inject_mmx(slug, bd):
    h = MMX[slug]() if slug in MMX else mm.for_page(slug)
    if not h: return bd
    blk = lib.H2("mmx", "🧠", "图标记忆地图（五种模式）", "var(--pink)") + h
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
