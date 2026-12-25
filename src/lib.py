# -*- coding: utf-8 -*-
import json, re, os, html as H, math
import bible, rcuv, vref
CCI = os.environ.get("CCI_DIR", "/workspace/cci")
VER = "20261225-v6"
_h = json.load(open(f"{CCI}/heidelberg.json")); _b = json.load(open(f"{CCI}/belgic.json")); _d = json.load(open(f"{CCI}/dort.json")); CREEDS = json.load(open(f"{CCI}/creeds.json"))
HCQ = {q["q"]: dict(q, ld=ld["number"], url=ld.get("url")) for ld in _h["lordsdays"] for q in ld["questions"]}
BCA = {a["number"]: a for a in _b["articles"]}
DT = {i + 1: {a["number"]: dict(a, head=hd["title"]) for a in hd["articles"]} for i, hd in enumerate(_d["heads"])}
DTN = {1: "第一项教义", 2: "第二项教义", 3: "第三、四项教义", 4: "第五项教义"}
def clean(t):
    t = re.sub(r"\^\d+", "", t)
    t = "\n".join(l for l in t.split("\n") if not l.strip().startswith("- "))
    return re.sub(r"\n{3,}", "\n\n", t).strip()
USED = []
def src(doc, n, h=None):
    if doc == "HC":
        q = HCQ[n]; return f"《海德堡要理问答》第{n}问（主日{q['ld']}）", q["url"], clean(q["question"]), clean(q["answer"])
    if doc == "BC":
        a = BCA[n]; return f"《比利时信条》{a['title']}", a["url"], "", clean(a["text"])
    a = DT[h][n]; return f"《多特信经》{DTN[h]} {a['title']}", a["url"], "", clean(a["text"])
def cq(doc, n, h=None, part=None, note=""):
    """三项联合信条逐字引文（来自 ccifellowship.org 抓取数据；脚注上标省略）"""
    lab, url, q, t = src(doc, n, h)
    if part:
        for p in (part if isinstance(part, list) else [part]):
            assert p in t, (doc, n, h, p)
        body = "……".join(part if isinstance(part, list) else [part])
        body = ("……" if not t.startswith((part if isinstance(part, list) else [part])[0]) else "") + body + ("……" if not t.endswith((part if isinstance(part, list) else [part])[-1]) else "")
    else: body = t
    key = f"{doc}{h or ''}.{n}"
    USED.append(dict(key=key, doc=doc, n=n, h=h, label=lab, url=url, parts=(part if isinstance(part, list) else [part]) if part else None, q=q))
    qq = f'<div class="cq-q">{H.escape(q)}</div>' if q else ""
    return (f'<blockquote class="cq reveal" data-k="{key}"><div class="cq-h">📜 {H.escape(lab)} <span class="badge">CCI 逐字</span></div>{qq}'
            f'<div class="cq-t">{H.escape(body)}</div><cite>出处：<a href="{url}" target="_blank" rel="noopener">{url.replace("https://","")}</a>{note}</cite></blockquote>')
VUSED = []
NOTES = []
def addnote(k):
    if k not in NOTES: NOTES.append(k)
