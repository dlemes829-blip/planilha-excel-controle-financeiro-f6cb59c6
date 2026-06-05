from pathlib import Path

root = Path.cwd()
entrada = root / "entrada"
saida = root / "saida"
entrada.mkdir(exist_ok=True)
saida.mkdir(exist_ok=True)

print("Agent Nexus Excel pronto")
print("Entrada:", entrada)
print("Saida:", saida)
