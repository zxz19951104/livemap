#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「奶油贴纸风」主题层铺到 template.html + 全部 maps/*.html（幂等，可反复跑）。

做三件事：
  1. 把 generator/cute_theme.css 注入到 </body> 前（标记包裹，重跑会整体替换）
  2. 每张图的主色（.eyebrow 的 color）写成 --lm-accent，主题层据此着色
  3. 默认底图 CARTO Voyager（现已要求 API key，会出水印）换成 OSM 标准瓦片

用法： python3 tools/apply_cute.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS = (ROOT / "generator" / "cute_theme.css").read_text(encoding="utf-8")
BEGIN, END = "<!-- LM-CUTE-THEME -->", "<!-- /LM-CUTE-THEME -->"
FONT = ('<link rel="stylesheet" media="print" onload="this.media=\'all\'" '
        'href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&family=ZCOOL+KuaiLe&display=swap">')

OLD_TILE = "https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png"
NEW_TILE = "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
OLD_ATTR = ("attribution: '© <a href=\"https://openstreetmap.org/\">OSM</a> · © <a href=\"https://carto.com/\">CARTO</a>',\n"
            "    subdomains: 'abcd', maxZoom: 19,")
NEW_ATTR = ("attribution: '© <a href=\"https://www.openstreetmap.org/copyright\">OpenStreetMap</a> 贡献者',\n"
            "    maxZoom: 19,")

files = [ROOT / "generator" / "template.html"] + sorted((ROOT / "maps").glob("*.html"))
for f in files:
    html = f.read_text(encoding="utf-8")
    m = re.search(r"\.eyebrow\s*\{[^}]*?color:\s*([^;]+);", html)
    accent = m.group(1).strip() if m else "#c2542e"
    block = f"{BEGIN}\n{FONT}\n<style id=\"lm-cute-theme\">\n:root {{ --lm-accent: {accent}; }}\n{CSS}</style>\n{END}"
    if BEGIN in html:
        html = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: block, html, flags=re.S)
        how = "更新"
    else:
        assert html.count("</body>") == 1, f"{f.name}: </body> 数量异常"
        html = html.replace("</body>", block + "\n</body>")
        how = "注入"
    tile = html.count(OLD_TILE)
    html = html.replace(OLD_TILE, NEW_TILE).replace(OLD_ATTR, NEW_ATTR)
    tile_ok = "已是 OSM" if (tile == 0 and NEW_TILE in html) else f"换瓦片×{tile}"
    f.write_text(html, encoding="utf-8")
    print(f"{f.name:34s} 主题{how}  accent={accent:12s} {tile_ok}  subdomains残留={'abcd' in html}")
