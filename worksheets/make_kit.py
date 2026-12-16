# 브레인 아일랜드 준비물 키트(A4): python3 worksheets/make_kit.py → worksheets/kit.html → 브라우저 A4 인쇄로 PDF
import os
D=os.path.dirname(os.path.abspath(__file__))
P=[]
def head(t,k): return f'<header><div><b>브레인 아일랜드</b> · {t}</div><div class="kind">{k}</div></header>'
P.append('''<div class="page"><h1>브레인 아일랜드 준비물 키트</h1><p class="sub">이 키트만 인쇄하면 돼요. 필요한 건 <b>가위</b> 하나뿐! (6모둠 기준)</p>
<table class="toc"><tr><th>쪽</th><th>내용</th><th>쓰는 차시</th><th>인쇄 수량(6모둠)</th></tr>
<tr><td>2</td><td>모둠 선택 카드 (협력/배신 · A/B · 숫자 0~10)</td><td>4·5·7차시, 추가 B</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>3</td><td>돌 토큰 21개 (마지막 돌·감옥/유배지 매치)</td><td>3차시, 매 차시 감옥 매치</td><td>한 장에 2모둠 → <b>3장</b></td></tr>
<tr><td>4</td><td>하노이 원판 5장 + 기둥 판</td><td>6차시</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>5</td><td>땅따먹기 점판 (3×4 · 4×5)</td><td>추가 C, 감옥 매치 대체</td><td>짝당 1판 → <b>2장</b></td></tr>
<tr><td>6</td><td>숫자 탐정 추리표</td><td>1·8차시</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>7</td><td>목표수·층별 과제 기록지</td><td>2차시, 매 차시 층별 과제</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>8</td><td>마지막 돌 규칙 찾기 표 · 하노이 기록표</td><td>3·6차시</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>9</td><td>개인 출구 카드 (한 장에 4명)</td><td>매 차시</td><td>학생 수 ÷ 4</td></tr>
<tr><td>10</td><td>섬 지도 피스 기록표</td><td>교사용</td><td>1장</td></tr>
<tr><td>11</td><td>수 피라미드 · 마방진 금고 풀이판</td><td>추가 D·E</td><td>모둠당 1장 → <b>6장</b></td></tr>
<tr><td>12</td><td>유배지 매치 대칭 퍼즐판</td><td>유배지 매치</td><td>필요할 때 2~3장</td></tr></table>
<div class="box"><b>미리 준비 팁</b><ol><li>선택 카드·돌 토큰·원판은 한 번 오려서 모둠 봉투(또는 클립)에 넣어 두면 8차시 내내 다시 써요.</li><li>두꺼운 종이(120g 이상)에 인쇄하면 오래 써요. 일반 A4도 충분해요.</li><li>비밀 선택은 카드를 엎어 두었다가 “하나, 둘, 셋!”에 동시에 뒤집어요. 화이트보드가 필요 없어요.</li><li>기억의 방·소수의 선택 질문·주사위 등은 모두 웹앱 화면에 나와요.</li></ol></div>
<p class="fine">브레인 아일랜드 · 개굴쌤 · CC BY-NC-SA 4.0 · 넷플릭스 「데블스 플랜: 데드 어게인」에서 영감을 받은 교실용 창작 게임이며 공식 콘텐츠가 아니에요.</p></div>''')
cards=['협력','배신','A','B']+[str(i) for i in range(11)]+['0','1','2']
P.append(f'<div class="page">{head("모둠 선택 카드","오려 쓰기 · 모둠당 1장")}<p class="rule">모둠 이름: <span class="bl"></span> · 카드를 엎어 두고 동시에 뒤집어요. 협력/배신(5차시), A/B(7차시), 숫자 0~10(4차시 경매 입찰), 아래 줄 0·1·2(추가 B 금고).</p><div class="cg">{"".join(f"<div class=\"cc {"r" if c=="배신" else "g" if c=="협력" else "a" if c in ("A","B") else ""}\">{c}</div>" for c in cards)}</div></div>')
st=''.join('<i></i>' for _ in range(21))
P.append(f'<div class="page">{head("돌 토큰","오려 쓰기 · 한 장에 2모둠")}<p class="rule">한 세트 21개. 마지막 돌(3차시)은 21개, 감옥·유배지 매치는 15개를 써요. 바둑돌·지우개 조각이 있으면 대신 써도 돼요.</p><h3>세트 1 · 모둠 <span class="bl"></span></h3><div class="stones">{st}</div><h3>세트 2 · 모둠 <span class="bl"></span></h3><div class="stones">{st}</div></div>')
discs=''.join(f'<div class="disc" style="width:{w}mm;background:{c}">{n}</div>' for n,(w,c) in enumerate([(30,'#3ee0b5'),(42,'#ffd23f'),(54,'#ff9f43'),(66,'#4cc9f0'),(78,'#ff4d6d')],1))
P.append(f'<div class="page">{head("하노이 원판 + 기둥 판","오려 쓰기 · 모둠당 1장")}<p class="rule">원판 5장을 오려요(1이 가장 작아요). 아래 기둥 판 위에서 옮겨요. 원판 3개 → 4개 → 5개 순서로 도전!</p><div class="discs">{discs}</div><div class="pegs">{"".join(f"<div><b></b><span>{x}</span></div>" for x in ["출발","가운데","도착"])}</div></div>')
def dots(R,C,u=13):
  s=''
  for r in range(R+1):
    for c in range(C+1): s+=f'<circle cx="{8+c*u}" cy="{8+r*u}" r="1.6"/>'
  return f'<svg viewBox="0 0 {16+C*u} {16+R*u}" style="width:{(16+C*u)*1.0}mm">{s}</svg>'
