F="font-family=\"Black Han Sans, Noto Sans KR, sans-serif\""
def tile(x,y,t,fill='#F7F0F1',ink='#0C090B',w=96,h=120,fs=78):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}"/><text x="{x+w/2}" y="{y+h*0.73}" {F} font-size="{fs}" fill="{ink}" text-anchor="middle">{t}</text>'
def txt(x,y,t,fs=44,fill='#F7F0F1',anc='middle'):
  return f'<text x="{x}" y="{y}" {F} font-size="{fs}" fill="{fill}" text-anchor="{anc}">{t}</text>'
def stone(x,y,r=30,fill='#9A7D85'):
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><circle cx="{x-r*.3}" cy="{y-r*.3}" r="{r*.3}" fill="#E9DCDF" opacity=".5"/>'
def coin(x,y,r=34,t=''):
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2C14E" stroke="#B8862A" stroke-width="5"/>'+(txt(x,y+12,t,32,'#5a3d00') if t else '')
def svg(label,body): return f'<svg viewBox="0 0 456 330" aria-label="{label}">{body}</svg>'
G=[]
# 1 숫자 탐정
G.append(dict(id='s1v',no=1,t='숫자 탐정',steps=[
 ('비밀 수가 숨어 있어요',"서로 다른 숫자 3개. 예시의 정답은 3 2 7!",svg('물음표 카드 세 장과 예시 정답 3 2 7',''.join(tile(60+i*120,40,'?','#E3263A','#F7F0F1') for i in range(3))+txt(228,250,'예시 정답',34,'#9A7D85')+''.join(txt(132+i*96,305,d,52,'#F2C14E') for i,d in enumerate('327')))),
 ('모둠이 수를 말해요',"우리 모둠의 추측: 1 2 3",svg('추측한 수 1 2 3 카드',''.join(tile(60+i*120,90,d) for i,d in enumerate('123'))+txt(228,290,'추측!',44,'#F2C14E'))),
 ('단서를 받아요',"2는 자리까지 맞음(스트라이크), 3은 숫자만 맞음(볼)",svg('1 2 3 아래 2는 스트라이크, 3은 볼 표시',''.join(tile(60+i*120,30,d,['#2A1C22','#3EE0B5','#F2C14E'][i],['#9A7D85','#0C090B','#0C090B'][i]) for i,d in enumerate('123'))+txt(228,228,'1 스트라이크',48,'#3EE0B5')+txt(228,298,'1 볼',48,'#F2C14E')))]))
# 2 목표수
G.append(dict(id='s2v',no=2,t='목표수 만들기',steps=[
 ('카드 4장이 나와요',"8, 3, 2, 1을 모두 한 번씩 써요",svg('숫자 카드 8 3 2 1',''.join(tile(22+i*106,95,d,w=94,h=124) for i,d in enumerate('8321')))),
 ('목표수를 확인해요',"이 카드로 24를 만들어 볼까요?",svg('빨간 원 안의 목표수 24','<circle cx="228" cy="165" r="140" fill="#E3263A"/>'+txt(228,205,'24',130))),
 ('식을 완성해요',"괄호를 쓰면 계산 순서가 바뀌어요",svg('식 (8−2)×(3+1)=24',txt(228,120,'(8−2)×(3+1)',62)+txt(228,200,'= 6 × 4',52,'#CDB9BE')+txt(228,290,'= 24 정답!',62,'#3EE0B5')))]))
