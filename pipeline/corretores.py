"""Corretores registrados por estado: totais públicos da SUSEP (a mesma rota que a página de estatísticas usa).

Grava docs/data/corretores.json. Se a SUSEP não responder ou a conta não fechar, fica o arquivo anterior.
"""
import json, time, urllib.request

URL = "https://www2.susep.gov.br/safe/corretoresapig/dadospublicos/totais"
UA = {"User-Agent": "Mozilla/5.0 (mirante-seguros; dados publicos SUSEP)"}


def montar(resposta):
    r = resposta["retorno"]
    uf = {x["uf"]: int(x["quantidade"]) for x in r["totaisPorUf"] if x.get("uf")}
    total = int(r["totalCadastro"])
    if len(uf) != 27 or sum(uf.values()) != total or total <= 0:
        raise ValueError(f"totais não fecham: {len(uf)} estados, soma {sum(uf.values())}, total {total}")
    tipo = lambda t: sum(int(x["quantidade"]) for x in r["totaisPorTipoPessoa"] if x.get("tipoPessoa") == t)
    return {"atualizado": r["dataLimite"][:10], "total": total, "pf": tipo("PF"), "pj": tipo("PJ"), "uf": uf,
            "fonte": "SUSEP, Estatísticas de corretores"}


def atualizar(destino):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=90) as r:
            novo = montar(json.loads(r.read().decode("utf-8")))
    except Exception as e:
        print(time.strftime("%H:%M:%S"), "corretores: mantenho o arquivo anterior:", e, flush=True)
        return
    (destino / "corretores.json").write_text(json.dumps(novo, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(time.strftime("%H:%M:%S"), f"corretores: {novo['total']:,} registros em {novo['atualizado']}", flush=True)
