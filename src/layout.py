# -*- coding: utf-8 -*-
import re, html as H
from lib import VER

# 17 active pages: index.html is "圣经", guide.html is second-to-last, sources.html is last
PAGES = [
    ("index", "📖 圣经"),
    ("history", "🏺 史地文化"),
    ("atlas", "🗺️ 地图集"),
    ("themes", "🧵 主题专题"),
    ("isaiah", "👑 以赛亚书"),
    ("jeremiah", "😢 耶利米·哀歌"),
    ("ezekiel", "🔥 以西结书"),
    ("daniel", "🦁 但以理书"),
    ("minor1", "🦅 亚述期小先知"),
    ("minor2", "⚔️ 巴比伦期小先知"),
    ("minor3", "🏛️ 波斯期小先知"),
    ("confessions", "📚 信条对照"),
    ("creeds", "✨ 三大信经"),
    ("compare", "⚖️ 信经对比"),
    ("memory", "🧠 速记自测"),
    ("guide", "🧭 使用导览"),
    ("sources", "🔖 来源核对"),
]
PAGE_SUB = {
    "index": "正典 · 救赎主线 · 六条金线 · 十七卷",
    "history": "帝国兴衰 · 年代矩阵 · 古近东",
    "atlas": "13 幅三视图地图 · 视频导览",
    "themes": "弥赛亚表 · 原文词汇 · 三大专题",
    "isaiah": "66 章 · 圣者与受苦仆人",
    "jeremiah": "52+5 章 · 新约与哀歌",
    "ezekiel": "48 章 · 荣耀 · 枯骨 · 新殿",
    "daniel": "12 章 · 至高者掌权 · 人子",
    "minor1": "何 · 珥 · 摩 · 俄 · 拿 · 弥",
    "minor2": "鸿 · 哈 · 番",
    "minor3": "该 · 亚 · 玛",
    "confessions": "三项联合信条 × 先知书",
    "creeds": "使徒 · 尼西亚 · 亚他那修",
    "compare": "深度对比与三一伏笔",
    "memory": "口诀 · 翻卡 · 测验 · 读经计划",
    "guide": "学习路线 · 四百年故事线 · 篇幅图",
    "sources": "引文核验 · 版权 · 版本记录",
}
TITLE = "先知书 · 欧陆改革宗深读"
GROUPS = [
    ("①", "📖", "圣经与史地", ["index", "history", "atlas", "themes"]),
    ("②", "👑", "大先知书", ["isaiah", "jeremiah", "ezekiel", "daniel"]),
    ("③", "🌿", "小先知书", ["minor1", "minor2", "minor3"]),
    ("④", "📜", "信条与速记", ["confessions", "creeds", "compare", "memory"]),
    ("⑤", "🧭", "导览与来源", ["guide", "sources"]),
]

_CN_DIG = "零一二三四五六七八九"
def _cn_no(n):
    if n <= 10: return ("十" if n == 10 else _CN_DIG[n]) + "、"
    if n < 20: return "十" + _CN_DIG[n - 10] + "、"
    a, b = divmod(n, 10)
    return _CN_DIG[a] + "十" + (_CN_DIG[b] if b else "") + "、"

CN = re.compile(r'^((?:<[^>]+>|[^\w<])*?\s*)(?:[一二三四五六七八九十]+、|\d+[\.、]\s*)')

