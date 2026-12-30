import sys,subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen([sys.executable,'-m','http.server','8900','--bind','127.0.0.1','-d','/home/claude/site/public'],stderr=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
  b=p.chromium.launch()
  for path in sys.argv[1:]:
    for w in(1440,390):
      pg=b.new_page(viewport={'width':w,'height':900});pg.on('console',lambda m:print(m.text) if m.type=='error' else 0);pg.goto('http://127.0.0.1:8900'+path)
      pg.evaluate("async()=>{for(const i of document.images){i.loading='eager';await i.decode().catch(()=>console.error('img '+i.src))}}");pg.wait_for_timeout(300)
      ov=pg.evaluate("document.documentElement.scrollWidth-innerWidth"); 
      pg.screenshot(path=f"/tmp/s_{path.strip('/').replace('/','_') or 'home'}_{w}.png",full_page=True);print(path,w,'overflow',ov)
  b.close()
s.kill()
