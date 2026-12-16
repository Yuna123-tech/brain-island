# 마인드 리그 활동지 생성: python3 mind-league/worksheets/make_worksheets.py  → worksheets.html (브라우저 인쇄 A4 → PDF)
import random,itertools,os,json
random.seed(2026)
D=os.path.dirname(os.path.abspath(__file__))
ANS=[]
def board(n,mx,mode,lo,hi,minT):
  while True:
    T=[random.randint(1,mx) for _ in range(n)];cnt={}
    for c in itertools.combinations(range(n),3):
      v=[T[i] for i in c];outs={sum(v)} if mode=='sum' else {v[0]*v[1]+v[2],v[0]*v[2]+v[1],v[1]*v[2]+v[0]}
      for o in outs: cnt.setdefault(o,[]).append(c)
    cand=[(k,v) for k,v in cnt.items() if lo<=len(v)<=hi and k>=minT]
    if cand:
      k,v=random.choice(cand);return T,k,v
L=lambda i:chr(65+i)
def head(ch,gr,kind):
  return f'<header><div><b>마인드 리그</b> · {ch} · {gr}</div><div class="kind">{kind}</div></header><div class="who">모둠 <span></span> 이름 <span></span> 날짜 <span class="s"></span></div>'
def grid(T,cols):
  return '<div class="bd" style="grid-template-columns:repeat(%d,1fr)">'%cols+''.join(f'<div class="tl"><small>{L(i)}</small>{v}</div>' for i,v in enumerate(T))+'</div>'
