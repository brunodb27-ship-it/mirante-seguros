"""Temporário: a SUSEP está respondendo? o endereço da base completa mudou? (24/12)"""
import re, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (painel-seguradoras; dados publicos SES/SUSEP)"}
for u in ("https://www2.susep.gov.br/menuestatistica/SES/principal.aspx",
          "https://www2.susep.gov.br/redarq.asp?arq=BaseCompleta.zip",
          "https://www2.susep.gov.br/"):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90) as r:
            t = r.read(300000).decode("latin-1")
            print("RES|", u, r.status, r.headers.get("Content-Type"), r.headers.get("Content-Length"))
    except Exception as e:
        t = e.read(3000).decode("latin-1") if hasattr(e, "read") else ""
        print("RES|", u, "ERRO", e)
    for x in sorted(set(re.findall(r'[^"\'<> ]*(?:BaseCompleta|redarq)[^"\'<> ]*', t, re.I)))[:10]:
        print("RES|   link", x)
    tit = re.search(r"<title>(.*?)</title>", t, re.I | re.S)
    print("RES|   titulo", " ".join(tit.group(1).split())[:120] if tit else "-")
