"""Temporário: testa o link que a página oficial do SES oferece (24/12, segundo pedido)."""
import urllib.request
UA = {"User-Agent": "Mozilla/5.0 (painel-seguradoras; dados publicos SES/SUSEP)"}
u = "https://www2.susep.gov.br/redarq.asp?arq=BaseCompleta%2ezip"
try:
    req = urllib.request.Request(u, headers={**UA, "Referer": "https://www2.susep.gov.br/menuestatistica/SES/principal.aspx"})
    with urllib.request.urlopen(req, timeout=120) as r:
        ini = r.read(4)
        print("RES|", r.status, r.geturl(), r.headers.get("Content-Type"), r.headers.get("Content-Length"), r.headers.get("Last-Modified"), ini)
except Exception as e:
    print("RES| ERRO", e)