pages=[]
# 표지
pages.append('''<div class="page cover"><h1>마인드 리그</h1><p class="sub">학기말 교과 연계 두뇌 리그 · 초등 3~6학년 · 4차시 + 추가 3차시 활동지</p>
<table class="toc"><tr><th>쪽</th><th>내용</th><th>인쇄 수량</th></tr>
<tr><td>2~3</td><td>1차시 세 칸의 합 모둠 기록지 (3~4 / 5~6)</td><td>모둠당 1장</td></tr>
<tr><td>4~5</td><td>2차시 숫자 카드 입찰전 모둠 기록지 (3~4 / 5~6)</td><td>모둠당 1장</td></tr>
<tr><td>6</td><td>숫자 카드 (오려서 모둠당 한 벌, 다시 써요)</td><td>모둠 3개당 1장</td></tr>
<tr><td>7</td><td>3차시 비밀 쪽지 (24칸)</td><td>2장</td></tr>
<tr><td>8~9</td><td>3차시 마음 읽기 수 모둠 기록지 (3~4 / 5~6)</td><td>모둠당 1장</td></tr>
<tr><td>10~11</td><td>4차시 주사위 경주 모둠 기록지 (3~4 / 5~6)</td><td>모둠당 1장</td></tr>
<tr><td>12~15</td><td>개인 출구 카드 (차시별, 한 장에 4명)</td><td>학생 수 ÷ 4</td></tr>
<tr><td>16</td><td>리그 칩 기록표 (교사용)</td><td>1장</td></tr>
<tr><td>17</td><td>개념 확인 정답</td><td>교사용</td></tr>
<tr><td>18</td><td>5차시(추가) 수 빙고판 (한 장에 2모둠)</td><td>3장</td></tr>
<tr><td>19</td><td>6차시(추가) 어림 저격 기록지 (+ 7쪽 비밀 쪽지)</td><td>모둠당 1장</td></tr>
<tr><td>20</td><td>7차시(추가) 보물섬 지도 (한 장에 2모둠)</td><td>3장</td></tr>
<tr><td>21</td><td>추가 차시 출구 카드</td><td>학생 수 ÷ 4</td></tr></table><p class="sub" style="margin-top:3mm"><b>준비물은 이 활동지 + 가위가 전부예요.</b> 주사위·숫자판·정답 확인은 웹앱 화면에 나와요.</p>
<div class="box"><b>쓰는 법</b><ol><li>웹앱: yuna123-tech.github.io/brain-island/mind-league/ (모둠 설정에서 학년군 선택)</li><li>모둠 기록지는 게임 중 기록자(2번)가 쓰고, 뒷부분 ‘개념 확인’은 교과 정리 시간에 모둠이 함께 풀어요.</li><li>출구 카드는 매 차시 마지막 5분, 개인별로 써요.</li><li>활동지의 연습 숫자판은 웹앱 문제와 달라요. 게임 전 연습이나 모둠 내 연습에 써요.</li><li>2차시 숫자 카드는 엎어 두었다가 동시에 뒤집어요(화이트보드 필요 없음). 3차시는 비밀 쪽지를 써요.</li></ol></div>
<p class="fine">「마인드 리그」 · 개굴쌤 · CC BY-NC-SA 4.0 (비영리 수업 사용 자유, 판매 금지, 출처 표시). 두뇌 서바이벌 예능 장르에서 영감을 받아 고전 게임 구조로 새로 만든 창작 게임이며, 특정 방송의 공식 콘텐츠가 아니에요.</p></div>''')
# 1차시
for gr,n,mx,mode,lo,hi,minT,cols in [('3~4학년군',9,9,'sum',3,7,8,3),('5~6학년군',16,15,'mix',4,8,15,4)]:
  T,k,sols=board(n,mx,mode,lo,hi,minT)
  if gr.startswith('3'):
    probs=[(a,b,c) for a,b,c in [(random.randint(100,499),random.randint(20,99),random.randint(100,399)) for _ in range(5)]]
    pq=[f'{a} + {b} + {c} = ' for a,b,c in probs];pa=[str(a+b+c) for a,b,c in probs]
    rule='세 칸의 수를 더해 목표수를 만들어요.'
  else:
    E=['36 ÷ 4 + 5 × 3','(12 + 8) × 3 − 15','48 − 6 × 7 + 9','7 × (14 − 9) ÷ 5','100 − (25 + 15) ÷ 8']
    pq=[e+' = ' for e in E];pa=[str(int(eval(e.replace('×','*').replace('÷','/').replace('−','-')))) for e in E]
    rule='세 칸으로 목표수를 만들어요: 세 수의 합, 또는 두 수의 곱 + 한 수(곱셈 먼저!).'
  ANS.append((f'1차시 {gr}',[f'연습판 목표 {k}: '+', '.join(''.join(L(i) for i in c) for c in sols)]+[f'({j+1}) {a}' for j,a in enumerate(pa)]))
  pages.append(f'''<div class="page">{head('1차시 세 칸의 합',gr,'모둠 기록지')}
<p class="rule">{rule} 처음 찾은 조합 +1, 이미 나왔거나 틀리면 −1.</p>
<h3>연습 숫자판 <span class="mut">목표수</span> <b class="tg">{k}</b></h3><div style="display:flex;gap:6mm;align-items:flex-start">{grid(T,cols)}<div class="mut sm" style="flex:1">칸 글자 세 개를 고르고 식을 써 보세요.<br>예: A + D + G = 목표수{'' if gr.startswith('3') else '<br>곱+합: A × B + C = 목표수 (곱셈 먼저!)'}</div></div>
<h3>우리가 찾은 조합 (연습판 · 웹앱 판)</h3><table class="rec"><tr><th>번</th><th>칸</th><th>식</th><th>결과(○/×)</th></tr>{''.join(f'<tr><td>{j+1}</td><td></td><td></td><td></td></tr>' for j in range(6))}</table>
<h3>개념 확인</h3><ol class="pr">{''.join(f'<li>{q}<span class="bl"></span></li>' for q in pq)}</ol>
<p class="think">생각: 빠짐없이 찾으려면 어떤 순서로 살펴보면 좋을까요? <span class="ln"></span></p></div>''')
# 2차시
for gr,N in [('3~4학년군',7),('5~6학년군',10)]:
  ANS.append((f'2차시 {gr}',[f'카드 1~{N}의 합: {N*(N+1)//2}',f'상품 1~{N}의 합(얻을 수 있는 최고 점수): {N*(N+1)//2}']))
  pages.append(f'''<div class="page">{head('2차시 숫자 카드 입찰전',gr,'모둠 기록지')}
<p class="rule">카드 1~{N}을 한 번씩만 써요. 가장 큰 카드가 상품을 가져가요. {'최고 카드가 같으면 상품이 다음 판으로 쌓여요.' if N==7 else '최고 카드가 같으면, 겹치지 않은 다음 높은 카드가 가져가요.'}</p>
<h3>우리 카드</h3><div class="cards">{''.join(f'<span>{c}</span>' for c in range(1,N+1))}</div><p class="mut sm">낸 카드에 X 표시하세요.</p>
<h3>입찰 기록</h3><table class="rec"><tr><th>판</th><th>상품</th><th>우리 카드</th><th>가장 큰 카드</th><th>가져간 모둠</th><th>우리 점수</th></tr>{''.join(f'<tr><td>{j+1}</td><td></td><td></td><td></td><td></td><td></td></tr>' for j in range(N))}</table>
<h3>개념 확인</h3><ol class="pr"><li>우리 카드 1~{N}을 모두 더하면? <span class="bl"></span></li><li>상품을 모두 가져가면 몇 점일까요? <span class="bl"></span></li><li>큰 카드를 앞에서 다 써 버리면 어떤 점이 불리할까요? <span class="ln"></span></li><li>다음 판에 우리 모둠은 어떤 전략을 쓸까요? <span class="ln"></span></li></ol></div>''')
# 숫자 카드
cards=''.join(f'<div class="cut">{c}</div>' for s in range(3) for c in range(1,11))
pages.append(f'<div class="page"><header><div><b>마인드 리그</b> · 2차시 숫자 카드</div><div class="kind">오려 쓰기</div></header><p class="rule">한 줄이 모둠 한 벌이에요. 3~4학년군은 1~7만 써요. 뒷면에 모둠 이름을 적어 두세요.</p><div class="cutgrid">{cards}</div></div>')
slips=''.join('<div class="slip"><span>모둠 ______ · ___라운드</span><b></b></div>' for _ in range(24))
pages.append(f'<div class="page"><header><div><b>마인드 리그</b> · 3차시 비밀 쪽지</div><div class="kind">오려 쓰기</div></header><p class="rule">한 칸 = 한 라운드. 수를 크게 쓰고 반으로 접어 두었다가 “하나, 둘, 셋!”에 동시에 펼쳐요. 6모둠 × 5라운드 = 30칸 → 2장 인쇄(한 장 24칸).</p><div class="slips">{slips}</div></div>')
# 3차시
p34=[[3,1,4,1,5,9,2,2],[2,2,5,7,3,3,8,6],[1,1,2,2,4,6,4,9],[5,3,5,3,8,10,7,8],[1,2,1,2,3,3,6,4]]
def lun(v):
  u=sorted(x for x in set(v) if v.count(x)==1);return u[0] if u else '없음'
