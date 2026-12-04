"""Adiciona questões inéditas (criadas a partir dos resumos) a um caderno.

Uso:
  python3 ferramentas/adicionar_ineditas.py m2-2va-tutoria materiais/m2-2va-tutoria/ineditas_*.py

Cada arquivo .py define uma lista Q de dicts com: topic, ang, pag, enun, opts, ans, com.
As inéditas viram a prova "INED" (aba "Inéditas" no Simulado) e aparecem marcadas em cada problema.
Rodar de novo substitui as inéditas anteriores, sem duplicar.
"""
import json, runpy, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PREFIXO = "window.CADERNO = "
LET = "ABCD"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    slug, fontes = sys.argv[1], sys.argv[2:]
    arq = RAIZ / "site" / "cadernos" / slug / "dados.js"
    t = arq.read_text(encoding="utf-8").strip()
    C = json.loads(t[len(PREFIXO):].rstrip(";"))

    novas = []
    for f in fontes:
        f = Path(f).resolve()
        sys.path.insert(0, str(f.parent))  # permite um arquivo importar constantes de outro
        novas += runpy.run_path(str(f))["Q"]

    C["questoes"] = [q for q in C["questoes"] if not q.get("inedita")]
    C["provas"]["INED"] = {"nome": "Inéditas", "inedita": True,
                           "descricao": "Questões inéditas, criadas a partir dos resumos da tutoria no estilo das provas. Não caíram em nenhuma prova."}
    cont = {}
    for i, q in enumerate(novas):
        assert q["topic"] in C["topicos"], q["topic"]
        assert len(q["opts"]) == 4 and 0 <= q["ans"] < 4, q["ang"]
        cont[q["topic"]] = cont.get(q["topic"], 0) + 1
        n = cont[q["topic"]]
        C["questoes"].append({
            "type": "mc", "inedita": True,
            "id": f"IN-{q['topic']}-{n}", "prova": "INED", "pos": f"{q['topic']}.{n}", "ord": i,
            "topic": q["topic"], "enun": q["enun"], "opts": q["opts"], "ans": q["ans"],
            "official": LET[q["ans"]], "com": q["com"],
            "angulo": q["ang"], "base": f"material da tutoria, p. {q['pag']}",
        })
    arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"{len(novas)} inéditas em {slug}: " + ", ".join(f"{k} {v}" for k, v in sorted(cont.items())))


if __name__ == "__main__":
    main()
