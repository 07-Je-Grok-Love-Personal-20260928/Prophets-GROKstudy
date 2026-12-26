# -*- coding: utf-8 -*-
"""v7 新增三大欧陆改革宗专题（含离线 SVG 示意图、CCI 逐字信条引文、可点经文、记忆钩与讨论题）。"""
from lib import *

def svg_true_false_prophet():
    return '''<figure class="v4fig v6fig reveal">
<svg viewBox="0 0 760 295" role="img" aria-label="真假先知三重圣经辨别流程图" style="width:100%;height:auto;display:block">
  <defs>
    <marker id="tf-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="var(--gold)"/>
    </marker>
  </defs>
  <rect x="20" y="24" width="170" height="72" rx="12" fill="var(--card-s)" stroke="var(--gold)" stroke-width="2"/>
  <text x="105" y="54" text-anchor="middle" font-size="13.5" font-weight="800" fill="var(--hd)">① 神学正统检验</text>
  <text x="105" y="76" text-anchor="middle" font-size="11.5" fill="var(--ink2)">申13:1-5 · 忠于独一真神</text>

  <line x1="190" y1="60" x2="232" y2="60" stroke="var(--gold)" stroke-width="2.2" marker-end="url(#tf-arr)"/>

  <rect x="236" y="24" width="176" height="72" rx="12" fill="var(--card-s)" stroke="var(--teal)" stroke-width="2"/>
  <text x="324" y="54" text-anchor="middle" font-size="13.5" font-weight="800" fill="var(--hd)">② 道德与悔改检验</text>
  <text x="324" y="76" text-anchor="middle" font-size="11.5" fill="var(--ink2)">耶23:14-22 · 叫人离开恶道</text>

  <line x1="412" y1="60" x2="454" y2="60" stroke="var(--gold)" stroke-width="2.2" marker-end="url(#tf-arr)"/>

  <rect x="458" y="24" width="176" height="72" rx="12" fill="var(--card-s)" stroke="var(--blue)" stroke-width="2"/>
  <text x="546" y="54" text-anchor="middle" font-size="13.5" font-weight="800" fill="var(--hd)">③ 历史应验检验</text>
  <text x="546" y="76" text-anchor="middle" font-size="11.5" fill="var(--ink2)">申18:20-22 · 耶28:9</text>

  <!-- 下方对比 -->
  <rect x="20" y="132" width="346" height="142" rx="12" fill="var(--card-s)" stroke="var(--red)" stroke-width="1.8"/>
  <text x="38" y="158" font-size="13.5" font-weight="800" fill="var(--red)">⚠️ 假先知典型特征（耶23 · 结13）</text>
  <text x="38" y="184" font-size="12" fill="var(--ink)">• 粉饰太平：“平安了，平安了！其实没有平安”（耶6:14）</text>
  <text x="38" y="208" font-size="12" fill="var(--ink)">• 未泡透的灰抹墙，迎合权贵与大众私欲（结13:10）</text>
  <text x="38" y="232" font-size="12" fill="var(--ink)">• 以个人异梦取代神已启示的圣约律法（耶23:28）</text>
  <text x="38" y="256" font-size="12" fill="var(--ink)">• 为银钱占卜、回避十字架与悔改（弥3:11）</text>

  <rect x="394" y="132" width="346" height="142" rx="12" fill="var(--card-s)" stroke="var(--green)" stroke-width="1.8"/>
  <text x="412" y="158" font-size="13.5" font-weight="800" fill="var(--green)">✅ 真先知与新约圣道权威（BC 3–7）</text>
  <text x="412" y="184" font-size="12" fill="var(--ink)">• 站在耶和华会中，忠实传讲“耶和华如此说”（耶23:22）</text>
  <text x="412" y="208" font-size="12" fill="var(--ink)">• 以神的话如火如大锤打碎硬心，呼召归回（耶23:29）</text>
  <text x="412" y="232" font-size="12" fill="var(--ink)">• 终极高峰：耶稣基督是大先知（海德堡第31问；来1:1-2）</text>
  <text x="412" y="256" font-size="12" fill="var(--ink)">• 今日检验标准：唯独完备正典圣经（比利时第7条）</text>
</svg>
<figcaption>真假先知三重检验与正典圣道权威：神迹奇事不能推翻已启示的圣经真理（申13:1-5）；今日教会以完备的圣经（《比利时信条》第3–7条）分辨一切教导。</figcaption>
</figure>'''