p56=[]
while len(p56)<5:
  v=[random.randint(0,100) for _ in range(6)]
  if sum(v)%6==0: p56.append(v)
for gr in ['3~4학년군','5~6학년군']:
  if gr.startswith('3'):
    pq=[f'{", ".join(map(str,v))} → 혼자인 가장 작은 수는?' for v in p34];pa=[str(lun(v)) for v in p34];rule='1~20 중 하나를 몰래 써요. 아무도 겹치지 않은 가장 작은 수가 이겨요.'
  else:
    pq=[f'{", ".join(map(str,v))} → 평균은?  그 절반(× 1/2)은?' for v in p56];pa=[f'평균 {sum(v)//6}, 절반 {sum(v)/12:g}' for v in p56];rule='0~100 중 하나를 몰래 써요. 모든 수의 평균 × 1/2에 가장 가까운 수가 이겨요.'
  ANS.append((f'3차시 {gr}',[f'({j+1}) {a}' for j,a in enumerate(pa)]))
  pages.append(f'''<div class="page">{head('3차시 마음 읽기 수',gr,'모둠 기록지')}
<p class="rule">{rule}</p>
<h3>라운드 기록</h3><table class="rec"><tr><th>라운드</th><th>우리 수</th><th>이렇게 고른 까닭</th><th>{'혼자인 가장 작은 수' if gr.startswith('3') else '평균 / 목표(× 1/2)'}</th><th>승리 모둠</th></tr>{''.join(f'<tr><td>{j+1}</td><td></td><td class="w"></td><td></td><td></td></tr>' for j in range(5))}</table>
<h3>개념 확인</h3><ol class="pr">{''.join(f'<li>{q} <span class="bl"></span></li>' for q in pq)}</ol>
<p class="think">생각: {'1이나 2를 쓰면 왜 위험할까요?' if gr.startswith('3') else '모두가 똑똑하게 생각하면 목표수는 어디로 가까워질까요? 그 까닭은?'} <span class="ln"></span></p></div>''')
# 4차시
tally='<table class="rec tal"><tr><th>합</th>'+''.join(f'<th>{k}</th>' for k in range(2,13))+'</tr><tr><td>바를 정(正)</td>'+'<td></td>'*11+'</tr><tr><td>횟수</td>'+'<td></td>'*11+'</tr></table>'
bars='<div class="bars">'+''.join(f'<div><div class="col"></div><span>{k}</span></div>' for k in range(2,13))+'</div>'
add6='<table class="rec six"><tr><th>+</th>'+''.join(f'<th>{b}</th>' for b in range(1,7))+'</tr>'+''.join(f'<tr><th>{a}</th>'+'<td></td>'*6+'</tr>' for a in range(1,7))+'</table>'
for gr in ['3~4학년군','5~6학년군']:
  q3=['표에서 합 7은 몇 칸인가요?','합 2와 합 12는 각각 몇 칸인가요?','어떤 합이 가장 많이 나올 것 같나요? 까닭은?'] if gr.startswith('3') else ['합 7이 나오는 경우는 36가지 중 몇 가지인가요?','합 2가 나올 가능성을 ‘불가능하다·~아닐 것 같다·반반이다·~일 것 같다·확실하다’ 중에서 말해 보세요.','합이 13일 가능성은? (말로 표현)','우리 경주 결과 그래프와 표의 칸 수를 비교해 보세요.']
  ANS.append((f'4차시 {gr}',(['합 7: 6칸','합 2: 1칸, 합 12: 1칸','합 7(만드는 방법이 가장 많아서)'] if gr.startswith('3') else ['6가지','~아닐 것 같다(36가지 중 1가지)','불가능하다','(관찰에 따라 다름) 7 근처가 많고 2·12가 적은 모양'])))
  pages.append(f'''<div class="page">{head('4차시 주사위 경주',gr,'모둠 기록지')}
<p class="rule">두 주사위 눈의 합과 같은 번호의 말이 한 칸 전진해요. 응원한 말: <span class="bl"></span> , <span class="bl"></span></p>
<h3>나온 합 기록</h3>{tally}
<h3>{'막대그래프로 나타내기' if gr.startswith('3') else '막대그래프'}</h3>{bars}
<h3>{'덧셈표 완성하기 (두 주사위의 합)' if gr.startswith('3') else '경우의 수 표 (36가지)'}</h3>{add6}
<h3>개념 확인</h3><ol class="pr">{''.join(f'<li>{q} <span class="ln"></span></li>' for q in q3)}</ol></div>''')
# 출구 카드
EX=[('1차시 세 칸의 합','오늘 목표수를 만든 식 하나를 써 보세요.'),('2차시 숫자 카드 입찰전','큰 카드를 언제 썼나요? 그 까닭은?'),('3차시 마음 읽기 수','다른 모둠의 생각을 어떻게 예측했나요?'),('4차시 주사위 경주','7번 말이 자주 달리는 까닭을 설명해 보세요.')]
for ch,q in EX:
  one=f'<div class="exit"><div class="eh"><b>출구 카드</b> · {ch}</div><p>이름 <span class="bl"></span></p><p>1. {q}</p><div class="ln2"></div><p>2. 우리 모둠에서 내가 한 역할과 잘한 점</p><div class="ln2"></div><p>3. 오늘 나의 참여: ○ 조금 ○ 보통 ○ 열심히</p></div>'
  pages.append(f'<div class="page exits">{one*4}</div>')
