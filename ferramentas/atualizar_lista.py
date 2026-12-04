"""Varre site/cadernos/*/dados.js e gera site/cadernos/lista.js, que a página inicial lê.

Rode sempre que adicionar, remover ou renomear um caderno:
  python3 ferramentas/atualizar_lista.py
"""
import json
from pathlib import Path

CADERNOS = Path(__file__).resolve().parent.parent / "site" / "cadernos"
PREFIXO = "window.CADERNO = "


def ler(arq):
    t = arq.read_text(encoding="utf-8").strip()
    if not t.startswith(PREFIXO):
        raise ValueError(f"{arq} não começa com `{PREFIXO}`")
    return json.loads(t[len(PREFIXO):].rstrip(";"))


lista, erros = [], []
for arq in sorted(CADERNOS.glob("*/dados.js")):
    try:
        c = ler(arq)
    except Exception as e:  # um caderno quebrado não derruba os outros
        erros.append(f"{arq.parent.name}: {e}")
        continue
    qs = c["questoes"]
    lista.append({
        "slug": arq.parent.name,
        "titulo": c["titulo"],
        "disciplina": c.get("disciplina", ""),
        "periodo": c.get("periodo", ""),
        "dataProva": c.get("dataProva", ""),
        "arquivado": c.get("arquivado", False),
        "nQuestoes": len(qs),
        "nObjetivas": sum(q["type"] == "mc" for q in qs),
        "nProvas": sum(1 for p in c["provas"].values() if not p.get("inedita")),
        "nIneditas": sum(1 for q in qs if q.get("inedita")),
        "topicos": [t["nome"] for t in c["topicos"].values()],
    })

(CADERNOS / "lista.js").write_text(
    "window.CADERNOS = " + json.dumps(lista, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(f"lista.js: {len(lista)} caderno(s)")
for e in erros:
    print("ERRO", e)
