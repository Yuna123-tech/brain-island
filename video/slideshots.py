import asyncio
from playwright.async_api import async_playwright
CSS=open('/home/claude/vid/fonts.css').read()+open('/home/claude/deck/project/deck.css').read()+"body{margin:0}section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}aside{display:none}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1920,'height':1080})
    for s in ['cover','overview','island','flow','s1','s4','s5']:
      html=open(f'/home/claude/deck/project/slides/{s}.html').read()
      open('/home/claude/vid/_s.html','w').write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>");await pg.goto('file:///home/claude/vid/_s.html')
      await pg.wait_for_timeout(900)
      await pg.screenshot(path=f'/home/claude/vid/p_{s}.jpg',type='jpeg',quality=92)
    await b.close()
asyncio.run(main())
