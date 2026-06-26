#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZIPVIEW(집뷰) DP 스타일링 제안서 생성기
- assets/ 의 공간별 렌더 JPG 를 base64 로 인라인하여 자체 완결형 proposal.html 생성
- A3 가로(420x297mm) / 세리프 디스플레이 에디토리얼 포맷
- 웹폰트 CDN 미사용(시스템 폰트 스택: 세리프=Georgia/Times, 본문=시스템 산세리프), 외부 의존성 없음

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
    "WHITE": "#F2F3F4", "COBALT": "#1746A0", "LIME": "#8DC63F",
    "NAVY": "#1E2A4A", "BLACK": "#16181C", "RED": "#E1342B",
    "YELLOW": "#F2C200", "GRAY": "#B8BCC0",
    "CREAM": "#EDE5D6", "OAK": "#A9764B", "SAGE": "#97A684",
    "TAUPE": "#8C7A66", "GOLD": "#C8A85E", "TERRACOTTA": "#C0694A",
}

# ---------------------------------------------------------------------------
# 스타일 / 공간 데이터  (공간 순서: 거실 · 방1·안방 · 방2 · 방3 · 주방)
# ---------------------------------------------------------------------------
STYLE_01 = {
    "no": "01", "code": "69 TYPE", "tag": "VIVID POP",
    "accent": "#1746A0",
    "intro_img": "pop_intro",
    "tagline": "Vivid & Playful",
    "quote": "화이트 톤 위 네이비와 코발트 — LED 라인 조명과 컬러 포인트로 완성하는 감각적인 도심형 거실",
    "general": "화이트 + 코발트 블루 · 프라이머리 포인트",
    "base": "보유 TYPE B (POP) 기반",
    "bar": ["COBALT", "LIME", "RED"],
    "spaces": [
        {"key": "pop_living", "kr": "거실", "en": "LIVING",
         "point": "화이트·그레이 톤 베이스에 네이비 오벌 러그를 깔고, 코발트·라임 쿠션과 오렌지 무드등으로 "
                  "경쾌한 포인트를 더한 거실. 천장 LED 라인 조명과 미니멀 모듈 소파가 도심형 감각을 완성합니다.",
         "chips": ["WHITE", "COBALT", "LIME"]},
        {"key": "pop_master", "kr": "방 1 · 안방", "en": "MASTER ROOM",
         "point": "코발트 헤드보드와 블랙·화이트 스트라이프 러그로 절제된 대비를 준 안방. "
                  "네이비 침구가 차분함을 더하고 간접 조명이 호텔라이크한 휴식 무드를 만듭니다.",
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
    "tagline": "Warm & Calm",
    "quote": "크림 톤과 오크 우드 — 자연 소재의 레이어드로 완성하는 편안하고 단정한 거실",
    "general": "크림·오크 우드 · 세이지/테라코타 포인트",
    "base": "보유 TYPE A (NATURE) + TYPE C (LUXURY)",
    "bar": ["OAK", "SAGE", "TERRACOTTA"],
    "spaces": [
        {"key": "nature_living", "kr": "거실", "en": "LIVING",
         "point": "크림 톤 벽과 오크 우드 가구로 따뜻함을 살린 거실. 라탄 질감 러그와 그린 식재가 "
                  "자연스러운 균형을 만들고, 넓은 창의 채광이 여유로운 분위기를 더합니다.",
         "chips": ["CREAM", "OAK", "SAGE"]},
        {"key": "nature_master", "kr": "방 1 · 안방", "en": "MASTER · LUXURY",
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

SPACE_LIST = "거실 · 방1 · 방2 · 방3 · 주방"   # 표지 하단 공간 표기 (보유 렌더 기준 5공간)

# ---------------------------------------------------------------------------
# 헬퍼
# ---------------------------------------------------------------------------
def data_uri(key):
    with open(os.path.join(ASSETS, key + ".jpg"), "rb") as f:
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


def footer(no):
    return (f'<div class="footer"><span class="ft-rule"></span>'
            f'<span class="ft-txt">DISPLAY PROPOSAL BY OLIMPLANET&nbsp;&nbsp;/&nbsp;&nbsp;{no:02d}</span></div>')


# ---------------------------------------------------------------------------
# 페이지 빌더
# ---------------------------------------------------------------------------
def page_cover():
    return f"""
<section class="page cover">
  <div class="skyline"></div>
  <div class="cover-eyebrow">집뷰 DP&nbsp;·&nbsp;DISPLAY DESIGN PROPOSAL</div>
  <div class="cover-mid">
    <span class="cover-rule"></span>
    <div class="cover-org">OLIMPLANET&nbsp;·&nbsp;ZIPVIEW</div>
    <h1 class="cover-title">DISPLAY DESIGN<br>PROPOSAL</h1>
    <p class="cover-sub">고객 요청 무드(69 · 84타입)를 올림플래닛 보유 DP 자산과 조합한<br>
    2가지 인테리어 디스플레이 스타일 제안</p>
    <span class="cover-rule"></span>
  </div>
  <div class="cover-bottom">
    <span class="cover-spaces">{SPACE_LIST}</span>
    <span class="cover-date">2026.06&nbsp;&nbsp;|&nbsp;&nbsp;DRAFT</span>
  </div>
</section>"""


def page_intro(no):
    def card(s):
        return f"""
    <div class="story-card" style="--accent:{s['accent']}">
      <div class="sc-code">STYLE {s['no']} · {s['code']}</div>
      <div class="sc-name">{s['tag']}</div>
      <div class="sc-desc">{s['general']}</div>
      <div class="sc-base">{s['base']}</div>
    </div>"""
    return f"""
<section class="page intro">
  <div class="intro-kicker">TWO MOODS, ONE SPACE</div>
  <h2 class="intro-title">DIFFERENT STORIES</h2>
  <p class="intro-quote">&ldquo;공간의 크고 작음보다, 공간에 맞는 &lsquo;나만의 라이프스타일&rsquo;을 담는다.<br>
  69타입은 컬러로 감각을, 84타입은 소재로 편안함을 — 서로 다른 두 무드로 제안합니다.&rdquo;</p>
  <div class="story-grid">{card(STYLE_01)}{card(STYLE_02)}</div>
  {footer(no)}
</section>"""


def page_style_intro(s, no):
    img = data_uri(s["intro_img"])
    bars = "".join(f'<span style="background:{SW[c]}"></span>' for c in s["bar"])
    return f"""
<section class="page style-intro" style="--accent:{s['accent']}">
  <div class="si-kicker">STYLE {s['no']}</div>
  <h2 class="si-type">{s['code']}</h2>
  <div class="si-tagline">{s['tagline']}</div>
  <p class="si-quote">&ldquo;{s['quote']}&rdquo;</p>
  <div class="si-figure">
    <div class="si-img" style="background-image:url('{img}')"></div>
    <div class="si-bar">{bars}</div>
  </div>
  {footer(no)}
</section>"""


def page_space(s, sp, no):
    img = data_uri(sp["key"])
    return f"""
<section class="page space" style="--accent:{s['accent']}">
  <header class="sp-head">
    <div class="sp-head-l">
      <div class="sp-eyebrow">집뷰 DP&nbsp;·&nbsp;ZIPVIEW</div>
      <div class="sp-title"><span class="sp-kr">{sp['kr']}</span><span class="sp-en">{sp['en']}</span></div>
    </div>
    <div class="sp-badge">{s['code']}</div>
  </header>
  <div class="sp-body">
    <div class="sp-img" style="background-image:url('{img}')"></div>
    <aside class="sp-side">
      <div class="sp-dp-label">DESIGN POINT</div>
      <p class="sp-dp-text">{sp['point']}</p>
      <div class="sp-chips">{chips_html(sp['chips'])}</div>
    </aside>
  </div>
  {footer(no)}
</section>"""


def page_closing(no):
    return f"""
<section class="page closing">
  <div class="cl-kicker">ZIPVIEW · DISPLAY DESIGN PROPOSAL</div>
  <h2 class="cl-title">Thank You</h2>
  <span class="cl-rule"></span>
  <p class="cl-desc">집뷰(ZIPVIEW) 공간을 두 가지 라이프스타일로 제안드렸습니다.<br>
  공간·타입별 디테일은 협의를 통해 조정 가능합니다.</p>
  <div class="cl-brand">OLIMPLANET</div>
  {footer(no)}
</section>"""


CSS = """
:root{
  --serif: Georgia,"Times New Roman","Nanum Myeongjo",serif;
  --sans: -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Segoe UI",sans-serif;
  --ink:#1C1F24; --mut:#9298A1; --hair:#E4E6EA; --paper:#FFFFFF; --dark:#15181D; --darkcard:#1E2228;
}
*{ box-sizing:border-box; margin:0; padding:0; }
html,body{ background:#34373C; font-family:var(--sans); color:var(--ink); -webkit-font-smoothing:antialiased; }
.page{ position:relative; width:420mm; height:297mm; background:var(--paper); margin:8mm auto; overflow:hidden;
  box-shadow:0 4px 24px rgba(0,0,0,.30); }
@media print{ html,body{ background:#fff; } .page{ margin:0; box-shadow:none; page-break-after:always; } }

/* footer (light pages) */
.footer{ position:absolute; left:20mm; right:20mm; bottom:13mm; display:flex; align-items:center; gap:8mm; }
.footer .ft-rule{ flex:1; height:1px; background:var(--hair); }
.footer .ft-txt{ font-size:8.5pt; letter-spacing:.18em; color:var(--mut); white-space:nowrap; }

/* ============ COVER ============ */
.cover{ background:var(--dark); color:#fff; padding:20mm 22mm; }
.skyline{ position:absolute; right:0; top:0; bottom:0; width:48%;
  background:
    linear-gradient(90deg, rgba(21,24,29,1) 0%, rgba(21,24,29,.55) 22%, rgba(21,24,29,.15) 60%, rgba(21,24,29,.4) 100%),
    repeating-linear-gradient(90deg, rgba(255,255,255,.05) 0 1px, transparent 1px 9px),
    linear-gradient(180deg, #20242b 0%, #171a1f 100%);
  -webkit-mask-image:linear-gradient(90deg, transparent 0%, #000 30%);
          mask-image:linear-gradient(90deg, transparent 0%, #000 30%); opacity:.9; }
.skyline::after{ content:""; position:absolute; right:6%; top:14%; width:30%; height:86%;
  background:repeating-linear-gradient(90deg, rgba(255,255,255,.045) 0 2px, transparent 2px 14px);
  box-shadow: -120px 40px 0 -40px rgba(255,255,255,.02); }
.cover-eyebrow{ position:relative; font-size:10pt; font-weight:700; letter-spacing:.26em; color:rgba(255,255,255,.85); }
.cover-mid{ position:absolute; left:22mm; top:50%; transform:translateY(-54%); }
.cover-rule{ display:block; width:34mm; height:2px; background:rgba(255,255,255,.85); margin:7mm 0; }
.cover-org{ font-size:11pt; letter-spacing:.34em; color:rgba(255,255,255,.55); font-weight:700; }
.cover-title{ font-family:var(--serif); font-weight:400; font-size:74pt; line-height:1.04; letter-spacing:.005em; margin:7mm 0; }
.cover-sub{ font-size:12.5pt; line-height:1.95; color:rgba(255,255,255,.72); }
.cover-bottom{ position:absolute; left:22mm; right:22mm; bottom:18mm; display:flex; justify-content:space-between;
  align-items:baseline; font-size:10pt; letter-spacing:.22em; color:rgba(255,255,255,.55); }
.cover-spaces{ font-weight:700; color:rgba(255,255,255,.7); }

/* ============ INTRO (DIFFERENT STORIES) ============ */
.intro{ background:var(--dark); color:#fff; padding:40mm 26mm 0; }
.intro-kicker{ font-family:var(--serif); font-style:italic; font-size:16pt; letter-spacing:.04em; color:rgba(255,255,255,.5); }
.intro-title{ font-family:var(--serif); font-weight:400; font-size:62pt; letter-spacing:.01em; margin:6mm 0 9mm; }
.intro-quote{ font-size:13pt; line-height:2.0; color:rgba(255,255,255,.78); max-width:230mm; }
.story-grid{ display:grid; grid-template-columns:1fr 1fr; gap:14mm; margin-top:16mm; max-width:250mm; }
.story-card{ border:1px solid rgba(255,255,255,.14); border-top:3px solid var(--accent); background:var(--darkcard);
  padding:11mm 12mm 12mm; }
.sc-code{ font-size:10pt; font-weight:700; letter-spacing:.2em; color:rgba(255,255,255,.55); }
.sc-name{ font-size:26pt; font-weight:800; letter-spacing:.02em; margin:5mm 0 6mm; }
.sc-desc{ font-size:12pt; color:rgba(255,255,255,.82); }
.sc-base{ font-size:10pt; letter-spacing:.04em; color:rgba(255,255,255,.45); margin-top:3mm; }

/* ============ STYLE INTRO (white, centered) ============ */
.style-intro{ background:var(--paper); padding:24mm 24mm 0; text-align:center; display:flex; flex-direction:column; align-items:center; }
.si-kicker{ font-size:11pt; font-weight:700; letter-spacing:.34em; color:var(--mut); }
.si-type{ font-weight:800; font-size:78pt; line-height:1; letter-spacing:.01em; color:var(--accent); margin:6mm 0 5mm; }
.si-tagline{ font-family:var(--serif); font-style:italic; font-size:24pt; color:var(--ink); }
.si-quote{ font-size:13pt; line-height:1.9; color:#54585F; max-width:175mm; margin:7mm auto 0; }
.si-figure{ display:flex; width:100%; height:118mm; margin-top:11mm; }
.si-img{ flex:1; background-size:cover; background-position:center; }
.si-bar{ width:26mm; display:flex; flex-direction:column; }
.si-bar span{ flex:1; }

/* ============ SPACE ============ */
.space{ background:var(--paper); padding:18mm 20mm 0; }
.sp-head{ display:flex; justify-content:space-between; align-items:flex-start; }
.sp-eyebrow{ font-size:9pt; font-weight:700; letter-spacing:.24em; color:var(--mut); }
.sp-title{ display:flex; align-items:baseline; gap:6mm; margin-top:3mm; }
.sp-kr{ font-size:30pt; font-weight:800; letter-spacing:-.01em; }
.sp-en{ font-family:var(--serif); font-style:italic; font-size:16pt; color:var(--mut); }
.sp-badge{ font-size:11pt; font-weight:700; letter-spacing:.16em; color:#fff; background:var(--accent);
  padding:3mm 7mm; border-radius:2px; }
.sp-body{ display:grid; grid-template-columns:1fr 92mm; gap:16mm; margin-top:11mm; align-items:start; }
.sp-img{ height:150mm; background-size:cover; background-position:center; box-shadow:0 2px 18px rgba(0,0,0,.14); }
.sp-side{ padding-top:4mm; }
.sp-dp-label{ font-size:10pt; font-weight:800; letter-spacing:.26em; color:var(--accent); padding-bottom:3.5mm;
  border-bottom:2px solid var(--accent); display:inline-block; }
.sp-dp-text{ font-size:12.5pt; line-height:2.0; color:#34373D; margin-top:7mm; }
.sp-chips{ margin-top:auto; }
.space .sp-side{ display:flex; flex-direction:column; min-height:150mm; }
.chips{ display:flex; flex-direction:column; gap:4mm; }
.chip{ display:flex; align-items:center; gap:4mm; }
.chip .sw{ width:9mm; height:9mm; border-radius:2px; display:inline-block; box-shadow:0 0 0 1px rgba(0,0,0,.10); }
.chip .cl{ font-size:9.5pt; font-weight:600; letter-spacing:.14em; color:#43474E; }

/* ============ CLOSING ============ */
.closing{ background:var(--dark); color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.cl-kicker{ font-size:10pt; font-weight:700; letter-spacing:.3em; color:rgba(255,255,255,.5); }
.cl-title{ font-family:var(--serif); font-weight:400; font-size:66pt; margin-top:6mm; }
.cl-rule{ width:34mm; height:2px; background:rgba(255,255,255,.8); margin:8mm 0; }
.cl-desc{ font-size:13pt; line-height:1.95; color:rgba(255,255,255,.72); }
.cl-brand{ margin-top:12mm; font-size:11pt; letter-spacing:.34em; color:rgba(255,255,255,.5); font-weight:700; }
.closing .footer .ft-rule{ background:rgba(255,255,255,.18); }
.closing .footer .ft-txt{ color:rgba(255,255,255,.45); }
"""


def build():
    pages = [page_cover()]
    no = 1
    pages.append(page_intro(no)); no += 1
    for s in STYLES:
        pages.append(page_style_intro(s, no)); no += 1
        for sp in s["spaces"]:
            pages.append(page_space(s, sp, no)); no += 1
    pages.append(page_closing(no))

    html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZIPVIEW · DISPLAY DESIGN PROPOSAL</title>
<style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    total = len(pages)
    print(f"generated {OUT}  ({total} pages, {len(html)//1024} KB)")


if __name__ == "__main__":
    build()
