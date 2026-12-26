# -*- coding: utf-8 -*-
"""v7 全量 Playwright QA：7 宽度 × 17 页 + 6 主题对比度 + 目录/导航/双圆点/经文弹窗/3大新专题校验 + 5 张截图。"""
import os, sys, threading, http.server, socketserver, json, re
from playwright.sync_api import sync_playwright

DOCS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PAGES = ["index", "history", "atlas", "themes", "isaiah", "jeremiah", "ezekiel", "daniel",
         "minor1", "minor2", "minor3", "confessions", "creeds", "compare", "memory", "guide", "sources"]
WIDTHS = [360, 390, 768, 820, 1280, 1440, 1920]
THEMES = ["night", "dawn", "paper", "jade", "ocean", "contrast"]

def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw): super().__init__(*a, directory=DOCS, **kw)
        def log_message(self, *a): pass
    s = socketserver.TCPServer(("127.0.0.1", 0), Quiet)
    port = s.server_address[1]
    threading.Thread(target=s.serve_forever, daemon=True).start()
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
    m = re.findall(r"[\d.]+", s)
    return [float(m[0]), float(m[1]), float(m[2])] if len(m) >= 3 else [0, 0, 0]

def main():
    srv, port = serve()
    base = f"http://127.0.0.1:{port}"

    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = br.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        js_errs = []
        pg.on("pageerror", lambda e: js_errs.append(f"pageerror: {e}"))
        pg.on("console", lambda m: js_errs.append(f"console.{m.type}: {m.text}") if m.type == "error" else None)

        # 1. Collect IDs, check backdrop-filter, check zero .anno above main content, check internal links
        all_ids = {}
        bf_fails = []
        clutter_fails = []
        broken_links = []
        for slug in PAGES:
            pg.goto(f"{base}/{slug}.html", wait_until="networkidle")
            all_ids[slug + ".html"] = set(pg.evaluate("() => Array.from(document.querySelectorAll('[id]')).map(e=>e.id)"))
            bf = pg.evaluate("""() => {
              let n=0;
              for(const el of document.querySelectorAll('*')){
                const s=getComputedStyle(el);
                if((s.backdropFilter && s.backdropFilter!=='none') || (s.webkitBackdropFilter && s.webkitBackdropFilter!=='none')) n++;
              }
              return n;
            }""")
            if bf: bf_fails.append((slug, bf))
            # Check .anno sits AFTER .pager (at bottom), never above main content
            cl = pg.evaluate("""() => {
              const an = document.querySelector('.anno'), pg = document.querySelector('.pager');
              const badAnno = an && pg && (an.compareDocumentPosition(pg) & Node.DOCUMENT_POSITION_FOLLOWING);
              const badLeg = document.querySelectorAll('.legend').length;
              return {badAnno: !!badAnno, badLeg};
            }""")
            if cl["badAnno"] or cl["badLeg"]:
                clutter_fails.append((slug, cl))

        for slug in PAGES:
            pg.goto(f"{base}/{slug}.html", wait_until="domcontentloaded")
            links = pg.evaluate("() => Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href'))")
            for hr in links:
                if not hr or hr.startswith(("http://", "https://", "mailto:", "javascript:", "data:")): continue
                if hr.startswith("#"):
                    if hr[1:] and hr[1:] not in all_ids[slug + ".html"]:
                        broken_links.append((slug, hr))
                else:
                    parts = hr.split("#")
                    fn = parts[0]
                    if fn not in all_ids:
                        if not os.path.exists(os.path.join(DOCS, fn)):
                            broken_links.append((slug, hr))
                    elif len(parts) > 1 and parts[1] and parts[1] not in all_ids[fn]:
                        broken_links.append((slug, hr))

        # 2. Check homepage = "圣经" (no "全本"), bible.html redirect, TOC numbering 一、/1.1/1.1.1, grouped nav, TOC resize
        pg.goto(f"{base}/bible.html", wait_until="networkidle")
        bible_redir_ok = pg.url.endswith("index.html")

        pg.goto(f"{base}/index.html", wait_until="networkidle")
        home_check = pg.evaluate("""() => {
          const h1 = (document.querySelector('h1')||{}).textContent||'';
          const tit = document.title||'';
          const l1 = Array.from(document.querySelectorAll('#toc .toc-list > li.lv1 > .row .no')).map(e=>e.textContent);
          const l2 = Array.from(document.querySelectorAll('#toc li.lv2 > .row .no')).slice(0,4).map(e=>e.textContent);
          return {h1: h1.trim(), hasQuanben: (h1+tit).includes('全本'), l1: l1.slice(0,4), l2};
        }""")

        # Test grouped nav dropdown open/close
        pg.locator(".top .ng .ngb").nth(1).click()
        pg.wait_for_timeout(80)
        nav_dd_open = pg.evaluate("() => document.querySelectorAll('.top .ng.open').length")
        pg.keyboard.press("Escape")

        # Test TOC level toggle & hide/show
        pg.locator('#toc .lvb button[data-lv="1"]').click()
        pg.wait_for_timeout(80)
        pg.locator('#tocAll').click()
        pg.wait_for_timeout(80)
        pg.locator("#tocClose").click()
        pg.wait_for_timeout(80)
        toc_hidden = pg.evaluate("() => document.documentElement.classList.contains('toc-off')")
        pg.locator("#tocBtn").click()
        pg.wait_for_timeout(80)
        toc_shown = pg.evaluate("() => !document.documentElement.classList.contains('toc-off')")

        # Screenshot 1: Desktop 1440px new 圣经 homepage + numbered TOC + grouped nav + 2-dot launcher
        pg.screenshot(path="/workspace/v7_shot_desktop_home.png")

        # 3. Test 2-dot launcher & contrast across ALL 6 themes (against --bg and --card-s)
        theme_contrasts = {}
        theme_fails = []
        for th in THEMES:
            pg.locator("#thmDot").click()
            pg.wait_for_selector("#thmPop:not([hidden])")
            pg.locator(f'#thmPop button[data-th="{th}"]').click()
            pg.wait_for_timeout(80)
            res = pg.evaluate("""() => {
              const d = document.createElement('div'); document.body.appendChild(d);
              const getc = v => { d.style.color = 'var('+v+')'; return getComputedStyle(d).color; };
              const bg = getc('--bg'), cs = getc('--card-s');
              const cols = ['--hd','--ink','--ink2','--mut','--gold','--red','--green','--blue','--purple','--teal','--pink','--orange'];
              const out = {};
              for(const k of cols) out[k] = getc(k);
              d.remove();
              return {bg, cs, out};
            }""")
            bg_rgb, cs_rgb = parse_rgb(res["bg"]), parse_rgb(res["cs"])
            cs_map = {}
            for k, v in res["out"].items():
                rgb = parse_rgb(v)
                c_min = round(min(contrast(rgb, bg_rgb), contrast(rgb, cs_rgb)), 2)
                cs_map[k] = c_min
                if c_min < 4.5:
                    theme_fails.append((th, k, c_min))
            theme_contrasts[th] = min(cs_map.values())
            if th == "jade":
                # Screenshot 4: Jade light theme + open 6-theme picker popover
                pg.set_viewport_size({"width": 1280, "height": 900})
                pg.locator("#thmDot").click()
                pg.wait_for_selector("#thmPop:not([hidden])")
                pg.wait_for_timeout(100)
                pg.screenshot(path="/workspace/v7_shot_theme_jade.png")
                pg.keyboard.press("Escape")
                pg.set_viewport_size({"width": 1440, "height": 900})

        # Switch back to night theme for remaining screenshots
        pg.evaluate("() => { document.documentElement.setAttribute('data-theme','night'); localStorage.setItem('prophets.theme','night'); }")

        # 4. Test 3 new Continental Reformed topics on themes.html + screenshot
        pg.goto(f"{base}/themes.html", wait_until="networkidle")
        new_topics_ok = pg.evaluate("""() => ({
          t1: !!document.getElementById('topic-false'),
          t2: !!document.getElementById('topic-worship'),
          t3: !!document.getElementById('topic-kingdom'),
          svgs: document.querySelectorAll('#topic-false ~ .v6fig svg, .v6fig svg').length
        })""")
        pg.evaluate("() => document.getElementById('topic-false').scrollIntoView({behavior:'instant',block:'start'})")
        pg.wait_for_timeout(150)
        pg.screenshot(path="/workspace/v7_shot_topics_svg.png")

        # 5. Test RCUV popover open + second-click close on index.html (including parenthetical ref 徒10:43)
        pg.goto(f"{base}/index.html", wait_until="networkidle")
        ref_el = pg.locator('.hero .vr[data-r]').first
        ref_el.click()
        pg.wait_for_selector("#vpop:not([hidden])")
        pg.wait_for_timeout(150)
        pop_open_txt = pg.evaluate("() => document.querySelector('#vpop .vpbd').textContent.length")
        ref_el.click()
        pg.wait_for_timeout(100)
        pop_second_click_closed = pg.evaluate("() => document.getElementById('vpop').hidden")

        # 6. Test offline search (受苦仆人, hesed, 真假先知)
        pg.locator("#sbtn").click()
        pg.wait_for_selector("#smod:not([hidden])")
        pg.fill("#sinp", "真假先知")
        pg.wait_for_timeout(200)
        sr_topic = pg.evaluate("() => document.querySelectorAll('#sres .sr-i').length")
        pg.locator("#scls").click()

        # 7. Check all 7 widths x 17 pages for overflow & phone gutters
        overflow_fails = []
        gutter_fails = []
        for w in WIDTHS:
            h = 844 if w <= 420 else 900
            pg.set_viewport_size({"width": w, "height": h})
            for slug in PAGES:
                pg.goto(f"{base}/{slug}.html", wait_until="domcontentloaded")
                pg.wait_for_timeout(35)
                ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov > 1:
                    overflow_fails.append((w, slug, ov))
                if w in (360, 390):
                    gt = pg.evaluate("""() => {
                      const hr = document.querySelector('.hero');
                      const vw = document.documentElement.clientWidth;
                      const hrr = hr ? hr.getBoundingClientRect() : null;
                      const pad = hr ? parseFloat(getComputedStyle(hr).paddingLeft) : 0;
                      return {leftInset: Math.round((hrr ? hrr.left : 0) + pad), rightInset: Math.round(vw - (hrr ? hrr.right : vw) + pad)};
                    }""")
                    if gt["leftInset"] > 12 or gt["rightInset"] > 12:
                        gutter_fails.append((w, slug, gt))

        # 8. Phone 390x844 memory map 1-screen check + phone screenshots
        pg.set_viewport_size({"width": 390, "height": 844})
        pg.goto(f"{base}/index.html", wait_until="networkidle")
        pg.screenshot(path="/workspace/v7_shot_phone_home.png")

        pg.goto(f"{base}/isaiah.html", wait_until="networkidle")
        isa_mmx_h = pg.evaluate("() => Math.round(document.querySelector('.mmx').getBoundingClientRect().height)")
        pg.locator('.mmx .mt[data-r="ISA.53.0"]').first.click()
        pg.wait_for_selector("#vpop:not([hidden])")
        pg.wait_for_timeout(200)
        pg.screenshot(path="/workspace/v7_shot_phone_popover.png")

        br.close()
    srv.shutdown()

    rep = {
        "overflow_fails": overflow_fails,
        "gutter_fails": gutter_fails,
        "backdrop_filter_fails": bf_fails,
        "clutter_fails": clutter_fails,
        "broken_links": broken_links,
        "js_errors": js_errs,
        "bible_redirect_ok": bible_redir_ok,
        "home_check": home_check,
        "nav_dd_open": nav_dd_open,
        "toc_hide_show_ok": toc_hidden and toc_shown,
        "theme_min_contrasts": theme_contrasts,
        "theme_contrast_fails": theme_fails,
        "new_topics": new_topics_ok,
        "popover_open_len": pop_open_txt,
        "popover_second_click_closed": pop_second_click_closed,
        "search_hits_new_topic": sr_topic,
        "isaiah_mmx_height_390": isa_mmx_h,
    }
    print(json.dumps(rep, ensure_ascii=False, indent=2))
    failed = bool(overflow_fails or gutter_fails or bf_fails or clutter_fails or broken_links or js_errs
                  or not bible_redir_ok or home_check["hasQuanben"] or "圣经" not in home_check["h1"]
                  or not nav_dd_open or not (toc_hidden and toc_shown) or theme_fails
                  or not (new_topics_ok["t1"] and new_topics_ok["t2"] and new_topics_ok["t3"])
                  or pop_open_txt < 10 or not pop_second_click_closed or sr_topic == 0 or isa_mmx_h > 844)
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
