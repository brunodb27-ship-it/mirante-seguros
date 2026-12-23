"""Temporário: espera a SUSEP responder e baixa a base uma vez."""
import os, subprocess, sys, time, zipfile
URL = "https://www2.susep.gov.br/redarq.asp?arq=BaseCompleta.zip"
ZIP = "/tmp/base.zip"
inicio = time.time()
while True:
    r = subprocess.run(["curl", "-sS", "--max-time", "900", "-A", "Mozilla/5.0 (painel-seguradoras; dados publicos SES/SUSEP)", "-o", ZIP, URL])
    if not r.returncode and os.path.exists(ZIP) and zipfile.is_zipfile(ZIP):
        print("PREVIA|baixado", os.path.getsize(ZIP))
        break
    print("PREVIA|SUSEP ainda fora", r.returncode, flush=True)
    if time.time() - inicio > 2700:
        print("PREVIA|desisti por agora")
        sys.exit(0)
    time.sleep(240)
with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write("ok=sim\n")
