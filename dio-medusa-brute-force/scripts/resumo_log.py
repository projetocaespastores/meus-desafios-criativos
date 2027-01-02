import re
import sys
from pathlib import Path

padrao = re.compile(r"ACCOUNT FOUND:\s+Host:\s+(\S+)\s+User:\s+(\S+)\s+Password:\s+(\S+)")

if len(sys.argv) != 2:
    print("Uso: python3 scripts/resumo_log.py <arquivo_log>")
    sys.exit(1)

arquivo = Path(sys.argv[1])
if not arquivo.exists():
    print(f"Arquivo não encontrado: {arquivo}")
    sys.exit(1)

achados = [
    m.groups()
    for linha in arquivo.read_text(encoding="utf-8", errors="ignore").splitlines()
    if (m := padrao.search(linha))
]

print(f"Credenciais encontradas: {len(achados)}")
for host, user, senha in achados:
    print(f"- {host} | {user}:{senha}")