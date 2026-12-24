# Temporário: descobre de onde a página de estatísticas de corretores da SUSEP tira os números. Só imprime no log.
import re, ssl, urllib.request, urllib.parse

UA = {"User-Agent": "Mozilla/5.0 (mirante-seguros; dados publicos SUSEP)"}
BASE = "https://www2.susep.gov.br/safe/Corretores/estatisticas"


def pega(u):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.status, r.headers.get("Content-Type"), r.read().decode("utf-8", "replace")


st, tipo, html = pega(BASE)
print("EST| pagina", st, tipo, len(html))
scripts = re.findall(r'<script[^>]+src="([^"]+)"', html) + re.findall(r'<link[^>]+href="([^"]+\.js)"', html)
_, _, env = pega("https://www2.susep.gov.br/safe/Corretores/env.js")
print("EST| env", " ".join(env.split())[:1500])
main = [s for s in scripts if "main." in s][0]
_, _, js = pega(urllib.parse.urljoin("https://www2.susep.gov.br/safe/Corretores/", main))
for m in list(re.finditer(r"recuperarTodas", js))[:4]:
    print("EST| fn", js[max(0, m.start() - 300): m.end() + 300].replace("\n", " "))
# a página pede os números a esta rota pública; tenta as formas prováveis e mostra só o começo e as somas
import json
base = re.search(r"apiGatewayUrl\W+(https://[^\"']+)", env)
print("EST| base", base and base.group(1))
for m in list(re.finditer(r"(?i)[\"'](corretores?/)?estatisticas?[^\"']{0,40}[\"']", js))[:10]:
    print("EST| rota", m.group(0))