def svg_worship_justice():
    return '''<figure class="v4fig v6fig reveal">
<svg viewBox="0 0 760 280" role="img" aria-label="先知书敬拜、圣殿与社会公义关系图" style="width:100%;height:auto;display:block">
  <!-- 顶部根基 -->
  <rect x="190" y="16" width="380" height="58" rx="12" fill="var(--card-s)" stroke="var(--gold)" stroke-width="2.2"/>
  <text x="380" y="42" text-anchor="middle" font-size="14" font-weight="800" fill="var(--hd)">✝️ 根基：神的救赎恩典与圣约之爱</text>
  <text x="380" y="62" text-anchor="middle" font-size="11.5" fill="var(--ink2)">出20:2 · 弥6:4“我曾将你从埃及地领出来” → 律法第三功用（感恩）</text>

  <!-- 左右两翼 -->
  <line x1="300" y1="74" x2="200" y2="112" stroke="var(--blue)" stroke-width="2"/>
  <line x1="460" y1="74" x2="560" y2="112" stroke="var(--teal)" stroke-width="2"/>

  <rect x="24" y="112" width="334" height="106" rx="12" fill="var(--card-s)" stroke="var(--blue)" stroke-width="2"/>
  <text x="42" y="138" font-size="13.5" font-weight="800" fill="var(--blue)">⛪ 向上：纯正敬拜（第一法版）</text>
  <text x="42" y="162" font-size="12" fill="var(--ink)">• 拒绝把圣殿当护身符（耶7:4）与献残缺祭物（玛1:8）</text>
  <text x="42" y="184" font-size="12" fill="var(--ink)">• 赛1:11-17：神厌恶带着罪孽的严肃会</text>
  <text x="42" y="206" font-size="12" fill="var(--ink)">• 玛3:1；约4:24：在基督里以心灵和诚实敬拜</text>

  <rect x="402" y="112" width="334" height="106" rx="12" fill="var(--card-s)" stroke="var(--teal)" stroke-width="2"/>
  <text x="420" y="138" font-size="13.5" font-weight="800" fill="var(--teal)">⚖️ 向外：公义怜悯（第二法版）</text>
  <text x="420" y="162" font-size="12" fill="var(--ink)">• 摩5:24：惟愿公平如大水滚滚，公义如江河滔滔</text>
  <text x="420" y="184" font-size="12" fill="var(--ink)">• 赛58:6-7：真禁食是松开凶恶的绳、分饼给饥饿者</text>
  <text x="420" y="206" font-size="12" fill="var(--ink)">• 弥6:8：行公义、好怜悯、存谦卑的心与神同行</text>

  <!-- 底部合一 -->
  <rect x="110" y="232" width="540" height="36" rx="9" fill="var(--card-s)" stroke="var(--purple)" stroke-width="1.6"/>
  <text x="380" y="255" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--hd)">🔗 改革宗平衡：真信心唯独靠恩称义，但必借着纯正敬拜与爱人公义显明（海德堡主日34–42）</text>
</svg>
<figcaption>敬拜与公义不可割裂：先知从未废除圣殿敬拜，而是痛斥把礼仪当作纵容压迫之遮羞布的假敬虔；蒙恩之人必同时爱神（纯正敬拜）与爱邻舍（公义怜悯）。</figcaption>
</figure>'''

