import base64,json
from playwright.sync_api import sync_playwright
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
nl=json.load(open('src/nl.json'));h='Get better with AI, a little every week.'
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':630})
  for l,t in(('en',h),('nl',nl[h])):
    pg.set_content(f'''<style>@font-face{{font-family:B;font-weight:200 800;src:url(data:font/woff2;base64,{b64('public/fonts/bricolage-grotesque-latin.woff2')})}}
body{{margin:0;background:#C6F432;color:#0B0B14;font-family:B;width:1200px;height:630px;overflow:hidden;position:relative}}h1{{font-size:92px;line-height:.93;letter-spacing:-.03em;margin:0;position:absolute;left:70px;top:70px;width:640px}}
.l{{position:absolute;left:70px;bottom:60px;display:flex;align-items:center;gap:18px;font-weight:800;font-size:42px}}.l img{{width:64px;border-radius:15px}}.p{{position:absolute;right:80px;top:70px;width:330px;border:9px solid #0B0B14;border-radius:44px;overflow:hidden;background:#0B0B14}}.p img{{width:100%}}</style>
<h1>{t}</h1><div class=l><img src="data:image/png;base64,{b64('public/img/logo-512.png')}">Brigvanti</div><div class=p><img src="data:image/webp;base64,{b64(f'public/img/{l}-progress.webp')}"></div>''')
    pg.wait_for_timeout(300);pg.screenshot(path=f'public/img/share-{l}.png')