# 점수표
pages.append('<div class="page"><header><div><b>마인드 리그</b> · 리그 칩 기록표</div><div class="kind">교사용</div></header><p class="rule">웹앱 칩과 함께 적어 두면 컴퓨터를 바꿔도 이어 갈 수 있어요.</p><table class="rec big"><tr><th>모둠</th><th>1차시</th><th>2차시</th><th>3차시</th><th>4차시</th><th>추가 5~7</th><th>합계</th><th>상 이름</th></tr>'+''.join('<tr>'+'<td></td>'*8+'</tr>' for _ in range(8))+'</table><h3>모둠 번호 역할</h3><p>1 대표(발표·카드 공개) · 2 기록(활동지) · 3 전략(작전 회의) · 4 시간·재료</p></div>')
# 정답
pages.append('<div class="page"><header><div><b>마인드 리그</b> · 개념 확인 정답</div><div class="kind">교사용</div></header><div class="anscol">'+''.join(f'<h3>{t}</h3><ul class="ans">'+''.join(f'<li>{a}</li>' for a in a_)+'</ul>' for t,a_ in ANS)+'</div></div>')

# ---------- 추가 차시 (5~7) ----------
XH=lambda t,k:f'<header><div><b>마인드 리그</b> · {t}</div><div class="kind">{k}</div></header>'
bb='<table class="bingo">'+''.join('<tr>'+'<td></td>'*4+'</tr>' for _ in range(4))+'</table>'
one=lambda: f'<div class="bgo"><div class="who">모둠 <span></span> 범위 ☐ 1~30 (3~4) ☐ 1~50 (5~6)</div>{bb}<p class="sm">서로 다른 수 16개를 적어요. 단서마다 맞는 수 하나에만 ○ (옆에 단서 번호를 작게 써 두면 빙고 확인이 쉬워요).</p></div>'
pages.append(f'<div class="page">{XH("5차시(추가) 수 빙고","모둠 빙고판 · 한 장에 2모둠")}<p class="rule">팁 3~4: 여러 단의 곱셈구구에 나오는 수(12, 18, 24 …) · 5~6: 약수가 많은 수, 여러 수의 공배수(12, 24, 30, 36 …)</p>{one()}<div class="cutline"></div>{one()}</div>')
rows=''.join(f'<tr><td>{i+1}</td><td class="w2"></td><td></td><td></td><td></td><td class="w2"></td></tr>' for i in range(5))
pages.append(f"""<div class="page">{XH("6차시(추가) 어림 저격","모둠 기록지")}<div class="who">모둠 <span></span> 날짜 <span class="s"></span></div>
<p class="rule">문제는 10~12초만 보여요. 정확히 계산하지 말고 <b>어림</b>해서 비밀 쪽지(7쪽)에 적어요. 공개한 뒤 이 표에 정리해요.</p>
<table class="rec"><tr><th>라운드</th><th>문제</th><th>우리 어림</th><th>실제 값</th><th>차이</th><th>어떻게 어림했나요?</th></tr>{rows}</table>
<h3>어림하는 방법 <span class="tg">3~4</span></h3><ul class="pr"><li>몇백으로 어림: 387 + 412 → 400 + 400 = 800</li><li>몇십으로 어림: 48 × 7 → 50 × 7 = 350</li><li>점 세기: 10개쯤 되는 묶음 하나를 보고, 그런 묶음이 몇 개인지 세어요</li></ul>
<h3>어림하는 방법 <span class="tg">5~6</span></h3><ul class="pr"><li>반올림해서 곱하기: 47 × 38 → 50 × 40 = 2000</li><li>나눗셈 몫: 1335 ÷ 22 → 1300 ÷ 20 = 65쯤</li><li>분수만큼: 472의 3/8 → 480 ÷ 8 × 3 = 180쯤</li></ul>
<h3>생각해 보기</h3><ol class="pr"><li>어림한 값이 실제 값보다 컸던 까닭은? <span class="ln"></span></li><li>다음에는 어느 자리까지 어림하면 더 가까울까요? <span class="ln"></span></li></ol></div>""")
COLS='가나다라마바사아'
def sea(n):
  return '<table class="sea"><tr><th></th>'+''.join(f'<th>{COLS[c]}</th>' for c in range(n))+'</tr>'+''.join(f'<tr><th>{r+1}</th>'+'<td></td>'*n+'</tr>' for r in range(n))+'</table>'
