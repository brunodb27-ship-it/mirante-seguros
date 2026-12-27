"""Temporário: mostra no log de onde vem o prêmio que falta nas tabelas por ramo. Não grava nada."""
import csv, io, json, subprocess, sys, zipfile, os
from collections import defaultdict
URL = "https://www2.susep.gov.br/redarq.asp?arq=BaseCompleta.zip"
ZIP = "/tmp/base.zip"
CIAS = {"04367", "05282", "06866", "05312", "06351", "02101"}
INI, FIM = "202601", "202612"
CHAVES = ("coramo", "ramo", "coramorun", "gracodigo", "cogrupo_ramo", "grupo_ramo", "tipo", "tipoprod", "produto")


def p(*a):
    print("RES|" + "|".join(str(x) for x in a), flush=True)


def num(s):
    s = (s or "").strip()
    if not s:
        return 0.0
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    return float(s)


import time
inicio = time.time()
while True:
    r = subprocess.run(["curl", "-sS", "--max-time", "900", "--connect-timeout", "60", "-A", "Mozilla/5.0 (painel-seguradoras; dados publicos SES/SUSEP)", "-o", ZIP, URL])
    if not r.returncode and os.path.exists(ZIP) and zipfile.is_zipfile(ZIP):
        break
    tam = os.path.getsize(ZIP) if os.path.exists(ZIP) else 0
    ini = open(ZIP, "rb").read(120) if tam else b""
    p("TENTATIVA", r.returncode, tam, ini)
    if time.time() - inicio > 900:
        p("FALHA", "SUSEP fora do ar")
        sys.exit(0)
    time.sleep(120)
zf = zipfile.ZipFile(ZIP)


def abrir(n):
    rd = csv.reader(io.TextIOWrapper(zf.open(n), encoding="cp1252", newline=""), delimiter=";")
    return [c.strip().lower() for c in next(rd)], rd


nomes = sorted(zf.namelist())
for n in nomes:
    cab, rd = abrir(n)
    p("CAB", n, ",".join(cab))

for n in nomes:
    base = n.split("/")[-1].lower()
    if base == "ses_campos.csv":
        cab, rd = abrir(n)
        for row in rd:
            linha = ";".join(x.strip() for x in row)
            if any(k in linha.lower() for k in ("premio", "prêmio", "ses_seguros", "contrib", "cap", "movram", "provramos")):
                p("CAMPO", linha[:300])

for n in nomes:
    base = n.split("/")[-1].lower()
    if base in ("ses_balanco.csv", "ses_campos.csv"):
        continue
    cab, rd = abrir(n)
    if "coenti" not in cab or "damesano" not in cab:
        continue
    ie, im = cab.index("coenti"), cab.index("damesano")
    chave = [cab.index(c) for c in CHAVES if c in cab]
    pular = {"coenti", "damesano", "cogrupo", "uf", "nogrupo", *CHAVES}
    numericas = [i for i, c in enumerate(cab) if c not in pular]
    ag = defaultdict(lambda: defaultdict(float))
    merc = defaultdict(float)
    for row in rd:
        try:
            if not INI <= row[im].strip() <= FIM:
                continue
            c = row[ie].strip()
            for i in numericas:
                try:
                    v = num(row[i])
                except ValueError:
                    continue
                if v:
                    merc[cab[i]] += v
                    if c in CIAS:
                        ag[(c, *[row[k].strip() for k in chave])][cab[i]] += v
        except IndexError:
            continue
    p("MERCADO", n, json.dumps({k: round(v / 1e6, 1) for k, v in merc.items()}))
    for k, vals in sorted(ag.items())[:400]:
        out = {c: round(v / 1e6, 2) for c, v in vals.items() if abs(v) >= 5e5}
        if out:
            p("CIA", n, "/".join(k), json.dumps(out))

# balanço: todas as contas das empresas no último mês
for n in nomes:
    if n.split("/")[-1].lower() != "ses_balanco.csv":
        continue
    cab, rd = abrir(n)
    ie, im, ic, iv = (cab.index(c) for c in ("coenti", "damesano", "cmpid", "valor"))
    vals = defaultdict(float)
    for row in rd:
        try:
            if row[im] == "202610" and row[ie].strip() in ("04367", "06351"):
                vals[(row[ie].strip(), row[ic].strip(), *[row[i].strip() for i, c in enumerate(cab) if c in ("seqordem", "quadro", "conta", "nomeconta", "noconta")])] += num(row[iv])
        except (IndexError, ValueError):
            continue
    for k, v in sorted(vals.items()):
        if abs(v) >= 1e8:
            p("BAL", "/".join(k), round(v / 1e6, 1))
p("FIM")
