import asyncio
from playwright.async_api import async_playwright
CSS=open('/home/claude/vid/fonts.css').read()+'.toast{display:none!important}'
O='/home/claude/vid4/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':800},device_scale_factor=1.5)
    await pg.route("**/fonts.googleapis.com/**",lambda r:r.abort())
    await pg.goto('file:///home/claude/brain-island/index.html'); await pg.evaluate("localStorage.clear()"); await pg.reload()
    for i,n in enumerate(['번개팀','두뇌팀','별빛팀','불꽃팀','바람팀','파도팀']): await pg.evaluate(f"A.rename({i},'{n}')")
    for i,d in enumerate([4,2,5,1,3,0]):
      for _ in range(d): await pg.evaluate(f"A.adj({i},1)")
    async def shot(name,h=None,prep=None,scroll=None):
      if h: await pg.evaluate(f"location.hash='{h}'"); await pg.wait_for_timeout(250)
      await pg.add_style_tag(content=CSS)
      if prep: await pg.evaluate(prep); await pg.wait_for_timeout(300)
      await pg.evaluate("document.querySelectorAll('details.rule').forEach(d=>{if(!d.closest('#teams'))d.open=false})")
      await pg.evaluate(f"(()=>{{const e={('document.querySelector('+repr(scroll)+')') if scroll else 'null'};if(e){{e.scrollIntoView();window.scrollBy(0,-110)}}else window.scrollTo(0,0)}})()")
      await pg.wait_for_timeout(400); await pg.screenshot(path=O+name+'.jpg',type='jpeg',quality=92)
    await pg.evaluate("location.hash='teams'"); await pg.wait_for_timeout(200); await pg.select_option('#tgr','34'); await pg.wait_for_timeout(200)
    await shot('bi_home','home')
    await shot('bi_teams','home',None,'#teams')
    await pg.evaluate("location.hash='g8'"); await pg.wait_for_timeout(200); await pg.select_option('#g8m','div')
    await pg.evaluate("A.g8flip(0);A.g8flip(1)"); await shot('bi_g8',None,None,'.stage')
    await pg.wait_for_timeout(1500)
    await shot('bi_g2','g2',None,'.stage')
    await pg.evaluate("location.hash='final'"); await pg.wait_for_timeout(300)
    await pg.fill('#cschool','행복초등학교 4학년 1반'); await pg.fill('#cteacher','김선생'); await pg.click('text=미리 보기'); await pg.wait_for_timeout(300)
    await shot('bi_cert',None,None,'#certs')
    await pg.select_option('#ckind','person'); await pg.fill('#cnames','김하늘'); await pg.click('text=미리 보기'); await pg.wait_for_timeout(300)
    el=await pg.query_selector('#cprev'); await el.screenshot(path=O+'bi_cert_person.png')
    await shot('bi_guide','guide')
    await b.close()
asyncio.run(main())
