# -*- coding: utf-8 -*-
"""v4 可视化：先知档案时间条、文体比例条、传讲基督四路径、新约引用热图、约的诉讼图、耶和华的日子山峰图、余民漏斗图。"""
import html as H
from v4data import *
from lib import table, card, grid, flow, co, KEY, XP, COV, MEM, HARD, BG, APP
X0, X1 = 850, 400
EMP = [("亚述", 850, 612, "#ff6b5b"), ("巴比伦", 626, 539, "#ff9f43"), ("波斯", 539, 400, "#5aa9ff")]
def _x(y, W=1000, pad=40): return pad + (X0 - y) / (X0 - X1) * (W - 2 * pad)
def _pc(y): return (X0 - y) / (X0 - X1) * 100
def era_svg(k):
    d = P[k]; a, b = d["era"]; uns = d.get("unsure")
    o = [f'<div class="v4era" role="img" aria-label="{d["who"]}的年代：主前{a}–{b}"><div class="ve-emp">']
    for n, s_, e, c in EMP: o.append(f'<span style="left:{_pc(s_):.1f}%;width:{_pc(e)-_pc(s_):.1f}%;--c:{c}">{n}</span>')
    o.append('</div><div class="ve-ax">')
    for yy in (722, 586, 538): o.append(f'<i class="ve-ev" style="left:{_pc(yy):.1f}%"><em>{yy}</em></i>')
    w = max(_pc(b) - _pc(a), 1.6)
    o.append(f'<b class="ve-me{" uns" if uns else ""}" style="left:{_pc(a):.1f}%;width:{w:.1f}%"></b></div><div class="ve-yr">')
    for y in range(850, 399, -100): o.append(f'<span style="left:{_pc(y):.1f}%">{y}</span>')
    o.append('</div></div><p class="ve-note">虚线：722 北国亡 · 586 圣殿被毁 · 538 首批归回；金色条＝本卷先知的工作年代。</p>'); return "".join(o)
def genre_bar(k):
    g = P[k]["g"]; tot = sum(p for _, p in g)
    seg = "".join(f'<i style="flex:{p};background:{GC.get(n,"#888")}" title="{n} 约{round(p*100/tot)}%"></i>' for n, p in g)
    leg = "".join(f'<span><b style="background:{GC.get(n,"#888")}"></b>{n} {round(p*100/tot)}%</span>' for n, p in g)
    return f'<div class="gbar reveal"><div class="gbar-s">{seg}</div><div class="gbar-l">{leg}</div><p class="sm">比例为篇幅的约略估计，用来提示“怎样读”，不是精确统计。</p></div>'
def genre_guide(k):
    names = [n for n, _ in P[k]["g"]]
    al = {"约的诉讼": "约的诉讼（rîb）", "哀歌": "哀歌 / 悲歌", "异象": "异象报告", "诗歌祷告": None, "耶和华的日子": "审判神谕", "劝勉": None, "圣殿蓝图": "异象报告"}
    seen, rows = set(), []
    for n in names:
        g = al.get(n, n)
        if not g or g in seen: continue
        for r in GENRE:
            if r[0] == g: rows.append([("g", r[0]), r[1], r[3], r[4]]); seen.add(g)
    return genre_bar(k) + (table(["文体", "辨认标志", "怎样读", "常见误读"], rows) if rows else "")
def profile(k):
    d = P[k]
    head = (f'<div class="prof reveal"><div class="prof-hd"><span class="prof-ic">{d["ic"]}</span><div><b>{d["who"]}</b><small>名字的意思：“{d["mean"]}”</small></div><span class="prof-tag">{d["tag"]}</span></div>'
            f'<div class="prof-g"><div><i>🏠 家乡 / 工作地</i>{d["home"]}</div><div><i>📅 年代（主前）</i>{"约" if d.get("unsure") else ""}{d["era"][0]}{"–"+str(d["era"][1]) if d["era"][1]!=d["era"][0] else ""}{"（两说之间，未定）" if d.get("unsure") else ""}</div>'
            f'<div><i>👥 听众</i>{d["aud"]}</div><div><i>🏛️ 帝国处境</i>{d["emp"]}</div><div><i>👑 同期君王</i>{d["kings"]}</div><div><i>✝️ 基督的称号</i>{d["christ"]}</div></div>'
            f'{era_svg(k)}</div>')
    return head
def ntq_for(k):
    ab = AB[k]; rows = [(n, o, t, g) for n, o, t, g in NTQ if o.startswith(ab) and not (ab == "亚" and o.startswith("亚伯"))]
    return rows
def preach(k):
    pr, ty, th, cv, outl, pit = PR[k]
    lanes = grid([card("应许 → 应验", f"<p>{pr}</p>", "📜", "var(--gold)"), card("预表 → 本体", f"<p>{ty}</p>", "🪞", "var(--teal)"),
                  card("主题 → 高峰", f"<p>{th}</p>", "🧵", "var(--purple)"), card("圣约 → 新约", f"<p>{cv}</p>", "🔗", "var(--blue)")], 230)
    ol = "".join(f"<li>{x}</li>" for x in outl)
    rows = ntq_for(k)
    nt = table(["新约", "引用本卷", "内容", "类别"], [[n, o, t, g] for n, o, t, g in rows]) if rows else '<p class="sm">本卷没有被新约直接逐字引用的经文；新约以主题与暗引承接（见“主题追踪”页）。</p>'
    return (lanes + f'<div class="grid" style="--min:300px"><div class="card top-c reveal" style="--c:var(--green)"><div class=ic>🗣️</div><h4>三点讲章提纲</h4><ol class="pre-ol">{ol}</ol></div>'
            f'<div class="card top-c reveal" style="--c:var(--red)"><div class=ic>🚧</div><h4>避免的误读</h4><p>{pit}</p></div></div>'
            f'<h5 class="v4h5">📖 新约怎样引用{NM[k]}</h5>{nt}')
