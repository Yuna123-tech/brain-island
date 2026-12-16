# 게임별 규칙 영상(1280×720, 무음, 약 22초) 만들기
#   python3 video/rules/make_rule_videos.py [bi|ml] [게임id ...]
# 슬라이드(게임 방법 s/x 슬라이드의 규칙 목록 + 그림 슬라이드의 SVG 3장)를 그대로 가져와 애니메이션으로 찍어요.
import re,os,sys,json,asyncio,subprocess,html as H
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS=open('/home/claude/vid/fonts.css').read() if os.path.exists('/home/claude/vid/fonts.css') else ''
APPS={
 'bi':dict(dir=R+'/slides/project/slides',out=R+'/video/rules',bg='#0c090b',pan='#191216',ac='#e3263a',hi='#f2c14e',ink='#f7f0f1',mut='#c4adb3',tf='Black Han Sans',name='브레인 아일랜드',
   games={'g1':('s1','s1v'),'g2':('s2','s2v'),'g3':('s3','s3v'),'g4':('s4','s4v'),'g5':('s5','s5v'),'g6':('s6','s6v'),'g7':('s7','s7v'),'g8':('x1','x1v'),'g9':('x2','x2v'),'g10':('x3','x3v'),'g11':('x4','x4v'),'g12':('x5','x5v'),'g13':('x6','x6v'),'g14':('x7','x7v')}),
 'ml':dict(dir=R+'/mind-league/slides/project/slides',out=R+'/mind-league/video/rules',bg='#121418',pan='#1b1f26',ac='#3d6bff',hi='#ffc94a',ink='#f3f5f8',mut='#a9b2c0',tf='Do Hyeon',name='마인드 리그',
   games={**{f'g{k}':(f's{k}',f'v{k}') for k in range(1,8)},'chipm':('sC','vC'),'duel':('sD','vD')}),
}
T0,ST,TE=2.6,4.6,2.0   # 제목, 단계당, 끝 화면(초)
def strip(s): return H.unescape(re.sub(r'<[^>]+>','',s)).strip()
def extract(A,g):
  sid,vid=A['games'][g]
  s=open(f"{A['dir']}/{sid}.html").read();v=open(f"{A['dir']}/{vid}.html").read()
  title=strip(re.search(r'<h2>(.*?)</h2>',s).group(1));sub=strip(re.search(r'<p class="lede">(.*?)</p>',s).group(1))
  ol=re.search(r'<h3>게임 방법</h3><ol>(.*?)</ol>',s,re.S).group(1);rules=[strip(x) for x in re.findall(r'<li>(.*?)</li>',ol,re.S)][:4]
  svgs=re.findall(r'(<svg.*?</svg>)',v,re.S)[:3];caps=[strip(x) for x in re.findall(r'<h3><span class="n">\d</span>(.*?)</h3>',v)]
  eb=strip(re.search(r'<p class="eyebrow">(.*?)</p>',s).group(1)).replace(' · 게임 방법','')
  return title,sub,rules,svgs,caps,eb
def page(A,g):
  title,sub,rules,svgs,caps,eb=extract(A,g);n=len(rules);TT=T0+n*ST+TE
  trophy=f'<svg viewBox="0 0 456 330"><path d="M168 60h120v60a60 60 0 0 1-120 0z" fill="{A["hi"]}"/><rect x="216" y="178" width="24" height="44" fill="{A["hi"]}"/><rect x="180" y="220" width="96" height="26" rx="8" fill="{A["ac"]}"/><path d="M168 74h-30a30 30 0 0 0 30 40M288 74h30a30 30 0 0 1-30 40" stroke="{A["hi"]}" stroke-width="10" fill="none"/></svg>'
  vis=[svgs[min(i,len(svgs)-1)] if i<3 else trophy for i in range(n)]
  def kf(name,a,b):  # a~b초 동안 보이기
    p=lambda x:max(0,min(100,x/TT*100))
    return f'@keyframes {name}{{0%,{p(a):.3f}%{{opacity:0;transform:translateY(24px)}}{p(a+.45):.3f}%,{p(b-.35):.3f}%{{opacity:1;transform:none}}{p(b):.3f}%,100%{{opacity:0;transform:translateY(-12px)}}}}'
  def pop(name,a):
    p=lambda x:max(0,min(100,x/TT*100))
    return f'@keyframes {name}{{0%,{p(a):.3f}%{{transform:scale(.82)}}{p(a+.6):.3f}%,100%{{transform:none}}}}'
  css=[kf('k0',0,T0)]+[kf(f'k{i+1}',T0+i*ST,T0+(i+1)*ST) for i in range(n)]+[kf('ke',T0+n*ST,TT+1)]+[pop(f'p{i+1}',T0+i*ST+.15) for i in range(n)]
  bar=f'@keyframes bar{{from{{width:0}}to{{width:100%}}}}'
  steps=''.join(f'<div class="st" style="animation:k{i+1} {TT}s linear both"><div class="vis" style="animation:p{i+1} {TT}s ease-out both">{vis[i]}</div><div class="tx"><div class="num">{i+1}</div><p>{H.escape(rules[i])}</p>{f"<small>{H.escape(caps[i])}</small>" if i<len(caps) and i<3 else ""}</div></div>' for i in range(n))
  dots=''.join(f'<i style="animation:k{i+1} {TT}s linear both"></i>' for i in range(n))
  return TT,f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box;margin:0}}body{{width:1280px;height:720px;overflow:hidden;background:{A["bg"]};color:{A["ink"]};font-family:"Noto Sans KR";position:relative}}
