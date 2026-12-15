import asyncio
from playwright.async_api import async_playwright
CSS=open('/home/claude/vid/fonts.css').read()+'.toast{display:none!important}'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def mk(w,h,scale=1):
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=scale)
      await pg.route("**/fonts.googleapis.com/**",lambda r:r.abort())
      await pg.goto('file:///home/claude/brain-island/index.html'); await pg.add_style_tag(content=CSS)
      await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.add_style_tag(content=CSS)
      await pg.evaluate("""{const n=['토끼반','호랑이','독수리','고래','여우','부엉이'];const S=JSON.parse(localStorage.getItem('brainIsland')||'null');}""")
      return pg
    pg=await mk(1280,800,1.5)
    # names & scores
    await pg.evaluate("""location.hash='teams'""")
    await pg.wait_for_timeout(300)
    names=['번개팀','두뇌팀','별빛팀','불꽃팀','바람팀','파도팀']
    for i,n in enumerate(names):
      await pg.evaluate(f"A.rename({i},'{n}')")
    await pg.evaluate("location.hash='home';");await pg.wait_for_timeout(200)
    for i,d in enumerate([4,2,5,1,3,0]):
      for _ in range(d): await pg.evaluate(f"A.adj({i},1)")
    await pg.evaluate("location.hash='home'"); await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/vid/a_home.jpg',type='jpeg',quality=92)
    await pg.evaluate("document.querySelector('#teams').scrollIntoView()"); await pg.wait_for_timeout(200)
    await pg.evaluate("window.scrollBy(0,-90)"); await pg.wait_for_timeout(200)
    await pg.screenshot(path='/home/claude/vid/a_teams.jpg',type='jpeg',quality=92)
    await pg.evaluate("document.querySelector('.grid').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-150)"); await pg.wait_for_timeout(200)
    await pg.screenshot(path='/home/claude/vid/a_grid.jpg',type='jpeg',quality=92)
    # g2 correct
    await pg.evaluate("location.hash='g2'"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('details.rule').open=false")
    await pg.click('text=풀이 보기'); sol=(await pg.inner_text('.stage .big.ok')).split('=')[0].strip()
    await pg.click('text=풀이 숨기기')
    await pg.select_option('#g2t','1'); await pg.fill('#g2in',sol); await pg.click('button.gold:has-text("확인")'); await pg.wait_for_timeout(100)
    await pg.evaluate("document.querySelector('details.rule').open=false; document.querySelector('.stage').scrollIntoView(); window.scrollBy(0,-80)"); await pg.wait_for_timeout(2600)
    await pg.screenshot(path='/home/claude/vid/a_g2.jpg',type='jpeg',quality=92)
    # g5 pick then shot, reveal
    await pg.evaluate("location.hash='g5'"); await pg.wait_for_timeout(300)
    await pg.evaluate("A.g5pick('0a','C');A.g5pick('1b','D');A.g5pick('2a','C')")
    await pg.evaluate("document.querySelector('details.rule').open=false; document.querySelector('.pairs').scrollIntoView(); window.scrollBy(0,-110)"); await pg.wait_for_timeout(200)
    await pg.screenshot(path='/home/claude/vid/a_g5a.jpg',type='jpeg',quality=92)
    await pg.evaluate("for(const k of ['0b','1a','2b'])A.g5pick(k,['C','D'][Math.random()<.5?0:1]);A.g5pick('0b','C');A.g5reveal()"); await pg.wait_for_timeout(2600)
    await pg.evaluate("document.querySelector('details.rule').open=false; document.querySelector('.pairs').scrollIntoView(); window.scrollBy(0,-110)"); await pg.wait_for_timeout(200)
    await pg.screenshot(path='/home/claude/vid/a_g5b.jpg',type='jpeg',quality=92)
    # map with jail
    await pg.evaluate("location.hash='map'"); await pg.wait_for_timeout(300)
    await pg.click('text=감옥 매치 소집'); await pg.wait_for_timeout(2600)
    await pg.evaluate("window.scrollTo(0,120)"); await pg.wait_for_timeout(200)
    await pg.screenshot(path='/home/claude/vid/a_map.jpg',type='jpeg',quality=92)
    await pg.click('text=마지막 돌로 결투'); await pg.wait_for_timeout(300)
    for m in [2,3]: await pg.evaluate(f"A.g3take({m})")
    await pg.evaluate("document.querySelector('details.rule').open=false; document.querySelector('.stage').scrollIntoView(); window.scrollBy(0,-80)"); await pg.wait_for_timeout(300)
    await pg.screenshot(path='/home/claude/vid/a_g3.jpg',type='jpeg',quality=92)
    # exile: set a team exile
    await pg.evaluate("A.zone(3,'exile')"); await pg.evaluate("location.hash='exile'"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('details.rule').open=false;window.scrollTo(0,0)"); await pg.wait_for_timeout(2600)
    await pg.screenshot(path='/home/claude/vid/a_exile.jpg',type='jpeg',quality=92)
    # mobile
    m=await b.new_page(viewport={'width':390,'height':780},device_scale_factor=2)
    await m.route("**/fonts.googleapis.com/**",lambda r:r.abort())
    st=await pg.evaluate("localStorage.getItem('brainIsland')")
    await m.goto('file:///home/claude/brain-island/index.html'); await m.evaluate(f"localStorage.setItem('brainIsland',{st!r})")
    await m.goto('file:///home/claude/brain-island/index.html#g1'); await m.add_style_tag(content=CSS); await m.wait_for_timeout(300)
    await m.fill('#g1in','123'); await m.click('button.gold:has-text("확인")'); await m.fill('#g1in','456'); await m.click('button.gold:has-text("확인")'); await m.wait_for_timeout(2600)
    await m.screenshot(path='/home/claude/vid/a_mobile.jpg',type='jpeg',quality=92)
    await b.close()
asyncio.run(main())