# ---------- 主题页 ----------
def ntq_heat():
    rows = list(AB.keys()); cnt = {(r, g): 0 for r in rows for g in NTG}
    for n, o_, t, g in NTQ:
        for r in rows:
            if o_.startswith(AB[r]) and not (AB[r] == "亚" and o_.startswith("亚伯")): cnt[(r, g)] += 1; break
    mx = max(cnt.values()) or 1; short = {"福音书": "福音书", "使徒行传": "行传", "保罗书信": "保罗", "希伯来·大公书信": "希·大公", "启示录": "启示录"}
    th = "".join(f"<th>{short[g]}</th>" for g in NTG)
    tr = []
    for r in rows:
        tot = sum(cnt[(r, g)] for g in NTG)
        td = "".join(f'<td style="--a:{0.06 + 0.8*cnt[(r, g)]/mx:.2f}">{cnt[(r, g)] or ""}</td>' for g in NTG)
        tr.append(f'<tr><td class="hb"><span class="hfull">{NM[r]}</span><span class="hshort">{AB[r]}</span></td>{td}<td class="ht"><i style="width:{tot*2}px"></i>{tot}</td></tr>')
    return f'<div class="tw"><table class="heat"><thead><tr><th>先知书</th>{th}<th>合计</th></tr></thead><tbody>{"".join(tr)}</tbody></table></div>', cnt
def rib_svg():
    return '<div class="rib">' + "".join(f'<div class="rib-s" style="--c:{c};--i:{i}"><b>{t}</b><small>{s_}</small></div>' for i, (t, s_, c) in enumerate(RIB_STEPS)) + '</div>'
def peaks_svg():
    W, Hh = 1000, 300  # 窄屏另配文字图例
    o = [f'<svg class="v4peaks" viewBox="0 0 {W} {Hh}" role="img" aria-label="先知的远景：近山、中山、远山">',
         '<defs><linearGradient id="pk1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9f43"/><stop offset="1" stop-color="#ff9f43" stop-opacity=".15"/></linearGradient>'
         '<linearGradient id="pk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c14e"/><stop offset="1" stop-color="#f2c14e" stop-opacity=".15"/></linearGradient>'
         '<linearGradient id="pk3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a98bff"/><stop offset="1" stop-color="#a98bff" stop-opacity=".15"/></linearGradient></defs>',
         '<path d="M560 250 L800 60 L1000 250Z" fill="url(#pk3)"/><path d="M300 250 L560 95 L780 250Z" fill="url(#pk2)"/><path d="M110 250 L310 130 L500 250Z" fill="url(#pk1)"/>',
         '<line x1="0" y1="250" x2="1000" y2="250" stroke="currentColor" opacity=".3"/>',
         '<g font-size="16" font-weight="800"><text x="310" y="120" text-anchor="middle" fill="#ff9f43">近山：列国与被掳</text><text x="560" y="85" text-anchor="middle" fill="#f2c14e">中山：基督第一次来临</text><text x="800" y="50" text-anchor="middle" fill="#a98bff">远山：基督再来</text></g>',
         '<g font-size="13" fill="currentColor" opacity=".85"><text x="310" y="200" text-anchor="middle">722 · 586 · 539</text><text x="560" y="180" text-anchor="middle">十字架 · 复活 · 五旬节</text><text x="800" y="160" text-anchor="middle">审判 · 复活 · 新天新地</text></g>',
         '<g><circle cx="40" cy="232" r="16" fill="#2ed3c6"/><text x="40" y="238" text-anchor="middle" font-size="16">👁️</text><text x="40" y="276" text-anchor="middle" font-size="13" fill="currentColor">先知</text>',
         '<line x1="58" y1="228" x2="790" y2="64" stroke="#2ed3c6" stroke-dasharray="6 6" opacity=".7"><animate attributeName="stroke-dashoffset" from="0" to="-48" dur="2.4s" repeatCount="indefinite"/></line></g>',
         '</svg>']
    return "".join(o)
def remnant_svg():
    lv = [("全人类（创1–11）", 100, "#8c97b2"), ("亚伯拉罕的后裔（创12）", 86, "#5aa9ff"), ("以色列民（出19）", 72, "#2ed3c6"), ("余民（赛10:20-22）", 56, "#3ccf8e"), ("唯一忠心的余民：基督（赛53）", 40, "#f2c14e"),
          ("在基督里的新以色列：犹太与外邦信徒（罗11:5；徒15:14-17；加6:16）", 100, "#a98bff")]
    return '<div class="funnel">' + "".join(f'<div style="width:{w}%;--c:{c}"{" class=fx" if i == 5 else ""}>{t}</div>' for i, (t, w, c) in enumerate(lv)) + '</div>'
