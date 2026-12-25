# -*- coding: utf-8 -*-
"""v5 图标记忆地图：每张图五种模式（一屏图块 / 完整标题 / 结构 / 脉络 / 关键词谱），参照
three-forms-of-unity-study-continental-GROKstudy 的 mmap5（t120）做法：短标题完整显示不截断、按类别着色、内联图例。
章图块本身就是经文出处（.vr[data-r=BOOK.c.0]），点开即弹出和合本修订版该章的段落标题；关键词谱由 RCUV 正文实时统计。"""
import html as H, re
import vref, rcuv, lib
from mmdata import BOOKS, CAT, PAGE_BOOKS, CORPUS
E = lambda s: H.escape(str(s), quote=True)
PAL = ["#f2c14e", "#5aa9ff", "#3ccf8e", "#a98bff", "#ff6b5b", "#2ed3c6", "#ff9f43", "#ff7eb6", "#8c97b2"]

# ---------- 基础部件 ----------
def _reg(code, c1, v1, c2, v2):
    vref.REFS.add((code, c1, v1, c2, v2)); vref.STATS['refs'] += 1
    return vref._key(code, c1, v1, c2, v2)
def tile(num, emo, lab, col, i, r=None, href=None, tip="", jump=None):
    st = f'style="--c:{col};--i:{i}"'
    inner = f'<b><i aria-hidden="true">{emo}</i>{E(num)}</b><small>{E(lab)}</small>'
    t = E(tip or f"{num} {lab}")
    jp = f' data-jump="{E(jump)}"' if jump else ""
    if r: return f'<button type="button" class="vr mt" data-r="{r}"{jp} {st} title="{t}" aria-label="{t}">{inner}</button>'
    if href: return f'<a class="mt" href="{href}" {st} title="{t}">{inner}</a>'
    return f'<span class="mt" {st} title="{t}">{inner}</span>'
def legend(items):
    return '<span class="mmx-k">' + "".join(f'<span style="--c:{c}"><i></i>{E(k)}</span>' for k, c in items) + "</span>"
def chips(refs):
    """refs: list of (label, data-r) → 可点经文小签。"""
    return "".join(f'<span class="vr mc" data-r="{r}" tabindex="0" role="button">{E(l)}</span>' for l, r in refs)
def wrapmap(mid, title, modes, panes, cls=""):
    tabs = "".join(f'<button type="button" class="mmx-tab{" on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-p="{k}" title="{E(tip)}">{E(lab)}</button>'
                   for i, (k, lab, tip) in enumerate(modes))
    ps = "".join(f'<div class="mmx-pane" data-p="{k}" role="tabpanel"{"" if i == 0 else " hidden"}>{h}</div>' for i, (k, h) in enumerate(panes))
    lib.addnote("mmx")
    return (f'<div class="mmx {cls}" id="{mid}" data-mmx><div class="mmx-h"><b>🧠 {E(title)}</b></div>'
            f'<div class="mmx-tabs" role="tablist" aria-label="记忆地图模式">{tabs}<i class="mmx-ind" aria-hidden="true"></i></div>{ps}</div>')
def band(name, sub, col, inner, extra=""):
    return f'<div class="mmx-band" style="--c:{col}"><h5>{E(name)} <small>{E(sub)}</small></h5>{extra}<div class="mmx-g">{inner}</div></div>'
def rng(a, b, unit=""): return f"{a}{unit}" if a == b else f"{a}–{b}{unit}"

# ---------- 章数据 ----------
def units(bid):
    b = BOOKS[bid]; code = b["code"]; out = []
    for i, u in enumerate(b["units"], 1):
        if len(u) == 3:
            e, lab, cat = u; c1, v1, c2, v2 = i, 0, i, 0; num = str(i)
        else:
            e, lab, cat, sfx, num = u
            m = re.match(r'(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$', sfx); c1, v1 = int(m[1]), int(m[2]); c2, v2 = int(m[3] or c1), int(m[4] or v1)
        out.append(dict(i=i, e=e, lab=lab, cat=cat, code=code, c1=c1, v1=v1, c2=c2, v2=v2, num=num, pre=b.get("pre", "")))
    return out
def utext(u):
    t = []
    for c in range(u["c1"], u["c2"] + 1):
        d = rcuv.chapter(u["code"], c)
        a = u["v1"] if (c == u["c1"] and u["v1"]) else 1; z = u["v2"] if (c == u["c2"] and u["v2"]) else max(d) if d else 0
        t += [rcuv.plain(d[v][0]) for v in range(a, z + 1) if v in d]
    return "".join(t)
