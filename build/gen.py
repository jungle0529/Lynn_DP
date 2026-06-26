#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZIPVIEW(집뷰) DP 스타일링 제안서 생성기
- assets/ 의 공간별 렌더 JPG 를 base64 로 인라인하여 자체 완결형 proposal.html 생성
- A3 가로(420x297mm) / 미니멀 에디토리얼 포맷
- 웹폰트 CDN 미사용(시스템 폰트 스택), 외부 의존성 없음

수정법:
  - 공간 문구/컬러칩  -> 아래 STYLE_01 / STYLE_02 의 spaces 항목 편집
  - 이미지 교체        -> assets/<key>.jpg 덮어쓰기 후 재실행
  - 재생성             -> cd build && python3 gen.py
"""

import base64
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ROOT, "proposal.html")

# ---------------------------------------------------------------------------
# 컬러칩 팔레트 (라벨 -> HEX)
# ---------------------------------------------------------------------------
SW = {
    "WHITE": "#F2F3F4", "COBALT": "#1746A0", "LIME": "#B5D334",
    "NAVY": "#1E2A4A", "BLACK": "#16181C", "RED": "#D7322B",
    "YELLOW": "#F2C200", "GRAY": "#B8BCC0",
    "CREAM": "#EDE5D6", "OAK": "#A9764B", "SAGE": "#97A684",
    "TAUPE": "#8C7A66", "GOLD": "#C8A85E", "TERRACOTTA": "#C0694A",
}

# ---------------------------------------------------------------------------
# 스타일 / 공간 데이터  (공간 순서: 거실 · 안방 · 방2 · 방3 · 주방)
# ---------------------------------------------------------------------------
STYLE_01 = {
    "no": "01", "code": "69 TYPE", "tag": "VIVID POP",
    "accent": "#1746A0",
    "intro_img": "pop_intro",
    "lead": "화이트와 코발트 블루를 기본으로, 레드·라임·오렌지 포인트가 더해진 경쾌한 도심형 스타일. "
            "미니멀한 마감 위에 비비드 컬러 소품으로 리듬을 주어 젊은 감각을 표현합니다.",
    "palette": ["WHITE", "COBALT", "LIME", "RED", "YELLOW"],
    "spaces": [
        {"key": "pop_living", "kr": "거실", "en": "LIVING",
         "point": "화이트·그레이 톤 베이스에 네이비 오벌 러그를 깔고, 코발트·라임 쿠션과 오렌지 무드등으로 "
                  "경쾌한 포인트를 더한 거실. 미니멀 모듈 소파와 발코니 전망이 도심형 감각을 완성합니다.",
         "chips": ["WHITE", "COBALT", "LIME"]},
        {"key": "pop_master", "kr": "안방", "en": "MASTER BEDROOM",
         "point": "코발트 헤드보드와 블랙·화이트 스트라이프 러그로 절제된 대비를 준 안방. "
                  "네이비 침구가 차분함을 더하고 간접 조명이 호텔라이크한 무드를 만듭니다.",
         "chips": ["NAVY", "WHITE", "BLACK"]},
        {"key": "pop_room2", "kr": "방 2", "en": "BEDROOM 02",
         "point": "프라이머리 컬러를 위트있게 배치한 침실. 코발트 벽과 레드·옐로 소품이 활기를 주어 "
                  "자녀방·취미방으로 어울리는 공간입니다.",
         "chips": ["COBALT", "RED", "YELLOW"]},
        {"key": "pop_room3", "kr": "방 3", "en": "BEDROOM 03",
         "point": "화이트 베이스에 레드 아트월을 포인트로 둔 모노톤 침실. "
                  "오픈 셸프와 데스크 구성으로 드레스룸·서재 겸용에 적합합니다.",
         "chips": ["WHITE", "RED", "GRAY"]},
        {"key": "pop_kitchen", "kr": "주방", "en": "KITCHEN",
         "point": "그레이·화이트 모듈 키친에 레드 셸프를 포인트로 더한 주방. "
                  "오벌 다이닝 테이블과 라임 소품이 경쾌한 다이닝 무드를 완성합니다.",
         "chips": ["WHITE", "GRAY", "RED"]},
    ],
}

STYLE_02 = {
    "no": "02", "code": "84 TYPE", "tag": "WARM NATURE",
    "accent": "#A9764B",
    "intro_img": "nature_intro",
    "lead": "크림 톤과 오크 우드를 기본으로, 세이지·테라코타 포인트가 더해진 따뜻한 자연주의 스타일. "
            "안방은 우드 슬랫과 업홀스터리 디테일로 격을 높여 여유로운 휴식을 담았습니다.",
    "palette": ["CREAM", "OAK", "SAGE", "TERRACOTTA", "GOLD"],
    "spaces": [
        {"key": "nature_living", "kr": "거실", "en": "LIVING",
         "point": "크림 톤 벽과 오크 우드 가구로 따뜻함을 살린 거실. 라탄 질감 러그와 그린 식재가 "
                  "자연스러운 균형을 만들고, 넓은 창의 채광이 여유로운 분위기를 더합니다.",
         "chips": ["CREAM", "OAK", "SAGE"]},
        {"key": "nature_master", "kr": "안방", "en": "MASTER · LUXURY",
         "point": "오크 우드 슬랫 월과 패브릭 업홀스터리 베드로 격을 높인 안방. "
                  "브라운·베이지 레이어드 침구와 골드 포인트 조명이 차분한 휴식 공간을 완성합니다.",
         "chips": ["OAK", "TAUPE", "GOLD"]},
        {"key": "nature_room2", "kr": "방 2", "en": "BEDROOM 02",
         "point": "세이지 그린과 오크 우드를 매치한 침실. 그린 러그와 라탄 디테일이 차분한 자연 무드를 만들어 "
                  "침실·서재로 활용하기 좋습니다.",
         "chips": ["SAGE", "OAK", "CREAM"]},
        {"key": "nature_room3", "kr": "방 3", "en": "BEDROOM 03",
         "point": "테라코타·오렌지 포인트와 행잉 체어로 경쾌함을 더한 침실. "
                  "오크 데스크 구성으로 자녀방·취미방에 어울립니다.",
         "chips": ["TERRACOTTA", "OAK", "CREAM"]},
        {"key": "nature_kitchen", "kr": "주방", "en": "KITCHEN",
         "point": "오크 우드 캐비닛과 크림 톤 마감의 따뜻한 주방. "
                  "우드 다이닝 테이블과 넓은 창이 자연광 가득한 다이닝 공간을 만듭니다.",
         "chips": ["OAK", "CREAM", "SAGE"]},
    ],
}

STYLES = [STYLE_01, STYLE_02]

# ---------------------------------------------------------------------------
# 이미지 인라인
# ---------------------------------------------------------------------------
def data_uri(key):
    path = os.path.join(ASSETS, key + ".jpg")
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return "data:image/jpeg;base64," + b64


def chips_html(labels):
    items = []
    for lb in labels:
        hexv = SW.get(lb, "#CCCCCC")
        items.append(
            f'<div class="chip"><span class="sw" style="background:{hexv}"></span>'
            f'<span class="cl">{lb}</span></div>'
        )
    return '<div class="chips">' + "".join(items) + "</div>"


# ---------------------------------------------------------------------------
# 페이지 빌더
# ---------------------------------------------------------------------------
def page_cover():
    return f"""
