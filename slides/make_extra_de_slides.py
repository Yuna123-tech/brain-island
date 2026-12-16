# 추가 매치 D(수 피라미드)·E(마방진 금고) 슬라이드: python3 slides/make_extra_de_slides.py → project/slides + deck.json
import json,os
D=os.path.dirname(os.path.abspath(__file__));P=D+'/project'
U={'g11':'aa5663499970cd613c8875b9b0e7e1ca','g12':'e9f4b87bce8b6579432ee22b1cd4336c','g13':'0e7e8cfe3fc7c0268da84f0536eb7950','g14':'b1996996787ca5293bb166828d3b7f17','exile':'f5a8ea2617ced06c8a41207799005b21'}
F='font-family="Black Han Sans, Noto Sans KR, sans-serif"'
def t(x,y,s,fs=44,c='#F7F0F1'): return f'<text x="{x}" y="{y}" {F} font-size="{fs}" fill="{c}" text-anchor="middle">{s}</text>'
def box(x,y,s,w=70,h=56,hid=False,c=None):
  st='#F2C14E' if hid else '#5A3A42';fill='#0C090B' if hid else '#2A1C22'
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{c or st}" stroke-width="4" {"stroke-dasharray=\"8 6\"" if hid else ""}/>'+t(x+w/2,y+h*0.72,s,34,'#F2C14E' if hid and s=='?' else ('#3EE0B5' if c else '#F7F0F1'))
def svg(lbl,b): return f'<svg viewBox="0 0 456 330" aria-label="{lbl}">{b}</svg>'
def pyr(rows,ox=228,y0=30,w=70,h=56,g=8):
  out='';L=len(rows)
  for ri,row in enumerate(rows):
    n=len(row);x0=ox-(n*w+(n-1)*g)/2
    for i,(v,hid,c) in enumerate(row): out+=box(x0+i*(w+g),y0+ri*(h+g),v,w,h,hid,c)
  return out
