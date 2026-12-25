# -*- coding: utf-8 -*-
"""v6 新增离线 SVG 示意图：以西结新殿平面与活水示意图（结40–48）、撒迦利亚八大夜间异象对称结构图（亚1–6）。"""

def ezekiel_temple_svg():
    return '''<figure class="v4fig v6fig reveal">
<svg viewBox="0 0 760 390" role="img" aria-label="以西结新殿（结40–48）平面与生命活水示意图" style="width:100%;height:auto;display:block">
  <defs>
    <marker id="ez-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="var(--teal)"/>
    </marker>
    <marker id="ez-arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="var(--gold)"/>
    </marker>
  </defs>
  <!-- 外院 500x500肘 -->
  <rect x="30" y="24" width="430" height="330" rx="10" fill="rgba(255,255,255,.02)" stroke="var(--line)" stroke-width="2.5"/>
  <text x="44" y="46" font-size="13" font-weight="700" fill="var(--mut)">外院围墙（结42:20 分别圣地与俗地 · 500×500肘）</text>
  <!-- 外院三门：北、南、东 -->
  <rect x="215" y="14" width="60" height="22" rx="4" fill="var(--card)" stroke="var(--blue)" stroke-width="1.8"/>
  <text x="245" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="var(--blue)">北门</text>
  <rect x="215" y="344" width="60" height="22" rx="4" fill="var(--card)" stroke="var(--blue)" stroke-width="1.8"/>
  <text x="245" y="359" text-anchor="middle" font-size="12" font-weight="700" fill="var(--blue)">南门</text>
  <rect x="444" y="164" width="32" height="50" rx="4" fill="var(--card)" stroke="var(--gold)" stroke-width="2.2"/>
  <text x="460" y="186" text-anchor="middle" font-size="11" font-weight="800" fill="var(--gold)">东</text>
  <text x="460" y="201" text-anchor="middle" font-size="11" font-weight="800" fill="var(--gold)">门</text>
  <!-- 内院 -->
  <rect x="92" y="82" width="306" height="214" rx="8" fill="rgba(167,139,250,.05)" stroke="var(--purple)" stroke-width="2"/>
  <text x="104" y="102" font-size="12" font-weight="700" fill="var(--purple)">内院（祭司撒督子孙事奉 · 结44:15）</text>
  <!-- 祭坛 -->
  <rect x="306" y="162" width="58" height="54" rx="6" fill="rgba(255,159,67,.14)" stroke="var(--orange)" stroke-width="2"/>
  <text x="335" y="186" text-anchor="middle" font-size="12" font-weight="800" fill="var(--orange)">铜祭坛</text>
  <text x="335" y="202" text-anchor="middle" font-size="10.5" fill="var(--mut)">结43:13</text>
  <!-- 圣殿主体：外殿+至圣所 -->
  <rect x="114" y="142" width="166" height="94" rx="8" fill="rgba(244,193,93,.08)" stroke="var(--gold)" stroke-width="2.2"/>
  <line x1="184" y1="142" x2="184" y2="236" stroke="var(--gold)" stroke-width="1.6" stroke-dasharray="4 3"/>
  <text x="149" y="183" text-anchor="middle" font-size="13" font-weight="800" fill="var(--gold)">至圣所</text>
  <text x="149" y="200" text-anchor="middle" font-size="10.5" fill="var(--mut)">20×20肘</text>
  <text x="149" y="216" text-anchor="middle" font-size="10" fill="var(--gold)">荣耀永居</text>
  <text x="232" y="183" text-anchor="middle" font-size="13" font-weight="800" fill="var(--hd)">外殿（圣所）</text>
  <text x="232" y="200" text-anchor="middle" font-size="10.5" fill="var(--mut)">40×20肘 · 木坛</text>
  <text x="232" y="216" text-anchor="middle" font-size="10" fill="var(--mut)">基路伯与棕树</text>
  <!-- 祭司圣屋 -->
  <rect x="130" y="110" width="134" height="22" rx="4" fill="rgba(255,255,255,.04)" stroke="var(--line)"/>
  <text x="197" y="125" text-anchor="middle" font-size="10.5" fill="var(--mut)">祭司圣屋（结42）</text>
  <rect x="130" y="246" width="134" height="22" rx="4" fill="rgba(255,255,255,.04)" stroke="var(--line)"/>
  <text x="197" y="261" text-anchor="middle" font-size="10.5" fill="var(--mut)">祭司圣屋（结42）</text>
  <!-- 荣耀从东门进入（结43） -->
  <path d="M560 132 L486 178" fill="none" stroke="var(--gold)" stroke-width="2.6" stroke-dasharray="5 3" marker-end="url(#ez-arr-g)"/>
  <rect x="520" y="88" width="218" height="48" rx="8" fill="rgba(244,193,93,.1)" stroke="var(--gold)" stroke-width="1.5"/>
  <text x="629" y="108" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--gold)">✨ 耶和华荣耀从东门重返</text>
  <text x="629" y="125" text-anchor="middle" font-size="11" fill="var(--mut)">结43:1-7（东门此后关闭 · 结44:2）</text>
  <!-- 生命活水江河从殿门槛东流（结47） -->
  <path d="M280 202 C355 218, 415 224, 480 228 C545 232, 600 245, 686 254" fill="none" stroke="var(--teal)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#ez-arr)"/>
  <text x="568" y="218" text-anchor="middle" font-size="12" font-weight="800" fill="var(--teal)">💧 殿门槛活水东流（结47:1-12）</text>
  <text x="568" y="268" text-anchor="middle" font-size="11" fill="var(--mut)">到踝 → 到膝 → 到腰 → 成可洑大河</text>
  <!-- 死海变甜 -->
  <rect x="520" y="286" width="218" height="68" rx="8" fill="rgba(45,212,191,.09)" stroke="var(--teal)" stroke-width="1.6"/>
  <text x="629" y="308" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--teal)">🌊 流入死海 · 苦水变甜</text>
  <text x="629" y="326" text-anchor="middle" font-size="11" fill="var(--ink)">两岸生命树每月结果、叶子治病</text>
  <text x="629" y="343" text-anchor="middle" font-size="10.5" fill="var(--mut)">指向启22:1-2 与基督“耶和华所在”</text>
  <!-- 方位 -->
  <text x="629" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="var(--mut)">🧭 上北 · 下南 · 左西 · 右东</text>
  <text x="629" y="62" text-anchor="middle" font-size="11" fill="var(--mut)">城名：耶和华的所在（结48:35）</text>
</svg>
<figcaption>以西结新殿（结40–48）平面与生命活水示意图：核心神学不是重建旧约动物献祭，而是“荣耀重返（43章）＋活水医治全地（47章）＋神永住祂百姓中间（48:35）”，终极应验在基督与新耶路撒冷（约2:21；启21–22章）。</figcaption>
</figure>'''