.top{{position:absolute;left:48px;top:30px;right:48px;display:flex;justify-content:space-between;font:400 26px "{A["tf"]}";color:{A["mut"]}}}.top b{{color:{A["hi"]};font-weight:400}}
.ti,.st,.end{{position:absolute;inset:80px 48px 60px;display:flex;align-items:center;gap:44px}}
.ti{{flex-direction:column;justify-content:center;align-items:flex-start;gap:14px}}.ti .eb{{background:{A["ac"]};color:#fff;font:400 30px "{A["tf"]}";padding:6px 20px;border-radius:12px}}
.ti h1{{font:400 118px/1.05 "{A["tf"]}"}}.ti p{{font-size:34px;color:{A["mut"]}}}
.vis{{flex:0 0 560px;height:420px;background:{A["pan"]};border-radius:30px;display:grid;place-items:center;padding:22px}}.vis svg{{width:100%;height:100%}}
.tx{{flex:1}}.num{{width:84px;height:84px;border-radius:50%;background:{A["ac"]};color:#fff;display:grid;place-items:center;font:400 52px "{A["tf"]}";margin-bottom:22px}}
.tx p{{font-size:40px;font-weight:900;line-height:1.38;word-break:keep-all}}.tx small{{display:block;margin-top:16px;font-size:28px;color:{A["hi"]};font-weight:700}}
.end{{flex-direction:column;justify-content:center;gap:18px}}.end h2{{font:400 96px "{A["tf"]}";color:{A["hi"]}}}.end p{{font-size:32px;color:{A["mut"]}}}
.dots{{position:absolute;left:48px;bottom:26px;display:flex;gap:10px}}.dots i{{width:46px;height:8px;border-radius:9px;background:{A["hi"]}}}
.bar{{position:absolute;left:0;bottom:0;height:6px;background:{A["ac"]};animation:bar {TT}s linear both}}
{''.join(css)}{bar}</style></head><body>
<div class="top"><span><b>{A["name"]}</b> · 규칙 영상</span><span>{H.escape(eb)}</span></div>
<div class="ti" style="animation:k0 {TT}s linear both"><span class="eb">{H.escape(eb)}</span><h1>{H.escape(title)}</h1><p>{H.escape(sub)}</p></div>
{steps}
<div class="end" style="animation:ke {TT}s linear both"><h2>준비됐나요?</h2><p>모둠 대표는 손을 들고, 게임 시작!</p></div>
<div class="bar"></div></body></html>'''
async def film(app,ids,still=False):
  A=APPS[app];os.makedirs(A['out'],exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1280,'height':720})
    await pg.route("**/fonts.googleapis.com/**",lambda r:r.abort())
    for g in ids:
      TT,h=page(A,g);f=f'/tmp/rv_{app}_{g}.html';open(f,'w').write(h)
      await pg.goto('file://'+f);await pg.wait_for_timeout(300)
      if still:
        for t in (1.5,T0+2,T0+ST*3+2):
          await pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})")
          await pg.screenshot(path=f'/tmp/rvs_{app}_{g}_{t}.jpg',type='jpeg',quality=80)
        continue
      tmp=f"{A['out']}/{g}.tmp.mp4"
      ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',tmp],stdin=subprocess.PIPE)
      for k in range(round(TT*30)):
        await pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k*1000/30}}})")
        ff.stdin.write(await pg.screenshot(type='jpeg',quality=90))
      ff.stdin.close();ff.wait()
      if ff.returncode==0: os.rename(tmp,f"{A['out']}/{g}.mp4");print(app,g,round(TT,1),'s',flush=True)
    await b.close()
if __name__=='__main__':
  app=sys.argv[1];ids=[a for a in sys.argv[2:] if a!='still'] or list(APPS[app]['games']);asyncio.run(film(app,ids,'still' in sys.argv))