NOTE_TXT = {
 "base": '<li><b>📜 信条与信经引文</b>：三大普世信经与三项联合信条的引文一字不差取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>（《赞美诗集》信条与信经部分），引文中的脚注编号省略；发布前后由 <code>tools/verify_quotes.py</code> 解析成品页面逐条与原文比对（0 处不符）。</li>'
         '<li><b>📖 经文</b>：可点击的经文出处与钥节卡均为《和合本修订版》（RCUV 2010），经文数据取自信望爱站 FHL 圣经 API，按卷打包存于本站，断网也能弹出；正文行文中零星的短句引用可能沿用和合本（1919）措辞，以点开的修订版经文为准。</li>'
         '<li><b>✍️ 讲解</b>：其余内容为本站学习概述，立场为欧陆改革宗（三项联合信条＋三大普世信经），并列举其他观点；不能取代教会的讲道、教导与牧养。</li>',
 "maps": '<li><b>🗺️ 地图</b>：🎨 讲解图与 🏔️ 地形图为本站绘制的本地 SVG（Natural Earth 公有领域底图，构建时预投影），断网可用；🌐 实时地图由自托管的 Leaflet 1.9.4（BSD-2）加载 12 个在线底图源（CARTO、OpenStreetMap、Esri、OpenTopoMap、OSM France HOT、高德等，各自版权见地图右下角），加载失败自动换源。区域为示意范围，路线为示意方向，地点为通行认定（如摩利沙、迦特希弗为约略位置）。</li>',
 "video": '<li><b>🎬 视频</b>：来自 <a href="https://bibleproject.com/zh-hans/" target="_blank" rel="noopener">BibleProject 简体中文</a>（youtube-nocookie 与 Mux MP4 直链；非改革宗机构，仅作结构导览，神学判断以本站与信条为准）。点击才加载；YouTube 不可用时请用“备用直链 MP4”。</li>',
 "confidx": '<li><b>🔎 信条脚注索引</b>：由程序从 ccifellowship.org 版本信条的脚注中自动检索引用本卷经文的条目，只列出带书卷缩写的经文。</li>',
 "stories": '<li><b>📚 《圣经故事》篇章</b>：链接取自 ccifellowship.org 的《圣经故事》（改革宗立场的家庭读本）。</li>',
 "compare": '<li><b>⚖️ 对比表引文</b>：表中带“使/尼/亚”标记的引号内文字，均由程序断言为 CCI 信经原文的逐字片段。</li>',
 "creeds": '<li><b>✨ 信经全文</b>：三大信经全文逐字取自 ccifellowship.org《赞美诗集》信经部分；背诵版逐行拼接后与原文逐字相等（程序验证）。</li>',
 "mmx": '<li><b>🧠 图标记忆地图</b>：参照本系列《三项联合信条》学习站（海德堡 52 主日图标地图）的做法，每张图有五种模式——<b>一屏图块</b>（每章/每项一个图块，短标题完整显示、不截断，尽量一屏看完）、<b>完整标题</b>（逐卷图取《和合本修订版》各章段落标题；“承上”表示该章没有新段落标题，沿用上一段）、<b>结构</b>（本卷大纲分段）、<b>圣约脉络 / 历史脉络</b>（逐卷图按各章主调着色：审判、呼召、盼望、基督、叙事·祷告——这是帮助记忆审判与盼望交替节律的粗分，不是唯一的分法）、<b>关键词谱</b>（关键词在各章出现的次数，由程序从《和合本修订版》正文统计；颜色越深次数越多，右侧是次数最多的三章）。章图块本身就是经文出处，点按即弹出该章段落标题，再点或按 Esc 收起。图标与短标题是本站的学习辅助，不是经文或信条原文。</li>',
 "confs": '<li><b>📚 信条对照</b>：本页所有信条引文均取自 ccifellowship.org，并经程序逐条比对。</li>',
}
def notes_html(extra=""):
    import layout as _lay
    ks = ["base"] + [k for k in NOTES if k in NOTE_TXT]
    return (_lay.ANNO + '<details class="srcnote" id="src-notes"><summary>🔖 来源与说明 <small>（转录 · 核对 · 版权）</small></summary><div class="srcnote-b"><ul>'
            + "".join(NOTE_TXT[k] for k in ks) + '</ul>' + extra + '<p class="sm"><a href="sources.html">完整来源、核对方法与版本记录 →</a></p></div></details>')
def V(ref, note=""):
    t = rcuv.verses(ref); VUSED.append(ref)
    return f'<blockquote class="vs reveal"><div>{H.escape(t)}</div><cite>📖 {ref}（和合本修订版）{note}</cite></blockquote>'
def vt(ref): VUSED.append(ref); return rcuv.verses(ref)
# ---------- components ----------
def H2(id, ic, t, c="var(--blue)"): return f'<h2 id="{id}" style="--c:{c}">{ic} {t}</h2>'
def H3(id, ic, t): return f'<h3 id="{id}">{ic} {t}</h3>'
def co(kind, title, body):
    return f'<div class="co {kind} reveal"><span class="ct">{title}</span>{body}</div>'