P.append(f'<div class="page">{head("땅따먹기 점판","짝 모둠당 1판")}<p class="rule">두 모둠이 번갈아 점과 점 사이에 선 하나씩. 네 변을 닫은 칸에 모둠 첫 글자를 쓰고 한 번 더! 색연필 2가지 색이면 더 좋아요.</p><div class="dgrid">{"".join(f"<div class=\"db\"><b>3×4 판</b> 모둠 <span class=\"bl s\"></span> vs <span class=\"bl s\"></span>{dots(3,4)}<p>칸 수: ___ : ___</p></div>" for _ in range(2))}{"".join(f"<div class=\"db\"><b>4×5 판</b> 모둠 <span class=\"bl s\"></span> vs <span class=\"bl s\"></span>{dots(4,5,11)}<p>칸 수: ___ : ___</p></div>" for _ in range(2))}</div></div>')
P.append(f'<div class="page">{head("숫자 탐정 추리표","모둠 기록지")}<p class="rule">모둠 <span class="bl"></span> · 확실히 아닌 숫자는 X, 자리까지 확실한 숫자는 ○. 0스트라이크 0볼도 좋은 단서예요!</p><h3>숫자판</h3><table class="rec"><tr><th></th>{"".join(f"<th>{d}</th>" for d in range(10))}</tr>{"".join(f"<tr><th>{p}</th>"+"<td></td>"*10+"</tr>" for p in ["첫째 자리","둘째 자리","셋째 자리","넷째 자리(결승)"])}</table><h3>추측 기록</h3><table class="rec"><tr><th>번</th><th>추측한 수</th><th>스트라이크</th><th>볼</th><th>알게 된 점</th></tr>{"".join(f"<tr><td>{i+1}</td><td></td><td></td><td></td><td class=\"w\"></td></tr>" for i in range(12))}</table></div>')
P.append(f'<div class="page">{head("목표수 · 층별 과제 기록지","모둠 기록지")}<p class="rule">모둠 <span class="bl"></span> · 카드를 모두 한 번씩 써서 목표수를 만든 식을 써요. 손을 들고 대표가 식을 말해요.</p><table class="rec"><tr><th>번</th><th>카드</th><th>목표수</th><th>우리 식</th><th>○/×</th></tr>{"".join(f"<tr><td>{i+1}</td><td></td><td></td><td class=\"w\"></td><td></td></tr>" for i in range(14))}</table><p class="think">계산 순서: 괄호 → 곱셈·나눗셈 → 덧셈·뺄셈 (5~6학년군)</p></div>')
P.append(f'<div class="page">{head("마지막 돌 규칙 찾기 · 하노이 기록표","모둠 기록지")}<p class="rule">모둠 <span class="bl"></span></p><h3>마지막 돌: 내 차례에 남은 돌과 결과</h3><table class="rec"><tr><th>판</th><th>상대 모둠</th><th>내가 남긴 돌</th><th>승/패</th><th>알게 된 점</th></tr>{"".join(f"<tr><td>{i+1}</td><td></td><td></td><td></td><td class=\"w\"></td></tr>" for i in range(5))}</table><p>상대에게 <span class="bl"></span>, <span class="bl"></span>, <span class="bl"></span>개를 남기면 반드시 이겨요. 규칙: <span class="bl l"></span></p><h3>하노이의 탑: 원판 수와 최소 이동</h3><table class="rec"><tr><th>원판 수</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr><tr><td>우리 이동</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>최소 이동</td><td>1</td><td>3</td><td></td><td></td><td></td><td></td></tr></table><p>규칙: <span class="bl l"></span></p></div>')
ex='<div class="exit"><div class="eh"><b>출구 카드</b> · <span class="bl s"></span>차시 · 이름 <span class="bl s"></span></div><p>1. 오늘 게임에서 쓴 교과 개념 한 가지</p><div class="ln2"></div><p>2. 우리 모둠의 전략과 내가 한 역할</p><div class="ln2"></div><p>3. 오늘 나의 참여: ○ 조금 ○ 보통 ○ 열심히</p></div>'
P.append(f'<div class="page exits">{ex*4}</div>')
P.append(f'<div class="page">{head("섬 지도 피스 기록표","교사용")}<p class="rule">웹앱 피스와 함께 적어 두면 컴퓨터를 바꿔도 이어 갈 수 있어요. 층: 생 = 생활동, 감 = 감옥동, 유 = 유배지</p><table class="rec big"><tr><th>모둠</th>{"".join(f"<th>{c}</th>" for c in ["1","2","3","4","5","6","7","8","추가"])}<th>합계</th></tr>{"".join("<tr>"+"<td></td>"*11+"</tr>" for _ in range(8))}</table></div>')
def pyr(L,u=17):
  return '<div class="kpyr">'+''.join('<div>'+''.join(f'<i style="width:{u}mm;height:{u*0.8:.1f}mm"></i>' for _ in range(L-r))+'</div>' for r in reversed(range(L)))+'</div>'
