# Rodada única: baixa o ícone oficial (do próprio site de cada seguradora) pelo serviço de ícones do Google.
import os, sys, urllib.request
LISTA = """g01203 www.bnpparibascardif.com.br
c06513 www.chubb.com
c03476 www.xs3seguros.com.br
c05720 www.sompo.com.br
c03654 www.sicoob.com.br
c03646 www.ezzeseguros.com.br
g01195 www.axa.com.br
c04952 www.suhaiseguradora.com
c06653 www.tooseguros.com.br
c03069 www.pottencial.com.br
c02101 www.mag.com.br
c02143 www.assurant.com.br
c08737 www.aig.com.br
c04669 www.fairfax.com.br
c06751 www.segurossura.com.br
g00213 www.generali.com.br
c04367 www.prudential.com.br
c01490 www.essor.com.br
c04928 www.starrcompanies.com
g00795 www.segurosunimed.com.br
c02798 www.akadseguros.com.br
c02461 www.australseguradora.com.br
g00345 www.safra.com.br
g00965 www.juntoseguros.com
c06122 www.fatorseguradora.com.br
g00612 www.excelsiorseguros.com.br
c02950 www.sancorseguros.com.br
c01414 www.berkley.com.br
c05193 www.previsul.com.br
c01741 www.daycoval.com.br
g00655 www.banestes.com.br
g01227 www.sinaf.com.br
g01228 www.allianz-trade.com.br
c03263 www.pier.digital
c03328 www.coface.com.br
g01192 www.alfaseguradora.com.br
c03417 www.bancobmg.com.br
c01007 www.sabemi.com.br
c04537 www.darwinseguros.com
g01188 www.capemisa.com.br
g01201 www.btgpactual.com
c02542 www.omint.com.br
c04570 www.iza.com.br
c03794 www.bs2.com
c01589 www.santander.com.br"""
os.makedirs("docs/logos/_novos", exist_ok=True)
for ln in LISTA.splitlines():
    cod, dom = ln.split()
    url = f"https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://{dom}&size=256"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
            b = r.read()
        open(f"docs/logos/_novos/{cod}.png", "wb").write(b)
        print(cod, dom, len(b))
    except Exception as e:
        print(cod, dom, "ERRO", e)