def uheads(u):
    d = rcuv.chapter(u["code"], u["c1"]); a = u["v1"] or 1; z = u["v2"] if u["v2"] else (max(d) if d else 0)
    hs = [h for v in range(a, z + 1) if v in d for h in d[v][1]]
    if hs: return hs, False
    # 承上：往前找最近的标题
    c, v = u["c1"], a - 1
    while c >= 1:
        dd = rcuv.chapter(u["code"], c)
        vv = v if v > 0 else (max(dd) if dd else 0)
        for x in range(vv, 0, -1):
            if x in dd and dd[x][1]: return [dd[x][1][-1]], True
        c -= 1; v = 0
    return [], True
def ukey(u): return _reg(u["code"], u["c1"], u["v1"], u["c2"], u["v2"])

# ---------- 卷图 ----------
def book_map(bids, mid):
    multi = len(bids) > 1; allu = []; groups = []   # groups: (book id, part name, lo, hi, col)
    for k, bid in enumerate(bids):
        b = BOOKS[bid]; us = units(bid)
        for u in us: u["bid"] = bid; u["key"] = ukey(u); u["shown"] = (u["pre"] + u["num"]) if (multi and (u["pre"])) else u["num"]
        for lo, hi, name, col in b["parts"]:
            for u in us[lo - 1:hi]: u["pc"] = col; u["pn"] = name
        allu += us
    # 一屏：多卷（小先知）按卷着色；单卷/耶利米页按段落着色
    by_book = multi and bids[0] != "jer"
    for k, bid in enumerate(bids):
        for u in allu:
            if u["bid"] == bid: u["bc"] = PAL[k % len(PAL)] if by_book else u["pc"]
    def tl(u, col=None, lab=None, tip=None):
        return tile(u["shown"], u["e"], lab or u["lab"], col or u["bc"], u["i"] if not multi else allu.index(u) + 1, r=u["key"], tip=tip, jump=f'#ch-{u["bid"]}-{u["c1"]}')
    if by_book: leg = legend([(BOOKS[b]["name"], PAL[k % len(PAL)]) for k, b in enumerate(bids)])
    else:
        seen = []; [seen.append((u["pn"], u["pc"])) for u in allu if (u["pn"], u["pc"]) not in seen]
        leg = legend(seen if len(seen) <= 9 else seen)
    fit = f'{leg}<div class="mmx-g fit" style="--n:{len(allu)}">' + "".join(tl(u) for u in allu) + "</div>"
    # 完整标题：和合本修订版段落标题
    rows = []
    for u in allu:
        hs, cont = uheads(u)
        ht = (" · ".join(hs) if hs else "—"); ht = ("（承上）" + ht) if cont else ht
        rows.append(f'<button type="button" class="vr mf" data-r="{u["key"]}" data-jump="#ch-{u["bid"]}-{u["c1"]}" style="--c:{u["bc"]};--i:{min(allu.index(u),60)}">'
                    f'<i aria-hidden="true">{u["e"]}</i><b>{E(u["shown"])}</b><span><em>{E(u["lab"])}</em><small>{E(ht)}</small></span></button>')
    full = f'{leg}<div class="mmx-full">' + "".join(rows) + "</div>"
    # 结构：本卷大纲分段
    bands = []
    for bid in bids:
        b = BOOKS[bid]; us = [u for u in allu if u["bid"] == bid]
        if multi:
            sub = " · ".join(f'{rng(lo, hi)} {n}' for lo, hi, n, c in b["parts"]) if bid not in ("oba", "hag") else " · ".join(n for lo, hi, n, c in b["parts"])
            bands.append(band(b["name"], sub, PAL[bids.index(bid) % len(PAL)] if by_book else b["parts"][0][3], "".join(tl(u, u["pc"]) for u in us)))
        else:
            for lo, hi, n, c in b["parts"]:
                bands.append(band(n, f'第 {rng(lo, hi)} 章', c, "".join(tl(u, c) for u in us[lo - 1:hi])))
    parts = '<div class="mmx-bands">' + "".join(bands) + "</div>"
    # 脉络：审判—盼望节律（主调条码 + 按主调着色）
    cnt = {k: sum(1 for u in allu if u["cat"] == k) for k in CAT}
    bar = '<div class="mmx-bar" role="img" aria-label="各章主调节律条">' + "".join(f'<i style="--c:{CAT[u["cat"]][1]};--i:{n}" title="{E(u["shown"])} {E(CAT[u["cat"]][0])}"></i>' for n, u in enumerate(allu)) + "</div>"
    sleg = legend([(f'{CAT[k][0]} {cnt[k]}', CAT[k][1]) for k in CAT if cnt[k]])
    story = f'{sleg}{bar}<div class="mmx-g fit">' + "".join(tl(u, CAT[u["cat"]][1], tip=f'{u["shown"]} {u["lab"]} · 主调：{CAT[u["cat"]][0]}') for u in allu) + "</div>"
    # 关键词谱：RCUV 正文统计
    texts = [utext(u) for u in allu]
    kws = []
    for bid in bids:
        for w in BOOKS[bid]["kw"]:
            if w not in kws: kws.append(w)
    krows = []
    for j, w in enumerate(kws):
        if isinstance(w, tuple): w, rx = w; cs = [len(re.findall(rx, t)) for t in texts]
        else: cs = [t.count(w) for t in texts]
        tot = sum(cs)
        if not tot: continue
        mx = max(cs); col = PAL[j % len(PAL)]
        cells = "".join(f'<i style="opacity:{(.12 + .88 * c / mx) if c else .06:.2f}" title="{E(allu[n]["shown"])} · {E(w)}：{c}次" data-ht="{E(allu[n]["shown"])} · {E(w)}：{c} 次"></i>' for n, c in enumerate(cs))
        top = sorted(range(len(cs)), key=lambda n: -cs[n])[:3]
        pk = chips([(f'{vref.SHORT[allu[n]["code"]]}{allu[n]["num"]}·{cs[n]}', allu[n]["key"]) for n in top if cs[n]])
        krows.append(f'<div class="mmx-kr" style="--c:{col};--i:{j}"><b>{E(w)}<small>{tot}</small></b><span class="mmx-cells" style="--n:{len(cs)}">{cells}</span><span class="mmx-pk">{pk}</span></div>')
    n_all = len(allu)
    step = 10 if n_all >= 36 else (5 if n_all >= 16 else (2 if n_all >= 8 else 1))
    ticks = []
    for idx, u in enumerate(allu):
        show = ""
        if multi:
            if idx == 0 or u["bid"] != allu[idx - 1]["bid"]: show = u["pre"] or u["shown"]
        else:
            if idx == 0 or idx == n_all - 1 or (idx + 1) % step == 0: show = str(idx + 1)
        ticks.append(f'<i title="{E(u["shown"])}">{E(show)}</i>')
    tick_row = f'<div class="mmx-ticks"><b>章标</b><span class="mmx-cells" style="--n:{n_all}">{"".join(ticks)}</span><span class="mmx-pk"><small>最高三章</small></span></div>'
    heat = '<div class="mmx-heat">' + tick_row + "".join(krows) + '<div class="mmx-htip" aria-live="polite">点按或悬停任意色块查看该章出现次数</div></div>'
    nm = " + ".join(f'{BOOKS[b]["name"]}' for b in bids) if len(bids) <= 2 else "·".join(BOOKS[b]["name"][:2] for b in bids)
    title = f'图标记忆地图 · {nm} {len(allu)} 图块' if multi else f'图标记忆地图 · {BOOKS[bids[0]]["name"]} {len(allu)} 章'
    modes = [("fit", "一屏图块", "每章一个图块，尽量一屏看完；点图块看和合本修订版段落标题"), ("full", "完整标题", "和合本修订版各章段落标题"),
             ("parts", "结构" if not multi else "各卷结构", "本卷大纲分段"), ("story", "圣约脉络", "审判—呼召—盼望—基督的节律"), ("heat", "关键词谱", "关键词在各章出现次数（RCUV 统计）")]
    return wrapmap(mid, title, modes, [("fit", fit), ("full", full), ("parts", parts), ("story", story), ("heat", heat)], "mmx-book")

