#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把首页 index.html 换成「奶油贴纸风」（幂等）。样式源：generator/cute_hub.css
用法： python3 tools/apply_cute_hub.py"""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
f = ROOT / "index.html"
h = f.read_text(encoding="utf-8")
css = (ROOT / "generator" / "cute_hub.css").read_text(encoding="utf-8")

def sub1(pat, rep, s, name, flags=re.S):
    out, n = re.subn(pat, lambda _: rep, s, count=1, flags=flags)
    print(f"{name:26s} 命中 {n}")
    return out

# 1) 整块样式替换 + 字体
FONT = ('<link rel="stylesheet" media="print" onload="this.media=\'all\'" '
        'href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&family=ZCOOL+KuaiLe&display=swap">\n')
h = sub1(r'(?:<link rel="stylesheet" media="print"[^>]*>\n)?<style>.*?</style>', FONT + "<style>\n" + css + "</style>", h, "样式块")

# 2) Hero：装饰 + 吉祥物 + 标题
MASCOT = '''<div class="deco cloud c1"></div><div class="deco cloud c2"></div>
    <div class="deco s s1">⭐</div><div class="deco s s2">✈️</div><div class="deco s s3">🌸</div><div class="deco s s4">🧭</div>
    <svg class="mascot" viewBox="0 -14 104 132" aria-hidden="true">
      <ellipse cx="52" cy="112" rx="24" ry="5" fill="rgba(90,64,50,.18)"/>
      <path d="M52 6 q-3 -14 -16 -12 q1 13 16 12z" fill="#a6e3c3" stroke="#5a4032" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M52 6 q3 -17 18 -15 q-1 15 -18 15z" fill="#c6efd9" stroke="#5a4032" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M52 108 C30 84 12 68 12 46 a40 40 0 0 1 80 0 C92 68 74 84 52 108Z" fill="#ffb9a3" stroke="#5a4032" stroke-width="4" stroke-linejoin="round"/>
      <path d="M24 36 q5 -13 18 -18" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".75"/>
      <circle cx="38" cy="48" r="5" fill="#5a4032"/><circle cx="66" cy="48" r="5" fill="#5a4032"/>
      <circle cx="39.6" cy="46.2" r="1.7" fill="#fff"/><circle cx="67.6" cy="46.2" r="1.7" fill="#fff"/>
      <ellipse cx="27" cy="59" rx="7" ry="4.5" fill="#ff9eb5" opacity=".85"/><ellipse cx="77" cy="59" rx="7" ry="4.5" fill="#ff9eb5" opacity=".85"/>
      <path d="M45 57 q7 8 14 0" stroke="#5a4032" stroke-width="3.2" stroke-linecap="round" fill="none"/>
    </svg>
    '''
if 'class="mascot"' not in h:
    h = sub1(r'<div class="brand-badge">', MASCOT + '<div class="brand-badge">', h, "吉祥物")
h = h.replace('<div class="brand-badge">⚡ LIVEMAP', '<div class="brand-badge">🗺️ LIVEMAP')
h = h.replace('<h1>把旅行攻略<br>变成一张能"看"的地图</h1>', '<h1>把旅行攻略<br>变成一张能<em>「看」</em>的地图</h1>')

# 3) 卖点小标签：去内联深色样式
if 'class="feat-row"' not in h:
    h = sub1(r'<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:18px;font-size:11px;">(.*?)</div>',
             '<div class="feat-row">\n      <span class="feat">🎨 手绘感地图</span><span class="feat">📸 实时图片搜索</span><span class="feat">💴 RMB 价格显示</span><span class="feat">📍 一键 Google 导航</span><span class="feat">🍜 拍照点 + 美食</span>\n    </div>', h, "卖点标签")
h = h.replace('<span style="font-size:11px; color:#888; align-self:center; margin-right:4px;">模式：</span>', '<span class="chips-label">模式</span>')
h = h.replace('<div class="gen-hint">💡 v0.2 预览版：演示生成流程（实际 AI 生成功能在 v0.2.1）</div>', '<div class="gen-hint">🐾 选好偏好，点一下就出发 · 生成约 20–60 秒</div>')

# 4) 空卡片
h = sub1(r'<div class="map-card" style="opacity:0\.4;[^"]*">\s*<div class="preview" style="background:transparent;">\s*<div class="preview-emoji" style="opacity:0\.3;">➕</div>',
         '<div class="map-card empty-card">\n      <div class="preview">\n        <div class="preview-emoji">🧳</div>', h, "空卡片") if 'class="map-card empty-card"' not in h else h
h = h.replace('<div class="card-title" style="color:#6a7a8a;">输入目的地生成</div>', '<div class="card-title">下一站去哪儿？</div>')
h = h.replace('<div style="margin-top:14px; font-size:11px; color:#5a6a7a;">↑ 用上方输入框创建</div>', '<div style="margin-top:12px; font-size:12px; font-weight:700; color:#8a6f5e;">↑ 在上面输入目的地</div>')
h = h.replace('<a href="PRD_LiveMap.md" style="color:#6a7a8a;">PRD</a>', '<a href="PRD_LiveMap.md">PRD</a>')

# 5) 弹窗 / 脚本里的深色主题内联色 → 可可棕系
body_start = h.index("<body")
head, body = h[:body_start], h[body_start:]
for a, b in [("color:#f4c065", "color:#e8623f"), ("color:#8a9aaa", "color:#8a6f5e"), ("color:#6a7a8a", "color:#8a6f5e"),
             ("color:#b8c4d4", "color:#8a6f5e"), ("background:rgba(0,0,0,0.3)", "background:#fff3c9")]:
    n = body.count(a); body = body.replace(a, b)
    print(f"内联色 {a:28s} ×{n}")
h = head + body

# 6) 卡片封面：优先用本项目 AI 明信片缩略图，失败再回退 Wikipedia 风景图
COVER_JS = '''
  // ===== 卡片封面：AI 明信片缩略图（assets/postcards/thumb/<name>.jpg），没有再回退 Wikipedia =====
  function applyPostcardCovers() {
    document.querySelectorAll('a.map-card[href*="maps/"]').forEach(card => {
      const pv = card.querySelector('.preview');
      if (!pv || pv.dataset.cover) return;
      pv.dataset.cover = '1';
      const name = card.getAttribute('href').split('/').pop().replace('.html', '');
      const img = new Image();
      img.onload = () => {
        pv.style.backgroundImage = `url("${img.src}")`;
        pv.style.backgroundSize = 'cover';
        pv.style.backgroundPosition = 'center 38%';
        pv.classList.add('has-cover');
        const emoji = pv.querySelector('.preview-emoji');
        if (emoji) emoji.style.display = 'none';
      };
      img.onerror = () => { if (pv.dataset.q) loadCardScenery(); };
      img.src = `assets/postcards/thumb/${name}.jpg`;
    });
  }
  applyPostcardCovers();
'''
if "function applyPostcardCovers" not in h:
    h = sub1(r"  function loadCardScenery\(\) \{", COVER_JS + "  function loadCardScenery() {", h, "封面脚本")
    h = h.replace("loadCardScenery();  // 懒加载每张卡片的目的地风景图", "applyPostcardCovers();  // 明信片封面（失败回退 Wikipedia 风景图）")
h = h.replace("<span style=\"padding:2px 6px;background:rgba(255,212,72,0.95);color:#1a1410;font-size:9px;border-radius:4px;font-weight:800;\">🤖 AI</span>",
              "<span>🤖 AI</span>")
f.write_text(h, encoding="utf-8")
print("✅ index.html 已更新")