def svg_kingdom_eschatology():
    return '''<figure class="v4fig v6fig reveal">
<svg viewBox="0 0 760 285" role="img" aria-label="欧陆改革宗已然未然国度论与末世盼望图" style="width:100%;height:auto;display:block">
  <defs>
    <marker id="es-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="var(--purple)"/>
    </marker>
  </defs>
  <!-- 主时间轴 -->
  <line x1="36" y1="126" x2="720" y2="126" stroke="var(--purple)" stroke-width="3" marker-end="url(#es-arr)"/>

  <!-- 节点1：旧约应许 -->
  <circle cx="96" cy="126" r="10" fill="var(--orange)"/>
  <rect x="20" y="18" width="168" height="86" rx="10" fill="var(--card-s)" stroke="var(--orange)" stroke-width="1.8"/>
  <text x="104" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="var(--orange)">📜 旧约先知预表</text>
  <text x="104" y="64" text-anchor="middle" font-size="11.5" fill="var(--ink)">非人手凿石（但2:44）</text>
  <text x="104" y="82" text-anchor="middle" font-size="11.5" fill="var(--ink)">枯骨活水（结37·47）</text>
  <text x="104" y="100" text-anchor="middle" font-size="11" fill="var(--ink2)">新天新地（赛65:17）</text>

  <!-- 节点2：基督初临 -->
  <circle cx="310" cy="126" r="11" fill="var(--gold)"/>
  <rect x="210" y="18" width="204" height="86" rx="10" fill="var(--card-s)" stroke="var(--gold)" stroke-width="2.2"/>
  <text x="312" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="var(--gold)">✝️ 基督初临：国度“已然”开启</text>
  <text x="312" y="64" text-anchor="middle" font-size="11.5" fill="var(--ink)">十架代赎 · 复活升天作王（但7:13）</text>
  <text x="312" y="82" text-anchor="middle" font-size="11.5" fill="var(--ink)">五旬节圣灵浇灌 · 万民归主（珥2）</text>
  <text x="312" y="100" text-anchor="middle" font-size="11" fill="var(--ink2)">海德堡第50–51问：主今执掌王权</text>

  <!-- 节点3：基督再临 -->
  <circle cx="628" cy="126" r="11" fill="var(--teal)"/>
  <rect x="520" y="18" width="218" height="86" rx="10" fill="var(--card-s)" stroke="var(--teal)" stroke-width="2.2"/>
  <text x="629" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="var(--teal)">👑 基督再临：国度“未然”成全</text>
  <text x="629" y="64" text-anchor="middle" font-size="11.5" fill="var(--ink)">身体复活与末日公义审判（但12:2）</text>
  <text x="629" y="82" text-anchor="middle" font-size="11.5" fill="var(--ink)">新耶路撒冷 · 耶和华所在（结48:35）</text>
  <text x="629" y="100" text-anchor="middle" font-size="11" fill="var(--ink2)">比利时第37条 · 海德堡第52、57–58问</text>

  <!-- 现今教会时代括弧 -->
  <rect x="210" y="156" width="420" height="110" rx="12" fill="var(--card-s)" stroke="var(--purple)" stroke-width="1.8"/>
  <text x="420" y="182" text-anchor="middle" font-size="13.5" font-weight="800" fill="var(--purple)">⛪ 教会时代（现今的“千禧年” · 欧陆改革宗无千禧年视角）</text>
  <text x="420" y="206" text-anchor="middle" font-size="12" fill="var(--ink)">基督已借复活捆绑撒但使福音传遍万邦（启20:2-3），教会一边在基督里已尝圣灵初果，</text>
  <text x="420" y="228" text-anchor="middle" font-size="12" fill="var(--ink)">一边在逼迫与叹息中忠心传道、祈求“愿你的国降临”（海德堡第123问），</text>
  <text x="420" y="250" text-anchor="middle" font-size="12" font-weight="700" fill="var(--hd)">不臆测末日时刻表，单单抬头仰望那位曾替我们受审的审判主荣耀再来。</text>
</svg>
<figcaption>欧陆改革宗“已然—未然”（Already / Not Yet）国度末世观：先知书的荣耀应许不是搁置到遥远字面千年才启动，而是已在基督初临、复活与圣灵浇灌中真实展开，并必在祂再来时臻于完全。</figcaption>
</figure>'''