KEY = lambda b, t="⭐ 重点": co("key", t, b)
HARD = lambda b, t="⚠️ 难点": co("hard", t, b)
APP = lambda b, t="🌱 应用": co("app", t, b)
BG = lambda b, t="🏺 历史文化背景": co("bg", t, b)
XP = lambda b, t="✝️ 指向基督": co("xp", t, b)
COV = lambda b, t="🔗 圣约神学": co("cov", t, b)
MEM = lambda b, t="🧠 记忆钩": co("mem", t, b)
WHY = lambda b, t="❓ 为什么写": co("why", t, b)
def grid(items, mn=260): return f'<div class="grid" style="--min:{mn}px">{"".join(items)}</div>'
def card(t, b, ic="", c="var(--blue)", cls=""):
    return f'<div class="card top-c reveal {cls}" style="--c:{c}">{("<div class=ic>"+ic+"</div>") if ic else ""}<h4>{t}</h4>{b}</div>'
def table(head, rows, cls=""):
    th = "".join(f"<th>{x}</th>" for x in head)
    tr = "".join("<tr>" + "".join((f'<td class="{c[0]}">{c[1]}</td>' if isinstance(c, tuple) else f"<td>{c}</td>") for c in r) + "</tr>" for r in rows)
    return f'<div class="tw reveal"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
def flow(nodes):
    o = []
    for i, n in enumerate(nodes):
        t, s, c = (n + ("var(--blue)",))[:3] if len(n) < 3 else n
        if i: o.append('<span class="fa" aria-hidden="true">➜</span>')
        o.append(f'<div class="fn" style="--c:{c}"><b>{t}</b><small>{s}</small></div>')
    return f'<div class="flow reveal">{"".join(o)}</div>'
def tl(items, cols=False):
    o = "".join(f'<div class="ti" style="--c:{c}"><span class="y">{y}</span>{t}</div>' for y, t, c in items)
    return f'<div class="tl{" cols" if cols else ""} reveal">{o}</div>'
def story(steps, c="var(--gold)"):
    dots = "".join(f'<button class="dot" aria-label="第{i+1}步">{i+1}</button>' for i in range(len(steps)))
    st = "".join(f'<div class="st"><span class="em">{e}</span><h4>{t}</h4><p>{b}</p></div>' for e, t, b in steps)
    return (f'<div class="story reveal" style="--c:{c}"><div class="sbar"><div class="dots">{dots}</div><button class="ib" data-a="p">◀</button><button class="ib" data-a="n">▶</button><button class="ib" data-a="play">▶ 自动播放</button></div><div class="stage">{st}</div></div>')
def mnem(t, s=""): return f'<div class="mnem reveal">{t}{("<small>"+s+"</small>") if s else ""}</div>'
def kv(pairs): return '<dl class="kv">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in pairs) + "</dl>"
def quiz(qs, id="q"):
    o = []
    for i, (q, ops, ans, ex) in enumerate(qs):
        b = "".join(f'<button class="o"{" data-ok" if j == ans else ""}>{chr(65+j)}. {op}</button>' for j, op in enumerate(ops))
        o.append(f'<div class="qq"><p>{i+1}. {q}</p><div class="op">{b}</div><div class="ex">💡 {ex}</div></div>')
    return f'<div class="quiz reveal" id="{id}"><div class="tools"><span class="score">得分 0 / {len(qs)}</span><button class="ib" data-a="reset">↺ 重做</button></div>{"".join(o)}</div>'
def flips(items):
    return grid([f'<div class="flip reveal" style="--c:{c}"><div class="fi"><div class="ff"><div class="big">{e}</div><b>{t}</b><small>点击翻面</small></div><div class="fb">{b}</div></div></div>' for e, t, b, c in items], 250)
