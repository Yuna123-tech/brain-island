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
  body+=f'<div class="sw">{h}</div>'
toc=''.join(f'<button data-go="{order.index(v["start"])}">{v["description"].split(":")[0]}</button>' for k,v in secs)
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>브레인 아일랜드 수업 슬라이드</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=Noto+Sans+KR:wght@400;700;900&display=swap">
<style>{css}
html,body{{margin:0;background:#000}}
body.pres{{height:100%;overflow:hidden}}
#deck{{position:relative}}
.sw{{position:relative;overflow:hidden}}
.sw>section{{position:absolute;left:0;top:0;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden;transform-origin:0 0;display:flex}}
.sw aside{{display:none}}
body.pres .sw{{display:none;position:fixed;left:50%;top:50%}}
body.pres .sw.on{{display:block}}
body.list #deck{{display:flex;flex-direction:column;align-items:center;gap:12px;padding:12px 0 90px}}
body.list .sw{{border-radius:8px;box-shadow:0 4px 16px #0008}}
#ui{{position:fixed;left:0;right:0;bottom:0;display:flex;flex-wrap:wrap;gap:6px;align-items:center;justify-content:center;padding:8px;padding-bottom:max(8px,env(safe-area-inset-bottom));background:linear-gradient(transparent,#000d 40%);font:15px 'Noto Sans KR',sans-serif;color:#f7f0f1;z-index:5;transition:opacity .3s}}
body.pres.mouse:not(.ui) #ui{{opacity:0}}
#ui button,#ui a{{font:inherit;color:inherit;background:#2a1c22;border:0;border-radius:10px;min-height:40px;padding:6px 12px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}}
#ui a{{color:#f2c14e}}
#ui button:hover{{background:#40272f}}
body.list #prev,body.list #next,body.list #cnt{{display:none}}
#cnt{{min-width:70px;text-align:center}}
#toc,#notes{{position:fixed;z-index:6;background:#191216;color:#f7f0f1;border:2px solid #40272f;border-radius:16px;padding:14px;font:16px/1.5 'Noto Sans KR',sans-serif;display:none}}
#toc{{left:50%;bottom:70px;transform:translateX(-50%);max-height:70vh;overflow:auto;width:min(420px,92vw)}}
#toc button{{display:block;width:100%;text-align:left;background:none;border:0;color:inherit;font:inherit;padding:10px;border-radius:8px;cursor:pointer}}
#toc button:hover{{background:#2a1c22}}
#notes{{right:12px;top:12px;width:min(460px,90vw);max-height:60vh;overflow:auto;white-space:pre-wrap}}
.show{{display:block!important}}
@media (max-width:600px){{#ui{{font-size:14px}}#ui button,#ui a{{padding:6px 9px}}#fsb{{display:none!important}}}}
@media print{{@page{{size:1920px 1080px;margin:0}}html,body{{height:auto!important;overflow:visible!important;background:#0c090b}}#deck{{display:block!important;padding:0!important}}.sw{{position:relative!important;display:block!important;left:0!important;top:0!important;transform:none!important;width:1920px!important;height:1080px!important;margin:0!important;border-radius:0!important;box-shadow:none!important;page-break-after:always;break-after:page}}.sw>section{{transform:none!important}}#ui,#toc,#notes{{display:none!important}}*{{animation:none!important}}}}
</style></head><body>
<div id="deck">{body}</div>
<div id="toc" role="dialog" aria-label="차시 목록">{toc}</div>
<div id="notes" role="dialog" aria-label="발표자 노트"></div>
<div id="ui"><button id="prev" aria-label="이전">◀ 이전</button><span id="cnt"></span><button id="next" aria-label="다음">다음 ▶</button><button id="tocb">차시 목록</button><button id="noteb">노트(N)</button><button id="modeb">목록 보기</button><button id="fsb">전체 화면(F)</button><a href="../" style="color:#f2c14e;padding:0 8px">웹앱 열기</a></div>
<script>{{
const W=[...document.querySelectorAll('.sw')],N=W.length,B=document.body;let i=0,mode='';
const portrait=()=>innerWidth<700&&innerHeight>innerWidth;
const layout=()=>{{if(mode==='pres'){{const k=Math.min(innerWidth/1920,innerHeight/1080);W.forEach(w=>{{w.style.width=1920*k+'px';w.style.height=1080*k+'px';w.style.transform='translate(-50%,-50%)';w.firstElementChild.style.transform=`scale(${{k}})`}})}}
 else{{const k=Math.min(innerWidth-16,1280)/1920;W.forEach(w=>{{w.style.width=1920*k+'px';w.style.height=1080*k+'px';w.style.transform='';w.firstElementChild.style.transform=`scale(${{k}})`}})}}}};
const setMode=m=>{{mode=m;B.classList.toggle('pres',m==='pres');B.classList.toggle('list',m==='list');document.getElementById('modeb').textContent=m==='pres'?'목록 보기':'한 장씩 보기';layout();if(m==='list')W[i].scrollIntoView({{block:'start'}});else go(i)}};
const go=n=>{{i=Math.max(0,Math.min(N-1,n));W.forEach((w,j)=>w.classList.toggle('on',j===i));document.getElementById('cnt').textContent=`${{i+1}} / ${{N}}`;
 const a=W[i].querySelector('aside');document.getElementById('notes').textContent=a?a.textContent:'(노트 없음)';history.replaceState(null,'','#slide-'+(i+1));if(mode==='list')W[i].scrollIntoView({{behavior:'smooth',block:'start'}})}};
const m=location.hash.match(/slide-(\\d+)/);i=m?+m[1]-1:0;
setMode(portrait()?'list':'pres');go(i);
let lastP=portrait();addEventListener('resize',()=>{{const p=portrait();if(p!==lastP){{lastP=p;setMode(p?'list':'pres')}}else layout()}});
if('IntersectionObserver' in window){{const io=new IntersectionObserver(es=>{{if(mode!=='list')return;es.forEach(e=>{{if(e.isIntersecting&&e.intersectionRatio>.5){{i=W.indexOf(e.target);const a=W[i].querySelector('aside');document.getElementById('notes').textContent=a?a.textContent:'';history.replaceState(null,'','#slide-'+(i+1))}}}})}},{{threshold:.5}});W.forEach(w=>io.observe(w))}}
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
document.getElementById('modeb').onclick=()=>setMode(mode==='pres'?'list':'pres');
const tog=id=>document.getElementById(id).classList.toggle('show');
document.getElementById('tocb').onclick=()=>tog('toc');document.getElementById('noteb').onclick=()=>tog('notes');
const fs=()=>{{try{{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{{}})}}catch(e){{}}}};document.getElementById('fsb').onclick=fs;
document.querySelectorAll('#toc [data-go]').forEach(b=>b.onclick=()=>{{tog('toc');go(+b.dataset.go)}});
addEventListener('keydown',e=>{{if(mode!=='pres'&&!['n','N','f','F'].includes(e.key))return;if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){{e.preventDefault();go(i+1)}}else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){{e.preventDefault();go(i-1)}}else if(e.key==='Home')go(0);else if(e.key==='End')go(N-1);else if(e.key==='n'||e.key==='N')tog('notes');else if(e.key==='f'||e.key==='F')fs()}});
document.getElementById('deck').addEventListener('click',e=>{{if(mode!=='pres'||e.target.closest('a'))return;go(e.clientX>innerWidth/3?i+1:i-1)}});
let x0=null,y0=null,ht;addEventListener('touchstart',e=>{{x0=e.touches[0].clientX;y0=e.touches[0].clientY;B.classList.add('mouse','ui');clearTimeout(ht);ht=setTimeout(()=>B.classList.remove('ui'),3000)}},{{passive:true}});
addEventListener('touchend',e=>{{if(x0==null||mode!=='pres')return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy))go(dx<0?i+1:i-1);x0=null}});
addEventListener('mousemove',()=>{{B.classList.add('mouse','ui');clearTimeout(ht);ht=setTimeout(()=>B.classList.remove('ui'),2500)}});
}}</script></body></html>'''
open(D+'/index.html','w').write(html); print('slides',N:=len(order))
