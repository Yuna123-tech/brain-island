# 슬라이드 웹 버전(slides/index.html) 생성: python3 slides/build_web_slides.py
import json,re,os
D=os.path.dirname(os.path.abspath(__file__)); P=D+'/project'
deck=json.load(open(P+'/deck.json')); css=open(P+'/deck.css').read()
U=dict(re.findall(r"'(\w+)':'([0-9a-f]{32})'",open(D+'/make_title_and_guide_slides.py').read()))
R={v:k for k,v in U.items()}
order=deck['order']; secs=sorted(deck['sections'].items(),key=lambda kv:order.index(kv[1]['start']))
body=''
for s in order:
  h=open(f'{P}/slides/{s}.html').read()
  h=re.sub(r'/_blob/(\w+)',lambda m:'screenshots/'+R[m.group(1)]+'.jpg',h)
  body+=h
toc=''.join(f'<button data-go="{order.index(v["start"])}">{v["description"].split(":")[0]}</button>' for k,v in secs)
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>브레인 아일랜드 수업 슬라이드</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700;900&display=swap">
<style>{css}
html,body{{margin:0;height:100%;background:#000;overflow:hidden}}
#stage{{position:fixed;inset:0;display:grid;place-items:center}}
#deck{{width:1920px;height:1080px;position:relative;transform-origin:center center;flex:none}}
#deck>section{{position:absolute;inset:0;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden;display:none}}
#deck>section.on{{display:flex}}
#deck aside{{display:none}}
#ui{{position:fixed;left:0;right:0;bottom:0;display:flex;gap:8px;align-items:center;justify-content:center;padding:8px;background:linear-gradient(transparent,#000c);font:15px 'Noto Sans KR',sans-serif;color:#f7f0f1;opacity:0;transition:opacity .3s;z-index:5}}
body:hover #ui,#ui:focus-within,body.touch #ui{{opacity:1}}
#ui button{{font:inherit;color:inherit;background:#2a1c22;border:0;border-radius:10px;min-height:40px;padding:6px 14px;cursor:pointer}}
#ui button:hover{{background:#40272f}}
#cnt{{min-width:80px;text-align:center}}
#toc,#notes{{position:fixed;z-index:6;background:#191216;color:#f7f0f1;border:2px solid #40272f;border-radius:16px;padding:14px;font:16px/1.5 'Noto Sans KR',sans-serif;display:none}}
#toc{{left:50%;bottom:64px;transform:translateX(-50%);max-height:70vh;overflow:auto;width:min(420px,92vw)}}
#toc button{{display:block;width:100%;text-align:left;background:none;border:0;color:inherit;font:inherit;padding:8px 10px;border-radius:8px;cursor:pointer}}
#toc button:hover{{background:#2a1c22}}
#notes{{right:12px;top:12px;width:min(460px,90vw);max-height:60vh;overflow:auto}}
.show{{display:block!important}}
@media print{{@page{{size:1920px 1080px;margin:0}}html,body{{height:auto;overflow:visible;background:#0c090b}}#stage{{position:static;display:block}}#deck{{transform:none!important;width:auto;height:auto}}#deck>section{{position:relative;display:flex!important;page-break-after:always;break-after:page}}#ui,#toc,#notes{{display:none!important}}*{{animation:none!important}}}}
</style></head><body>
<div id="stage"><div id="deck">{body}</div></div>
<div id="toc" role="dialog" aria-label="차시 목록">{toc}</div>
<div id="notes" role="dialog" aria-label="발표자 노트"></div>
<div id="ui"><button id="prev" aria-label="이전">◀ 이전</button><span id="cnt"></span><button id="next" aria-label="다음">다음 ▶</button><button id="tocb">차시 목록</button><button id="noteb">노트(N)</button><button id="fsb">전체 화면(F)</button><a href="../" style="color:#f2c14e;padding:0 8px">웹앱 열기</a></div>
<script>{{
const S=[...document.querySelectorAll('#deck>section')],N=S.length;let i=0;
const fit=()=>{{const k=Math.min(innerWidth/1920,innerHeight/1080);document.getElementById('deck').style.transform=`scale(${{k}})`}};
const go=n=>{{i=Math.max(0,Math.min(N-1,n));S.forEach((s,j)=>s.classList.toggle('on',j===i));document.getElementById('cnt').textContent=`${{i+1}} / ${{N}}`;
 const a=S[i].querySelector('aside');document.getElementById('notes').textContent=a?a.textContent:'(노트 없음)';history.replaceState(null,'','#slide-'+(i+1))}};
const m=location.hash.match(/slide-(\\d+)/);addEventListener('resize',fit);fit();go(m?+m[1]-1:0);
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
const tog=id=>document.getElementById(id).classList.toggle('show');
document.getElementById('tocb').onclick=()=>tog('toc');document.getElementById('noteb').onclick=()=>tog('notes');
const fs=()=>{{try{{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}}catch(e){{}}}};document.getElementById('fsb').onclick=fs;
document.querySelectorAll('#toc [data-go]').forEach(b=>b.onclick=()=>{{go(+b.dataset.go);tog('toc')}});
addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){{e.preventDefault();go(i+1)}}else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){{e.preventDefault();go(i-1)}}else if(e.key==='Home')go(0);else if(e.key==='End')go(N-1);else if(e.key==='n'||e.key==='N')tog('notes');else if(e.key==='f'||e.key==='F')fs()}});
document.getElementById('stage').addEventListener('click',e=>{{if(e.target.closest('a'))return;go(e.clientX>innerWidth/3?i+1:i-1)}});
let x0=null;addEventListener('touchstart',e=>{{document.body.classList.add('touch');x0=e.touches[0].clientX}},{{passive:true}});
addEventListener('touchend',e=>{{if(x0==null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)go(d<0?i+1:i-1);x0=null}});
}}</script></body></html>'''
open(D+'/index.html','w').write(html); print('slides',N:=len(order))
