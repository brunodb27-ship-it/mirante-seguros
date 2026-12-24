# Temporário: mostra o formato dos totais públicos de corretores (a mesma rota que a página da SUSEP usa).
import json, urllib.request
u = "https://www2.susep.gov.br/safe/corretoresapig/dadospublicos/totais"
req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (mirante-seguros; dados publicos SUSEP)"})
with urllib.request.urlopen(req, timeout=90) as r:
    d = json.loads(r.read().decode("utf-8"))
print("EST| JSON", json.dumps(d, ensure_ascii=False, separators=(",", ":")))