PALC = ["#f2c14e", "#5aa9ff", "#3ccf8e", "#a98bff", "#ff6b5b", "#2ed3c6", "#ff9f43", "#ff7eb6"]
def mind(center, branches, W=1200, Hh=720):
    """径向思维导图（SVG）。branches: [(title, [leaf,...]), ...]"""
    cx, cy = W / 2, Hh / 2; n = len(branches); o = []
    o.append(f'<svg viewBox="0 0 {W} {Hh}" role="img" aria-label="思维导图：{H.escape(center)}">')
    for i, (bt, leaves) in enumerate(branches):
        a = -math.pi / 2 + 2 * math.pi * i / n; c = PALC[i % len(PALC)]
        bx, by = cx + math.cos(a) * W * .25, cy + math.sin(a) * Hh * .29
        o.append(f'<g class="br" style="animation-delay:{i*0.08:.2f}s;transform-origin:{cx}px {cy}px">')
        o.append(f'<path class="ml" stroke="{c}" d="M{cx:.0f},{cy:.0f} Q{(cx+bx)/2:.0f},{(cy+by)/2 - 30:.0f} {bx:.0f},{by:.0f}"/>')
        right = math.cos(a) >= -0.05
        lx = bx + (110 if right else -110)
        for j, lf in enumerate(leaves):
            ly = by + (j - (len(leaves) - 1) / 2) * 30
            o.append(f'<path class="ml" stroke="{c}" stroke-width="1.4" d="M{bx + (70 if right else -70):.0f},{by:.0f} C{lx - (20 if right else -20):.0f},{by:.0f} {lx - (30 if right else -30):.0f},{ly:.0f} {lx:.0f},{ly:.0f}"/>')
            o.append(f'<g class="lf"><text x="{lx + (6 if right else -6):.0f}" y="{ly + 5:.0f}" text-anchor="{"start" if right else "end"}">{H.escape(lf)}</text></g>')
        w = max(120, 17 * len(bt) + 28)
        o.append(f'<g class="mb"><rect x="{bx - w/2:.0f}" y="{by - 20:.0f}" width="{w}" height="40" rx="20" fill="{c}" fill-opacity=".22" stroke="{c}"/><text x="{bx:.0f}" y="{by + 6:.0f}" text-anchor="middle" font-weight="800" font-size="16">{H.escape(bt)}</text></g></g>')
    w = max(200, 22 * len(center) + 40)
    o.append(f'<g class="mc"><rect x="{cx - w/2:.0f}" y="{cy - 30:.0f}" width="{w}" height="60" rx="30" fill="#f2c14e"/><text x="{cx:.0f}" y="{cy + 7:.0f}" text-anchor="middle" font-size="21">{H.escape(center)}</text></g></svg>')
    mob = ['<div class="mind-mob" aria-label="思维导图（手机列表版）">', f'<div class="mm-c">{H.escape(center)}</div><div class="mm-bs">']
    for i, (bt, leaves) in enumerate(branches):
        c = PALC[i % len(PALC)]
        lis = "".join(f'<li>{H.escape(lf)}</li>' for lf in leaves)
        mob.append(f'<div class="mm-b" style="--c:{c}"><b>{H.escape(bt)}</b><ul>{lis}</ul></div>')
    mob.append('</div></div>')
    return f'<div class="mind reveal"><div class="mind-svg">{"".join(o)}</div>{"".join(mob)}</div>'
