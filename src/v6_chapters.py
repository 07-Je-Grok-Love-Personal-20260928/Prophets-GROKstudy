# -*- coding: utf-8 -*-
"""v6 逐章导读汇总与渲染模块（覆盖全部 17 卷先知书、250 章）。"""
import html as H
import rcuv
from v6_ch_isa import ISA
from v6_ch_jer import JER
from v6_ch_ezk import EZK
from v6_ch_dan_lam import LAM, DAN
from v6_ch_minor import MINOR

BOOK_TO_RCUV = {
    "isa": "ISA", "jer": "JER", "lam": "LAM", "eze": "EZK", "dan": "DAN",
    "hos": "HOS", "joel": "JOL", "amos": "AMO", "oba": "OBA", "jonah": "JON",
    "micah": "MIC", "nahum": "NAM", "hab": "HAB", "zeph": "ZEP", "hag": "HAG",
    "zech": "ZEC", "mal": "MAL",
}
RCUV_TO_BOOK = {v: k for k, v in BOOK_TO_RCUV.items()}

ALL = {"isa": ISA, "jer": JER, "lam": LAM, "eze": EZK, "dan": DAN}
ALL.update(MINOR)

def _rcuv_heading(code, ch):
    """获取和合本修订版(2010)该章的首个段落标题；若本章无段落标题，则沿用前一章标题并标明（承上）。"""
    try:
        secs = rcuv.chapter(code, ch)
        for v in sorted(secs):
            for lv, t in secs[v][1]:
                if t:
                    return t
        for prev in range(ch - 1, 0, -1):
            psecs = rcuv.chapter(code, prev)
            last = ""
            for v in sorted(psecs):
                for lv, t in psecs[v][1]:
                    if t:
                        last = t
            if last:
                return f"（承上）{last}"
    except Exception:
        pass
    return f"第{ch}章"

def render(book_id, color="var(--gold)"):
    rows = ALL.get(book_id)
    if not rows:
        return ""
    code = BOOK_TO_RCUV[book_id]
    items = []
    for ch, pts, kv, nt, hook in rows:
        hd = _rcuv_heading(code, ch)
        items.append(
            f'<article class="ch-item" id="ch-{book_id}-{ch}" style="--c:{color}">'
            f'<header class="ch-h"><span class="ch-n">第 {ch} 章</span>'
            f'<strong class="ch-t">{H.escape(hd)}</strong>'
            f'<span class="ch-hk">🧠 {H.escape(hook)}</span></header>'
            f'<p class="ch-p">{pts}</p>'
            f'<div class="ch-m"><span>🔑 钥节：{kv}</span><span>✝️ 新约：{nt}</span></div>'
            f'</article>'
        )
    return (
        f'<details class="chg" id="{book_id}-chguide" style="--c:{color}">'
        f'<summary><span>📖 逐章导读（全卷共 {len(rows)} 章 · 点击展开 / 从记忆地图章格可直跳本章）</span>'
        f'<small>含 RCUV 段落标题 · 改革宗要点 · 钥节 · 新约关联 · 记忆钩</small></summary>'
        f'<div class="ch-list">{"".join(items)}</div>'
        f'</details>'
    )

if __name__ == "__main__":
    tot = sum(len(v) for v in ALL.values())
    print(f"Books: {len(ALL)}, Chapters: {tot}")
    assert len(ALL) == 17 and tot == 250, f"Expected 17 books / 250 chapters, got {len(ALL)}/{tot}"
    for bid, rows in ALL.items():
        nums = [r[0] for r in rows]
        assert nums == list(range(1, len(rows) + 1)), f"Gap in {bid}: {nums}"
    print("ALL 250 CHAPTERS VALIDATED OK")