<section class="page cover">
  <div class="cover-top">
    <span class="brand">OLIMPLANET</span>
    <span class="brand-sub">IMMERSIVE SPACE</span>
  </div>
  <div class="cover-mid">
    <div class="cover-kicker">DP STYLING PROPOSAL</div>
    <h1 class="cover-title">ZIPVIEW</h1>
    <div class="cover-line"></div>
    <div class="cover-desc">두 가지 라이프스타일 제안 · 2 STYLES &times; 5 SPACES</div>
  </div>
  <div class="cover-bottom">
    <div class="cover-styles">
      <span><b>STYLE 01</b> 69 TYPE — VIVID POP</span>
      <span><b>STYLE 02</b> 84 TYPE — WARM NATURE</span>
    </div>
    <div class="cover-date">2026</div>
  </div>
</section>"""


def page_intro():
    p_img = data_uri(STYLE_01["intro_img"])
    n_img = data_uri(STYLE_02["intro_img"])
    return f"""
<section class="page intro">
  <div class="intro-head">
    <div class="intro-kicker">INTRO</div>
    <h2 class="intro-title">DIFFERENT STORIES,<br>ONE SPACE</h2>
    <p class="intro-lead">같은 평면, 전혀 다른 두 개의 무드. 비비드한 도심형 감각의 <b>VIVID POP</b> 과
    따뜻한 자연주의의 <b>WARM NATURE</b>, 두 방향으로 집뷰(ZIPVIEW) 스타일링을 제안합니다.</p>
  </div>
  <div class="intro-grid">
    <div class="intro-card">
      <div class="intro-img" style="background-image:url('{p_img}')"></div>
      <div class="intro-meta">
        <span class="intro-no" style="color:{STYLE_01['accent']}">01</span>
        <div>
          <div class="intro-name">VIVID POP</div>
          <div class="intro-code">69 TYPE</div>
        </div>
      </div>
    </div>
    <div class="intro-card">
      <div class="intro-img" style="background-image:url('{n_img}')"></div>
      <div class="intro-meta">
        <span class="intro-no" style="color:{STYLE_02['accent']}">02</span>
        <div>
          <div class="intro-name">WARM NATURE</div>
          <div class="intro-code">84 TYPE</div>
        </div>
      </div>
    </div>
  </div>
  {footer(2, "ZIPVIEW DP STYLING PROPOSAL")}
