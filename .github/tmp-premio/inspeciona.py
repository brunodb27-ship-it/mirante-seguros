"""Temporário: só diz se a SUSEP está respondendo agora (tentativa de 24/12)."""
import subprocess
r = subprocess.run("curl -sS --max-time 120 -r 0-3 -A 'Mozilla/5.0 (painel-seguradoras; dados publicos SES/SUSEP)' -o /tmp/x -w '%{http_code} %{content_type}' 'https://www2.susep.gov.br/redarq.asp?arq=BaseCompleta.zip'; echo; head -c 8 /tmp/x | od -c | head -2", shell=True, capture_output=True, text=True)
print("RES|", r.stdout.replace("\n", " | "), r.stderr)
