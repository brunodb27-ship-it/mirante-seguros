"""Temporário: compara a soma por ramo (com e sem capitalização) com o balanço."""
import glob, json, pathlib, zipfile, io, csv
cab = next(csv.reader(io.TextIOWrapper(zipfile.ZipFile("/tmp/base.zip").open(next(n for n in zipfile.ZipFile("/tmp/base.zip").namelist() if n.lower().endswith("ses_seguros.csv"))), encoding="cp1252"), delimiter=";"))
print("CONF|colunas", ",".join(cab))
raiz = pathlib.Path("docs/data")
for pasta in ("", "sem-cap"):
    m = json.loads((raiz / pasta / "meta.json").read_text())
    ano = m["ses_ate"][:4]
    tot = {}
    for f in glob.glob(str(raiz / pasta / "ses" / "*.json")):
        for r in json.load(open(f))["rows"]:
            if m["meses"][r[0]].startswith(ano):
                g = m["grupos"][m["cias"][r[1]][2]][1]
                tot[g] = tot.get(g, 0) + r[3]
    bal = json.loads((raiz / pasta / "balanco.json").read_text())["grupos"]
    for i, g in enumerate(m["grupos"]):
        b = bal.get(str(i), {}).get("ytd", {}).get("premio_emitido", 0)
        if any(x in g[1] for x in ("Prudential", "Bradesco", "MetLife", "MAG", "Icatu", "HDI")):
            print("CONF|", pasta or "com-cap", g[1], "ramos", tot.get(g[1], 0), "balanco", b)
    print("CONF|", pasta or "com-cap", "mercado", sum(tot.values()))
