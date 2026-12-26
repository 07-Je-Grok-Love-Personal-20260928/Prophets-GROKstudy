# -*- coding: utf-8 -*-
from lib import *
import lib
from v4data import *
import v4viz as Z
import v6_discuss, v7_topics
def body():
    o = []
    o.append('''<section class="hero reveal"><div class="kick">THEMES · GENRES · CHRIST</div><h1>🧵 主题追踪 · 文体 · 新约中的先知</h1>
<p class="lead">十七卷书怎样读成一本书？本页给四把钥匙：<b class="k">文体</b>（先知在用什么体裁说话）、<b class="k">约的诉讼</b>（神以大君王身份控告背约的子民）、<b class="k">两条主题线</b>（耶和华的日子、余民）以及<b class="k">新约怎样引用先知书</b>——最后收束于怎样从先知书传讲基督。</p>
<div class="chips"><span class="chip">🎼 11 种文体</span><span class="chip">⚖️ 约的诉讼</span><span class="chip">🌋 耶和华的日子</span><span class="chip">🌱 余民</span><span class="chip">🗺️ 新约引用热图</span><span class="chip">✝️ 七条路径</span></div></section>''')
    # ---- 读法
    o.append(H2("th-ane", "🏺", "先知在古近东：同与不同", "var(--orange)"))
    o.append(table(["古近东资料", "年代（主前）", "内容", "与圣经先知的对照"], [
        ["马里文书（叙利亚幼发拉底河畔）", "约 1800", "神谕传达者向国王转达神明的话，常带出神状态", "形式相似；但以色列先知以约为根据，责备君王与百姓的罪"],
        ["代尔阿拉铭文（约旦河谷）", "约 800", "提到“比珥的儿子巴兰，众神的先见”", "与民22–24 的巴兰同名：圣经外的旁证"],
        ["亚述先知神谕（给以撒哈顿）", "约 680–669", "阿贝拉的伊什塔尔女先知安慰君王“不要惧怕”", "同用“不要惧怕”，但以色列的先知常宣告审判自己的王"],
        ["拉吉信件第3封（犹大）", "约 588", "军官信中提到“那先知”传递的警告", "印证耶利米时代先知信息在军中流传（耶34:7 拉吉与亚西加）"]]))
    o.append(KEY('<p>以色列的先知不是“占卜师”，而是<b class="k">约的使者</b>：他们回到西奈之约与申命记的祝福咒诅，宣告审判与恩典，并且所说的话被写下、成为正典（申18:18-22；彼后1:19-21）。</p>', "⭐ 关键区别"))
    o.append(H2("th-genre", "🎼", "先知书文体指南", "var(--gold)"))
    o.append(flow([("① 辨认文体", "神谕？哀歌？异象？", "var(--gold)"), ("② 原初处境", "谁 · 何时 · 对谁说", "var(--orange)"), ("③ 约的框架", "哪条约？祝福还是咒诅？", "var(--purple)"), ("④ 在基督里", "应许 · 预表 · 主题", "var(--gold)"), ("⑤ 今日应用", "教会 · 个人 · 世界", "var(--green)")]))
    o.append(table(["文体", "辨认标志", "例子", "怎样读", "常见误读"], [[("g", a), b, c, d, e] for a, b, c, d, e in GENRE]))
    o.append(MEM('<p><span class="mm">读先知书五问</span>：“<b class="k">什么体 · 何处境 · 哪条约 · 怎指基督 · 如何活</b>”。</p>'))
    o.append(H2("th-rib", "⚖️", "约的诉讼（rîb）结构图", "var(--purple)"))
    o.append(f'<figure class="v4fig reveal">{Z.rib_svg()}<figcaption>“耶和华与他的百姓争辩”（弥6:2）：先知的控诉沿用古近东宗主条约的法律程序。</figcaption></figure>')
    o.append(table(["经文", "① 传唤证人", "② 控诉", "③ 回顾恩典", "④ 驳斥假宗教", "⑤ 判决 / 呼召"], [list(r) for r in RIB]))
    o.append(H3("th-treaty", "📜", "宗主条约 → 西奈之约 → 先知诉讼"))
    o.append(table(["条约要素", "西奈之约", "先知的用法"], [list(r) for r in TREATY]))
    o.append(COV('<p>诉讼并不是约的终点。被控告的百姓无法自辩；先知同时预告<b class="k">另一位</b>要承担判决——“他为我们的过犯受害”（赛53:5）——并立<b class="k">新约</b>（耶31:31-34）。三项联合信条称之为在基督里的“满足神的公义”（海德堡第12–18问）。</p>'))
    # ---- 主题追踪
    o.append(H2("th-dotl", "🌋", "主题追踪①：耶和华的日子", "var(--red)"))
    o.append(f'<figure class="v4fig reveal">{Z.peaks_svg()}<ol class="pk-leg"><li><b style="color:#ff9f43">近山</b>列国与被掳：722 · 586 · 539</li><li><b style="color:#f2c14e">中山</b>基督第一次来临：十字架 · 复活 · 五旬节</li><li><b style="color:#a98bff">远山</b>基督再来：审判 · 复活 · 新天新地</li></ol><figcaption>先知的远景：像远望山脉，前后几座山峰看来连成一片。近处的审判（亚述、巴比伦）预演了基督第一次来临与再来时的终极审判和拯救。</figcaption></figure>')
    rows = [[r, w, f"约 {y}" if w != "约珥" else "未定", t, ("g" if n == "拯救" else "r" if n == "审判" else "b", n)] for r, w, y, t, n in sorted(DOTL, key=lambda x: -x[2])]
    o.append(table(["经文", "先知", "主前", "那日的样子", "性质"], rows))
    o.append(H3("th-dotl-nt", "✝️", "新约里的“主的日子”"))
    o.append(tl([(a, b, "var(--purple)") for a, b in DOTL_NT]))
    o.append(XP('<p>“耶和华的日子”在新约成为“<b class="k">主（耶稣）的日子</b>”：五旬节表明末后的日子已经开始（徒2:16-21），而它的完成在基督再来（帖前5:2；彼后3:10）。比利时信条第37条以此安慰信徒：最后审判对恶人是可怕的，对义人却是盼望与安慰。</p>'))
    o.append(H2("th-rem", "🌱", "主题追踪②：余民", "var(--green)"))
    o.append(f'<figure class="v4fig reveal">{Z.remnant_svg()}<figcaption>余民的线：越收越窄，直到唯一忠心的那一位——基督；从他再向列国扩展。</figcaption></figure>')
    o.append(table(["经文", "原文要点", "余民的特征"], [list(r) for r in REM]))
    o.append(tl([(a, b, "var(--green)") for a, b in REM_NT]))
    o.append(BG('<p>多特信经第一项教义第7条：拣选是神在创立世界以前，出于纯粹的恩典，从堕落的全人类中拣选一定数目的人在基督里得救。先知书的余民主题就是这条教义在历史中的展开——并非因余民比别人好，而是出于恩典（罗11:5-6）。</p>', "🏺 改革宗读法"))
    # ---- 基督
    o.append(H2("th-nt", "🗺️", "新约引用先知书地图", "var(--blue)"))
    svg, cnt = Z.ntq_heat()
    tot = len(NTQ); isa = sum(v for (r, g), v in cnt.items() if r == "isa")
    o.append(f'<figure class="v4fig reveal">{svg}<figcaption>本站选列的 {tot} 处新约直接引用与明显暗引（非穷尽）：以赛亚书占 {isa} 处，是新约最常引用的先知书；颜色越深表示次数越多。</figcaption></figure>')
    o.append(f'<details class="v4more"><summary>展开全部 {tot} 处引用（新约 → 先知书）</summary>' + table(["新约", "先知书", "内容", "类别"], [list(r) for r in NTQ]) + '</details>')
    o.append(H2("th-preach", "✝️", "怎样从先知书传讲基督：七条路径", "var(--gold)"))
    o.append(grid([card("① 应许 → 应验", "<p>直接的弥赛亚应许：弥5:2 → 太2:6。</p>", "📜", "var(--gold)"),
                   card("② 预表 → 本体", "<p>人物、事件、制度：约拿三日（太12:40）；圣殿（约2:21）。</p>", "🪞", "var(--teal)"),
                   card("③ 救赎历史进展", "<p>从被掳到归回，到“末后的日子”（来1:1-2）。</p>", "🧭", "var(--blue)"),
                   card("④ 主题贯穿", "<p>王、牧人、仆人、荣耀、同在 → 在基督里达到高峰。</p>", "🧵", "var(--purple)"),
                   card("⑤ 圣约", "<p>西奈约的咒诅由基督担当，新约由他的血设立（路22:20）。</p>", "🔗", "var(--green)"),
                   card("⑥ 新约引用", "<p>跟着使徒的读法走（见上图）。</p>", "🗺️", "var(--orange)"),
                   card("⑦ 对比", "<p>以色列不忠 ↔ 基督完全顺服；旧约祭司 ↔ 永远的大祭司。</p>", "⚖️", "var(--red)")], 230))
    o.append(HARD('<p>改革宗的提醒：不要跳过原初处境直接“寓意化”找基督，也不要停在道德教训。<b class="k">先读懂先知对当时百姓说了什么，再沿着救赎历史走到基督</b>（路24:27、44）。</p>', "⚠️ 两种偏差"))
    o.append(quiz([("“约的诉讼”通常以什么开头？", ["传唤天地作证", "列国神谕", "圣殿异象", "家谱"], 0, "赛1:2；弥6:1-2：天地是约的见证。"),
                   ("新约最常引用的先知书是？", ["以西结书", "以赛亚书", "但以理书", "撒迦利亚书"], 1, "以赛亚书被新约引用最多。"),
                   ("阿摩司说耶和华的日子是什么？", ["光明", "黑暗没有光", "节日", "丰收"], 1, "摩5:18-20。"),
                   ("保罗在罗9:27 引用哪段讲余民？", ["赛10:22-23", "耶31:31", "结37", "珥2:28"], 0, "得救的不过是剩下的余数。"),
                   ("“义人必因信得生”出自？", ["哈2:4", "弥6:8", "摩5:24", "番3:17"], 0, "罗1:17；加3:11；来10:38 都引用。")], id="q-themes"))
    # 6. 弥赛亚预言总表
    o.append(H2("messianic", "👑", "弥赛亚预言总表", "var(--gold)"))
    o.append('<p>十七卷先知书从不同角度描绘那位将要来的救赎主（君王、仆人、祭司、牧人、人子）。下表汇集 25 条核心弥赛亚预言，所有旧约与新约经文皆可点击阅读和合本修订版：</p>')
    o.append(v6_discuss.render_messianic())
    # 7. 原文关键词表
    o.append(H2("glossary", "🔤", "原文关键词表", "var(--teal)"))
    o.append('<p>掌握这 16 个贯穿先知书的希伯来文核心神学词汇，能瞬间打通各卷书之间的圣约脉络（点击经文可弹出原文对照的修订版经文）：</p>')
    o.append(v6_discuss.render_glossary())
    o.append(v7_topics.render_topics())
    return "".join(o)
