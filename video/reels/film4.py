import asyncio,json,sys,os,subprocess
R=sys.argv[1]
from playwright.async_api import async_playwright
L=json.load(open('/home/claude/vid4/'+R+'/list.json'))
only=sys.argv[2] if len(sys.argv)>2 else None
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
    for sid,d in L:
      if only=='still':
        await pg.goto(f'file:///home/claude/vid4/{R}/s{sid}.html'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=2000})")
        await pg.screenshot(path=f'/tmp/still_'+R+f'_{sid}.jpg',type='jpeg',quality=85); continue
      if only and only!=sid: continue
      await pg.goto(f'file:///home/claude/vid4/{R}/s{sid}.html'); await pg.wait_for_timeout(500)
      tmp=f'/home/claude/vid4/{R}/out_{sid}.tmp.mp4'
      ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30',tmp],stdin=subprocess.PIPE)
      n=round(d*30)
      for f in range(n):
        await pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={f*1000/30}}})")
        ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
      ff.stdin.close(); ff.wait()
      if ff.returncode==0: os.rename(tmp,f'/home/claude/vid4/{R}/out_{sid}.mp4')
      print(sid,n,flush=True)
    await b.close()
asyncio.run(main())
