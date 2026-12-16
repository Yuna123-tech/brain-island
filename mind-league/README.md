# 마인드 리그 — 학기말 교과 연계 두뇌 리그 (초등 3~6학년 · 4차시)

- **웹앱:** https://yuna123-tech.github.io/brain-island/mind-league/
- **수업 슬라이드(웹):** https://yuna123-tech.github.io/brain-island/mind-league/slides/ (26장, `N` 노트, `F` 전체 화면)
- **슬라이드 PDF:** https://yuna123-tech.github.io/brain-island/mind-league/slides/mind-league-slides.pdf
- **활동지 PDF(A4 16쪽):** https://yuna123-tech.github.io/brain-island/mind-league/worksheets/mind-league-worksheets.pdf

두뇌 서바이벌 예능 장르에서 영감을 받아, 공개된 고전 게임 구조(합 찾기, 카드 입찰, 수 고르기, 주사위 경주, 빙고, 어림 맞히기, 좌표 찾기)로 게임 이름·규칙·화면을 새로 만든 교실용 창작물입니다. 특정 방송의 공식 콘텐츠가 아니며 방송 게임을 옮기지 않았습니다. CC BY-NC-SA 4.0.

| 차시 | 게임 | 3~4학년군 | 5~6학년군 |
|---|---|---|---|
| 1 | 세 칸의 합 | 세 수의 덧셈 [4수01-03] | 합 / 곱+합 혼합 계산 [6수01-01] |
| 2 | 숫자 카드 입찰전 | 카드 1~7, 동점이면 상품 이월 | 카드 1~10, 동점이면 다음 높은 단독 카드 |
| 3 | 마음 읽기 수 | 혼자인 가장 작은 수(1~20) | 평균 × 1/2 (0~100), [6수01-09] |
| 4 | 주사위 경주 | 두 수의 합·그래프(결승 5칸) | 가능성·경우의 수(결승 7칸) |
| 5(추가) | 수 빙고 | 곱셈구구·수의 범위(1~30) | 약수·배수·공약수·공배수(1~50), [6수01-04·05] |
| 6(추가) | 어림 저격 | 덧셈·뺄셈·곱셈 어림, 점 세기 | 곱셈·나눗셈 어림, 분수만큼 [6수01-09] |
| 7(추가) | 보물섬 좌표 | 6×6 보물 2개 | 8×8 보물 3개 |
| ★ | 시상식 | 칩 순위, 상장·수료증 인쇄/PNG | 〃 |

## 칩 지급
- 세 칸의 합·입찰전: 게임 점수 1·2·3위에 칩 5·3·2
- 마음 읽기 수: 라운드 승리 +2
- 주사위 경주: 1등 말 응원 +4, 2등 말 +2
- 수 빙고: 빙고 순서대로 +5 · +3 · +2, 그다음 +1 / 어림 저격: 가장 가까운 모둠 +2 / 보물섬 좌표: 보물 찾으면 +3
- 위쪽 `칩` 버튼으로 빠른 지급(−1/+1/+2/+3)

## 파일
- `index.html` 웹앱(한 파일, localStorage 키 `mindLeague`)
- `slides/make_slides.py` → `slides/project/`(Claude Slides 형식) → `slides/build_web_slides.py` → `slides/index.html`
- `worksheets/make_worksheets.py` → `worksheets/worksheets.html` → 브라우저 A4 인쇄로 PDF