def era(rows, y0=-1500, y1=-400, W=1200, title=""):
    """时间跨度条形图（主前年代，负数）。rows: [(label, start, end, color, note)]"""
    rh = 34; top = 30; Hh = top + rh * len(rows) + 40
    X = lambda y: 160 + (y - y0) / (y1 - y0) * (W - 190)
    o = [f'<svg viewBox="0 0 {W} {Hh}" role="img" aria-label="{H.escape(title)}">']
    for yy in range((y0 // 100) * 100, y1 + 1, 100):
        if yy < y0: continue
        x = X(yy); o.append(f'<line class="ax" x1="{x:.0f}" y1="{top-6}" x2="{x:.0f}" y2="{Hh-30}"/><text class="tx" x="{x:.0f}" y="{Hh-12}" text-anchor="middle">主前{-yy}</text>')
    for i, (lab, a, b, c, note) in enumerate(rows):
        y = top + i * rh; x1, x2 = X(a), X(b)
        o.append(f'<text x="150" y="{y+20}" text-anchor="end" font-size="14" font-weight="700">{H.escape(lab)}</text>')
        o.append(f'<rect class="bar" style="animation-delay:{i*0.07:.2f}s" x="{x1:.0f}" y="{y+5}" width="{max(4,x2-x1):.0f}" height="{rh-10}" rx="7" fill="{c}" fill-opacity=".85"/>')
        tx = x2 + 6; anc = "start"
        tw = 13.5 * len(note); fill = ""
        if tx + tw > W - 8:
            tx = x1 - 6; anc = "end"
            if tx - tw < 162: tx = x1 + 10; anc = "start"; fill = ' fill="#111" font-weight="700"'
        o.append(f'<text x="{tx:.0f}" y="{y+21}" font-size="13" text-anchor="{anc}"{fill}>{H.escape(note)}</text>')
    o.append("</svg>")
    mob = ['<div class="era-mob" aria-label="年代跨度（手机列表版）">']
    span = max(1, y1 - y0)
    for lab, a, b, c, note in rows:
        lf = max(0, (a - y0) / span * 100)
        wd = max(4, (b - a) / span * 100)
        yr = f"主前{-a}–{-b}" if a != b else f"主前{-a}"
        mob.append(f'<div class="em-r" style="--c:{c}"><div class="em-t"><b>{H.escape(lab)}</b><span>{yr}</span></div>'
                   f'<div class="em-track"><i style="left:{lf:.1f}%;width:{wd:.1f}%"></i></div>'
                   f'<small>{H.escape(note)}</small></div>')
    mob.append('</div>')
    return f'<div class="era reveal"><div class="in era-svg">{"".join(o)}</div>{"".join(mob)}</div>'
def H4(id, ic, t): return f'<h4 id="{id}" class="hs4">{ic} {t}</h4>'
def _demote(x): return re.sub(r'<(/?)h3(\b[^>]*)>', lambda m: f'<{m.group(1)}h4{m.group(2)}{" class=hs4" if not m.group(1) else ""}>', x)
def book(d):
    """每卷三级结构：卷（一级）→ 六个部分（二级）→ 小节（三级）。"""
    p = d["id"]; c = d.get("color", "var(--gold)"); o = []
    o.append(H2(p, d["icon"], d["name"], c))
    o.append(f'<p class="lead" style="font-size:1.08em">{d["lead"]}</p>')
    # 1 速览
    o.append(H3(p + "-p1", "💎", "速览：本质 · 钥节 · 视频"))
    o.append(ESS(p, c))
    o.append(H4(p + "-glance", "👁️", "一眼速览：资料与钥节"))
    o.append(grid([f'<div class="card reveal" style="--c:{c}"><h4>📌 基本资料</h4>{kv(d["glance"])}</div>',
                   f'<div class="card reveal" style="--c:{c}"><h4>🔑 钥字 · 钥节</h4><p>{d["keys"]}</p>{"".join(V(v) for v in d["kv"])}</div>'], 320))
    o.append(mnem(*d["mnem"]))
    import v4viz
    if p in v4viz.P:
        o.append(H4(p + "-prof", "🪪", "先知档案：人物 · 年代 · 处境")); o.append(v4viz.profile(p))
    if p in VID:
        o.append(H4(p + "-vid", "🎬", "视频导览（BibleProject 中文）")); o.append(vids(p))
    # 2 处境
    o.append(H3(p + "-p2", "🏺", "处境：为什么写 · 何时 · 何地 · 何种文化"))
    o.append(H4(p + "-why", "❓", "写作处境与目的"))
    o.append(WHY(d["why"], "❓ 写作处境与目的"))
    o.append(H4(p + "-time", "⏳", "时间线"))
    o.append(tl(d["timeline"], cols=True))
    if d.get("maps"):
        o.append(H4(p + "-map", "🗺️", "地理位置：讲解图 · 地形图 · 实时地图"))
        o.append(d.get("mapintro", ""))
        for m in d["maps"]: o.append(MAP(m))
    o.append(H4(p + "-bg", "🏛️", "真实历史背景与文化区域特征"))
    o.append(grid(d["bg"], 280))
    if p in V2:
        o.append(H4(p + "-deep", "📜", "历史深挖：年代 · 事件 · 意义"))
        o.append(table(["年代（未注明者为主前）", "事件", "意义 / 经文"], [list(r) for r in V2[p]["deep"]], "deep"))
        o.append(H4(p + "-ane", "🌍", "古近东文化透视"))
        o.append('<div class="ane">' + "".join(f'<div class="reveal" style="--c:{cc}"><h5>{t}</h5><p>{b}</p></div>' for t, b, cc in V2[p]["ane"]) + '</div>')
    # 3 信息
    o.append(H3(p + "-p3", "🧭", "信息：结构 · 故事线 · 本卷特色"))
    o.append(H4(p + "-what", "🧩", "结构流程与故事线"))
    o.append(flow(d["outline"]))
    o.append(story(d["story"], c))
    if d.get("extra"): o.append(_demote(d["extra"]))
    import v6_chapters, v6_discuss, v6_angles
    ch_html = v6_chapters.render(p, c)
    if ch_html:
        o.append(H4(p + "-ch", "📖", "逐章导读（全卷覆盖 · 记忆地图可直跳）"))
        o.append(ch_html)
    # 4 神学
    if p in v4viz.P:
        o.append(H4(p + "-genre", "🎼", "文体与读法")); o.append(v4viz.genre_guide(p))
    o.append(H3(p + "-p4", "🔗", "神学：圣约 · 基督 · 信条"))
    o.append(H4(p + "-cov", "🔗", "圣经神学 · 圣约神学"))
    o.append(d["cov"])
    o.append(H4(p + "-xp", "✝️", "指向基督"))
    o.append(d["christ"])
    if p in v4viz.PR:
        o.append(H4(p + "-preach", "🗣️", "怎样从本卷传讲基督")); o.append(v4viz.preach(p))
    o.append(H4(p + "-conf", "📜", "信条对照（三项联合信条 · 逐字）"))
    o.append(_demote(d["conf"]))
    # 5 释读
    o.append(H3(p + "-p5", "⚠️", "释读：难点 · 多角度"))
    o.append(H4(p + "-hard", "⚠️", "难点剖析"))
    o.append("".join(HARD(b, "⚠️ 难点：" + t) for t, b in d["hard"]))
    o.append(H4(p + "-angles", "🔭", "多角度解读"))
    o.append(grid([card(t, f"<p>{b}</p>", ic, PALC[i % 8]) for i, (ic, t, b) in enumerate(v6_angles.ANGLES.get(p, d["angles"]))], 260))
    # 6 应用
    o.append(H3(p + "-p6", "🌱", "应用 · 自测"))
    o.append(H4(p + "-apply", "🌱", "如何应用"))
    o.append(APP("<ol>" + "".join(f"<li>{(a.replace('<b>', '<b class=ap>', 1) if a.startswith('<b>') else a)}</li>" for a in d["apply"]) + "</ol>", "🌱 今日应用（先信神所作，再行神所命）"))
    if p in V2:
        o.append(H4(p + "-card", "🧠", "一页背诵卡"))
        o.append(mcard(d, c))
    disc_html = v6_discuss.render_discuss(p, c)
    if disc_html:
        o.append(H4(p + "-disc", "💬", "深度讨论题与参考解析"))
        o.append(disc_html)
    o.append(H4(p + "-quiz", "✅", "小测验"))
    o.append(quiz(d["quiz"], p + "-q"))
    return "".join(o)
MAP = None
def mcard(d, c):
    p = d["id"]; v = V2[p]
    pil = "".join(f'<li style="--c2:{cc}"><b>{t}</b></li>' for t, b, cc in v["pil"])
    mt, ms = (list(d["mnem"]) + [""])[:2]
    return (f'<div class="mcard reveal" style="--c:{c}"><div class="mc-h">{d["icon"]} {d["name"]}</div>'
            f'<div class="mc-r"><span class="box">本质</span><div>{v["one"]}</div></div>'
            f'<div class="mc-r"><span class="box">三柱</span><ol class="mc-pil">{pil}</ol></div>'
            f'<div class="mc-r"><span class="box">钥节</span><div>{d["keys"]}</div></div>'
            f'<div class="mc-r"><span class="box">口诀</span><div><span class="mm">{mt}</span>{(" <small>" + ms + "</small>") if ms else ""}</div></div>'
            f'<div class="mc-r"><span class="box">时间</span><div>{" → ".join(f"<span class=d>{y}</span> {t}" for y, t, *_ in d["timeline"][:4])}</div></div></div>')
from v2data import D as V2, VID, VNOTE, MUX
def ESS(p, c="var(--gold)"):
    if p not in V2: return ""
    d = V2[p]
    pil = "".join(f'<div style="--c2:{cc}"><b>{t}</b><p>{b}</p></div>' for t, b, cc in d["pil"])
    return f'<div class="ess reveal" style="--c:{c}"><div class="one">{d["one"]}</div><div class="pil">{pil}</div></div>'
def vids(key, note=True):
    out = []
    for i, (yt, mx, t, dur) in enumerate(VID[key]):
        out.append(f'<div class="vid reveal" data-yt="{yt}" data-mp4="{MUX.format(mx)}" data-t="{H.escape(t)}" style="--c:{PALC[(i*3+len(key)) % 8]}"><div class="vbox"><div><span class="em">🎬</span><span class="vt">{H.escape(t)}</span></div><span class="pb">BibleProject 普通话{(" · " + dur) if dur else ""}</span></div>'
                   f'<div class="vact"><button data-a="yt">▶ 播放（YouTube）</button><button data-a="mp4">📼 备用直链 MP4</button><a href="https://www.youtube.com/watch?v={yt}" target="_blank" rel="noopener">↗ 新窗口</a></div></div>')
    n = f'<p class="sm vnote">⚠️ {VNOTE[key]}</p>' if note and key in VNOTE else ""
    addnote('video')
    return f'<div class="vids">{"".join(out)}</div>{n}'
def _story_idx():
    import re as _re
    d = {}
    for l in open("/workspace/cci/text/INDEX.md", encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        m = _re.match(r"books_bible-story_2_(\d+)\.txt", p[1]) if len(p) > 4 else None
        if m: d[int(m.group(1))] = (p[2], p[3])
    return d
_SI = None
def reading(nums, title="CCI《圣经故事》第二册 · 延伸阅读"):
    global _SI
    if _SI is None: _SI = _story_idx()
    li = "".join(f'<li><a href="{_SI[n][1]}" target="_blank" rel="noopener">{_SI[n][0]}</a></li>' for n in nums if n in _SI)
    addnote('stories')
    return co("bg", "📚 " + title, f'<p>适合家庭敬拜时配合本页使用的篇章：</p><ul class="rd">{li}</ul>')
BOOKN = {"赛": "以赛亚书", "耶": "耶利米书", "哀": "耶利米哀歌", "结": "以西结书", "但": "但以理书", "何": "何西阿书", "珥": "约珥书", "摩": "阿摩司书", "俄": "俄巴底亚书", "拿": "约拿书",
         "弥": "弥迦书", "鸿": "那鸿书", "哈": "哈巴谷书", "番": "西番雅书", "该": "哈该书", "亚": "撒迦利亚书", "玛": "玛拉基书"}
def proofidx():
    """三项联合信条（CCI 版本）脚注经文中显式引用先知书的位置索引。"""
    out = []
    pat = re.compile(r'(赛|耶|哀|结|但|何|珥|摩|俄|拿|弥|鸿|哈|番|该|亚|玛)(\d+:[\d,\-–]+)')
    for ld in _h["lordsdays"]:
        for q in ld["questions"]:
            out.append((f"海德堡 第{q['q']}问", ld.get("url"), " ".join(q.get("refs") or []), ("HC", q["q"])))
    for a in _b["articles"]: out.append((f"比利时 第{a['number']}条", a["url"], " ".join(a.get("refs") or []), ("BC", a["number"])))
    for i, hd in enumerate(_d["heads"]):
        for a in hd["articles"]: out.append((f"多特 {DTN[i+1]}第{a['number']}条", a["url"], " ".join(a.get("refs") or []), ("DT", i + 1, a["number"])))
    res = []
    for lab, url, refs, k in out:
        for m in pat.finditer(refs.replace("：", ":")): res.append((m.group(1), m.group(1) + m.group(2), lab, url))
    return res
_PI = None
def prooftexts(abbrs, title="信条脚注里的本卷经文（索引）"):
    global _PI
    if _PI is None: _PI = proofidx()
    rows = {}
    for ab, ref, lab, url in _PI:
        if ab in abbrs: rows.setdefault((lab, url), []).append(ref)
    if not rows: return ""
    tr = [[f'<a href="{u}" target="_blank" rel="noopener">{l}</a>', ("vrc", "、".join(dict.fromkeys(r)))] for (l, u), r in rows.items()]
    addnote('confidx')
    return (f'<h4 style="margin-top:18px">🔎 {title}</h4><p class="sm">下列信条条目的脚注引用了本卷经文，点击可读该条全文。</p>' + table(["信条条目", "引用经文"], tr, "pt-tbl"))