M=[('D','x4','g11','수 피라미드','아래 두 칸의 합이 위 칸, 빈칸을 모두 채워라',
  ['수학 · 덧셈과 뺄셈의 관계','추론'],
  ['위 칸의 수는 바로 아래 두 칸의 합이에요.','? 칸을 모두 채워요. 아래 칸이 비면 <b class="gold">뺄셈</b>으로 거꾸로!','모든 모둠이 키트 풀이판(11쪽)에 동시에 풀고 손을 들어요.','정답 공개 후 맞힌 순서대로 <b class="gold">피스 3 · 2 · 1개</b>.'],
  '덧셈과 뺄셈의 관계를 이용해 빈칸의 수를 구할 수 있다.','“아래 칸이 비어 있을 땐 무엇을 해야 할까?”',
  '3~4학년군: 덧셈 3층(연습)·4층 / 5~6학년군: 덧셈 5층, 소수 4층(소수 한 자리). 덧셈식을 뺄셈식으로 바꾸는 과정을 소리 내어 말하게 하면 [4수01-03]과 연결됩니다.',
  [('위 칸 = 아래 두 칸의 합','8 = 3 + 5',svg('3과 5 위에 8',pyr([[('8',False,None)],[('3',False,None),('5',False,None)]],y0=60,w=110,h=80))),
   ('빈칸은 거꾸로','12 − 5 = 7',svg('12 아래 ?와 5',pyr([[('12',False,None)],[('?',True,None),('5',False,None)]],y0=40,w=110,h=80)+t(228,290,'12 − 5 = 7',48,'#3EE0B5'))),
   ('다 채우면 손!','먼저 맞힌 순서대로 피스',svg('완성된 피라미드',pyr([[('20',False,None)],[('9',False,None),('11',False,'#3EE0B5')],[('4',False,None),('5',False,'#3EE0B5'),('6',False,None)]],y0=40)+t(228,300,'+3 · +2 · +1',40,'#F2C14E')))],
  [(5,'도입','“8을 두 수의 합으로 나타내 볼까?”'),(5,'규칙·시범','3층 연습판 함께 풀기'),(18,'메인 매치','새 피라미드 3판: 모든 모둠이 키트 풀이판에 동시에 풀기 → 도착 순서 → 정답 공개'),(6,'감옥 매치 ∥ 층별 과제','앞 책상 결투와 전자칠판 과제를 동시에'),(6,'정리','덧셈식 ↔ 뺄셈식 바꾸기, 출구 카드')],
  '키트 11쪽 수 피라미드 풀이판','칸마다 계산하는 사람을 돌아가며 바꾸기','빈칸을 뺄셈으로 구하는 까닭을 말하는가',
  ['<b>모드</b>(3~4: 3층·4층 / 5~6: 5층·소수 4층)를 고르고 <b>새 피라미드</b>.','다 푼 모둠이 손을 들면 <b>도착 순서</b>의 모둠 이름을 차례로 눌러요.','<b>정답 공개</b> → 모둠 풀이판을 보고 <b>맞음/틀림</b>.','<b>맞힌 순서대로 피스 지급</b>(3 · 2 · 1).'],'막힌 모둠이 많으면 ? 칸 하나를 눌러 힌트로 열어 주세요.'),
 ('E','x5','g12','마방진 금고','모든 줄의 합이 같아지면 금고가 열린다',
  ['수학 · 덧셈과 합 비교','추론과 문제 해결'],
  ['3×3 칸에 주어진 아홉 수를 한 번씩 넣어요.','가로·세로·대각선, 여덟 줄의 합이 <b class="gold">모두 같게</b>!','가운데 칸과 한 줄의 합이 첫 단서예요.','키트 풀이판에 동시에 풀고, 맞힌 순서대로 <b class="gold">피스 3 · 2 · 1개</b>.'],
  '여러 수의 합을 비교하며 조건에 맞게 수를 배치할 수 있다.','“가운데 칸에는 왜 한가운데 수가 들어갈까?”',
  '3~4학년군: 1~9(한 줄의 합 15)와 연속된 9개 수, 한 줄의 합을 알려 줍니다. 5~6학년군: 일정하게 커지는 수·소수 0.1씩 커지는 수, 한 줄의 합을 직접 구합니다(아홉 수의 합 ÷ 3).',
  [('아홉 수를 한 번씩','빈칸에 들어갈 수 고르기',svg('3×3 칸',''.join(f'<rect x="{108+(k%3)*82}" y="{20+(k//3)*82}" width="74" height="74" rx="10" fill="{"#2A1C22" if k in (0,4,8) else "#0C090B"}" stroke="{"#5A3A42" if k in (0,4,8) else "#F2C14E"}" stroke-width="4"/>' for k in range(9))+t(145,75,'2',40)+t(227,157,'5',40)+t(309,239,'8',40)+t(228,316,'1 ~ 9',30,'#C4ADB3'))),
   ('여덟 줄의 합이 같게','가로 3 · 세로 3 · 대각선 2',svg('2 7 6 합 15',''.join(f'<rect x="{30+k*100}" y="80" width="88" height="88" rx="12" fill="#2A1C22" stroke="#3EE0B5" stroke-width="4"/>'+t(74+k*100,140,v,48) for k,v in enumerate(['2','7','6']))+t(370,140,'= 15',48,'#F2C14E'))),
   ('금고 열림!','맞힌 순서대로 피스',svg('완성된 마방진',''.join(f'<rect x="{108+(k%3)*82}" y="{14+(k//3)*82}" width="74" height="74" rx="10" fill="#2A1C22" stroke="#3EE0B5" stroke-width="4"/>'+t(145+(k%3)*82,66+(k//3)*82,v,38) for k,v in enumerate('276951438'))+t(228,316,'+3 · +2 · +1',34,'#F2C14E')))],
  [(5,'도입','“1부터 9까지 더하면?” (45)'),(5,'규칙·시범','한 줄 합 15 확인, 가운데 수 찾기'),(18,'메인 매치','새 금고 3판: 모든 모둠이 키트 풀이판에 동시에 풀기 → 도착 순서 → 정답 공개'),(6,'감옥 매치 ∥ 층별 과제','앞 책상 결투와 전자칠판 과제를 동시에'),(6,'정리','합이 같아지는 까닭 발표, 출구 카드')],
  '키트 11쪽 마방진 풀이판','한 사람이 넣고 다른 사람이 줄의 합 검산','여러 줄의 합을 비교하며 수를 옮기는가',
  ['<b>모드</b>를 고르고 <b>새 금고</b>. 미리 채워진 칸과 쓸 수 있는 수가 보여요.','다 푼 모둠 순서대로 <b>도착 순서</b>를 눌러요.','<b>정답 공개</b> → 풀이판을 보고 <b>맞음/틀림</b>.','<b>맞힌 순서대로 피스 지급</b>(3 · 2 · 1).'],'5~6학년군은 한 줄의 합이 ?로 가려져 있어요. 아홉 수의 합 ÷ 3으로 구하게 해 주세요.'),
]

def grid_svg(n,cells,axis):
  u=min(36,260//n);x0=228-n*u/2;y0=165-n*u/2;o=''
  for r in range(n):
    for c in range(n):
      col=cells.get((r,c),'#0C090B');o+=f'<rect x="{x0+c*u}" y="{y0+r*u}" width="{u-3}" height="{u-3}" fill="{col}" stroke="#5A3A42" stroke-width="1.5"/>'
  if axis: o+=f'<path d="M{x0+n*u/2-1.5} {y0-10}V{y0+n*u+8}" stroke="#E3263A" stroke-width="5"/>'
  return o
G='#F2C14E'
half={(0,1):G,(1,0):G,(1,2):G,(2,1):G,(3,2):G,(4,0):G}
full=dict(half);full.update({(r,5-c):v for (r,c),v in half.items()})
M+=[('유1','x6','g13','대칭 퍼즐','접으면 꼭 겹치게, 남은 절반을 완성하라',['수학 · 도형 뒤집기 / 선대칭·점대칭','관찰'],
  ['화면에는 그림의 <b class="gold">절반</b>만 색칠되어 있어요. 빨간 선은 대칭축!','대칭축으로 접었을 때 꼭 겹치도록 나머지를 색칠해요(점대칭은 반 바퀴 돌려도 같게).','유배지 모둠이 키트 12쪽에 동시에 풀고 손을 들어요.','못 맞혔거나 가장 늦게 맞힌 모둠이 집니다 → <b class="gold">심판단</b>.'],
  '대칭축이나 대칭의 중심을 기준으로 도형을 완성할 수 있다.','“대칭축에서 한 칸 떨어진 칸은 반대쪽에서 어디에 생길까?”',
  '3~4학년군: 6×6, 세로·가로 대칭축(뒤집기와 연결). 5~6학년군: 8×8, 선대칭(한 축·두 축)과 점대칭, 색 두 가지. 유배지 모둠이 메인 매치 시간에 책상에서 진행합니다.',
  [('절반만 보여요','빨간 선 = 대칭축',svg('절반',grid_svg(6,half,True))),('접으면 겹치게','반대쪽 같은 거리에 색칠',svg('완성',grid_svg(6,full,True))),('늦거나 틀리면','심판단으로',svg('심판단',t(228,150,'심판단',64,'#7AA7FF')+t(228,230,'판정 · 기록 · 해설',30,'#C4ADB3')))],
  None,'','','',['유배지에 두 모둠 이상이면 <b>유배지 매치 · 부활의 문</b> → <b>대칭 퍼즐</b>.','<b>모드</b>를 고르고 <b>새 퍼즐</b>. 다 푼 모둠은 <b>다 풀었어요</b>.','<b>정답 공개</b> → 맞음/틀림 → <b>진 모둠 → 심판단</b>.','혼자 남은 모둠은 <b>부활의 문</b>에 도전해요.'],'유배지 모둠이 한 모둠뿐이면 연습용으로 쓰고 피스를 줄 수 있어요.'),
 ('유2','x7','g14','틀린 그림 찾기','두 그림의 다른 곳을 칸 이름으로 찾아라',['수학 · 도형 관찰과 비교','위치 나타내기'],
  ['두 그림에서 모양·색·크기가 다르거나 <b class="gold">없어진</b> 곳을 찾아요.','찾은 곳을 칸 이름(예: <b class="gold">C2</b>)으로 쪽지에 적어요.','3~4학년군 5군데, 5~6학년군 7군데. 다 찾으면 손을 들어요.','못 찾았거나 가장 늦게 맞힌 모둠이 집니다 → <b class="gold">심판단</b>.'],
  '모양, 색, 크기를 비교하고 위치를 칸 이름으로 나타낼 수 있다.','“어떤 순서로 살피면 빠뜨리지 않을까?”',
  '가로 A~F, 세로 1~4 칸 이름으로 답하게 해 위치 표현을 연습합니다. 정답 공개 때 화면에 다른 곳이 동그라미로 표시돼요.',
  [('두 그림 비교','모양 · 색 · 크기 · 없어짐',svg('두 그림','<rect x="30" y="60" width="180" height="200" rx="14" fill="#1A1216"/><rect x="246" y="60" width="180" height="200" rx="14" fill="#1A1216"/><circle cx="120" cy="130" r="30" fill="#F2C14E"/><circle cx="336" cy="130" r="30" fill="#E3263A"/><rect x="95" y="185" width="50" height="50" fill="#3EE0B5"/><rect x="311" y="185" width="50" height="50" fill="#3EE0B5"/>')),('칸 이름으로','예: C2',svg('C2',t(228,190,'C2',120,'#F2C14E'))),('늦거나 틀리면','심판단으로',svg('심판단',t(228,150,'심판단',64,'#7AA7FF')+t(228,230,'판정 · 기록 · 해설',30,'#C4ADB3')))],
  None,'','','',['<b>유배지 매치 · 부활의 문</b> → <b>틀린 그림 찾기</b>.','<b>새 그림</b>. 다 찾은 모둠은 <b>다 찾았어요</b> 대신 <b>다 풀었어요</b>를 눌러요.','<b>정답 공개</b>: 다른 곳에 동그라미 → 맞음/틀림.','<b>진 모둠 → 심판단</b>.'],'모둠 쪽지의 칸 이름이 정답과 모두 같아야 ‘맞음’이에요.'),
]
ids=[]
for (L,x,g,title,sub,tags,rules,goal,q,aside,vis,blocks,mat,inc,obs,wst,tip) in M:
  lab='유배지 매치' if L.startswith('유') else f'추가 매치 {L}'
  assert blocks is None or sum(b[0] for b in blocks)==40
  d='d'+x[0]+x[1:].replace('x','');dx='dx'+x[1:];px='px'+x[1:];wx='wx'+x[1:]
  S={}
  S[dx]=f'<section id="{dx}" class="divider">\n<p class="dbig">{L[0]}</p>\n<p class="dno">{lab}</p>\n<h1>{title}</h1>\n<p class="dsub">{sub}</p>\n<p class="dtags"><span>{lab}</span><span>{tags[0]}</span></p>\n<aside>{lab} 시작. 제목을 함께 읽고 지난 차시 피스 순위와 섬 지도를 잠깐 확인한 뒤 게임 설명으로 넘어가세요.</aside>\n</section>\n'
  t0=0;bh=''
  for m,h,p in (blocks or []):
    bh+=f'<div class="blk{" par" if "∥" in h else ""}" style="flex:{m}"><span class="min">{t0}–{t0+m}분</span><h3>{h}</h3><p>{p}</p></div>';t0+=m
  S[px]=f'<section id="{px}" class="plan">\n<p class="eyebrow">{lab} · 40분 수업 흐름 (교사용)</p>\n<h2>{goal[:-1]}</h2>\n<div class="tl">{bh}</div>\n<div class="pinfo"><div class="card"><h3>준비물</h3><p>{mat}</p></div><div class="card"><h3>모두 참여 장치</h3><p>{inc}</p></div><div class="card"><h3>관찰 포인트(과정 평가)</h3><p>{obs}</p></div></div>\n<aside>모둠전(6모둠, 모둠당 4명 안팎)으로 운영합니다. 상단 ‘대표 N번’ 버튼으로 라운드마다 대표 번호를 바꿔 주세요. 초록 테두리 블록은 두 활동을 동시에 진행하는 시간입니다.</aside>\n</section>\n'
  S[x]=f'<section id="{x}" class="lesson">\n<p class="num">{L[0]}</p>\n<div class="lhead"><p class="eyebrow">{lab}</p><h2>{title}</h2><p class="lede">{sub}</p></div>\n<div class="cols lcols">\n<div class="col"><h3>게임 방법</h3><ol>\n'+''.join(f'<li>{r}</li>\n' for r in rules)+f'</ol></div>\n<div class="col"><h3>교과 연계</h3><p>{"".join(f"<span class=\"tag\">{y}</span>" for y in tags)}</p>\n<h3 style="margin-top:20px">학습 목표</h3><p>{goal}</p>\n<h3 style="margin-top:28px">생각 질문</h3><p class="q">{q}</p></div>\n</div>\n<aside>{aside}</aside>\n</section>\n'
  S[x+'v']=f'<section id="{x}v" class="vis">\n<p class="eyebrow">{lab} · 그림으로 보는 게임 방법</p>\n<h2>{title}</h2>\n<div class="row3">'+''.join(f'<div class="vstep">{s}<h3><span class="n">{i+1}</span> {h}</h3><p>{p}</p></div>' for i,(h,p,s) in enumerate(vis))+'</div>\n<aside>학생이 보는 화면입니다. 1, 2, 3 순서로 설명하세요.</aside>\n</section>\n'
  S[wx]=f'<section id="{wx}" class="guide">\n<p class="eyebrow">{lab} · 웹앱 사용법</p>\n<h2>웹앱에서 이렇게 진행해요</h2>\n<div class="gcols"><img src="/_blob/{U[g]}" alt="{title} 화면"><div class="gsteps"><ol>{"".join(f"<li>{s}</li>" for s in wst)}</ol><p class="gtip">{tip}</p></div></div>\n<aside>웹앱(브레인 아일랜드)을 전자칠판에 띄우고 이 순서대로 진행하세요. 버튼 이름은 굵게 표시했습니다.</aside>\n</section>\n'
  if blocks is None: del S[px]
  for k,v in S.items(): open(f'{P}/slides/{k}.html','w').write(v)
  ids.append((L,title,[k for k in [dx,px,x,x+'v',wx] if k in S]))
deck=json.load(open(P+'/deck.json'));o=deck['order']
for _,_,s in ids:
  for k in s:
    if k in o:o.remove(k)
i=o.index('d8')
for L,title,s in reversed(ids):
  o[i:i]=s
  deck['sections']['lx'+s[0][2:]]={'description':f'{"유배지 매치" if L.startswith("유") else "추가 매치 "+L} {title}: 제목, 설명과 교과 연계, 그림 방법, 웹앱 사용법','start':s[0]}
deck['order']=o
json.dump(deck,open(P+'/deck.json','w'),ensure_ascii=False,indent=1)
print(len(o))