def _dq(qs, col):
    items = []
    for i, (q, ans) in enumerate(qs, 1):
        items.append(
            f'<div class="dq-item reveal" style="--c:{col}">'
            f'<p class="dq-q"><span class="dq-no">Q{i}</span>{q}</p>'
            f'<details class="dq-a"><summary>💡 展开参考解析</summary><p>{ans}</p></details></div>'
        )
    return f'<div class="dq-wrap">{"".join(items)}</div>'

def render_topics():
    o = []

    # 专题一：真假先知辨别与圣道权威
    o.append(H2("topic-false", "⚖️", "专题一：真假先知辨别与圣道权威", "var(--red)"))
    o.append('<p class="lead">先知书里最激烈的冲突之一，不是以色列人与外邦拜偶像者的冲突，而是<b class="h">真先知与同样口称“耶和华如此说”的假先知之间的生死对决</b>（耶23、28；结13）。这一主题直接奠定了改革宗“唯独圣经”的圣道权威观。</p>')
    o.append(svg_true_false_prophet())
    o.append(H3("tf-criteria", "🔎", "旧约三重检验与经典对决"))
    o.append(table(
        ["检验维度", "旧约依据", "真先知表现", "假先知破绽"],
        [
            ["神学正统", "申13:1-5", "忠于神已启示的圣约与独一真神，即便对方行奇事也不妥协", "引诱人离弃真神、歪曲神的圣洁与公义属性"],
            ["道德与悔改", "耶23:14-22；弥3:11", "站在神会中，直指罪恶，呼召百姓离开恶道回转（耶23:22）", "用“平安了，平安了”粉饰太平（耶6:14），坚固恶人的手"],
            ["历史应验", "申18:20-22；耶28:9", "耶利米预言被掳七十年与哈拿尼雅当年死亡皆按时应验（耶28:15-17）", "哈拿尼雅谎称两年内器皿归回，反在两个月后身亡"],
            ["话语来源", "耶23:28-29；结13:2-3", "宣讲神的话如火如大锤，不掺杂私意（彼后1:21）", "随从自己心意、把个人异梦当启示，用未泡透的灰抹墙（结13:10）"],
        ],
        "ms-tbl"
    ))
    o.append(H3("tf-conf", "📜", "信条对照：正典完备与基督的大先知职分"))
    o.append(cq("BC", 3, part="神吩咐他的仆人、先知与使徒将他所启示的道记录成文"))
    o.append(cq("BC", 7, part="我们相信，圣经中包含了神全部的旨意；我们也相信它对人得救所必须信的一切真理作了充分的教导。"))
    o.append(cq("HC", 31, part="因为他被父神所立，又被圣灵所膏，作我们的大先知和教师，向我们完全启示神在我们的救恩上预定的奥秘计划和旨意"))
    o.append(MEM('<p>辨别真假先知口诀 = <b class="k">“道 · 德 · 验”</b>：合乎已启示的圣道（申13）· 促成离恶归主（耶23）· 经得起神主权历史的检验（申18）；今日则以<b class="xr">基督与完备正典圣经</b>为最高试金石（来1:1-2；比利时第7条）。</p>'))
    o.append(_dq([
        ("为什么申13:1-3警告“就算那先知的奇事应验了，也不可听从他”？这对今日教会有何警醒？",
         "因为超自然经历或情绪震撼本身绝不能凌驾于神已启示的圣经真理之上。假教师常借灵验经历、成功见证或悦耳应许吸引会众，但若偏离圣经所启示的三一真神与十字架福音，就必须按申13与加1:8坚决拒绝。"),
        ("耶28章哈拿尼雅与耶利米同样引用“万军之耶和华如此说”，当时的普通百姓如何分辨谁是真的？",
         "耶利米指出两条清晰线索：① 历代真先知多奉差针对背约发出严厉警戒，而迎合人心的“平安预言”必须经由应验才能证实（耶28:8-9）；② 百姓若肯对照摩西之约（申28章）和自己当下的偶像与不义，就能看出谁在说真话、谁在哄骗他们。")
    ], "var(--red)"))

    # 专题二：先知书中的敬拜、圣殿与社会公义
    o.append(H2("topic-worship", "⛪", "专题二：先知书中的敬拜、圣殿与社会公义", "var(--teal)"))
    o.append('<p class="lead">先知书常被误读为“反对圣殿礼仪的道德主义”。恰恰相反：先知最深爱神的圣所，正因如此，他们才痛斥把敬拜当作压迫穷人遮羞布的分裂信仰，要求<b class="k">纯正敬拜与社会公义在圣约恩典中合而为一</b>。</p>')
    o.append(svg_worship_justice())
    o.append(H3("wj-texts", "📖", "五大核心经文脉络"))
    o.append(table(
        ["经文", "斥责的分裂光景", "神喜悦的真敬虔", "海德堡对照"],
        [
            ["赛1:11-17", "双手满是流血，却在院中践踏献上无数牛羊与严肃会", "洗濯自洁、止住作恶、学习行善、寻求公平、解救受欺压者", "主日34–35（敬拜的圣洁）"],
            ["赛58:3-14", "一面禁食披麻，一面欺压工人、彼此争竞", "松开凶恶的绳、分饼给饥饿者，并称安息日为可喜乐的", "主日38（安息日与怜悯）"],
            ["摩5:21-24", "伯特利盛大节期与琴瑟歌声掩盖卖穷人与弯曲审判", "惟愿公平如大水滚滚，使公义如江河滔滔", "主日42（第八诫与公义）"],
            ["弥6:6-8", "以为献千千公羊、万万油河就能换取神的宽容", "回应出埃及救赎恩典：行公义、好怜悯、存谦卑的心与神同行", "主日32（感恩善行）"],
            ["玛1:6-14；3:8-10", "把瞎眼瘸腿有病的牲畜献给大君王，又夺取当纳的十分之一", "尊万军之耶和华的名为大，在婚姻、奉献与敬拜上忠心", "主日35、38（尊神为圣）"],
        ],
        "ms-tbl"
    ))
    o.append(H3("wj-conf", "📜", "信条对照：律法第三功用与感恩生活"))
    o.append(cq("HC", 86, part="因为基督用他的宝血救赎了我们，并且藉着圣灵更新我们，使我们能重新反映出他的形像，好叫我们用全部的生命，为基督所赐的一切恩惠向神表明我们的感恩"))
    o.append(cq("HC", 111, part="我要尽自己所能增进邻舍的福祉；当按照我愿意人待我的方式去待别人；也当忠心做工，以使自己能帮助有需要的人。"))
    o.append(MEM('<p>敬拜与公义口诀 = <b class="k">“恩典为根 · 敬拜向上 · 公义向外”</b>：先蒙救赎（弥6:4）→ 以心灵诚实敬拜主（赛1；玛1）→ 在家庭、职场与弱者中活出公平怜悯（摩5:24；赛58；弥6:8）。</p>'))
    o.append(_dq([
        ("如何避免当代两种极端——“只讲社会公义淡化十架福音”与“只讲礼拜敬虔漠视邻舍苦难”？",
         "先知书与改革宗《海德堡要理问答》三部曲（知罪—救赎—感恩）提供完美平衡：救恩唯独本乎恩、因着信（绝非靠社会行动赚取），但真实蒙恩重生的心必借圣灵结出爱神与爱人的果子（比利时第24条）。脱离十架的公义沦为人本主义，脱离公义的敬拜则沦为赛1章与摩5章所斥责的假敬虔。"),
        ("赛58章为什么把“真禁食（帮扶穷人）”与“以安息日为可喜乐的”（58:13-14）紧挨在一起？",
         "因为十诫两块法版是一体的：安息日的核心是停止人的骄傲自救、单单以立约之神为乐，这恰恰释放人心去慷慨分享、不再靠压榨他人获取安全感。")
    ], "var(--teal)"))

    # 专题三：先知书的国度论与基督教末世盼望
    o.append(H2("topic-kingdom", "👑", "专题三：先知书的国度论与基督教末世盼望", "var(--purple)"))
    o.append('<p class="lead">读先知书的末世应许（但2、7；赛65–66；结37、47；亚14），欧陆改革宗既拒绝自由派把复活与再来象征化，也拒绝时代论式的末日时刻表臆测，而是紧抓新约钥匙：<b class="xr">神的国已在基督初临中“已然”展开，并必在祂荣耀再临中“未然”成全</b>。</p>')
    o.append(svg_kingdom_eschatology())
    o.append(H3("ke-compare", "🧭", "先知书末世应许的“已然”与“未然”"))
    o.append(table(
        ["先知书应许", "初临“已然”开启（教会时代）", "再临“未然”完全成全（新天新地）"],
        [
            ["但2:44；7:13-14 人子得国", "基督复活升天执掌天上地下一切权柄（太28:18；海德堡第50问）", "万国彻底臣服，基督交国与父神，神在万物之上为万物之主（林前15:24-28）"],
            ["结37；但12:2 枯骨复生与复活", "圣灵使死在过犯中的罪人属灵重生（弗2:1-6；约5:25）", "基督再来时一切在坟墓里的必听见祂的声音身体复活（约5:28-29；海德堡第57问）"],
            ["结47；亚14:8 圣殿活水江河", "五旬节圣灵浇灌教会，活水从信徒腹中流出滋润万邦（约7:38-39）", "生命水的河从神和羔羊的宝座流出，再没有咒诅与死亡（启22:1-3）"],
            ["赛65:17；66:22 新天新地", "在基督里成为新造的人，教会预尝来世的权能与平安（林后5:17）", "宇宙彻底更新洁净，神亲自与人同住，擦去一切眼泪（启21:1-5；比利时第37条）"],
        ],
        "ms-tbl"
    ))
    o.append(H3("ke-conf", "📜", "信条对照：基督作王、身体复活与末日审判"))
    o.append(cq("HC", 52, part="这使我能在诸般的忧愁和逼迫中，仰望并迫切地等候曾为我的缘故甘愿受神的审判，又除去我一切咒诅的那一位来作从天降临的审判官。"))
    o.append(cq("HC", 123, part="即求神用他的话语和圣灵来管理我们，使我们越来越顺服他；保守、兴旺他的教会；败坏魔鬼的作为，摧毁凡高抬自己、抵挡神的一切权势"))
    o.append(cq("BC", 37, part="最后，我们相信，正如圣经所说的，当主所定的那日子、那时辰来到时——那日子、那时辰无人知道，当被选的人数添满时，我们的主耶稣基督将在大荣耀和威严中，有形有体地从天降临"))
    o.append(MEM('<p>国度末世观口诀 = <b class="k">“已然掌权 · 忠心宣教 · 昂首候主”</b>：基督今天已经作王（但7:14；海德堡第50问），不是等待失败后的挽救；祂的再来对信徒不是惊恐，而是最甘甜的安慰（海德堡第52问；比利时第37条）。</p>'))
    o.append(_dq([
        ("为什么欧陆改革宗称《海德堡要理问答》第52问（基督再来审判）为“极大的安慰”，而不是恐惧的来源？",
         "因为那位即将坐上白色大宝座的审判主，正是曾在十字架上替我们承受神公义忿怒的救主耶稣基督！信靠祂的人已经因信称义，所以末日审判不是重新定罪，而是公开为受苦的教会伸冤并领我们进入永远的喜乐。"),
        ("改革宗无千禧年（Amillennialism）为何认为结40–48章与赛65章不需要在字面一千年里恢复旧约动物献祭？",
         "因为希伯来书9–10章明确宣告，旧约牛羊之血本是影儿，基督一次献上自己作永远赎罪祭后，实体既已来到，影儿就永不复返。先知书用当时以色列人最熟悉的圣殿、祭司、分地、长寿与狼羊同食意象，来描绘基督国度与新天新地无与伦比的圣洁与和平。")
    ], "var(--purple)"))

    return "".join(o)
