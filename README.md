# 집뷰(ZIPVIEW) DP 스타일링 제안서

인테리어 디스플레이(DP) 스타일링 제안서. **자체 완결형 HTML** 한 장으로,
브라우저에서 바로 열리고 A3 가로(420×297mm)로 인쇄됩니다. 외부 의존성·웹폰트 CDN 없음.

## 컨셉

2가지 스타일 × 5개 공간(거실 · 안방 · 방2 · 방3 · 주방).

- **STYLE 01 · 69 TYPE — VIVID POP** : 화이트 + 코발트 블루, 레드·라임·옐로 포인트
- **STYLE 02 · 84 TYPE — WARM NATURE** : 크림·오크 우드, 세이지·테라코타 포인트
  (안방은 우드 슬랫·업홀스터리 디테일로 격상)

포맷: 미니멀 에디토리얼.
표지(다크) → DIFFERENT STORIES 인트로 → 스타일 인트로 + 공간 5p → … → 클로징. **총 15p.**

> 참고: 6번째 공간(욕실)은 렌더 원본이 없어 현재 5공간 구성. 욕실 렌더 확보 시
> `assets/`에 추가하고 `build/gen.py`의 `spaces` 목록에 항목을 넣으면 자동 반영됩니다.

## 파일 구조

```
proposal.html     완성 제안서 (이미지 base64 인라인, 단독 실행)
assets/           공간별 렌더 이미지 (JPG, 가로형 ~1000px, q84)
build/gen.py      assets/ 를 읽어 proposal.html 을 재생성
README.md         이 문서
```

## 이미지 매핑 (`assets/<key>.jpg` → 페이지)

| key | 스타일 | 공간 | 페이지 |
|-----|--------|------|--------|
| `pop_intro`     | 01 POP | 스타일 인트로 히어로 | 03 |
| `pop_living`    | 01 POP | 거실 | 04 |
| `pop_master`    | 01 POP | 안방 | 05 |
| `pop_room2`     | 01 POP | 방 2 | 06 |
| `pop_room3`     | 01 POP | 방 3 | 07 |
| `pop_kitchen`   | 01 POP | 주방 | 08 |
| `nature_intro`  | 02 NATURE | 스타일 인트로 히어로 | 09 |
| `nature_living` | 02 NATURE | 거실 | 10 |
| `nature_master` | 02 NATURE | 안방 (LUXURY) | 11 |
| `nature_room2`  | 02 NATURE | 방 2 | 12 |
| `nature_room3`  | 02 NATURE | 방 3 | 13 |
| `nature_kitchen`| 02 NATURE | 주방 | 14 |

## 수정법

- **문구 / 컬러칩** : `build/gen.py`의 `STYLE_01` · `STYLE_02` 딕셔너리에서 해당 공간의
  `point`(DESIGN POINT 문구) · `chips`(컬러칩 라벨) 편집. 칩 색상값은 상단 `SW` 표에서 관리.
- **이미지 교체** : `assets/<key>.jpg`를 같은 이름으로 덮어쓰기. (가로형, 약 1000px, JPG 품질 84 권장)
- **재생성** :

  ```bash
  cd build && python3 gen.py
  ```

  → 루트에 `proposal.html` 재생성. `proposal.html`은 자동 생성물이므로 직접 편집하지 말 것.

## 미리보기 / 인쇄

`proposal.html`을 브라우저로 열기. 인쇄(또는 PDF 저장) 시 용지를 **A3 가로**로 지정하면
페이지가 1:1로 떨어집니다.
