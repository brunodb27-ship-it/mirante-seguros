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
for s in scripts:
    u = urllib.parse.urljoin("https://www2.susep.gov.br/safe/Corretores/", s)
    print("EST| script", u)
    if not u.startswith("https://www2.susep.gov.br/"):
        continue
    try:
        _, _, js = pega(u)
    except Exception as e:
        print("EST|   falhou", e)
        continue
    for m in re.finditer(r"(?i)(estatistic|/api/|registrosporestado|porestado)", js):
        print("EST|   ", js[max(0, m.start() - 100): m.end() + 120].replace("\n", " "))
for m in re.finditer(r"(?i)(estatistic|/api/|porestado)", html):
    print("EST| html", html[max(0, m.start() - 100): m.end() + 120].replace("\n", " "))