</section>"""


def page_style_intro(style, pageno):
    img = data_uri(style["intro_img"])
    palette = chips_html(style["palette"])
    return f"""
<section class="page style-intro" style="--accent:{style['accent']}">
  <div class="si-img" style="background-image:url('{img}')"></div>
  <div class="si-overlay"></div>
  <div class="si-content">
    <div class="si-no">STYLE {style['no']}</div>
    <h2 class="si-title">{style['tag']}</h2>
    <div class="si-code">{style['code']}</div>
    <p class="si-lead">{style['lead']}</p>
    {palette}
  </div>
  {footer(pageno, f"STYLE {style['no']} — {style['tag']}", light=True)}
</section>"""


def page_space(style, sp, pageno):
    img = data_uri(sp["key"])
    return f"""
<section class="page space" style="--accent:{style['accent']}">
  <header class="sp-head">
    <div class="sp-head-l">
      <span class="sp-kr">{sp['kr']}</span>
      <span class="sp-en">{sp['en']}</span>
    </div>
    <div class="sp-head-r">
      <span class="sp-style">STYLE {style['no']} · {style['tag']}</span>
      <span class="sp-code">{style['code']}</span>
    </div>
  </header>
  <div class="sp-body">
    <div class="sp-img" style="background-image:url('{img}')"></div>
    <aside class="sp-side">
      <div class="sp-dp">
        <div class="sp-dp-label">DESIGN POINT</div>
        <p class="sp-dp-text">{sp['point']}</p>
      </div>
      <div class="sp-cm">
        <div class="sp-cm-label">COLOR &amp; MATERIAL</div>
        {chips_html(sp['chips'])}
      </div>
    </aside>
  </div>
  {footer(pageno, f"STYLE {style['no']} — {style['tag']}")}
</section>"""


def page_closing(pageno):
    return f"""
<section class="page closing">
  <div class="cl-mark">olim</div>
  <h2 class="cl-title">THANK YOU</h2>
  <div class="cl-line"></div>
  <p class="cl-desc">집뷰(ZIPVIEW) 공간을 두 가지 라이프스타일로 제안드렸습니다.<br>
  공간·타입별 디테일은 협의를 통해 조정 가능합니다.</p>
  <div class="cl-brand">OLIMPLANET · IMMERSIVE SPACE</div>
  {footer(pageno, "ZIPVIEW DP STYLING PROPOSAL", light=True)}