pages.append(f"""<div class="page">{XH("7차시(추가) 보물섬 좌표","모둠 지도 · 한 장에 2모둠")}
<p class="rule">웹앱에 나온 숫자를 그 칸에 옮겨 적어요. 숫자 = 가장 가까운 보물까지 <b>가로 칸 수 + 세로 칸 수</b>. 그 숫자만큼 떨어진 칸들을 연필로 표시하면 보물 칸이 좁혀져요.</p>
<div class="seas"><div><div class="who">모둠 <span></span></div>{sea(8)}</div><div><div class="who">모둠 <span></span></div>{sea(8)}</div></div>
<p class="sm">3~4학년군은 가~바, 1~6만 써요(6×6, 보물 2개) · 5~6학년군은 8×8 전체(보물 3개).</p>
<h3>생각해 보기</h3><ol class="pr"><li>‘라4’ 칸의 숫자가 1이었다면, 보물이 있을 수 있는 칸을 모두 쓰세요. <span class="ln"></span></li><li>숫자가 큰 칸 다음에는 어디를 고르면 좋을까요? 까닭은? <span class="ln"></span></li></ol></div>""")
EX2=[('5차시 수 빙고','어떤 수를 빙고판에 넣었을 때 유리했나요? 까닭은?'),('6차시 어림 저격','오늘 가장 잘 어림한 방법을 식으로 써 보세요.'),('7차시 보물섬 좌표','숫자 단서로 보물 칸을 좁힌 방법을 설명해 보세요.')]
one2=''.join(f'<div class="exit"><div class="eh"><b>출구 카드</b> · {ch}</div><p>이름 <span class="bl"></span></p><p>1. {q}</p><div class="ln2"></div><p>2. 오늘 나의 참여: ○ 조금 ○ 보통 ○ 열심히</p></div>' for ch,q in EX2)
pages.append(f'<div class="page exits">{one2}<div class="exit"><div class="eh"><b>출구 카드</b> · 추가 차시 (자유)</div><p>이름 <span class="bl"></span></p><p>1. 오늘 게임에서 쓴 수학 개념은?</p><div class="ln2"></div><p>2. 다음에 바꿔 볼 전략은?</p><div class="ln2"></div></div></div>')
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:'Noto Sans KR',sans-serif;color:#121418;background:#888}
.page{width:210mm;height:297mm;padding:14mm 14mm 12mm;background:#fff;margin:0 auto 6mm;page-break-after:always;break-after:page;position:relative;overflow:hidden;font-size:11.5pt}
header{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #3D6BFF;padding-bottom:3mm;margin-bottom:3mm;font-size:12pt}header b{font-family:'Do Hyeon';font-size:17pt;color:#3D6BFF;font-weight:400}
.kind{background:#121418;color:#fff;border-radius:6px;padding:1mm 3mm;font-size:10pt}
.who{display:flex;gap:6mm;font-size:11pt;margin-bottom:3mm}.who span{display:inline-block;width:32mm;border-bottom:1px solid #333}.who span.s{width:28mm}
.rule{background:#EEF2FF;border-radius:6px;padding:2.5mm 4mm;margin:0 0 3mm;font-size:10.5pt}
h3{font-family:'Do Hyeon';font-weight:400;font-size:15pt;margin:4mm 0 2mm;color:#121418}.tg{display:inline-block;background:#3D6BFF;color:#fff;border-radius:8px;padding:0 4mm;font-weight:400}
.mut{color:#666}.sm{font-size:9pt;margin:1mm 0}
.bd{display:grid;gap:2mm;width:70mm}.tl{border:2px solid #333;border-radius:4mm;aspect-ratio:1;display:grid;place-items:center;font-family:'Do Hyeon';font-size:19pt;position:relative}.tl small{position:absolute;left:2mm;top:1mm;font:700 9pt 'Noto Sans KR';color:#666}
table.rec{border-collapse:collapse;width:100%;font-size:10.5pt}table.rec th,table.rec td{border:1px solid #888;padding:1.2mm 2mm;text-align:center;height:7mm}table.rec th{background:#F1F3F7}table.rec td.w{width:45%}
table.big td{height:12mm}
.pr{margin:0;padding-left:6mm;line-height:2}.bl{display:inline-block;min-width:30mm;border-bottom:1px solid #333}.ln{display:block;border-bottom:1px solid #333;height:7mm}
.think{margin-top:3mm}
.cards{display:flex;gap:2mm}.cards span{width:13mm;height:16mm;border:2px solid #3D6BFF;border-radius:2mm;display:grid;place-items:center;font-family:'Do Hyeon';font-size:16pt}
.cutgrid{display:grid;grid-template-columns:repeat(10,1fr);gap:0;margin-top:4mm}.cut{border:1px dashed #666;height:30mm;display:grid;place-items:center;font-family:'Do Hyeon';font-size:30pt;color:#3D6BFF}
.tal td,.tal th{padding:1mm;font-size:9.5pt}
.bars{display:grid;grid-template-columns:repeat(11,1fr);gap:1.5mm;height:32mm;align-items:end;border-bottom:1px solid #333;background:repeating-linear-gradient(to top,#fff 0 3.7mm,#e3e7ef 3.7mm 3.9mm)}.bars>div{display:flex;flex-direction:column;align-items:center;height:100%}.bars .col{flex:1}.bars span{font-size:9pt}
.six{width:auto}.six td,.six th{width:10mm;height:6.5mm;padding:0}
.exits{display:grid;grid-template-rows:repeat(4,1fr);gap:0;padding:8mm 12mm}.exit{border:1px dashed #666;padding:3mm 5mm;font-size:10.5pt}.exit p{margin:1mm 0}.eh{font-size:11pt;color:#3D6BFF}.ln2{border-bottom:1px solid #333;height:7mm}
.cover h1{font-family:'Do Hyeon';font-weight:400;font-size:46pt;margin:10mm 0 2mm;color:#3D6BFF}.cover .sub{font-size:14pt;margin:0 0 8mm}
table.toc{border-collapse:collapse;width:100%;font-size:11pt}table.toc th,table.toc td{border-bottom:1px solid #ccc;padding:2mm;text-align:left}
.box{border:2px solid #3D6BFF;border-radius:4mm;padding:4mm 6mm;margin-top:8mm;font-size:11pt}.fine{position:absolute;bottom:12mm;left:14mm;right:14mm;font-size:8.5pt;color:#666}
.slips{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px dashed #666;border-left:1px dashed #666}.slip{border-right:1px dashed #666;border-bottom:1px dashed #666;height:37mm;padding:2mm;display:flex;flex-direction:column;font-size:8.5pt;color:#666}.slip b{flex:1}
.ans{margin:0 0 1mm;padding-left:6mm;font-size:9.5pt;line-height:1.35}.anscol{columns:2;column-gap:8mm}.anscol h3{font-size:12pt;margin:2mm 0 1mm;break-after:avoid}
table.bingo{border-collapse:collapse;margin:2mm auto}table.bingo td{width:22mm;height:22mm;border:2px solid #121418}table.rec td.w2{width:28%}
.bgo{height:110mm}.cutline{border-top:1px dashed #666;margin:2mm 0 4mm}
.seas{display:grid;grid-template-columns:1fr 1fr;gap:6mm}table.sea{border-collapse:collapse;width:100%}table.sea th{font-size:10pt;padding:0;height:9mm}table.sea td{border:1px solid #333;height:9.2mm}
@media print{body{background:#fff}.page{margin:0}}'''
open(D+'/worksheets.html','w').write(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>마인드 리그 활동지</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Noto+Sans+KR:wght@400;700;900&display=swap"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
print(len(pages),'pages')
