import urllib.request, json
nomes=["miranteseguros","mirantedeseguros","mirante-seguros","miranteseg","mirantesegur","mirantevida","miranteinsights","mirantedomercado","mirantesecuritas","miranteseguro","mirantepro","miranteanalytics"]
out={}
def st(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"Accept":"application/rdap+json"}),timeout=20) as r: return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return str(e)
for n in nomes:
    out[n+".com.br"]=st(f"https://rdap.registro.br/domain/{n}.com.br")
    out[n+".com"]=st(f"https://rdap.verisign.com/com/v1/domain/{n}.com")
    print(n, out[n+".com.br"], out[n+".com"])
json.dump(out,open(".github/tmp2/resultado.json","w"),indent=1)