msq='<div class="kmsq">'+'<i></i>'*9+'</div>'
P.append(f'<div class="page">{head("수 피라미드 · 마방진 금고 풀이판","모둠 기록지 · 모둠당 1장")}<p class="rule">모둠 <span class="bl"></span> · 전자칠판의 수를 옮겨 적고 빈칸을 채워요. 다 풀면 손을 들어요(추가 매치 D·E).</p><h3>수 피라미드 — 위 칸 = 아래 두 칸의 합</h3><div class="kpyrs">{pyr(4)}{pyr(4)}</div><div class="kpyrs" style="margin-top:4mm">{pyr(5)}{pyr(3)}</div><p class="sm">3~4학년군: 3층·4층 · 5~6학년군: 5층, 소수 4층 (안 쓰는 칸은 비워 둬요)</p><h3>마방진 금고 — 가로·세로·대각선의 합이 모두 같게</h3><div class="kmsqs">{msq*4}</div><p>한 줄의 합 <span class="bl"></span> · 가운데 수 <span class="bl"></span> · 알게 된 점: <span class="bl l"></span></p></div>')
def sg(n,u):
  return f'<table class="ksym">'+''.join('<tr>'+''.join(f'<td style="width:{u}mm;height:{u}mm"></td>' for _ in range(n))+'</tr>' for _ in range(n))+'</table>'
