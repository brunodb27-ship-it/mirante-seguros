import subprocess, time, os, shutil
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python','-m','http.server','8000','-d','docs']); time.sleep(2)
shutil.rmtree('.github/tmp3/out',ignore_errors=True); os.makedirs('.github/tmp3/out')
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (1450,1100):
        pg=b.new_page(viewport={'width':w,'height':900}); pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8000/'); pg.wait_for_timeout(3000)
        pg.click('nav.abas button[data-aba="resultados"]'); pg.wait_for_timeout(2500)
        pg.screenshot(path=f'.github/tmp3/out/{w}_res.png')
        pg.fill('#sq-q','HDI'); pg.dispatch_event('#sq-q','change'); pg.wait_for_timeout(800)
        pg.screenshot(path=f'.github/tmp3/out/{w}_hdi.png')
        pg.fill('#sq-q',''); pg.dispatch_event('#sq-q','change'); pg.wait_for_timeout(500)
        pg.click('button[data-sqniv="empresa"]'); pg.wait_for_timeout(800)
        r=pg.query_selector('.sq tr.foco')
        if r: r.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
        pg.screenshot(path=f'.github/tmp3/out/{w}_emp.png')
        print(w,'linhas em destaque (empresas):',len(pg.query_selector_all('.sq tr.foco')))
    b.close()
srv.terminate()
open('.github/tmp3/out/erros.txt','w').write('\n'.join(errs) or 'nenhum')