</section>"""


def footer(no, mid, light=False):
    cls = "footer light" if light else "footer"
    return f"""<div class="{cls}">
    <span>ZIPVIEW</span><span>{mid}</span><span>{no:02d} / {TOTAL:02d}</span>
  </div>"""


# ---------------------------------------------------------------------------
# 페이지 수 계산 (cover + intro + sum(style: 1 intro + N spaces) + closing)
# ---------------------------------------------------------------------------
TOTAL = 2 + sum(1 + len(s["spaces"]) for s in STYLES) + 1


CSS = """
:root{ --ink:#1A1C20; --mut:#8A8F98; --hair:#E4E6EA; --paper:#FFFFFF; --dark:#101216; }
*{ box-sizing:border-box; margin:0; padding:0; }
html,body{ background:#3A3D42; font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Segoe UI",sans-serif;
  color:var(--ink); -webkit-font-smoothing:antialiased; }
.page{ position:relative; width:420mm; height:297mm; background:var(--paper); margin:8mm auto; overflow:hidden;
  box-shadow:0 4px 24px rgba(0,0,0,.28); }
@media print{ html,body{ background:#fff; } .page{ margin:0; box-shadow:none; page-break-after:always; } }

/* footer */
.footer{ position:absolute; left:18mm; right:18mm; bottom:11mm; display:flex; justify-content:space-between;
  font-size:9pt; letter-spacing:.14em; color:var(--mut); text-transform:uppercase; }
.footer span:first-child{ font-weight:700; color:var(--ink); }
.footer.light{ color:rgba(255,255,255,.7); }
.footer.light span:first-child{ color:#fff; }

/* cover */
.cover{ background:var(--dark); color:#fff; display:flex; flex-direction:column; justify-content:space-between; padding:22mm; }
.cover-top{ display:flex; justify-content:space-between; align-items:baseline; font-size:10pt; letter-spacing:.22em; }
.cover-top .brand{ font-weight:700; } .cover-top .brand-sub{ color:rgba(255,255,255,.45); }
.cover-mid{ margin-top:-10mm; }
.cover-kicker{ font-size:12pt; letter-spacing:.4em; color:rgba(255,255,255,.55); margin-bottom:6mm; }
.cover-title{ font-size:120pt; font-weight:800; letter-spacing:-.02em; line-height:.95; }
.cover-line{ width:60mm; height:2px; background:#fff; margin:8mm 0 6mm; }
.cover-desc{ font-size:13pt; letter-spacing:.12em; color:rgba(255,255,255,.7); }
.cover-bottom{ display:flex; justify-content:space-between; align-items:flex-end; }
.cover-styles{ display:flex; flex-direction:column; gap:3mm; font-size:11pt; letter-spacing:.06em; color:rgba(255,255,255,.85); }
.cover-styles b{ color:#fff; margin-right:8px; letter-spacing:.1em; }
.cover-date{ font-size:14pt; letter-spacing:.3em; color:rgba(255,255,255,.5); }

/* intro */
.intro{ padding:22mm; }
.intro-kicker{ font-size:11pt; letter-spacing:.4em; color:var(--mut); }
.intro-title{ font-size:46pt; font-weight:800; line-height:1.02; margin:5mm 0 6mm; letter-spacing:-.01em; }
.intro-lead{ max-width:170mm; font-size:13pt; line-height:1.9; color:#43474E; }
.intro-lead b{ color:var(--ink); }
.intro-grid{ position:absolute; left:22mm; right:22mm; bottom:26mm; display:grid; grid-template-columns:1fr 1fr; gap:14mm; }
.intro-card .intro-img{ width:100%; height:118mm; background-size:cover; background-position:center; }
.intro-meta{ display:flex; align-items:center; gap:6mm; margin-top:6mm; }
.intro-no{ font-size:34pt; font-weight:800; line-height:1; }
.intro-name{ font-size:18pt; font-weight:700; letter-spacing:.06em; }
.intro-code{ font-size:10pt; letter-spacing:.24em; color:var(--mut); margin-top:1mm; }

/* style intro (full bleed) */
.style-intro{ color:#fff; }
.si-img{ position:absolute; inset:0; background-size:cover; background-position:center; }
.si-overlay{ position:absolute; inset:0;
  background:linear-gradient(90deg, rgba(8,10,14,.82) 0%, rgba(8,10,14,.55) 42%, rgba(8,10,14,0) 78%); }
.si-content{ position:absolute; left:24mm; top:0; bottom:0; width:175mm; display:flex; flex-direction:column; justify-content:center; }
.si-no{ font-size:13pt; letter-spacing:.4em; color:rgba(255,255,255,.7); }
.si-title{ font-size:58pt; font-weight:800; line-height:1; margin:4mm 0 3mm; letter-spacing:-.01em; }
.si-code{ display:inline-block; font-size:11pt; letter-spacing:.22em; padding:2.5mm 6mm; border:1px solid rgba(255,255,255,.55);
  border-radius:999px; align-self:flex-start; }
.si-lead{ font-size:13pt; line-height:1.95; color:rgba(255,255,255,.88); margin:8mm 0 10mm; max-width:150mm; }
.style-intro .chips .cl{ color:rgba(255,255,255,.85); }
.style-intro .chips .sw{ box-shadow:0 0 0 1px rgba(255,255,255,.25); }

/* space */
.space{ padding:18mm 18mm 0; display:flex; flex-direction:column; }
.sp-head{ display:flex; justify-content:space-between; align-items:flex-end; padding-bottom:5mm; border-bottom:1px solid var(--hair); }
.sp-head-l{ display:flex; align-items:baseline; gap:6mm; }
.sp-kr{ font-size:30pt; font-weight:800; letter-spacing:-.01em; }
.sp-en{ font-size:11pt; letter-spacing:.26em; color:var(--mut); text-transform:uppercase; }
.sp-head-r{ text-align:right; display:flex; flex-direction:column; gap:1.5mm; }
.sp-style{ font-size:9pt; letter-spacing:.16em; color:var(--mut); text-transform:uppercase; }
.sp-code{ font-size:12pt; font-weight:700; letter-spacing:.18em; color:var(--accent); }
.sp-body{ flex:1; display:grid; grid-template-columns:1fr 96mm; gap:14mm; padding:12mm 0; align-items:stretch; }
.sp-img{ background-size:cover; background-position:center; box-shadow:0 2px 18px rgba(0,0,0,.14); }
.sp-side{ display:flex; flex-direction:column; justify-content:center; }
.sp-dp-label{ font-size:10pt; letter-spacing:.3em; color:var(--accent); font-weight:700; padding-bottom:4mm;
  border-bottom:2px solid var(--accent); display:inline-block; margin-bottom:6mm; }
.sp-dp-text{ font-size:12.5pt; line-height:2.0; color:#34373D; }
.sp-cm{ margin-top:14mm; }
.sp-cm-label{ font-size:9pt; letter-spacing:.26em; color:var(--mut); margin-bottom:5mm; }

/* chips */
.chips{ display:flex; gap:9mm; flex-wrap:wrap; }
.chip{ display:flex; align-items:center; gap:3mm; }
.chip .sw{ width:11mm; height:11mm; border-radius:50%; display:inline-block; box-shadow:0 0 0 1px rgba(0,0,0,.08); }
.chip .cl{ font-size:9.5pt; letter-spacing:.12em; color:#43474E; }

/* closing */
.closing{ background:var(--dark); color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.cl-mark{ font-size:22pt; font-weight:800; letter-spacing:.04em; color:#fff; opacity:.9; }
.cl-title{ font-size:64pt; font-weight:800; letter-spacing:.02em; margin-top:8mm; }
.cl-line{ width:42mm; height:2px; background:#fff; margin:7mm 0; }
.cl-desc{ font-size:13pt; line-height:1.95; color:rgba(255,255,255,.72); }
.cl-brand{ margin-top:12mm; font-size:10pt; letter-spacing:.28em; color:rgba(255,255,255,.5); }
"""


def build():
    pages = [page_cover(), page_intro()]
    pageno = 3
    for style in STYLES:
        pages.append(page_style_intro(style, pageno)); pageno += 1
        for sp in style["spaces"]:
            pages.append(page_space(style, sp, pageno)); pageno += 1
    pages.append(page_closing(pageno))

    html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZIPVIEW · DP STYLING PROPOSAL</title>
<style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>"""

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"generated {OUT}  ({TOTAL} pages, {len(html)//1024} KB)")


if __name__ == "__main__":
    build()