P.append(f'<div class="page">{head("유배지 매치 · 대칭 퍼즐판","유배지 모둠당 1장")}<p class="rule">모둠 <span class="bl"></span> · 전자칠판의 색칠된 칸과 대칭축(빨간 선)을 옮겨 그리고, 접었을 때 꼭 겹치도록 나머지를 색칠해요. 점대칭은 가운데 점을 중심으로 반 바퀴 돌렸을 때 같도록!</p><h3>3~4학년군 6×6</h3><div class="ksyms">{sg(6,11)}{sg(6,11)}</div><h3>5~6학년군 8×8</h3><div class="ksyms">{sg(8,10)}{sg(8,10)}</div><p class="sm">틀린 그림 찾기는 비밀 쪽지(키트 2쪽 선택 카드 뒷면이나 아무 종이)에 칸 이름(예: C2)을 적어요.</p></div>')
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:'Noto Sans KR',sans-serif;color:#17111a;background:#888}
.page{width:210mm;height:297mm;padding:14mm;background:#fff;margin:0 auto 6mm;page-break-after:always;break-after:page;position:relative;overflow:hidden;font-size:11.5pt}
h1{font-family:'Black Han Sans';font-weight:400;font-size:34pt;color:#e3263a;margin:6mm 0 2mm}.sub{font-size:13pt;margin:0 0 6mm}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #e3263a;padding-bottom:3mm;margin-bottom:3mm}header b{font-family:'Black Han Sans';font-weight:400;font-size:16pt;color:#e3263a}
.kind{background:#17111a;color:#fff;border-radius:6px;padding:1mm 3mm;font-size:10pt}
.rule{background:#fdeef0;border-radius:6px;padding:2.5mm 4mm;margin:0 0 3mm;font-size:10.5pt}
h3{font-family:'Black Han Sans';font-weight:400;font-size:14pt;margin:4mm 0 2mm}
.bl{display:inline-block;min-width:28mm;border-bottom:1px solid #333}.bl.s{min-width:16mm}.bl.l{min-width:110mm}
table.toc,table.rec{border-collapse:collapse;width:100%;font-size:10.5pt}table.toc th,table.toc td{border-bottom:1px solid #ccc;padding:2mm;text-align:left}
table.rec th,table.rec td{border:1px solid #888;padding:1.2mm 2mm;text-align:center;height:8mm}table.rec th{background:#f4eff1}table.rec td.w{width:45%}table.big td{height:13mm}
.box{border:2px solid #e3263a;border-radius:4mm;padding:4mm 6mm;margin-top:6mm}.fine{position:absolute;bottom:12mm;left:14mm;right:14mm;font-size:8.5pt;color:#666}
.cg{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:44mm;border-top:1px dashed #666;border-left:1px dashed #666}
.cc{border-right:1px dashed #666;border-bottom:1px dashed #666;display:grid;place-items:center;font-family:'Black Han Sans';font-size:46pt}.cc.g{color:#1a9c78;font-size:34pt}.cc.r{color:#e3263a;font-size:34pt}.cc.a{color:#2b7fd6}
.stones{display:grid;grid-template-columns:repeat(7,1fr);gap:4mm;margin-bottom:4mm}.stones i{display:block;aspect-ratio:1;border-radius:50%;border:1.5px dashed #555;background:radial-gradient(circle at 35% 30%,#eee,#bbb 60%,#999)}
.discs{display:flex;flex-direction:column;align-items:center;gap:4mm;margin:2mm 0 6mm}.disc{height:14mm;border-radius:7mm;border:1.5px dashed #333;display:grid;place-items:center;font-family:'Black Han Sans';font-size:16pt}
.pegs{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;border-top:3px solid #17111a;padding-top:3mm}.pegs div{text-align:center}.pegs b{display:block;width:84%;height:30mm;margin:0 auto 2mm;border:2px solid #999;border-radius:4mm;background:repeating-linear-gradient(90deg,transparent 0 48%,#bbb 48% 52%,transparent 52%)}
.dgrid{display:grid;grid-template-columns:1fr 1fr;gap:6mm}.db{border:1px solid #ccc;border-radius:3mm;padding:3mm;font-size:10pt}.db svg{display:block;margin:2mm auto}.db circle{fill:#17111a}
.exits{display:grid;grid-template-rows:repeat(4,1fr);padding:8mm 12mm}.exit{border:1px dashed #666;padding:3mm 5mm;font-size:10.5pt}.exit p{margin:1mm 0}.eh{color:#e3263a}.ln2{border-bottom:1px solid #333;height:7mm}
.think{margin-top:3mm;font-size:10.5pt}

.kpyrs{display:flex;justify-content:space-around;align-items:flex-end}.kpyr{display:grid;gap:1.5mm;justify-items:center}.kpyr div{display:flex;gap:1.5mm}.kpyr i{border:2px solid #17111a;border-radius:2mm}
.kmsqs{display:grid;grid-template-columns:repeat(4,1fr);gap:6mm}.kmsq{display:grid;grid-template-columns:repeat(3,1fr);border:3px solid #17111a}.kmsq i{aspect-ratio:1;border:1px solid #17111a}
.sm{font-size:9pt;color:#666;margin:1mm 0}

.ksyms{display:flex;justify-content:space-around;margin:2mm 0 4mm}table.ksym{border-collapse:collapse;border:3px solid #17111a}table.ksym td{border:1px solid #17111a}
@media print{body{background:#fff}.page{margin:0}}'''
open(D+'/kit.html','w').write(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>브레인 아일랜드 준비물 키트</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700;900&display=swap"><style>{CSS}</style></head><body>{"".join(P)}</body></html>')
print(len(P),'pages')
