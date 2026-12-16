exec(open('/tmp/vis.py').read().split('G=[]')[0])
G=[]
def mcard(x,y,t,up=True,c='#F7F0F1',w=120,h=150,fs=48):
  return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{c if up else "#2A1C22"}" stroke="#5A3A42" stroke-width="{0 if up else 5}"/>'+txt(x+w/2,y+h*0.62,t if up else '?',fs,'#0C090B' if up else '#9A7D85')
G.append(dict(id='x1v',no='추가 매치 A',t='기억의 방',steps=[
 ('카드 두 장을 뒤집어요',"모둠마다 한 번에 두 장씩",svg('뒤집힌 카드 여섯 장 중 두 장이 열림',''.join(mcard(18+(i%3)*146,10+(i//3)*165,'1/2' if i==1 else '0.3',i in(1,),w=128,h=150) for i in range(6)))),
 ('값이 같으면 짝!',"1/2과 0.5는 같은 수예요",svg('1/2 카드와 0.5 카드가 등호로 연결',mcard(40,70,'1/2',w=150,h=190,fs=64)+txt(228,185,'=',90,'#F2C14E')+mcard(266,70,'0.5',w=150,h=190,fs=64)+txt(228,315,'피스 +1, 한 번 더!',38,'#3EE0B5'))),
 ('다르면 다시 덮어요',"어디에 있었는지 기억해 두세요",svg('3/4와 0.2 카드, 짝 아님',mcard(40,70,'3/4',w=150,h=190,fs=64)+txt(228,185,'≠',90,'#E3263A')+mcard(266,70,'0.2',w=150,h=190,fs=64)+txt(228,315,'기억하기!',40,'#F2C14E')))]))
def safe(x,y,n,w=220):
  return f'<rect x="{x}" y="{y}" width="{w}" height="170" rx="20" fill="#9A7D85"/><rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="#5A3A42"/><circle cx="{x+w/2}" cy="{y+105}" r="34" fill="#5A3A42"/>'+txt(x+w/2,y+122,n,46,'#F2C14E')
G.append(dict(id='x2v',no='추가 매치 B',t='모두의 금고',steps=[
 ('몰래 0~2개를 넣어요',"선택 카드 0·1·2 중 하나를 엎어 둬요",svg('모둠들이 금고에 피스를 넣는 모습',safe(118,140,'?')+''.join(coin(80+i*100,70,28) for i in range(4))+''.join(f'<path d="M{80+i*100} 105L{190+i*25} 150" stroke="#F2C14E" stroke-width="5" stroke-dasharray="6 8"/>' for i in range(4)))),
 ('금고는 두 배가 돼요',"모인 피스 6개 → 12개",svg('금고 6이 12로 두 배',safe(10,80,'6',190)+txt(228,185,'×2',60,'#F2C14E')+safe(256,80,'12',190))),
 ('모두에게 똑같이 나눠요',"12개 ÷ 6모둠 = 한 모둠에 2개",svg('여섯 모둠에게 2개씩',''.join(f'<circle cx="{58+i*68}" cy="90" r="26" fill="{c}"/>' for i,c in enumerate(['#E3263A','#F2C14E','#3EE0B5','#4CC9F0','#B388FF','#FF9F43']))+''.join(coin(44+i*68,170,16)+coin(72+i*68,170,16) for i in range(6))+txt(228,300,'12 ÷ 6 = 2',56,'#F7F0F1')))]))
def dots(R,C,lines,boxes,U=90,ox=0,oy=0):
  s=''
  for (r,c,col) in boxes: s+=f'<rect x="{ox+c*U+6}" y="{oy+r*U+6}" width="{U-12}" height="{U-12}" rx="8" fill="{col}"/>'
  for (x1,y1,x2,y2,col) in lines: s+=f'<line x1="{ox+x1*U}" y1="{oy+y1*U}" x2="{ox+x2*U}" y2="{oy+y2*U}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
  for r in range(R+1):
    for c in range(C+1): s+=f'<circle cx="{ox+c*U}" cy="{oy+r*U}" r="9" fill="#F7F0F1"/>'
  return s
G.append(dict(id='x3v',no='추가 매치 C',t='선 긋기 땅따먹기',steps=[
 ('번갈아 선 하나씩',"점과 점 사이를 이어요",svg('점판에 선 두 개',dots(2,3,[(0,0,1,0,'#E3263A'),(1,1,1,2,'#F2C14E')],[],U=110,ox=63,oy=50))),
 ('네 변을 닫으면 내 땅',"칸을 차지하고 한 번 더 그어요",svg('네 변이 닫힌 칸이 빨간 땅',dots(2,3,[(0,0,1,0,'#E3263A'),(0,0,0,1,'#F2C14E'),(1,0,1,1,'#E3263A'),(0,1,1,1,'#E3263A')],[(0,0,'#E3263A')],U=110,ox=63,oy=50))),
 ('땅이 많은 쪽이 승리',"빨강 4칸, 노랑 2칸이면 빨강 승!",svg('빨강 4칸 노랑 2칸',dots(2,3,[],[(0,0,'#E3263A'),(0,1,'#E3263A'),(1,0,'#E3263A'),(1,1,'#E3263A'),(0,2,'#F2C14E'),(1,2,'#F2C14E')],U=110,ox=63,oy=50)))]))
for g in G:
  steps=''.join(f'<div class="vstep">{s}<h3><span class="n">{i+1}</span> {h}</h3><p>{p}</p></div>' for i,(h,p,s) in enumerate(g['steps']))
  open(f'slides/{g["id"]}.html','w').write(f'<section id="{g["id"]}" class="vis">\n<p class="eyebrow">{g["no"]} · 그림으로 보는 게임 방법</p>\n<h2>{g["t"]}</h2>\n<div class="row3">{steps}</div>\n<aside>학생들이 함께 보는 화면입니다. 그림을 하나씩 가리키며 1번, 2번, 3번 순서로 규칙을 설명해 주세요.</aside>\n</section>\n')
print('ok')