def for_page(slug):
    return "".join(book_map(g, f"mmx-{slug}" + (f"-{i}" if i else "")) for i, g in enumerate(PAGE_BOOKS.get(slug, [])))

# ---------- 十七卷总图 ----------
ERAB = [("722 前 · 亚述", "#ff6b5b"), ("586 前 · 亚述末—巴比伦", "#ff9f43"), ("被掳时期", "#a98bff"), ("归回之后 · 波斯", "#3ccf8e"), ("年代未定", "#8c97b2")]
ERA_OF = {"jonah": 0, "amos": 0, "hos": 0, "isa": 0, "micah": 0, "nahum": 1, "zeph": 1, "hab": 1, "jer": 1, "lam": 2, "oba": 2, "eze": 2, "dan": 2, "hag": 3, "zech": 3, "mal": 3, "joel": 4}
CKW = ["耶和华的日子", "余民", "公义", "怜悯", "荣耀", "偶像", "回转", "锡安"]
def _btext(code, n): return "".join(rcuv.plain(t[0]) for c in range(1, n + 1) for v, t in sorted(rcuv.chapter(code, c).items()))
def corpus_map(mid, cur=""):
    import v4data
    P = v4data.P; items = []
    for k, (bid, emo, name, n, page, one, canon, _e, _d) in enumerate(CORPUS):
        era = P[bid]["era"]; ds = "年代有争议" if P[bid].get("unsure") else (f'{era[0]}' if era[0] == era[1] else f'{era[0]}–{era[1]}')
        items.append(dict(k=k + 1, bid=bid, e=emo, name=name, n=n, href=("" if page == cur else page + ".html") + "#" + bid, one=one, canon=canon, era=ERA_OF[bid], ds=ds, code=BOOKS[bid]["code"]))
    def tl(it, col): return tile(it["k"], it["e"], it["name"], col, it["k"], href=it["href"], tip=f'{it["name"]} · {it["n"]} 章 · {it["one"]}')
    leg = legend([(n, c) for n, c in ERAB])
    fit = f'{leg}<div class="mmx-g fit c17">' + "".join(tl(it, ERAB[it["era"]][1]) for it in items) + "</div>"
    full = f'{leg}<div class="mmx-full">' + "".join(f'<a class="mf" href="{it["href"]}" style="--c:{ERAB[it["era"]][1]};--i:{it["k"]}"><i aria-hidden="true">{it["e"]}</i><b>{it["k"]}</b><span><em>{E(it["name"])} · {it["n"]} 章 · 主前 {E(it["ds"])}</em><small>{E(it["one"])}</small></span></a>' for it in items) + "</div>"
    # 正典结构 + 每卷章节主调条码
    def mini(bid):
        return '<span class="mmx-bar mini">' + "".join(f'<i style="--c:{CAT[u[2]][1]};--i:{n}"></i>' for n, u in enumerate(BOOKS[bid]["units"])) + "</span>"
    bb = []
    for cn, sub, col in [("大", "大先知书 · 5 卷 · 183 章", "#f2c14e"), ("小", "小先知书（十二先知书）· 12 卷 · 67 章", "#5aa9ff")]:
        rows = "".join(f'<a class="mmx-cr" href="{it["href"]}" style="--i:{it["k"]}"><b>{it["e"]} {E(it["name"])}</b>{mini(it["bid"])}</a>' for it in items if it["canon"] == cn)
        bb.append(f'<div class="mmx-band" style="--c:{col}"><h5>{E(sub)}</h5><div class="mmx-crs">{rows}</div></div>')
    sleg = legend([(CAT[k][0], CAT[k][1]) for k in CAT])
    parts = f'{sleg}<div class="mmx-bands">' + "".join(bb) + "</div>"
    story = '<div class="mmx-bands mmx-flow">' + "".join(band(n, "", c, "".join(tile(it["k"], it["e"], it["name"], c, it["k"], href=it["href"], tip=f'主前 {it["ds"]}') for it in items if it["era"] == j), f'<p class="mmx-yr">' + " · ".join(f'{E(it["name"][:2] if len(it["name"])>3 else it["name"])} {E(it["ds"])}' for it in items if it["era"] == j) + '</p>') for j, (n, c) in enumerate(ERAB)) + "</div>"
    # 关键词谱：每卷每 10 章出现次数
    texts = [_btext(it["code"], it["n"]) for it in items]
    head = '<div class="mmx-kh"><b></b><span class="mmx-cells" style="--n:17">' + "".join(f'<i title="{E(it["name"])}">{it["e"]}</i>' for it in items) + "</span></div>"
    rows = []
    for j, w in enumerate(CKW):
        cs = [t.count(w) for t in texts]; dens = [c / it["n"] for c, it in zip(cs, items)]; mx = max(dens) or 1
        cells = "".join(f'<i style="opacity:{(.12 + .88 * d / mx) if c else .06:.2f}" title="{E(it["name"])}：{c} 次"></i>' for c, d, it in zip(cs, dens, items))
        top = sorted(range(17), key=lambda n: -dens[n])[:3]
        pk = "".join(f'<a class="mc" href="{items[n]["href"]}">{E(items[n]["name"])}·{cs[n]}</a>' for n in top if cs[n])
        rows.append(f'<div class="mmx-kr" style="--c:{PAL[j % 9]};--i:{j}"><b>{E(w)}<small>{sum(cs)}</small></b><span class="mmx-cells" style="--n:17">{cells}</span><span class="mmx-pk">{pk}</span></div>')
    heat = f'<div class="mmx-heat">{head}' + "".join(rows) + "</div>"
    modes = [("fit", "一屏图块", "十七卷，一屏看完"), ("full", "完整标题", "卷名 · 章数 · 年代 · 一句话"), ("parts", "正典结构", "大先知书与十二小先知书；每卷章节主调条码"),
             ("story", "历史脉络", "按 722 / 586 / 538 三条分水岭"), ("heat", "关键词谱", "关键词在各卷的密度（RCUV 统计，每章平均）")]
    return wrapmap(mid, "图标记忆地图 · 十七卷先知书", modes, [("fit", fit), ("full", full), ("parts", parts), ("story", story), ("heat", heat)], "mmx-corpus")

