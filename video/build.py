import json
FONT=open('/home/claude/vid/fonts.css').read()
SC=[
 dict(id='01',d=3.4,tag='교실 두뇌 서바이벌',l1='데블스플랜3 분위기 그대로',l2='[우리 반] 두뇌 서바이벌',img='a_home.jpg',cap='8차시 웹앱 + 수업 PPT',frog='wink',credit=True),
 dict(id='02',d=2.9,l1='전자칠판에 링크 띄우고',l2='[모둠 이름]만 정하면 끝',img='a_teams.jpg',cap='설치·로그인 없이 바로 시작',frog='wink',hl=[2,27,93,40]),
 dict(id='03',d=2.9,l1='매 차시 하나씩',l2='[메인 매치] 7종',img='a_grid.jpg',cap='숫자 탐정 · 목표수 · 비밀 경매 …',frog='wow'),
 dict(id='04',d=2.9,l1='정답 확인은',l2='[자동 채점]으로',img='a_g2.jpg',cap='식만 입력하면 피스까지 자동 지급',frog='wink',hl=[2,69,22,10]),
 dict(id='05',d=3.2,l1='협력할까? 배신할까?',l2='[몰래 골라] 동시 공개',img='a_g5a.jpg',img2='a_g5b.jpg',cap='신뢰의 저울 · 도덕 연계',frog='think'),
 dict(id='06',d=2.9,l1='피스 꼴찌 2모둠은',l2='[감옥동]으로!',img='a_map.jpg',cap='감옥 매치에서 지면 유배지행',frog='wow',hl=[33.5,13,32,36]),
 dict(id='07',d=2.9,l1='그래도 걱정 마세요',l2='유배지도 [탈락]은 없어요',img='a_exile.jpg',cap='부활 미션 성공하면 생활동 복귀',frog='wink',hl=[3,39,42,22]),
 dict(id='08',d=2.9,l1='휴대폰·태블릿에서도',l2='[그대로] 돼요',phone='a_mobile.jpg',cap='PC · 모바일 화면 모두 최적화',frog='wink'),
 dict(id='09',d=2.9,tag='수업 PPT 활용법',l1='수업 PPT도',l2='[차시별]로 준비 완료',slide='p_overview.jpg',cap='8차시 교과 연계 한눈에',frog='wow'),
 dict(id='10',d=2.9,tag='수업 PPT 활용법',l1='게임 설명 슬라이드로',l2='[규칙 안내] 5분 컷',slide='p_s1.jpg',cap='게임 방법 · 학습 목표 · 생각 질문',frog='wink',hl=[5,33,44,32]),
 dict(id='11',d=3.0,tag='수업 PPT 활용법',l1='PPT로 설명하고',l2='[웹앱]으로 바로 게임',slide='p_flow.jpg',img2b='a_g3.jpg',cap='발표자 노트에 40분 진행 팁까지',frog='think',hl=[23.5,26,17.5,31]),
]
def hl2(t):
  import re
  return re.sub(r'\[(.+?)\]',r'<span class="hl">\1</span>',t)