# 3 마지막 돌
pile=''.join(stone(70+(i%6)*63,60+(i//6)*62) for i in range(21))
G.append(dict(id='s3v',no=3,t='마지막 돌',steps=[
 ('돌 21개로 시작해요',"두 모둠이 번갈아 가져가요",svg('돌 21개 더미',pile[:]+'' )),
 ('한 번에 1~3개',"몇 개 가져갈지 모둠이 정해요",svg('1개, 2개, 3개 묶음',stone(80,150,34)+stone(196,150,34)+stone(260,150,34)+stone(358,120,30)+stone(410,150,30)+stone(358,180,30)+txt(80,280,'1개',44,'#F2C14E')+txt(228,280,'2개',44,'#F2C14E')+txt(384,280,'3개',44,'#F2C14E'))),
 ('마지막 돌을 가지면 져요',"마지막 1개를 상대에게 남겨야 이겨요",svg('마지막 돌 하나에 빨간 X',stone(228,150,90)+'<path d="M140 62l176 176M316 62L140 238" stroke="#E3263A" stroke-width="22" stroke-linecap="round"/>'+txt(228,312,'가져가면 패배',44,'#E3263A')))]))
# 4 비밀 경매
G.append(dict(id='s4v',no=4,t='비밀 경매',steps=[
 ('코인 10개로 시작',"보물 5개에 나눠 써요. 피스와는 달라요",svg('금화 열 개',''.join(coin(70+(i%5)*79,110+(i//5)*90) for i in range(10))+txt(228,310,'10코인',48,'#F2C14E'))),
 ('몰래 금액을 적어요',"숫자 카드를 엎어 두고 동시에 뒤집어요",svg('엎어 둔 숫자 카드 4','<rect x="98" y="30" width="260" height="210" rx="20" fill="#F7F0F1"/><rect x="98" y="30" width="260" height="210" rx="20" fill="none" stroke="#9A7D85" stroke-width="8"/>'+txt(228,190,'4',150,'#0C090B')+txt(228,305,'쉿! 비밀',44,'#F2C14E'))),
 ('가장 많이 쓴 모둠이 낙찰',"최고 금액이 같으면 무효!",svg('막대 그래프 4, 2, 3 중 4가 낙찰',''.join(f'<rect x="40" y="{40+i*90}" width="{w}" height="60" rx="12" fill="{c}"/>'+txt(60+w,82+i*90,v,44,'#F7F0F1','start') for i,(w,c,v) in enumerate([(250,'#F2C14E','4 낙찰'),(125,'#4CC9F0','2'),(188,'#4CC9F0','3')]))))]))
# 5 신뢰의 저울
def duo(a,b,sa,sb):
  ca={'협력':'#3EE0B5','배신':'#E3263A'}
  return ''.join(f'<rect x="{x}" y="40" width="180" height="150" rx="24" fill="{ca[c]}"/>'+txt(x+90,135,c,54,'#0C090B')+txt(x+90,275,s,72,ca[c]) for x,c,s in [(30,a,sa),(246,b,sb)])
G.append(dict(id='s5v',no=5,t='신뢰의 저울',steps=[
 ('둘 다 협력하면',"두 모둠 모두 +2, 함께 웃어요",svg('협력 협력, 각각 +2',duo('협력','협력','+2','+2'))),
 ('한쪽만 배신하면',"배신한 쪽 +3, 믿은 쪽은 0",svg('배신 +3, 협력 0',duo('배신','협력','+3','0'))),
 ('둘 다 배신하면',"둘 다 0. 아무도 얻지 못해요",svg('배신 배신, 둘 다 0',duo('배신','배신','0','0')))]))
# 6 하노이
def tower(cx,disks,base=290):
  s=f'<rect x="{cx-6}" y="70" width="12" height="{base-70}" rx="6" fill="#5A3A42"/>'
  cols={3:'#E3263A',2:'#F2C14E',1:'#3EE0B5'}
  for k,d in enumerate(disks): w=40+d*32; s+=f'<rect x="{cx-w/2}" y="{base-26-k*30}" width="{w}" height="26" rx="8" fill="{cols[d]}"/>'
  return s
pegs=lambda a,b,c:'<rect x="10" y="290" width="436" height="14" rx="7" fill="#2A1C22"/>'+tower(80,a)+tower(228,b)+tower(376,c)
G.append(dict(id='s6v',no=6,t='하노이의 탑',steps=[
 ('왼쪽 탑에서 출발',"원판을 모두 오른쪽 기둥으로 옮겨요",svg('왼쪽 기둥에 원판 3개',pegs([3,2,1],[],[]))),
 ('큰 원판은 아래로',"작은 원판 위에 큰 원판은 안 돼요",svg('작은 원판 위 큰 원판 금지',pegs([3],[1],[])+'<rect x="164" y="150" width="128" height="26" rx="8" fill="#F2C14E" opacity=".9"/><path d="M178 110l100 100M278 110L178 210" stroke="#E3263A" stroke-width="16" stroke-linecap="round"/>')),
 ('최소 7번에 도전!',"원판 3개는 7번이면 옮길 수 있어요",svg('오른쪽 기둥에 탑 완성, 7번',pegs([],[],[3,2,1])+txt(150,60,'7번!',56,'#F2C14E')))]))
# 7 소수의 선택
def card(x,y,t,c,ink='#0C090B',w=170,h=200): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{c}"/>'+txt(x+w/2,y+h*0.66,t,90,ink)
G.append(dict(id='s7v',no=7,t='소수의 선택',steps=[
 ('두 가지 중 하나',"예: A 짜장면 vs B 짬뽕",svg('A 카드와 B 카드',card(40,50,'A','#4CC9F0')+card(246,50,'B','#E3263A','#F7F0F1')+txt(125,300,'짜장면',40)+txt(331,300,'짬뽕',40))),
 ('모둠마다 몰래 골라요',"다른 모둠이 뭘 고를지 예상해요",svg('뒤집힌 카드 여섯 장',''.join(f'<rect x="{30+(i%3)*140}" y="{30+(i//3)*140}" width="116" height="120" rx="16" fill="#2A1C22" stroke="#5A3A42" stroke-width="5"/>'+txt(88+(i%3)*140,112+(i//3)*140,'?',64,'#9A7D85') for i in range(6)))),
 ('적은 쪽이 이겨요',"A 2모둠, B 4모둠이면 A 승리!",svg('A 두 모둠, B 네 모둠, A 승리',''.join(f'<circle cx="{60+i*70}" cy="80" r="28" fill="#4CC9F0"/>' for i in range(2))+txt(380,95,'A 2',52,'#4CC9F0')+''.join(f'<circle cx="{60+i*70}" cy="190" r="28" fill="#E3263A"/>' for i in range(4))+txt(380,205,'B 4',52,'#E3263A')+txt(228,305,'A 승리!',56,'#3EE0B5')))]))
# 8 최종 결전
G.append(dict(id='s8v',no=8,t='최종 결전',steps=[
 ('피스 순위 발표',"생활동 상위 2모둠이 결승에!",svg('1, 2, 3위 시상대','<rect x="168" y="90" width="120" height="210" rx="10" fill="#F2C14E"/><rect x="40" y="160" width="120" height="140" rx="10" fill="#CDB9BE"/><rect x="296" y="200" width="120" height="100" rx="10" fill="#9A7D85"/>'+txt(228,170,'1',90,'#0C090B')+txt(100,240,'2',80,'#0C090B')+txt(356,270,'3',70,'#0C090B'))),
 ('네 자리 숫자 탐정',"결승 승리 모둠은 피스 5개!",svg('물음표 카드 네 장',''.join(tile(14+i*110,90,'?','#E3263A','#F7F0F1',w=98) for i in range(4))+txt(228,300,'결승전',48,'#F2C14E'))),
 ('우리 모둠 전략 발표',"가장 기억에 남는 전략을 말해요",svg('마이크와 말풍선','<rect x="190" y="60" width="76" height="130" rx="38" fill="#F7F0F1"/><path d="M160 150a68 68 0 0 0 136 0" stroke="#F7F0F1" stroke-width="12" fill="none"/><rect x="222" y="218" width="12" height="50" fill="#F7F0F1"/><rect x="180" y="268" width="96" height="14" rx="7" fill="#F7F0F1"/><path d="M310 40h120v80h-70l-30 26v-26h-20z" fill="#F2C14E"/>'+txt(370,95,'전략!',34,'#0C090B')))]))
for g in G:
  steps=''.join(f'<div class="vstep">{s}<h3><span class="n">{i+1}</span> {h}</h3><p>{p}</p></div>' for i,(h,p,s) in enumerate(g['steps']))
  open(f'slides/{g["id"]}.html','w').write(f'<section id="{g["id"]}" class="vis">\n<p class="eyebrow">{g["no"]}차시 · 그림으로 보는 게임 방법</p>\n<h2>{g["t"]}</h2>\n<div class="row3">{steps}</div>\n<aside>학생들이 함께 보는 화면입니다. 그림을 하나씩 가리키며 “1번, 2번, 3번” 순서로 규칙을 설명해 주세요. 예시 숫자는 설명용입니다.</aside>\n</section>\n')
print('ok')