# ---------- 通用：主题类图（史地 / 地图集 / 主题 / 信经 / 信条 / 速记） ----------
def generic(mid, title, items, groups, modes, flow_order=None, flow_title="", chips_label="", href_fn=None, full_fn=None, cols=""):
    """items: dict(n, e, lab, full, g(组索引), refs[(label,data-r)], href)；groups: [(name, sub, col)]"""
    for it in items:
        it.setdefault("refs", []); it.setdefault("href", None)
    def tl(it, col=None):
        return tile(it["n"], it["e"], it["lab"], col or groups[it["g"]][2], it["i"], href=it.get("href"), tip=f'{it["n"]} {it["full"]}')
    for i, it in enumerate(items, 1): it["i"] = i
    leg = legend([(g[0], g[2]) for g in groups])
    fit = f'{leg}<div class="mmx-g fit {cols}">' + "".join(tl(it) for it in items) + "</div>"
    def frow(it):
        tag = "a" if it.get("href") else "div"; hr = f' href="{it["href"]}"' if it.get("href") else ""
        return f'<{tag} class="mf"{hr} style="--c:{groups[it["g"]][2]};--i:{it["i"]}"><i aria-hidden="true">{it["e"]}</i><b>{E(it["n"])}</b><span><em>{E(it["lab"])}</em><small>{it["full"]}</small></span></{tag}>'
    full = f'{leg}<div class="mmx-full">' + "".join(frow(it) for it in items) + "</div>"
    parts = '<div class="mmx-bands">' + "".join(band(g[0], g[1], g[2], "".join(tl(it) for it in items if it["g"] == j)) for j, g in enumerate(groups) if any(it["g"] == j for it in items)) + "</div>"
    order = flow_order or [it["n"] for it in items]
    byn = {it["n"]: it for it in items}
    steps = "".join(f'<li style="--c:{groups[byn[n]["g"]][2]};--i:{k}"><span class="mmx-fi">{byn[n]["e"]}</span><b>{E(byn[n]["lab"])}</b><small>{E(byn[n].get("flow", ""))}</small></li>' for k, n in enumerate(order))
    story = f'<ol class="mmx-steps" aria-label="{E(flow_title)}">{steps}</ol>'
    kr = "".join(f'<div class="mmx-ref" style="--c:{groups[it["g"]][2]};--i:{it["i"]}"><b>{it["e"]} {E(it["lab"])}</b><span>{chips(it["refs"]) if it["refs"] else (it.get("ex") or "<em>—</em>")}</span></div>' for it in items)
    heat = f'<div class="mmx-refs">{kr}</div>'
    return wrapmap(mid, title, modes, [("fit", fit), ("full", full), ("parts", parts), ("story", story), ("heat", heat)], "mmx-gen")

def R(s):
    """'赛6:3' / '赛53' / '摩1–2' → (label, data-r)"""
    m = re.match(r'^(\D+?)(\d+)(?::(\d+)(?:-(\d+))?)?(?:[–-](\d+))?$', s)
    code = vref.NAME[m[1]]; c = int(m[2])
    if m[3]: v1 = int(m[3]); v2 = int(m[4] or v1); return (s, _reg(code, c, v1, c, v2))
    c2 = int(m[5] or c); return (s, _reg(code, c, 0, c2, 0))
def RS(s): return [R(x) for x in s.split()] if s else []