BASE="""<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#1b1b18}
body{font-family:'Noto Sans KR',sans-serif;color:#f5f5f0;position:relative}
.tag{position:absolute;top:130px;left:0;right:0;margin:auto;width:max-content;border:3px solid #f5c242;color:#f5c242;font-weight:700;font-size:30px;padding:6px 26px;border-radius:99px;animation:fd .4s both}
.h{position:absolute;top:215px;left:40px;right:40px;text-align:center}
.h .a{font-size:60px;font-weight:700;color:#cfcfc8;letter-spacing:-1px;animation:up .45s .05s both}
.h .b{font-size:76px;font-weight:900;letter-spacing:-2px;margin-top:10px;animation:up .45s .15s both}
.hl{background:#f5c242;color:#1b1b18;border-radius:10px;padding:0 12px;margin:0 4px;display:inline-block;line-height:1.15}
.card{position:absolute;left:50px;top:470px;width:980px;height:900px;border-radius:30px;overflow:hidden;background:#0c090b;box-shadow:0 20px 60px #000a;animation:pop .5s .2s both}
.card img{position:absolute;left:0;top:0;width:100%%;height:100%%;object-fit:cover;object-position:top left;animation:kb %ss linear both}
.card .i2{animation:fd .35s %ss both,kb %ss linear both}
.box{position:absolute;border:7px solid #e4302b;border-radius:14px;animation:fd .3s .9s both}
.cur{position:absolute;width:64px;height:64px;animation:cur .8s .35s both}
.cap{position:absolute;top:1420px;left:0;right:0;margin:auto;width:max-content;max-width:1000px;background:#e4302b;color:#fff;font-weight:900;font-size:44px;padding:16px 44px;border-radius:99px;animation:pop .4s .55s both}
.frog{position:absolute;right:50px;top:1560px;width:240px;animation:fr .55s .7s both}
.frog img{width:100%%;display:block;animation:bob 1.4s 1.25s ease-in-out infinite alternate}
.credit{position:absolute;bottom:120px;left:60px;width:640px;font-size:24px;color:#9c9a92;line-height:1.4;animation:fd .4s .8s both}
.phone{position:absolute;left:300px;top:450px;width:480px;height:950px;border-radius:60px;background:#000;padding:18px;box-shadow:0 20px 60px #000a,inset 0 0 0 4px #444;animation:pop .5s .2s both}
.phone img{width:100%%;height:100%%;object-fit:cover;object-position:top;border-radius:44px}
.sl{position:absolute;left:40px;top:560px;width:1000px;height:563px;border-radius:24px;overflow:hidden;box-shadow:0 20px 60px #000a;animation:pop .5s .2s both}
.sl img{width:100%%;height:100%%;display:block}
.mini{position:absolute;left:300px;top:1140px;width:480px;height:270px;border-radius:18px;overflow:hidden;border:5px solid #f5c242;animation:pop .45s 1.4s both}
.mini img{width:100%%;height:100%%;object-fit:cover;object-position:top}
@keyframes up{from{opacity:0;transform:translateY(40px)}}
@keyframes fd{from{opacity:0}}
@keyframes pop{from{opacity:0;transform:scale(.9)}}
@keyframes fr{from{opacity:0;transform:translateY(80px) rotate(-12deg)}}
@keyframes bob{to{transform:translateY(-14px) rotate(3deg)}}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.06)}}
@keyframes cur{from{opacity:0;transform:translate(260px,260px)}}
</style></head><body>%s</body></html>"""
for s in SC:
  d=s['d']; b=''
  if s.get('tag'): b+=f'<div class="tag">{s["tag"]}</div>'
  b+=f'<div class="h"><div class="a">{s["l1"]}</div><div class="b">{hl2(s["l2"])}</div></div>'
  hl=s.get('hl')
  if s.get('img'):
    b+=f'<div class="card"><img src="{s["img"]}">'
    if s.get('img2'): b+=f'<img class="i2" src="{s["img2"]}">'
    b+='</div>'
    # card image covers 980x900 from 1920x1200 image scaled: width fit 980 -> height 612 < 900 so cover scales by height 900/1200 -> width 1440 crop left
    if hl:
      sc=900/1200; W=1920*sc
      x=50+hl[0]/100*W; y=470+hl[1]/100*900; w=hl[2]/100*W; h=hl[3]/100*900
      w=min(w,1030-x)
      b+=f'<div class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div><svg class="cur" style="left:{x+w-50}px;top:{y+h-40}px" viewBox="0 0 24 24"><path d="M3 2l17 9-7 2-3 7z" fill="#fff" stroke="#111" stroke-width="1.5"/></svg>'
  if s.get('phone'): b+=f'<div class="phone"><img src="{s["phone"]}"></div>'
  if s.get('slide'):
    b+=f'<div class="sl"><img src="{s["slide"]}"></div>'
    if hl:
      x=40+hl[0]/100*1000; y=560+hl[1]/100*563; w=hl[2]/100*1000; h=hl[3]/100*563
      b+=f'<div class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div><svg class="cur" style="left:{x+w-50}px;top:{y+h-40}px" viewBox="0 0 24 24"><path d="M3 2l17 9-7 2-3 7z" fill="#fff" stroke="#111" stroke-width="1.5"/></svg>'
    if s.get('img2b'): b+=f'<div class="mini"><img src="{s["img2b"]}"></div>'
  b+=f'<div class="cap">{s["cap"]}</div><div class="frog"><img src="frog_{s["frog"]}.png"></div>'
  if s.get('credit'): b+='<div class="credit">넷플릭스 「데블스 플랜: 데드 어게인」에서 영감을 받은 교실판 게임 · 공식 콘텐츠 아님</div>'
  open(f'scenes/s{s["id"]}.html','w').write(BASE%(FONT,d,1.5,d,b))
# CTA
cta="""<div class="h" style="top:300px"><div class="a" style="color:#f5f5f0;font-weight:900;font-size:58px">저장해 두고 수업 때 꺼내 보세요</div></div>
<div style="position:absolute;left:110px;top:470px;width:860px;background:#f5c242;color:#1b1b18;border-radius:40px;padding:50px 40px;text-align:center;animation:pop .5s .2s both">
<div style="font-size:52px;font-weight:900">댓글에</div>
<div style="display:inline-block;background:#1b1b18;color:#f5c242;font-weight:900;font-size:120px;border-radius:24px;padding:0 44px;margin:14px 0;line-height:1.3">플랜</div>
<div style="font-size:46px;font-weight:900">남기면 웹앱 · PPT 링크 DM 드려요</div>
<svg viewBox="0 0 80 60" style="position:absolute;left:120px;bottom:-56px;width:90px"><path d="M0 0h80L20 60z" fill="#f5c242"/></svg></div>
<div style="position:absolute;left:90px;top:1000px;width:330px;animation:fr .55s .5s both"><img src="frog_wave.png" style="width:100%;animation:bob 1.2s 1s ease-in-out infinite alternate"></div>
<div style="position:absolute;left:460px;top:1080px;animation:up .45s .7s both"><div style="font-size:44px;font-weight:700;color:#cfcfc8">다른 수업 꿀팁도</div><div style="font-size:64px;font-weight:900;margin-top:6px"><span class="hl">계속</span> 올려요!</div></div>
<div style="position:absolute;top:1390px;left:0;right:0;text-align:center;animation:up .45s 1s both"><div style="font-size:50px;font-weight:700;color:#cfcfc8">전부 프로필 링크에서</div><div style="font-size:66px;font-weight:900;margin-top:6px"><span class="hl">바로 확인</span>할 수 있어요</div>
<div style="display:inline-block;margin-top:40px;border:4px solid #f5f5f0;border-radius:99px;padding:8px 40px;font-size:44px;font-weight:900">팔로우 개굴쌤</div></div>
<div class="credit" style="bottom:90px;width:960px;text-align:center;left:60px">게임 영감: 넷플릭스 「데블스 플랜: 데드 어게인」 · 공식 콘텐츠가 아닌 교실용 창작 게임</div>"""
open('scenes/s12.html','w').write(BASE%(FONT,4.2,1.5,4.2,cta))
json.dump([[s['id'],s['d']] for s in SC]+[['12',4.4]],open('scenes/list.json','w'))