def zech_visions_svg():
    return '''<figure class="v4fig v6fig reveal">
<svg viewBox="0 0 760 330" role="img" aria-label="撒迦利亚八大夜间异象（亚1–6）对称结构示意图" style="width:100%;height:auto;display:block">
  <!-- 外层对称弧线 -->
  <path d="M95 62 C260 12, 500 12, 665 62" fill="none" stroke="var(--blue)" stroke-width="1.6" stroke-dasharray="4 3"/>
  <text x="380" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--blue)">外层对应：巡行全地的马与车（神的主权看顾）</text>
  <!-- 8个异象左右对称排列，中心4与5高亮 -->
  <!-- 左列 1,2,3 -->
  <rect x="20" y="64" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--blue)" stroke-width="1.8"/>
  <text x="103" y="85" text-anchor="middle" font-size="12" font-weight="800" fill="var(--blue)">① 番石榴树骑红马者</text>
  <text x="103" y="103" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚1:7-17 · 巡行全地看顾锡安</text>

  <rect x="20" y="130" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--red)" stroke-width="1.8"/>
  <text x="103" y="151" text-anchor="middle" font-size="12" font-weight="800" fill="var(--red)">② 四角与四匠</text>
  <text x="103" y="169" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚1:18-21 · 打散压迫列邦</text>

  <rect x="20" y="196" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--green)" stroke-width="1.8"/>
  <text x="103" y="217" text-anchor="middle" font-size="12" font-weight="800" fill="var(--green)">③ 手拿准绳量圣城</text>
  <text x="103" y="235" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚2:1-13 · 神作火城与荣耀</text>

  <!-- 右列 8,7,6 -->
  <rect x="574" y="64" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--blue)" stroke-width="1.8"/>
  <text x="657" y="85" text-anchor="middle" font-size="12" font-weight="800" fill="var(--blue)">⑧ 铜山间四辆车</text>
  <text x="657" y="103" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚6:1-8 · 巡行全地平息神怒</text>

  <rect x="574" y="130" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--red)" stroke-width="1.8"/>
  <text x="657" y="151" text-anchor="middle" font-size="12" font-weight="800" fill="var(--red)">⑦ 量器中的妇人</text>
  <text x="657" y="169" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚5:5-11 · 罪恶移至巴比伦</text>

  <rect x="574" y="196" width="166" height="50" rx="8" fill="var(--card)" stroke="var(--green)" stroke-width="1.8"/>
  <text x="657" y="217" text-anchor="middle" font-size="12" font-weight="800" fill="var(--green)">⑥ 飞行的书卷</text>
  <text x="657" y="235" text-anchor="middle" font-size="10.5" fill="var(--mut)">亚5:1-4 · 洁净城中道德罪</text>

  <!-- 中央核心 ④ 和 ⑤ -->
  <rect x="218" y="68" width="324" height="178" rx="12" fill="rgba(244,193,93,.08)" stroke="var(--gold)" stroke-width="2.4"/>
  <text x="380" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="var(--gold)">★ 中心枢纽：救恩称义与圣灵建殿 ★</text>

  <rect x="236" y="106" width="288" height="56" rx="8" fill="var(--card)" stroke="var(--purple)" stroke-width="1.8"/>
  <text x="380" y="128" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--purple)">④ 大祭司约书亚换洁净礼服（亚3章）</text>
  <text x="380" y="148" text-anchor="middle" font-size="11" fill="var(--ink)">脱污衣穿义袍 · 应许“大卫的苗裔”一日除罪</text>

  <rect x="236" y="174" width="288" height="56" rx="8" fill="var(--card)" stroke="var(--teal)" stroke-width="1.8"/>
  <text x="380" y="196" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--teal)">⑤ 纯金灯台与两棵橄榄树（亚4章）</text>
  <text x="380" y="216" text-anchor="middle" font-size="11" fill="var(--ink)">“不是倚靠势力才能，乃是倚靠我的灵方能成事”</text>

  <!-- 底部加冕高峰 -->
  <rect x="148" y="264" width="464" height="50" rx="10" fill="rgba(244,114,182,.09)" stroke="var(--pink)" stroke-width="2"/>
  <text x="380" y="286" text-anchor="middle" font-size="13" font-weight="800" fill="var(--pink)">👑 高潮加冕礼（亚6:9-15）：大卫苗裔兼作君王与祭司</text>
  <text x="380" y="304" text-anchor="middle" font-size="11" fill="var(--mut)">“必建造耶和华的殿，并在宝座上作祭司”——在耶稣基督里完全合一（来7章）</text>
</svg>
<figcaption>撒迦利亚八大夜间异象（亚1–6章）呈严密交叉对称（①↔⑧、②↔⑦、③↔⑥），将读者的视线牢牢聚焦在正中央的称义（④）与圣灵大能（⑤），最终收束于君王祭司合一的弥赛亚加冕礼（亚6:9-15）。</figcaption>
</figure>'''
