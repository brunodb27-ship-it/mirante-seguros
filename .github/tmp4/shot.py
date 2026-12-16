import subprocess, time, os, shutil, json
from playwright.sync_api import sync_playwright
OUT='.github/tmp4/out'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
# conferência dos números da HDI (R$ mil)
s=json.load(open('docs/data/seguros.json',encoding='utf-8')); b=json.load(open('docs/data/balanco.json',encoding='utf-8')); m=json.load(open('docs/data/meta.json',encoding='utf-8'))
linhas=[f"balanco_ate={s['balanco_ate']} ses_ate={s['ses_ate']} assinatura={s['assinatura']}"]
for gid in ('g:01230',):
    cs=[c for c in s['cias'] if c['g']==gid and 'b' in c]
    tot={k:sum(c['b'].get(k,0) for c in cs) for k in ('l','l0','l12','l120','pl')}
    linhas.append(f"{gid} seguros.json soma das empresas: {tot}")
    for c in cs: linhas.append(f"  {c['c']} {c['n']}: l={c['b']['l']} l0={c['b']['l0']} l12={c['b'].get('l12')} l120={c['b'].get('l120')} la={c['b'].get('la')}")
    gi=[g[0] for g in m['grupos']].index(gid); B=b['grupos'][str(gi)]
    linhas.append(f"{gid} balanco.json: ytd.lucro={B['ytd']['lucro']} ttm.lucro={B['ttm']['lucro']} pl={B['pl']} anos.lucro={ {a:v['lucro'] for a,v in B['anos'].items()} }")
# mercado: quantas empresas ganharam l12
linhas.append(f"empresas com l12: {sum(1 for c in s['cias'] if 'b' in c and 'l12' in c['b'])} de {sum(1 for c in s['cias'] if 'b' in c)}")
open(f'{OUT}/conferencia.txt','w').write('\n'.join(linhas)); print('\n'.join(linhas))
srv=subprocess.Popen(['python','-m','http.server','8000','-d','docs']); time.sleep(2)
errs=[]
with sync_playwright() as p:
    br=p.chromium.launch()
    for w in (1450,420):
        pg=br.new_page(viewport={'width':w,'height':900},device_scale_factor=2 if w<600 else 1); pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8000/'); pg.wait_for_timeout(3000)
        pg.click('nav.abas button[data-aba="seguradora"]'); pg.wait_for_timeout(1500)
        pg.select_option('#seg-alvo',label='HDI'); pg.wait_for_timeout(3500)
        pg.select_option('#per','ytd'); pg.wait_for_timeout(3500)
        pg.screenshot(path=f'{OUT}/{w}_seg_topo.png')
        g=pg.locator('#ch-anos').locator('xpath=ancestor::div[contains(@class,"grade2")]')
        g.scroll_into_view_if_needed(); pg.wait_for_timeout(600); g.screenshot(path=f'{OUT}/{w}_seg_lucro.png')
        # tooltip da barra parcial
        cv=pg.locator('#ch-anos'); bb=cv.bounding_box()
        pg.mouse.move(bb['x']+bb['width']*0.95,bb['y']+bb['height']*0.5); pg.wait_for_timeout(500)
        g.screenshot(path=f'{OUT}/{w}_seg_lucro_dica.png')
        pg.evaluate('window.scrollTo(0,0)')
        pg.click('nav.abas button[data-aba="resultados"]'); pg.wait_for_timeout(3000)
        t=pg.locator('table').filter(has_text='12 meses').first
        t.locator('xpath=ancestor::section[1]').screenshot(path=f'{OUT}/{w}_res_tabela.png')
        pg.fill('#sq-q','HDI'); pg.dispatch_event('#sq-q','change'); pg.wait_for_timeout(800)
        t=pg.locator('table').filter(has_text='12 meses').first
        t.locator('xpath=ancestor::section[1]').screenshot(path=f'{OUT}/{w}_res_hdi.png')
        ths=pg.locator('th').filter(has_text='12 meses').first.inner_text(); print(w,'cabeçalho:',ths.replace('\n',' | '))
        row=pg.locator('tbody tr').filter(has_text='HDI').first.inner_text(); print(w,'linha HDI:',row.replace('\n',' | ').replace('\t',' | '))
        open(f'{OUT}/linhas.txt','a').write(f"{w} cabeçalho: {ths}\n{w} linha HDI: {row}\n")
    br.close()
srv.terminate()
open(f'{OUT}/erros.txt','w').write('\n'.join(errs) or 'nenhum')
