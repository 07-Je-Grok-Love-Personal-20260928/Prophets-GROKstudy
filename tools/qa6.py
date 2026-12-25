# -*- coding: utf-8 -*-
"""v6 全量 Playwright QA：7 宽度 × 17 页 + v6 全项专项校验 + 5 张代表性截图。"""
import os, sys, threading, functools, http.server, socketserver, json, math
from playwright.sync_api import sync_playwright

DOCS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PAGES = ["index", "bible", "history", "atlas", "themes", "isaiah", "jeremiah", "ezekiel", "daniel",
         "minor1", "minor2", "minor3", "confessions", "creeds", "compare", "memory", "sources"]
WIDTHS = [360, 390, 768, 820, 1280, 1440, 1920]

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DOCS)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw): super().__init__(*a, directory=DOCS, **kw)
        def log_message(self, *a): pass
    s = socketserver.TCPServer(("127.0.0.1", 0), Quiet)
    port = s.server_address[1]
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    return s, port

def rel_lum(rgb):
    def c(v):
        v /= 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * c(rgb[0]) + 0.7152 * c(rgb[1]) + 0.0722 * c(rgb[2])

def contrast(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)

def parse_rgb(s):
    import re
    m = re.findall(r"[\d.]+", s)
    return [float(m[0]), float(m[1]), float(m[2])] if len(m) >= 3 else [0, 0, 0]

