# 마인드 리그 수업 슬라이드 생성: python3 mind-league/slides/make_slides.py
import json,os
D=os.path.dirname(os.path.abspath(__file__))+'/project'; S=D+'/slides'; os.makedirs(S,exist_ok=True)
F='font-family="Do Hyeon, Noto Sans KR, sans-serif"'
def t(x,y,s,fs=44,c='#F3F5F8',a='middle'): return f'<text x="{x}" y="{y}" {F} font-size="{fs}" fill="{c}" text-anchor="{a}">{s}</text>'
def tile(x,y,s,c='#0D0F13',ink='#F3F5F8',w=96,h=96,fs=58,stroke='#333B48'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{c}" stroke="{stroke}" stroke-width="4"/>'+t(x+w/2,y+h*0.7,s,fs,ink)
def svg(lbl,b): return f'<svg viewBox="0 0 456 330" aria-label="{lbl}">{b}</svg>'
W={}
def put(id,html): W[id]=html; open(f'{S}/{id}.html','w').write(html)
order=[]
def add(id,html): order.append(id); put(id,html)
SRC='「마인드 리그」는 두뇌 서바이벌 예능 장르에서 영감을 받아 공개된 고전 게임 구조로 새로 만든 교실용 창작 게임이에요. 특정 방송의 공식 콘텐츠가 아니에요. CC BY-NC-SA 4.0'
add('cover',f'''<section id="cover" style="justify-content:center">
<svg aria-label="트로피와 숫자 카드, 주사위" viewBox="0 0 400 260" style="position:absolute;right:90px;top:200px;width:720px;height:468px"><rect x="40" y="200" width="320" height="18" rx="9" fill="#262c36"/><path d="M160 70h80v40a40 40 0 0 1-80 0z" fill="#ffc94a"/><rect x="190" y="150" width="20" height="30" fill="#ffc94a"/><rect x="165" y="178" width="70" height="20" rx="6" fill="#ff9f43"/><path d="M160 80h-22a22 22 0 0 0 22 30M240 80h22a22 22 0 0 1-22 30" stroke="#ffc94a" stroke-width="8" fill="none"/><g transform="rotate(-12 80 130)"><rect x="50" y="90" width="60" height="84" rx="10" fill="#3d6bff"/><text x="80" y="146" font-size="40" fill="#fff" text-anchor="middle" font-family="Do Hyeon">7</text></g><g transform="rotate(10 320 130)"><rect x="292" y="96" width="60" height="60" rx="12" fill="#f3f5f8"/><g fill="#121418"><circle cx="308" cy="112" r="6"/><circle cx="336" cy="140" r="6"/><circle cx="322" cy="126" r="6"/></g></g></svg>
<p class="eyebrow">학기말 교과 연계 두뇌 리그 · 초등 3~6학년 · 4차시</p>
<h1>마인드<br><span style="color:#3D6BFF">리그</span></h1>
<p class="lede" style="margin-top:32px;width:900px">계산하고, 비교하고, 예측하고, 가능성을 따지는 모둠 두뇌 대회</p>
<p class="foot">{SRC}</p>
<aside>학기말 4차시 동안 모둠별로 칩을 모으는 두뇌 리그입니다. 웹앱은 https://yuna123-tech.github.io/brain-island/mind-league/ 에서 열고, 활동지 PDF는 같은 주소의 worksheets 폴더에 있습니다.</aside></section>''')
add('overview','''<section id="overview" class="light">
<p class="eyebrow">4차시 + 추가 3차시(*) 한눈에 · 2022 개정 교육과정 연계</p>
<h2>무엇을 배우나요</h2>
<table>
<tr><th>차시</th><th>게임</th><th>3~4학년군</th><th>5~6학년군</th></tr>
<tr><td>1</td><td><b>세 칸의 합</b></td><td>세 수의 덧셈 · [4수01-03]</td><td>세 수의 합 / 곱+합 혼합 계산 · [6수01-01]</td></tr>
<tr><td>2</td><td><b>숫자 카드 입찰전</b></td><td>수의 크기 비교 · 카드 1~7</td><td>수의 크기 비교 · 카드 1~10 · 합리적 선택</td></tr>
<tr><td>3</td><td><b>마음 읽기 수</b></td><td>혼자인 가장 작은 수(1~20)</td><td>평균 × 1/2 (0~100) · 평균, [6수01-09] 분수의 곱셈</td></tr>
<tr><td>4</td><td><b>주사위 경주</b></td><td>두 수의 덧셈 · 자료 정리(그래프)</td><td>가능성 비교 · 경우의 수 탐색</td></tr>
<tr><td>5*</td><td><b>수 빙고</b></td><td>곱셈구구 · 수의 범위 · [4수01-04]</td><td>약수 · 배수 · 공약수 · 공배수 · [6수01-04·05]</td></tr>
<tr><td>6*</td><td><b>어림 저격</b></td><td>덧셈·뺄셈·곱셈 어림, 점 세기</td><td>곱셈·나눗셈 어림 · 분수만큼 [6수01-09]</td></tr>
<tr><td>7*</td><td><b>보물섬 좌표</b></td><td>위치 나타내기 · 6×6 · 덧셈</td><td>위치와 좌표 · 8×8 · 추론</td></tr>
<tr><td>★</td><td><b>시상식</b></td><td colspan="2">칩 순위 · 전략 발표(국어 · 근거 들어 말하기) · 상장·수료증</td></tr>
</table>
<aside>웹앱 모둠 설정에서 학년군을 고르면 문제 범위와 성취기준 표시가 바뀝니다. 성취기준 코드는 교육부 고시 제2022-33호 수학과 교육과정 기준이며, 교과서 단원에 맞춰 확인해 주세요. 평균·가능성은 5~6학년군 ‘자료와 가능성’ 영역입니다.</aside></section>''')
add('howto','''<section id="howto">
<p class="eyebrow">운영 방법 · 모둠전</p>
<h2>한 차시 40분, 이렇게 해요</h2>
<div class="cols" style="gap:20px;flex:none">
<div class="card" style="flex:1"><h3>3분 · 도입</h3><p>칩 순위·심판단 확인</p></div>
<div class="card" style="flex:1"><h3>4분 · 규칙</h3><p>규칙 영상이나 그림 슬라이드</p></div>
<div class="card" style="flex:1;border:3px solid #3D6BFF"><h3>17분 · 메인 매치</h3><p>웹앱 + 활동지 기록</p></div>
<div class="card" style="flex:1;border:3px solid #FFC94A"><h3>5분 · 칩 매치</h3><p>비밀 입찰</p></div>
<div class="card" style="flex:1;border:3px solid #FF6B5B"><h3>8분 · 결투 매치</h3><p>지목 → 3판 2선승 → 심판단</p></div>
<div class="card" style="flex:1"><h3>3분 · 성찰</h3><p>출구 카드</p></div>
</div>
<div class="cols" style="gap:20px;flex:none;margin-top:24px">
<div class="card" style="flex:1"><h3>모둠 번호 역할</h3><p>1 대표 · 2 기록 · 3 전략 · 4 시간·재료. 웹앱 위쪽 <b>대표 N번</b>을 라운드마다 눌러 바꿔요.</p></div>
<div class="card" style="flex:1"><h3>준비물</h3><p>활동지 PDF 인쇄 + 가위가 전부예요. 숫자 카드·비밀 쪽지·기록지·출구 카드는 활동지에, 주사위는 웹앱에</p></div>
</div>
<aside>칩은 그 컴퓨터 브라우저에 저장됩니다. 컴퓨터를 바꿀 때는 모둠 설정의 칩 백업을 쓰세요. 학생 개인정보는 필요 없습니다.</aside></section>''')
L=[
('1','세 칸의 합','세 칸을 골라 목표수를 완성하라',['수학 · 덧셈 / 혼합 계산','추론'],'g1',
 '세 수의 합(5~6: 곱+합)으로 목표수를 만드는 조합을 찾을 수 있다',
 [(5,'도입','칩 순위, 세 수의 덧셈 복습 1문제'),(5,'규칙·시범','A·B·C 칸 고르는 법 시범'),(20,'게임','2~3판. 활동지 연습판·기록표로 조합 찾기 → 대표가 칸 글자 발표'),(5,'개념 정리','활동지: 같은 목표수를 만드는 다른 방법 찾기'),(5,'성찰','출구 카드')],
 '활동지 1차시 모둠 기록지','기록자는 찾은 조합 식을 활동지에, 대표는 라운드마다 교체','덧셈(5~6: 계산 순서)을 바르게 쓰며 체계적으로 찾는가',
 ['숫자판에서 칸 세 개를 골라 목표수를 만들어요.','3~4: 세 수의 합 / 5~6: 세 수의 합, 또는 두 수의 곱 + 한 수','처음 찾은 조합 +1, 이미 나왔거나 틀리면 −1','“다 찾았다!”가 맞으면 +3. 점수 1·2·3위에 칩 5·3·2'],
 '“빠짐없이 찾으려면 어떤 순서로 살펴봐야 할까?”',
 [('숫자판과 목표수','A~I 칸에 숫자가 있어요',svg('3×3 숫자판과 목표 15',''.join(tile(14+(k%3)*104,14+(k//3)*104,v,fs=50) for k,v in enumerate([4,7,2,9,5,1,6,3,8]))+'<rect x="334" y="110" width="110" height="110" rx="24" fill="#3D6BFF"/>'+t(389,188,'15',58,'#fff'))),
  ('세 칸 고르기','합이 목표수가 되면 정답!',svg('4, 9, 2를 골라 15',''.join(tile(14+k*150,40,v,'#2a2410','#FFC94A',w=120,h=120,stroke='#FFC94A') for k,v in enumerate([4,9,2]))+t(228,260,'4 + 9 + 2 = 15',52,'#2FD6A3'))),
  ('5~6학년군 도전','두 수의 곱 + 한 수',svg('3×4+3=15',t(228,150,'3 × 4 + 3',70)+t(228,250,'= 15 정답!',60,'#2FD6A3')))],
 ['위쪽 <b>방식</b>(5~6: 합 / 곱+합)과 <b>틀리면 −1</b>을 정하고 <b>새 판</b>.','모둠이 말한 칸 3개를 눌러 고르고, 모둠을 골라 <b>확인</b>.','<b>“다 찾았다!” 확인</b>으로 마무리 도전.','<b>판 끝내기·칩 지급</b>: 1·2·3위에 칩 5·3·2.'],'정답 모두 보기는 판이 끝난 뒤 눌러 주세요.'),
('2','숫자 카드 입찰전','한 번 낸 카드는 다시 못 쓴다',['수학 · 수의 크기 비교','사회 · 합리적 선택'],'g2',
 '한정된 카드를 언제 쓸지 계획하며 수의 크기를 비교할 수 있다',
 [(5,'도입','“가진 것이 한정되면 어떻게 고를까?”'),(5,'규칙·시범','카드 나누기, 시범 1판'),(20,'게임','상품 7장(5~6: 10장). 숫자 카드를 엎어 두기 → 동시에 뒤집기 → 입력'),(5,'개념 정리','활동지: 남은 카드로 얻을 수 있는 최고 점수'),(5,'성찰','출구 카드')],
 '활동지 숫자 카드(오려서 모둠당 한 벌)','카드 결정 전 모둠원이 돌아가며 의견 한 번씩','카드를 아끼거나 쓰는 까닭을 말하는가',
 ['모둠마다 숫자 카드 한 벌(3~4: 1~7 / 5~6: 1~10)','상품 카드가 공개되면 카드 한 장을 몰래 내요','가장 큰 카드가 상품 점수를 가져가요. 낸 카드는 다시 못 써요','최고 카드가 같으면 3~4는 상품이 쌓이고, 5~6은 겹치지 않은 다음 높은 카드가 가져가요'],
 '“큰 카드를 언제 쓰는 게 좋을까?”',
 [('카드 한 벌씩','1부터 10까지(3~4는 7까지)',svg('숫자 카드 1~5',''.join(tile(10+k*90,110,str(k+1),'#3D6BFF','#fff',w=78,h=110,fs=56,stroke='#3D6BFF') for k in range(5)))),
  ('상품 공개, 몰래 내기','카드를 엎어 두고 동시에 뒤집어요',svg('상품 8, 뒤집힌 카드','<rect x="20" y="60" width="150" height="200" rx="20" fill="#FFC94A"/>'+t(95,190,'8',100,'#2a1d00')+''.join(f'<rect x="{200+k*84}" y="90" width="70" height="100" rx="12" fill="#262C36" stroke="#5C85FF" stroke-width="4"/>'+t(235+k*84,160,'?',50,'#B7C0CE') for k in range(3)))),
  ('가장 큰 카드가 낙찰','낸 카드는 다시 못 써요',svg('9가 낙찰',tile(30,90,'5',w=100,h=130)+tile(178,60,'9','#FFC94A','#2a1d00',w=100,h=160,fs=80,stroke='#FFC94A')+tile(326,90,'7',w=100,h=130)+t(228,300,'9 낙찰! +8점',46,'#2FD6A3')))],
 ['처음부터 누르면 카드 한 벌과 상품 순서가 섞여요.','모둠별 칸에 낼 카드 번호를 입력(가려짐). 이미 낸 카드는 막혀요.','<b>동시에 공개</b> → 막대그래프와 낙찰 결과 → <b>다음 상품</b>.','끝나면 <b>칩 지급</b>: 점수 1·2·3위에 칩 5·3·2.'],'각 모둠 칸 아래에 남은 카드가 보여요.'),
('3','마음 읽기 수','다른 모둠의 생각을 읽어라',['수학 · 수 비교 / 평균','국어 · 근거 들어 예측하기'],'g3',
 '다른 모둠의 선택을 근거를 들어 예측하고, (5~6) 평균을 구할 수 있다',
 [(5,'도입','“다른 사람은 무엇을 고를까?”'),(5,'규칙·시범','예시 라운드로 결과 계산 시범'),(18,'게임','5라운드. 비밀 쪽지에 수 → 동시에 펼치기 → 입력·공개'),(7,'개념 정리','활동지: 3~4 수 비교 / 5~6 평균과 그 절반 구하기'),(5,'성찰','출구 카드')],
 '활동지 3차시 기록지 · 비밀 쪽지','적기 전에 모둠원이 예측 근거 한 문장씩','예측의 근거를 말하는가, 평균을 바르게 구하는가',
 ['모든 모둠이 몰래 수 하나를 적어요','3~4: 1~20 중 아무도 겹치지 않은 가장 작은 수가 승리','5~6: 0~100 중 평균 × 1/2에 가장 가까운 수가 승리','라운드마다 이긴 모둠 +2칩'],
 '“모두가 똑똑하게 생각하면 답은 어디로 가까워질까?”',
 [('몰래 수 쓰기','다른 모둠의 생각을 예측해요',svg('비밀 쪽지 12','<rect x="98" y="40" width="260" height="200" rx="20" fill="#F3F5F8"/>'+t(228,180,'12',120,'#121418')+t(228,300,'쉿! 비밀',44,'#FFC94A'))),
  ('3~4: 혼자인 가장 작은 수','겹친 수는 탈락',svg('1과 1 겹침, 3이 승리',tile(20,80,'1','#262C36','#B7C0CE')+tile(130,80,'1','#262C36','#B7C0CE')+tile(240,80,'3','#2FD6A3','#062b20',stroke='#2FD6A3')+tile(350,80,'5')+'<path d="M30 110l76 50M106 110l-76 50M140 110l76 50M216 110l-76 50" stroke="#FF6B5B" stroke-width="8"/>'+t(228,270,'3 승리!',56,'#2FD6A3'))),
  ('5~6: 평균의 절반','평균 × 1/2에 가장 가까운 수',svg('평균 30, 목표 15',t(228,110,'평균 30',64)+t(228,200,'× 1/2 = 15',64,'#FFC94A')+t(228,290,'15에 가장 가까운 모둠 승리',30,'#2FD6A3')))],
 ['모둠별 칸에 수를 입력(가려짐). 범위를 벗어나면 안내가 떠요.','<b>동시에 공개</b>: 수직선에 모든 수가 표시돼요.','3~4는 겹친 수와 혼자인 수, 5~6은 합 ÷ 모둠 수 = 평균 → × 1/2 계산이 보여요.','이긴 모둠은 자동으로 +2칩. <b>다음 라운드</b>로 5라운드.'],'계산 과정을 칠판에 함께 써 보면 교과 정리가 쉬워요.'),
('4','주사위 경주','어떤 말이 가장 자주 달릴까',['수학 · 덧셈 / 가능성','자료 정리'],'g4',
 '두 주사위 합의 경우를 찾아 가능성을 비교할 수 있다(3~4: 덧셈과 그래프)',
 [(5,'도입','“2와 7 중 어느 쪽이 더 자주 나올까?”'),(5,'규칙·시범','말 고르기, 굴리기 시범'),(18,'게임','경주 2판. 기록자는 나온 합을 활동지 표에 표시'),(7,'개념 정리','활동지: 합 만드는 방법 표(36칸) 완성'),(5,'성찰','출구 카드')],
 '활동지 4차시 기록지 (주사위는 웹앱)','굴릴 때마다 대표가 합을 크게 말하고 기록자가 표시','합의 경우의 수로 결과를 설명하는가',
 ['2~12번 말 11마리가 출발해요','모둠마다 응원할 말 두 마리를 골라요','두 주사위 눈의 합과 같은 번호의 말이 한 칸 전진','1등 말을 고른 모둠 +4칩, 2등 말 +2칩'],
 '“7번 말은 왜 자주 달릴까?”',
 [('말 두 마리 고르기','2~12 중에서 응원할 말',svg('말 번호 2~12',''.join(f'<rect x="{14+(k%6)*74}" y="{40+(k//6)*120}" width="62" height="90" rx="12" fill="{"#3D6BFF" if k+2 in (7,8) else "#262C36"}"/>'+t(45+(k%6)*74,100+(k//6)*120,str(k+2),40) for k in range(11)))),
  ('주사위 두 개 굴리기','두 눈의 합만큼의 말이 전진',svg('3과 4, 합 7','<rect x="60" y="70" width="120" height="120" rx="22" fill="#F3F5F8"/><rect x="250" y="70" width="120" height="120" rx="22" fill="#F3F5F8"/><g fill="#121418"><circle cx="90" cy="100" r="11"/><circle cx="120" cy="130" r="11"/><circle cx="150" cy="160" r="11"/><circle cx="280" cy="100" r="11"/><circle cx="340" cy="100" r="11"/><circle cx="280" cy="160" r="11"/><circle cx="340" cy="160" r="11"/></g>'+t(228,290,'3 + 4 = 7번 말 전진',44,'#FFC94A'))),
  ('결승선 먼저!','합의 경우가 많을수록 자주 나와요',svg('합 7은 6가지',t(228,120,'합 7을 만드는 방법',36,'#B7C0CE')+t(228,200,'1+6 2+5 3+4',52)+t(228,270,'4+3 5+2 6+1',52)))],
 ['모둠마다 말 두 마리를 고르고 <b>경주 시작</b>.','<b>굴리기</b>(또는 <b>자동 진행</b>)로 경주해요. 기록자는 나온 합을 활동지 표에 표시해요.','1등 말이 나오면 칩이 자동 지급돼요.','<b>나온 합 그래프</b>를 펼쳐 가능성을 이야기해요.'],'5~6은 36가지 경우 표와 그래프를 비교해 보세요.'),
]
L+=[
('5','수 빙고','단서마다 딱 한 칸, 줄을 먼저 완성하라',['수학 · 곱셈구구 / 약수·배수','전략적 사고'],'g5',
 '단서(3~4: 곱셈구구·수의 범위 / 5~6: 약수·배수·공약수·공배수)에 맞는 수를 찾을 수 있다',
 [(5,'도입','“12는 몇 단에 나올까?” 약수·배수 복습'),(5,'규칙·시범','빙고판 채우기(3분), 단서 1개 시범'),(20,'게임','단서 공개 → 모둠마다 수 하나에 ○ → 빙고 확인'),(5,'개념 정리','“가장 쓸모 있던 수와 그 까닭” 발표'),(5,'성찰','출구 카드(21쪽)')],
 '활동지 18쪽 빙고판(한 장에 2모둠)','○ 칠 수를 정할 때 모둠원 모두 손가락으로 후보 가리키기','단서에 맞는 수를 빠짐없이 찾는가, 수의 성질을 근거로 배치하는가',
 ['빙고판에 서로 다른 수 16개(3~4: 1~30 / 5~6: 1~50)','단서가 공개되면 맞는 수 하나에만 ○','한 줄을 완성하면 “빙고!” → 웹앱에서 네 수 확인','빙고 순서대로 +5 · +3 · +2칩, 그다음은 +1칩'],
 '“어떤 수를 빙고판에 넣어야 유리할까?”',
 [('빙고판 채우기','1~30(5~6: 1~50) 중 16개',svg('4×4 빙고판',''.join(tile(60+(k%4)*84,10+(k//4)*78,v,w=74,h=70,fs=36) for k,v in enumerate([12,7,24,18,5,30,9,16,21,4,15,28,8,27,10,20])))),
  ('단서 공개','맞는 수 딱 하나에 ○',svg('6의 배수 단서','<rect x="40" y="40" width="376" height="90" rx="20" fill="#0D0F13" stroke="#FFC94A" stroke-width="5"/>'+t(228,102,'6의 배수',52,'#FFC94A')+tile(80,170,'12','#2a2410','#FFC94A',w=90,h=90,fs=48,stroke='#FFC94A')+tile(190,170,'18')+tile(300,170,'24')+'<circle cx="125" cy="215" r="52" fill="none" stroke="#2FD6A3" stroke-width="7"/>')),
  ('한 줄 완성!','가로·세로·대각선',svg('빙고',''.join(tile(30+k*102,100,v,'#2FD6A3' if True else '','#062b20',w=88,h=88,fs=44,stroke='#2FD6A3') for k,v in enumerate([12,30,21,8]))+t(228,280,'빙고! +5칩',56,'#FFC94A')))],
 ['모둠이 빙고판을 채우면 <b>첫 단서 공개</b>.','단서마다 <b>맞는 수 보기</b>로 확인하고 <b>다음 단서</b>.','빙고를 외친 모둠: 모둠을 고르고 줄의 네 수를 적어 <b>빙고 확인</b>.','맞으면 칩이 자동 지급(+5 · +3 · +2 · +1).'],'빙고 확인은 네 수가 이미 나온 서로 다른 단서에 하나씩 맞는지 웹앱이 따져 줘요.'),
('6','어림 저격','정확히 셀 시간은 없다, 어림으로 맞혀라',['수학 · 어림하기','곱셈 · 분수의 곱셈'],'g6',
 '수를 몇십·몇백으로 어림하여 계산 결과를 예상할 수 있다',
 [(5,'도입','“387 + 412는 대략 얼마?” 어림 시범'),(5,'규칙·시범','10초 문제 맛보기 1번'),(20,'게임','5라운드. 문제 보기 → 비밀 쪽지에 어림 → 동시에 공개'),(5,'개념 정리','가장 가까웠던 모둠의 어림 방법 발표, 기록지 정리'),(5,'성찰','출구 카드(21쪽)')],
 '활동지 19쪽 기록지 + 7쪽 비밀 쪽지','모둠원이 각자 어림한 값을 말하고 가운데 값을 고르기','몇십·몇백으로 바꾸는 근거를 말하는가',
 ['계산식이나 점 그림이 10~12초만 보여요','정확히 계산하지 말고 어림해서 비밀 쪽지에','동시에 공개하면 실제 값과의 차이가 막대로','가장 가까운 모둠 +2칩(같으면 함께)'],
 '“어느 자리까지 어림하면 더 가까울까?”',
 [('잠깐만 보여요','10~12초 뒤 사라져요',svg('48 × 7','<rect x="40" y="70" width="376" height="140" rx="24" fill="#0D0F13" stroke="#FFC94A" stroke-width="5"/>'+t(228,170,'48 × 7',80)+t(228,290,'10초!',50,'#FF6B5B'))),
  ('어림해서 적기','몇십·몇백으로 바꿔요',svg('50 × 7 = 350',t(228,130,'48 → 50',60,'#B7C0CE')+t(228,230,'50 × 7 = 350',64,'#FFC94A'))),
  ('가장 가까운 모둠','차이가 가장 작으면 +2칩',svg('차이 막대','<rect x="40" y="60" width="330" height="40" rx="10" fill="#FFC94A"/><rect x="40" y="130" width="220" height="40" rx="10" fill="#3D6BFF"/><rect x="40" y="200" width="120" height="40" rx="10" fill="#3D6BFF"/>'+t(228,300,'실제 값 336',44,'#2FD6A3')))],
 ['<b>문제 보여 주기</b>: 숫자가 거꾸로 세어지고, 끝나면 문제가 사라져요.','모둠별 칸에 어림한 수를 입력(가려짐).','<b>동시에 공개</b>: 실제 값, 어림 예시, 차이 막대가 보여요. 가장 가까운 모둠 자동 +2칩.','<b>다음 라운드</b>로 5라운드.'],'점 그림 문제도 섞여 나와요. 10개 묶음을 떠올리게 해 주세요.'),
('7','보물섬 좌표','숫자 단서로 숨은 보물의 칸을 찾아라',['수학 · 위치 나타내기','덧셈 · 추론'],'g7',
 '가로·세로 칸 수로 위치와 거리를 나타내고 단서로 추론할 수 있다',
 [(5,'도입','“다4는 어디일까?” 좌표 읽기 연습'),(5,'규칙·시범','칸 하나 열어 숫자 뜻 시범'),(20,'게임','모둠이 차례로 좌표 말하기 → 숫자를 지도에 옮겨 적고 추리'),(5,'개념 정리','“숫자 1이 나온 칸 주변 보물 후보” 함께 찾기'),(5,'성찰','출구 카드(21쪽)')],
 '활동지 20쪽 지도(한 장에 2모둠)','좌표를 말하기 전 모둠 안에서 후보 칸 한 번씩 말하기','가로 칸 수 + 세로 칸 수로 거리를 바르게 세는가',
 ['바다(3~4: 6×6 보물 2개 / 5~6: 8×8 보물 3개)','모둠이 차례로 좌표(예: 다4)를 말해요','빈칸이면 가장 가까운 보물까지 가로 + 세로 칸 수가 나와요','보물을 찾은 모둠 +3칩'],
 '“숫자 1이 나왔다면 보물은 어디에 있을 수 있을까?”',
 [('좌표 말하기','가~바, 1~6 (5~6: 가~아, 1~8)',svg('좌표판',''.join(f'<rect x="{70+c*62}" y="{20+r*62}" width="56" height="56" rx="8" fill="{"#FFC94A" if (r,c)==(3,2) else "#0f2a3a"}" stroke="#1d4660" stroke-width="3"/>' for r in range(5) for c in range(5))+''.join(t(98+c*62,14,"가나다라마"[c],22,'#B7C0CE') for c in range(5))+''.join(t(50,56+r*62,str(r+1),22,'#B7C0CE') for r in range(5)))),
  ('숫자 단서','가로 칸 수 + 세로 칸 수',svg('거리 3','<rect x="60" y="60" width="100" height="100" rx="14" fill="#16323f" stroke="#1d4660" stroke-width="4"/>'+t(110,135,'3',64,'#FFC94A')+'<path d="M110 170v60h150" stroke="#2FD6A3" stroke-width="8" fill="none" stroke-dasharray="14 10"/>'+t(330,250,'★',80,'#FFC94A')+t(228,310,'아래로 1 + 옆으로 2 = 3',30,'#B7C0CE'))),
  ('보물 발견!','찾은 모둠 +3칩',svg('보물','<rect x="158" y="60" width="140" height="140" rx="24" fill="#FFC94A"/>'+t(228,170,'★',110,'#2a1d00')+t(228,280,'+3칩!',60,'#2FD6A3')))],
 ['<b>새 바다</b>로 시작. 지금 차례 모둠이 말한 좌표의 칸을 눌러요.','빈칸이면 숫자가, 보물이면 ★과 칩이 자동 지급돼요.','숫자는 남은 보물 기준으로 바뀌어요. 모둠은 지도에 옮겨 적어요.','모든 보물을 찾으면 끝.'],'처음엔 가운데보다 넓게 흩어진 칸을 고르는 것이 유리해요.'),
]
# ---- 리그 구조 슬라이드 (매 차시 공통) ----
add('league','''<section id="league" class="light">
<p class="eyebrow">리그 진행 방식 · 매 차시</p>
<h2>메인 매치 다음엔 칩 매치, 그리고 결투</h2>
<div class="cols" style="gap:16px;flex:none">
<div class="card" style="flex:1;border:3px solid #3D6BFF"><h3>① 메인 매치</h3><p>그 차시 게임으로 칩 모으기</p></div>
<div class="card" style="flex:1"><h3>② 보호 배지 · 탈락 후보</h3><p>1등은 보호 배지(지목 면제), 꼴찌는 탈락 후보</p></div>
<div class="card" style="flex:1;border:3px solid #FFC94A"><h3>③ 칩 매치</h3><p>칩으로 보호 배지·칩 상자를 비밀 입찰</p></div>
<div class="card" style="flex:1"><h3>④ 지목</h3><p>탈락 후보가 보호 배지 없는 모둠을 지목하고 까닭 말하기</p></div>
<div class="card" style="flex:1;border:3px solid #FF6B5B"><h3>⑤ 결투 매치</h3><p>3판 2선승. 진 모둠은 심판단, 이긴 모둠은 리그에 남기</p></div>
</div>
<p class="mut" style="margin-top:36px"><b>심판단</b>은 리그 순위에서 빠지지만 다음 메인 매치의 판정·기록·해설을 맡아 수업에 계속 참여하고, 시상식에서 수료증을 함께 받아요.</p>
<aside>웹앱 첫 화면의 ‘리그 진행판’에서 ②~⑤를 순서대로 진행합니다. 모둠 수가 적거나 시간이 부족하면 결투 매치는 격 차시로만 해도 됩니다. 지목할 때 “왜 그 모둠을 골랐는지” 근거를 말하게 하면 국어(근거 들어 말하기)와 연결됩니다.</aside></section>''')
XL=[('C','칩 매치: 비밀 입찰','혼자만 낸 가장 큰 수가 상품을 가져간다',['수학 · 수의 크기 비교 · 손익','사회 · 합리적 선택'],'chipm',
  ['상품(보호 배지, 칩 상자)이 하나씩 나와요.','리그 모둠은 비밀 쪽지에 낼 칩 수(0 ~ 가진 칩)를 적어요.','동시에 공개! <b>혼자만 낸 가장 큰 수</b>가 상품을 가져가요. 같은 수끼리는 무효.','낙찰된 모둠만 낸 칩이 빠져요. 6칩 상자에 7칩을 내면 손해!'],
  '“칩 상자(+6)에 몇 칩까지 내면 이득일까?”',
  [('상품 공개','보호 배지 · 칩 상자',svg('칩 상자','<rect x="128" y="80" width="200" height="150" rx="20" fill="#FFC94A"/>'+t(228,180,'+6칩',64,'#2a1d00'))),
   ('비밀 쪽지에 칩 수','0 ~ 가진 칩',svg('5',tile(160,80,'5',w=136,h=150,fs=90))),
   ('혼자만 낸 가장 큰 수','같은 수끼리는 무효',svg('7 7 5',tile(40,100,'7','#3a1f1f','#FF6B5B',w=110,h=120,fs=64,stroke='#FF6B5B')+tile(170,100,'7','#3a1f1f','#FF6B5B',w=110,h=120,fs=64,stroke='#FF6B5B')+tile(300,100,'5','#062b20','#2FD6A3',w=110,h=120,fs=64,stroke='#2FD6A3')+t(355,270,'낙찰!',40,'#2FD6A3')))],
  ['<b>리그 진행판 → 칩 매치</b>. 상품이 화면에 나와요.','모둠별 칸에 쪽지의 칩 수를 입력(가려짐).','<b>동시에 공개</b>: 낙찰 모둠의 칩이 자동으로 빠지고 상품이 들어가요.','<b>다음 상품</b>으로 넘어가요(5분 안에 2~3개).'],'보호 배지를 산 모둠은 그 차시 결투 매치에서 지목되지 않아요.'),
 ('D','결투 매치','지목당한 모둠과 탈락 후보의 3판 2선승',['수학 · 배수 규칙 / 자릿값·소수 비교','전략'],'duel',
  ['탈락 후보와 지목당한 모둠이 <b>3판 2선승</b>으로 겨뤄요.','21 부르기(5~6: 31 부르기): 1부터 차례로 수를 1~2개(5~6: 1~3개) 이어 말해요. 마지막 수를 말하면 져요.','자릿수 쟁탈전: 나온 숫자를 자기 칸에 하나씩 넣어 더 큰 수 만들기(5~6: □□.□□).','진 모둠은 <b>심판단</b>이 돼요.'],
  '“31 부르기에서 이기려면 어떤 수들을 내가 말해야 할까?”',
  [('지목','보호 배지 없는 모둠 중에서',svg('지목',t(228,170,'⚔',120,'#FF6B5B')+t(228,270,'까닭을 말해요',36,'#B7C0CE'))),
   ('31 부르기','27 · 23 · 19 … 4씩 거꾸로',svg('31',''.join(f'<rect x="{18+k*54}" y="120" width="48" height="60" rx="10" fill="{"#3D6BFF" if k<7 else "#1b1f26"}" stroke="{"#FF6B5B" if k==7 else "#2b3240"}" stroke-width="3"/>'+t(42+k*54,163,str(24+k),26) for k in range(8)))),
   ('자릿수 쟁탈전','큰 숫자는 높은 자리에',svg('9 7 . 4 2',''.join(tile(30+k*100,100,v,w=86,h=110,fs=64) for k,v in enumerate(['9','7','4','2']))+t(228,150,'.',90,'#FFC94A')))],
  ['<b>리그 진행판</b>에서 지목하면 두 모둠이 자동으로 정해져요(직접 고를 수도 있어요).','<b>결투 게임</b>을 골라요: 21(31) 부르기 / 자릿수 쟁탈전.','부르기: 차례 모둠이 말한 수 버튼 · 쟁탈전: 두 모둠이 말한 칸 버튼.','2판 먼저 이기면 <b>결과 반영</b> → 진 모둠 심판단.'],'21 부르기는 3의 배수, 31 부르기는 4의 배수가 이기는 비밀이에요. 끝나고 함께 찾아보세요.')]
for (k,title,sub,tags,img,rules,q,vis,wsteps,tip) in XL:
  add('s'+k,f'<section id="s{k}" class="lesson">\n<p class="num">{k}</p>\n<div class="lhead"><p class="eyebrow">매 차시 · 리그 매치</p><h2>{title}</h2><p class="lede">{sub}</p></div>\n<div class="cols lcols">\n<div class="col"><h3>게임 방법</h3><ol>\n'+''.join(f'<li>{r}</li>\n' for r in rules)+f'</ol></div>\n<div class="col"><h3>교과 연계</h3><p>{"".join(f"<span class=\"tag\">{y}</span>" for y in tags)}</p>\n<h3 style="margin-top:28px">생각 질문</h3><p class="q">{q}</p></div>\n</div>\n<aside>메인 매치가 끝난 뒤 리그 진행판에서 이어서 진행합니다.</aside>\n</section>')
  add('v'+k,f'<section id="v{k}">\n<p class="eyebrow">리그 매치 · 그림으로 보는 게임 방법</p>\n<h2>{title}</h2>\n<div class="row3">{"".join(f"<div class=\"vstep\">{s}<h3><span class=\"n\">{i+1}</span> {h}</h3><p>{p}</p></div>" for i,(h,p,s) in enumerate(vis))}</div>\n<aside>학생이 보는 화면입니다.</aside>\n</section>')
  add('w'+k,f'<section id="w{k}" class="guide">\n<p class="eyebrow">리그 매치 · 웹앱 사용법</p>\n<h2>웹앱에서 이렇게 진행해요</h2>\n<div class="gcols"><img src="IMG:{img}" alt="{title} 웹앱 화면"><div class="gsteps"><ol>{"".join(f"<li>{x}</li>" for x in wsteps)}</ol><p class="gtip">{tip}</p></div></div>\n<aside>웹앱(마인드 리그)을 전자칠판에 띄우고 이 순서대로 진행하세요.</aside>\n</section>')
add('wL',f'<section id="wL" class="guide">\n<p class="eyebrow">매 차시 · 웹앱 사용법</p>\n<h2>리그 진행판</h2>\n<div class="gcols"><img src="IMG:league" alt="리그 진행판 화면"><div class="gsteps"><ol><li>메인 매치가 끝나면 첫 화면의 <b>리그 진행판</b>.</li><li>1등·꼴찌를 고르고 <b>확정</b>: 1등에게 🛡 보호 배지.</li><li><b>칩 매치</b>로 비밀 입찰(5분).</li><li>탈락 후보가 상대를 고르면 <b>결투 매치로</b>.</li></ol><p class="gtip">결투가 끝나면 보호 배지는 모두 사라져요. 심판단은 선생님 판단으로 ‘리그 복귀’ 할 수 있어요.</p></div></div>\n<aside>심판단 모둠은 점수 막대에 흐리게 표시됩니다.</aside>\n</section>')

def std(b):
  return [(3,'도입',b[0][2]),(4,'규칙·시범',b[1][2]),(17,'메인 매치',b[2][2]),(5,'칩 매치','보호 배지·칩 상자 비밀 입찰(비밀 쪽지)'),(8,'결투 매치','탈락 후보가 지목 → 21(31) 부르기·자릿수 쟁탈전 → 진 모둠 심판단'),(3,'성찰','출구 카드 · 개념 확인은 다음 차시 도입에')]
for (k,title,sub,tags,img,goal,blocks,mat,inc,obs,rules,q,vis,wsteps,tip) in L:
  blocks=std(blocks)
  assert sum(b[0] for b in blocks)==40
  add('d'+k,f'<section id="d{k}" class="divider" style="background:#3D6BFF">\n<p class="dbig">0{k}</p>\n<p class="dno">{k}차시{" (추가)" if int(k)>4 else ""}</p>\n<h1>{title}</h1>\n<p class="dsub">{sub}</p>\n<p class="dtags">{"".join(f"<span>{x}</span>" for x in tags)}</p>\n<aside>{k}차시 시작. 칩 순위를 확인하고 오늘의 게임을 소개하세요.</aside>\n</section>\n')
  tt=0;bh=''
  for m,h,d in blocks: bh+=f'<div class="blk" style="flex:{max(m,4)}"><span class="min">{tt}–{tt+m}분</span><h3>{h}</h3><p>{d}</p></div>'; tt+=m
  add('p'+k,f'<section id="p{k}">\n<p class="eyebrow">{k}차시 · 40분 수업 흐름 (교사용)</p>\n<h2 style="font-size:60px">{goal}</h2>\n<div class="tl">{bh}</div>\n<div class="pinfo"><div class="card"><h3>준비물</h3><p>{mat}</p></div><div class="card"><h3>모두 참여 장치</h3><p>{inc}</p></div><div class="card"><h3>관찰 포인트</h3><p>{obs}</p></div></div>\n<aside>모둠전으로 운영합니다. 라운드마다 대표 번호를 바꾸고, 활동지는 모둠 기록지와 개인 출구 카드로 씁니다.</aside>\n</section>\n')
  add('s'+k,f'<section id="s{k}" class="lesson">\n<p class="num">0{k}</p>\n<div class="lhead"><p class="eyebrow">{k}차시{" (추가)" if int(k)>4 else ""} · 게임 방법</p><h2>{title}</h2><p class="lede">{sub}</p></div>\n<div class="cols"><div class="col"><h3>게임 방법</h3><ol>{"".join(f"<li>{r}</li>" for r in rules)}</ol></div><div class="col"><h3>교과 연계</h3><p>{"".join(f"<span class=\"tag\">{x}</span>" for x in tags)}</p><h3 style="margin-top:20px">학습 목표</h3><p>{goal}</p><h3 style="margin-top:28px">생각 질문</h3><p class="q">{q}</p></div></div>\n<aside>규칙은 그림 슬라이드로 한 번 더 보여 주세요.</aside>\n</section>\n')
  add('v'+k,f'<section id="v{k}">\n<p class="eyebrow">{k}차시 · 그림으로 보는 게임 방법</p>\n<h2>{title}</h2>\n<div class="row3">{"".join(f"<div class=\"vstep\">{s}<h3><span class=\"n\">{i+1}</span> {h}</h3><p>{p}</p></div>" for i,(h,p,s) in enumerate(vis))}</div>\n<aside>학생이 보는 화면입니다. 1, 2, 3 순서로 설명하세요.</aside>\n</section>\n')
  add('w'+k,f'<section id="w{k}" class="guide">\n<p class="eyebrow">{k}차시 · 웹앱 사용법</p>\n<h2>웹앱에서 이렇게 진행해요</h2>\n<div class="gcols"><img src="IMG:{img}" alt="{title} 웹앱 화면"><div class="gsteps"><ol>{"".join(f"<li>{s}</li>" for s in wsteps)}</ol><p class="gtip">{tip}</p></div></div>\n<aside>버튼 이름은 굵게 표시했습니다.</aside>\n</section>\n')
add('dF','<section id="dF" class="divider" style="background:#FF6B5B">\n<p class="dbig">★</p>\n<p class="dno">마무리</p>\n<h1>시상식</h1>\n<p class="dsub">칩 순위 발표, 전략 발표, 상장과 수료증</p>\n<p class="dtags"><span>국어 · 근거 들어 발표하기</span><span>창체 · 학기말 공동체</span></p>\n<aside>4차시 마지막 10분이나 별도 1차시로 운영합니다.</aside>\n</section>\n')
add('wF','<section id="wF" class="guide">\n<p class="eyebrow">시상식 · 웹앱 사용법</p>\n<h2>상장과 수료증 만들기</h2>\n<div class="gcols"><img src="IMG:final" alt="상장 미리 보기 화면"><div class="gsteps"><ol><li><b>시상식</b> 화면에서 시상대와 칩 순위를 보여 줘요.</li><li>아래 <b>상장 · 수료증 만들기</b>에서 학교·반, 담임, 날짜를 적어요.</li><li>모둠 상장은 상 이름(우승, 전략상 …)을 고칠 수 있고, 개인 수료증은 이름을 한 줄에 한 명씩.</li><li><b>모두 인쇄</b>(A4 가로) 또는 <b>이미지로 저장(PNG)</b>.</li></ol><p class="gtip">깃허브 주소에서 열어야 인쇄·저장이 돼요.</p></div></div>\n<aside>모든 모둠이 상을 받도록 상 이름을 다양하게 정해 주세요.</aside>\n</section>\n')
add('tips','''<section id="tips" class="light">
<p class="eyebrow">선생님 안내</p>
<h2>바로 수업하려면</h2>
<div class="cols" style="gap:28px;flex:none">
<div class="card" style="flex:1"><h3>웹앱</h3><p>yuna123-tech.github.io/brain-island/mind-league/<br>첫 화면 <b>사용 설명서</b> → <b>모둠 설정</b>에서 학년군·모둠 수 정하기</p></div>
<div class="card" style="flex:1"><h3>활동지 PDF</h3><p>차시별 모둠 기록지(3~4 / 5~6), 숫자 카드, 출구 카드, 리그 점수표, 정답. A4로 바로 인쇄</p></div>
<div class="card" style="flex:1"><h3>칩 저장</h3><p>칩은 그 컴퓨터 브라우저에 저장. 컴퓨터를 바꾸면 <b>칩 백업</b> 코드로 옮기기</p></div>
</div>
<p class="mut" style="margin-top:40px">「마인드 리그」 · 개굴쌤 · CC BY-NC-SA 4.0 (비영리 수업 사용 자유, 판매 금지, 출처 표시)<br>두뇌 서바이벌 예능 장르에서 영감을 받아 고전 게임 구조로 새로 만든 창작 게임이에요. 특정 방송의 공식 콘텐츠가 아니에요.</p>
<aside>활동지 PDF: https://yuna123-tech.github.io/brain-island/mind-league/worksheets/mind-league-worksheets.pdf</aside></section>''')
secs={'intro':{'description':'소개와 운영 방법','start':'cover'}}
for (k,title,*_) in L: secs['l'+k]={'description':f'{k}차시 {title}','start':'d'+k}
secs['lg']={'description':'리그 진행 방식: 칩 매치와 결투 매치','start':'league'}
secs['fin']={'description':'시상식과 상장','start':'dF'};secs['end']={'description':'선생님 안내','start':'tips'}
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-16T11:20:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"마인드 리그 학기말 수업","order":order,"sections":secs,"cover":"cover","faces":{"do-hyeon":{"family":"Do Hyeon","href":"https://fonts.googleapis.com/css2?family=Do+Hyeon&display=swap"},"noto-sans-kr":{"family":"Noto Sans KR","href":"https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&display=swap"}},"designSystems":[]},open(D+'/deck.json','w'),ensure_ascii=False)
print(len(order))