def outline(body):
    """参考站三级大纲编号：一级 一、/二、，二级 1.1/1.2，三级 1.1.1；正文与目录严格一致。"""
    if not re.search(r'<h4 id=', body):
        n = [0]
        def aid(m):
            n[0] += 1; return f'<h4 id="s{n[0]}" data-aid{m.group(1)}>'
        body = re.sub(r'<h4((?![^>]*\bid=)[^>]*)>', aid, body)
    nodes, stack, cnt = [], [], {}
    def rep(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        lv = 1 if 'class="part"' in attrs else int(tag[1])
        id_ = re.search(r'id="([^"]+)"', attrs).group(1)
        while stack and stack[-1][0] >= lv: stack.pop()
        depth = len(stack) + 1
        if depth > 3: return m.group(0)
        parent = stack[-1][1] if stack else None
        key = parent["num"] if parent else ""
        cnt[key] = cnt.get(key, 0) + 1
        num = (key + "." if key else "") + str(cnt[key])
        disp = _cn_no(cnt[key]) if depth == 1 else num
        inner = CN.sub(r'\1', inner, count=1)
        node = {"id": id_, "num": num, "no": disp, "t": re.sub(r"<[^>]+>", "", inner).strip(), "ch": [], "d": depth}
        (parent["ch"] if parent else nodes).append(node)
        stack.append((lv, node))
        show = "data-aid" not in attrs
        return f'<{tag}{attrs} data-no="{disp}">' + (f'<span class="hn">{disp}</span>' if show else "") + f'{inner}</{tag}>'
    body = re.sub(r'<(h[234])(\s[^>]*\bid="[^"]+"[^>]*)>(.*?)</\1>', rep, body, flags=re.S)
    def li(nd):
        ch = "".join(li(c) for c in nd["ch"])
        cls = f'lv{nd["d"]}' + (" has" if ch else "") + (" closed" if ch and nd["d"] >= 2 else "")
        tg = f'<button class="tg" aria-expanded="{"false" if nd["d"] >= 2 else "true"}" aria-label="展开/收起">▾</button>' if ch else '<i class="sp"></i>'
        return (f'<li class="{cls}" data-id="{nd["id"]}"><div class="row">{tg}<a href="#{nd["id"]}"><b class="no">{nd["no"]}</b><span class="tx">{H.escape(nd["t"])}</span></a></div>'
                + (f'<ol>{ch}</ol>' if ch else "") + "</li>")
    return body, "".join(li(n) for n in nodes), nodes

PARTS = {
    "index": [("canon", "b-a", "📚", "正典与救赎主线"), ("covenant", "b-b", "🔗", "圣约与先知职分"), ("reading", "b-c", "🔍", "读法与六条金线"), ("books", "b-d", "📖", "十七卷先知书")],
    "history": [("chrono", "h-time", "⏳", "年代 · 帝国 · 列王"), ("map", "h-space", "🌍", "地图与古近东"), ("treaty", "h-cov", "📜", "条约 · 被掳 · 考古")],
    "atlas": [("atl-how", "a-use", "🧭", "地图导览"), ("atl-land", "a-maps", "🗺️", "十三幅地图"), ("atl-anim", "a-media", "🎬", "动画与视频")],
    "themes": [("th-ane", "t-read", "📖", "古近东 · 文体 · 诉讼"), ("th-dotl", "t-trace", "🧵", "耶和华的日子与余民"), ("th-nt", "t-christ", "✝️", "基督 · 弥赛亚 · 原文词汇"), ("topic-false", "t-ref", "🛡️", "改革宗核心专题")],
    "confessions": [("conf-what", "c-know", "🧾", "认识三项联合信条"), ("conf-themes", "c-th", "🔍", "逐主题对照"), ("conf-idx", "c-more", "🔎", "脚注索引与比较")],
    "compare": [("cmp-id", "k-who", "🪪", "身份与核心对比"), ("cmp-heresy", "k-why", "🛡️", "异端 · 历史 · 和子"), ("cmp-why", "k-so", "🧠", "必要 · 连接 · 自测")],
    "creeds": [("cr-how", "r-how", "🧠", "背诵方法"), ("cr-apostles", "r-text", "📜", "三大信经全文"), ("cr-hist", "r-link", "🔗", "连接先知书")],
    "memory": [("m-big", "y-hook", "🔑", "口诀 · 君王 · 术语"), ("m-flip", "y-drill", "🃏", "翻卡与测验"), ("m-plan", "y-plan", "📅", "读经计划")],
    "guide": [("start", "g-go", "🧭", "学习路线与视频"), ("books-chart", "g-arc", "🌈", "篇幅与四百年故事线"), ("why", "g-why", "💎", "为何读先知书")],
    "sources": [("src-cci", "z-text", "📜", "原文与核对"), ("src-bible", "z-ref", "🌐", "资料与参考"), ("src-ver", "z-ver", "🗂️", "版本记录")],
}

def addparts(slug, body):
    for before, pid, ic, t in PARTS.get(slug, []):
        tag = f'<h2 id="{before}"'
        assert tag in body, (slug, before)
        body = body.replace(tag, f'<h2 id="{pid}" class="part" data-lv="1">{ic} {t}</h2>' + tag, 1)
    return body

def topnav(slug):
    lab = dict(PAGES)
    out = []
    for gi, (gn, ic, name, ss) in enumerate(GROUPS, 1):
        act = slug in ss
        links = []
        for pi, s in enumerate(ss, 1):
            links.append(
                f'<a href="{s}.html"{" class=on aria-current=page" if s == slug else ""}>'
                f'<span class="pn">{gi}.{pi}</span><span class="pt">{lab[s]}</span>'
                f'<small>{H.escape(PAGE_SUB.get(s, ""))}</small></a>'
            )
        out.append(
            f'<div class="ng{" on" if act else ""}">'
            f'<button type="button" class="ngb" aria-haspopup="true" aria-expanded="false">'
            f'<span class="gn">{gn}</span><span class="gi">{ic}</span>{name}<i>▾</i></button>'
            f'<div class="ndd" role="menu"><b class="ndh">{gn} {name}</b>{"".join(links)}</div></div>'
        )
    return "".join(out)

def sitenav(slug):
    lab = dict(PAGES); o = []
    for gi, (gn, ic, name, ss) in enumerate(GROUPS, 1):
        a = "".join(
            f'<a href="{x}.html"{" class=on aria-current=page" if x == slug else ""}>'
            f'<b class="no">{gi}.{pi}</b>{lab[x]}</a>'
            for pi, x in enumerate(ss, 1)
        )
        o.append(f'<details class="sg"{" open" if slug in ss else ""}><summary>{gn} {ic} {name} <small>{len(ss)}</small></summary><div>{a}</div></details>')
    return "".join(o)

ANNO = ('<details class="anno"><summary>🖍️ 笔记标记图例 · 背诵工具</summary><div class="lg">'
        '<span><b class="k">金色荧光＝重点</b></span><span><span class="h">红色波浪线＝难点</span></span>'
        '<span><span class="xr">紫色双线＝基督</span></span><span><span class="cv">青色虚线＝圣约</span></span>'
        '<span><span class="ap">绿色实线＝应用</span></span><span><span class="mm">粉色底纹＝记忆钩</span></span>'
        '<span><span class="box">框＝术语</span></span><span><span class="d">蓝＝年代</span> · <span class="pl">绿＝地点</span> · <span class="pn">橙＝人物</span></span></div>'
        '<div class="tools"><button class="ib" data-mode="cloze" aria-pressed="false">🙈 遮盖重点（点击揭开）</button><button class="ib" data-mode="plain" aria-pressed="false">🎨 彩色 / 简洁</button></div></details>')

SPEC = '<script type="speculationrules">{"prefetch":[{"source":"document","where":{"href_matches":"*.html"},"eagerness":"moderate"}]}</script>'
NOTES = ""
BK = {"isa": "ISA", "jer": "JER", "lam": "LAM", "eze": "EZK", "dan": "DAN", "hos": "HOS", "joel": "JOL", "amos": "AMO", "oba": "OBA", "jonah": "JON",
      "micah": "MIC", "nahum": "NAM", "hab": "HAB", "zeph": "ZEP", "hag": "HAG", "zech": "ZEC", "mal": "MAL"}

def sections(body):
    parts = re.split(r'(?=<h[23] id=|<h4 id="[^"]+" class="?hs4)', body)
    head, rest = parts[0], parts[1:]
    out, cur = [], None
    for p in rest:
        m = re.match(r'<h2 id="([^"]+)"', p)
        if m: cur = BK.get(m.group(1))
        out.append(f'<section class="sec"{f" data-bk={chr(34)}{cur}{chr(34)}" if cur else ""}>{p}</section>')
    return head + "".join(out)

THEMES_HTML = (
    '<div class="thpop" id="thmPop" hidden role="menu" aria-label="选择配色主题">'
    '<b class="thp-h">🎨 配色主题</b><div class="thp-g">'
    '<button type="button" data-th="night" style="--sw:#0b1020;--sa:#f2c14e"><i aria-hidden="true"></i><span>深蓝星空</span></button>'
    '<button type="button" data-th="dawn" style="--sw:#f6f3ec;--sa:#8a5200"><i aria-hidden="true"></i><span>晨光书卷</span></button>'
    '<button type="button" data-th="paper" style="--sw:#f6f0e3;--sa:#6b4100"><i aria-hidden="true"></i><span>羊皮纸</span></button>'
    '<button type="button" data-th="jade" style="--sw:#edf8f2;--sa:#046646"><i aria-hidden="true"></i><span>青玉静读</span></button>'
    '<button type="button" data-th="ocean" style="--sw:#031a22;--sa:#36e4da"><i aria-hidden="true"></i><span>深海雅蓝</span></button>'
    '<button type="button" data-th="contrast" style="--sw:#0b0a08;--sa:#ffd400"><i aria-hidden="true"></i><span>高对比黑金</span></button>'
    '</div></div>'
)

def page(slug, title, body, desc=""):
    i = [s for s, _ in PAGES].index(slug)
    pv = PAGES[i - 1] if i > 0 else None; nx = PAGES[i + 1] if i + 1 < len(PAGES) else None
    pager = '<nav class="pager">' + (f'<a href="{pv[0]}.html"><small>← 上一页</small>{pv[1]}</a>' if pv else "<span></span>") + (f'<a href="{nx[0]}.html"><small>下一页 →</small>{nx[1]}</a>' if nx else "") + "</nav>"
    pv_btn = f'<a class="fb" href="{pv[0]}.html" title="上一页：{pv[1]}" aria-label="上一页">‹</a>' if pv else ''
    nx_btn = f'<a class="fb" href="{nx[0]}.html" title="下一页：{nx[1]}" aria-label="下一页">›</a>' if nx else ''
    body = addparts(slug, body)
    body, tc, _ = outline(body)
    return f'''<!doctype html><html lang="zh-Hans" data-theme="night"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{H.escape(title)} · {TITLE}</title><meta name="description" content="{H.escape(desc or title)}"><meta name="theme-color" content="#0b1020"><meta name="view-transition" content="same-origin">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E📖%3C/text%3E%3C/svg%3E">
<script>(function(h){{h.classList.add('js');try{{var t=localStorage.getItem('prophets.theme');if(t&&/^(night|dawn|paper|jade|ocean|contrast)$/.test(t))h.setAttribute('data-theme',t);if(localStorage.getItem('prophets.toc')==='off')h.classList.add('toc-off');if(localStorage.getItem('prophets.plain')==='1')h.classList.add('plain');var w=+localStorage.getItem('prophets.tocw'),m=+localStorage.getItem('prophets.tocwm');if(w)h.style.setProperty('--tocw',w+'px');if(m)h.style.setProperty('--tocm',m+'px');if(localStorage.getItem('prophets.tocnw')==='1')h.classList.add('toc-nw')}}catch(e){{}}}})(document.documentElement)</script>
<link rel="stylesheet" href="assets/site.css?v={VER}">{SPEC}</head><body>
<a class="skip-link" href="#main">跳到正文</a>
<div class="prog" aria-hidden="true"></div>
<header class="top"><button class="ib" id="tocBtn" aria-label="显示/隐藏目录" title="显示 / 隐藏目录">☰ <small>目录</small></button><a class="brand" href="index.html">📖 <span>{TITLE}</span></a><nav class="nav" aria-label="全站分组导航">{topnav(slug)}</nav><button class="ib" id="sbtn" title="全站搜索（快捷键 /）" aria-label="全站搜索">🔍</button></header>
<div class="wrap"><aside class="toc" id="toc" aria-label="目录"><div class="toc-hd"><div class="toc-tabs" role="tablist"><button role="tab" data-tt="page" aria-selected="true">📑 本页目录</button><button role="tab" data-tt="site" aria-selected="false">🗂️ 全站 17 页</button></div><button type="button" class="toc-x" id="tocClose" aria-label="隐藏目录" title="隐藏目录">✕</button></div><div class="toc-bd"><div class="toc-pane on" data-tt="page"><h5>{H.escape(title)}</h5><input id="tocQ" type="search" placeholder="🔍 筛选目录…" aria-label="筛选目录"><div class="toc-tools"><span class="lvb" role="group" aria-label="展开到第几级"><button class="ib" data-lv="1">1级</button><button class="ib" data-lv="2">2级</button><button class="ib" data-lv="3">3级</button></span><button class="ib" id="tocAll" title="全部展开 / 收起">全部</button><button class="ib" id="tocWrap" aria-pressed="false" title="单行 / 换行">↔</button></div><nav class="tree" aria-label="本页三级目录"><ol class="toc-list">{tc}</ol></nav></div><div class="toc-pane" data-tt="site"><nav class="site" aria-label="全站页面">{sitenav(slug)}</nav></div></div><div class="toc-rs" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度（双击恢复）" tabindex="0"><i></i></div></aside><div class="scrim"></div>
<main id="main">{sections(body)}{pager}{NOTES}</main></div>
<footer>📖 {TITLE} · 版本 {VER} · GROKstudy · <a href="https://github.com/07-Je-Grok-Love-Personal-20260928/Prophets-GROKstudy" target="_blank" rel="noopener">GitHub</a></footer>
<nav class="fab2" aria-label="主题与快捷导航">
  {THEMES_HTML}
  <div class="navpop" id="navPop" hidden role="group" aria-label="快捷导航">
    <button type="button" class="fb" data-fa="top" title="回到顶部" aria-label="回到顶部">⬆</button>
    <button type="button" class="fb" data-fa="back" title="后退" aria-label="后退">←</button>
    <button type="button" class="fb" data-fa="fwd" title="前进" aria-label="前进">→</button>
    <a class="fb" href="index.html" title="圣经（首页）" aria-label="圣经首页">🏠</a>
    {pv_btn}{nx_btn}
    <button type="button" class="fb" data-fa="bot" title="到页底" aria-label="到页底">⬇</button>
  </div>
  <div class="fab2-dots">
    <button type="button" class="fdot" id="thmDot" aria-expanded="false" aria-controls="thmPop" title="切换配色主题" aria-label="切换配色主题">🎨</button>
    <button type="button" class="fdot fdot-nav" id="navDot" aria-expanded="false" aria-controls="navPop" title="快捷导航" aria-label="快捷导航"><svg class="fring" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18"/></svg><span>✦</span></button>
  </div>
</nav>
<div id="smod" class="smod" hidden role="dialog" aria-modal="true" aria-label="全站搜索">
  <div class="smod-b"><div class="smod-h"><span>🔍</span><input id="sinp" type="search" placeholder="搜索书卷、章节、希伯来关键词、弥赛亚预言、专题、信条…" autocomplete="off"><button id="scls" class="ib" aria-label="关闭搜索">✕</button></div>
  <div id="sres" class="smod-r"><p class="sm">输入关键词即时搜索全站 17 页、250 章逐章导读与原文词汇表（离线可用）。</p></div></div>
</div>
<script src="assets/site.js?v={VER}" defer></script><script src="assets/verse.js?v={VER}" defer></script></body></html>'''