def main():
    srv, port = serve()
    base = f"http://127.0.0.1:{port}"
    errs = []
    stats = {}

    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = br.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        js_errs = []
        pg.on("pageerror", lambda e: js_errs.append(f"pageerror: {e}"))
        pg.on("console", lambda m: js_errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)

        # 1. 7 widths x 17 pages overflow, JS errors, backdrop-filter, broken internal links, phone gutters
        overflow_fails = []
        gutter_fails = []
        bf_fails = []
        broken_links = []
        all_ids_by_page = {}

        # First pass at 1280 to collect IDs & check links & backdrop-filter
        for slug in PAGES:
            pg.goto(f"{base}/{slug}.html", wait_until="networkidle")
            ids = set(pg.evaluate("() => Array.from(document.querySelectorAll('[id]')).map(e=>e.id)"))
            all_ids_by_page[slug + ".html"] = ids
            bf = pg.evaluate("""() => {
              let n=0;
              for(const el of document.querySelectorAll('*')){
                const s=getComputedStyle(el);
                if((s.backdropFilter && s.backdropFilter!=='none') || (s.webkitBackdropFilter && s.webkitBackdropFilter!=='none')) n++;
              }
              return n;
            }""")
            if bf: bf_fails.append((slug, bf))

        for slug in PAGES:
            pg.goto(f"{base}/{slug}.html", wait_until="networkidle")
            links = pg.evaluate("() => Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href'))")
            for hr in links:
                if not hr or hr.startswith(("http://", "https://", "mailto:", "javascript:", "data:")): continue
                if hr.startswith("#"):
                    if hr[1:] and hr[1:] not in all_ids_by_page[slug + ".html"]:
                        broken_links.append((slug, hr))
                else:
                    parts = hr.split("#")
                    fn = parts[0]
                    if fn not in all_ids_by_page:
                        if not os.path.exists(os.path.join(DOCS, fn)):
                            broken_links.append((slug, hr))
                    elif len(parts) > 1 and parts[1] and parts[1] not in all_ids_by_page[fn]:
                        broken_links.append((slug, hr))

        # Check all 7 widths x 17 pages for overflow & phone gutters
        for w in WIDTHS:
            h = 844 if w <= 420 else 900
            pg.set_viewport_size({"width": w, "height": h})
            for slug in PAGES:
                pg.goto(f"{base}/{slug}.html", wait_until="domcontentloaded")
                pg.wait_for_timeout(40)
                ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov > 1:
                    overflow_fails.append((w, slug, ov))
                if w in (360, 390):
                    gt = pg.evaluate("""() => {
                      const m = document.querySelector('main');
                      const hr = document.querySelector('.hero');
                      const vw = document.documentElement.clientWidth;
                      const mr = m ? m.getBoundingClientRect() : null;
                      const hrr = hr ? hr.getBoundingClientRect() : null;
                      const mPadL = m ? parseFloat(getComputedStyle(m).paddingLeft) : 0;
                      const hrPadL = hr ? parseFloat(getComputedStyle(hr).paddingLeft) : 0;
                      return {leftInset: Math.round((hrr ? hrr.left : 0) + hrPadL), rightInset: Math.round(vw - (hrr ? hrr.right : vw) + hrPadL), mainPad: mPadL};
                    }""")
                    if gt["leftInset"] > 12 or gt["rightInset"] > 12:
                        gutter_fails.append((w, slug, gt))

        # 2. Verify all 165+ td.vrc cells are clickable & zero unclickable td.vr remain
        pg.set_viewport_size({"width": 1280, "height": 900})
        td_vr_left = 0
        td_vrc_total = 0
        td_vrc_with_vr = 0
        for slug in PAGES:
            pg.goto(f"{base}/{slug}.html", wait_until="domcontentloaded")
            res = pg.evaluate("""() => ({
              tdvr: document.querySelectorAll('td.vr').length,
              vrc: document.querySelectorAll('td.vrc').length,
              vrcOk: Array.from(document.querySelectorAll('td.vrc')).filter(td=>td.querySelector('.vr[data-r]')).length
            })""")
            td_vr_left += res["tdvr"]
            td_vrc_total += res["vrc"]
            td_vrc_with_vr += res["vrcOk"]

        # 3. Verify 17 index book cards have clickable key verses that open popover without navigating
        pg.goto(f"{base}/index.html", wait_until="networkidle")
        idx_kv = pg.evaluate("() => document.querySelectorAll('.card.bk .bk-kv .vr[data-r]').length")
        pg.locator(".card.bk .bk-kv .vr[data-r]").first.click()
        pg.wait_for_selector("#vpop:not([hidden])")
        pg.wait_for_timeout(150)
        idx_pop_ok = pg.evaluate("() => location.pathname.endsWith('index.html') && document.querySelector('#vpop .vpbd').textContent.length > 10")

        # 4. Verify the 7 previously empty chapter popovers (ISA 27,53,62,64; JER 41; EZK 18; NAM 3) + jump-to-chapter link
        seven_checks = [
            ("isaiah", "ISA.27.0", "ch-isa-27"),
            ("isaiah", "ISA.53.0", "ch-isa-53"),
            ("isaiah", "ISA.62.0", "ch-isa-62"),
            ("isaiah", "ISA.64.0", "ch-isa-64"),
            ("jeremiah", "JER.41.0", "ch-jer-41"),
            ("ezekiel", "EZK.18.0", "ch-eze-18"),
            ("minor2", "NAM.3.0", "ch-nahum-3"),
        ]
        seven_fails = []
        jump_ok = False
        for slug, ref, chid in seven_checks:
            pg.goto(f"{base}/{slug}.html", wait_until="networkidle")
            pg.locator(f'.mmx .mt[data-r="{ref}"]').first.click()
            pg.wait_for_selector("#vpop:not([hidden])")
            pg.wait_for_timeout(200)
            info = pg.evaluate("""() => ({
              txt: document.querySelector('#vpop .vpbd').textContent,
              jump: document.querySelector('#vpop .vpj') ? document.querySelector('#vpop .vpj').getAttribute('href') : '',
              jumpHidden: document.querySelector('#vpop .vpj') ? document.querySelector('#vpop .vpj').hidden : true
            })""")
            if "本章无段落标题" in info["txt"] or len(info["txt"].strip()) < 25 or info["jumpHidden"] or info["jump"] != f"#{chid}":
                seven_fails.append((slug, ref, info))
            if ref == "ISA.53.0":
                # Take screenshot of Isa 53 popover!
                pg.screenshot(path="/workspace/v6_shot_isa53_popover.png")
                pg.locator("#vpop .vpj").click()
                pg.wait_for_timeout(250)
                jump_ok = pg.evaluate(f"() => {{ const el=document.getElementById('{chid}'); const d=el && el.closest('details'); return !!(el && d && d.open); }}")

        # 5. Verify 250 chapter guides & 68 discussion Qs
        ch_count = 0
        dq_count = 0
        for slug in ["isaiah", "jeremiah", "ezekiel", "daniel", "minor1", "minor2", "minor3"]:
            pg.goto(f"{base}/{slug}.html", wait_until="domcontentloaded")
            ch_count += pg.evaluate("() => document.querySelectorAll('.ch-item').length")
            dq_count += pg.evaluate("() => document.querySelectorAll('.dq-item').length")

        # 6. Verify site-wide search modal
        pg.goto(f"{base}/index.html", wait_until="networkidle")
        pg.locator("#sbtn").click()
        pg.wait_for_selector("#smod:not([hidden])")
        pg.fill("#sinp", "受苦仆人")
        pg.wait_for_timeout(200)
        sr1 = pg.evaluate("() => document.querySelectorAll('#sres .sr-i').length")
        pg.fill("#sinp", "hesed")
        pg.wait_for_timeout(150)
        sr2 = pg.evaluate("() => document.querySelectorAll('#sres .sr-i').length")
        pg.locator("#scls").click()

        # 7. Verify 5-mode memory maps fit one screen at 390x844 + ticks in 关键词谱
        pg.set_viewport_size({"width": 390, "height": 844})
        mmx_one_screen = []
        for slug in ["isaiah", "jeremiah", "ezekiel", "daniel", "minor1", "minor2", "minor3", "index"]:
            pg.goto(f"{base}/{slug}.html", wait_until="networkidle")
            mh = pg.evaluate("() => { const m=document.querySelector('.mmx'); return m ? Math.round(m.getBoundingClientRect().height) : 0; }")
            mmx_one_screen.append((slug, mh))
        pg.goto(f"{base}/isaiah.html", wait_until="networkidle")
        pg.locator('.mmx .mmx-tab[data-p="heat"]').first.click()
        pg.wait_for_timeout(150)
        has_ticks = pg.evaluate("() => document.querySelectorAll('.mmx-ticks i').length")

        # 8. Verify parchment theme card title contrast >= 4.5:1
        pg.set_viewport_size({"width": 1280, "height": 900})
        pg.goto(f"{base}/themes.html", wait_until="networkidle")
        pg.evaluate("() => document.documentElement.setAttribute('data-theme','paper')")
        pg.wait_for_timeout(100)
        min_contrast = pg.evaluate("""() => {
          const s = getComputedStyle(document.documentElement);
          const bg = s.getPropertyValue('--bg').trim();
          const cols = ['--gold','--red','--green','--blue','--purple','--teal','--pink','--orange','--mut','--hd'];
          const d = document.createElement('div'); document.body.appendChild(d);
          d.style.backgroundColor = bg;
          const bgr = getComputedStyle(d).backgroundColor;
          const out = {};
          for(const k of cols){ d.style.color = 'var('+k+')'; out[k] = getComputedStyle(d).color; }
          d.remove();
          return {bg: bgr, cols: out};
        }""")
        bg_rgb = parse_rgb(min_contrast["bg"])
        contrasts = {k: round(contrast(parse_rgb(v), bg_rgb), 2) for k, v in min_contrast["cols"].items()}
        min_c = min(contrasts.values())

        # 9. Verify mobile mindmap & timeline on bible.html at 390px + screenshots
        pg.set_viewport_size({"width": 390, "height": 844})
        pg.goto(f"{base}/bible.html", wait_until="networkidle")
        mob_viz = pg.evaluate("""() => ({
          mindSvgVis: getComputedStyle(document.querySelector('.mind-svg')).display !== 'none',
          mindMobVis: getComputedStyle(document.querySelector('.mind-mob')).display !== 'none',
          eraSvgVis: getComputedStyle(document.querySelector('.era-svg')).display !== 'none',
          eraMobVis: getComputedStyle(document.querySelector('.era-mob')).display !== 'none',
          mindFont: parseFloat(getComputedStyle(document.querySelector('.mind-mob .mm-b ul')).fontSize)
        })""")
        pg.locator(".mind-mob").first.scroll_into_view_if_needed()
        pg.wait_for_timeout(150)
        pg.screenshot(path="/workspace/v6_shot_phone_mindmap.png")

        # Screenshot: Phone 390 confession index stacked cards
        pg.goto(f"{base}/confessions.html", wait_until="networkidle")
        pg.locator("table.pt-tbl").first.scroll_into_view_if_needed()
        pg.wait_for_timeout(150)
        pg.screenshot(path="/workspace/v6_shot_phone_confidx.png")

        # Screenshot: Phone 390 full-width + expanded 逐章导读 on isaiah.html
        pg.goto(f"{base}/isaiah.html", wait_until="networkidle")
        pg.evaluate("() => { const d=document.getElementById('isa-chguide'); if(d) d.open=true; }")
        pg.locator("#ch-isa-53").scroll_into_view_if_needed()
        pg.wait_for_timeout(150)
        pg.screenshot(path="/workspace/v6_shot_phone_chguide.png")

        # Screenshot: Desktop themes.html Messianic table + Hebrew glossary
        pg.set_viewport_size({"width": 1280, "height": 900})
        pg.goto(f"{base}/themes.html", wait_until="networkidle")
        pg.locator("#glossary").scroll_into_view_if_needed()
        pg.wait_for_timeout(150)
        pg.screenshot(path="/workspace/v6_shot_themes_v6.png")

        br.close()
    srv.shutdown()

    report = {
        "overflow_fails": overflow_fails,
        "gutter_fails": gutter_fails,
        "backdrop_filter_fails": bf_fails,
        "broken_links": broken_links,
        "js_errors": js_errs,
        "td_vr_left": td_vr_left,
        "td_vrc_total": td_vrc_total,
        "td_vrc_clickable": td_vrc_with_vr,
        "index_card_kv_clickable": idx_kv,
        "index_kv_popover_ok": idx_pop_ok,
        "seven_empty_popovers_fails": seven_fails,
        "isa53_jump_to_chapter_ok": jump_ok,
        "chapter_guides_count": ch_count,
        "discussion_qs_count": dq_count,
        "search_hits_servant": sr1,
        "search_hits_hesed": sr2,
        "mmx_heights_390": mmx_one_screen,
        "heat_ticks_isaiah": has_ticks,
        "paper_min_contrast": min_c,
        "paper_contrasts": contrasts,
        "mobile_mindmap_era": mob_viz,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    failed = bool(overflow_fails or gutter_fails or bf_fails or broken_links or js_errs or td_vr_left
                  or td_vrc_total != td_vrc_with_vr or idx_kv != 17 or not idx_pop_ok
                  or seven_fails or not jump_ok or ch_count != 250 or dq_count != 68
                  or sr1 == 0 or sr2 == 0 or min_c < 4.5 or mob_viz["mindSvgVis"] or not mob_viz["mindMobVis"])
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
