import subprocess, time, os
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python','-m','http.server','8000','-d','docs']); time.sleep(2)
os.makedirs('.github/tmp3/out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (1366,1100):
        pg=b.new_page(viewport={'width':w,'height':500}); pg.goto('http://localhost:8000/'); pg.wait_for_timeout(3000)
        for a in ('corrida','resultados','como'):
            pg.click(f'nav.abas button[data-aba="{a}"]'); pg.wait_for_timeout(1200)
            pg.screenshot(path=f'.github/tmp3/out/{w}_{a}.png',clip={'x':0,'y':0,'width':w,'height':80})
    b.close()
srv.terminate()
