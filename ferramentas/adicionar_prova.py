"""Adiciona (ou substitui) as questões de uma ou mais provas em um caderno.

Uso:
  python3 ferramentas/adicionar_prova.py m2-2va-tutoria materiais/m2-2va-tutoria/provas_t28_t29.py

O arquivo .py define PROVAS (dict) e Q (lista de dicts com prova, pos, topic, enun,
opts/ans/official ou tipo='card' + answer, com, e opcionalmente warn/note/img/imp/ord).
Rodar de novo substitui as questões daquelas provas, sem duplicar. As provas ficam em
ordem alfabética e a prova de inéditas ("INED"), quando existe, vai para o fim.
"""
import json, re, runpy, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PREFIXO = "window.CADERNO = "
LET = "ABCDEFGH"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    slug, fontes = sys.argv[1], sys.argv[2:]
    arq = RAIZ / "site" / "cadernos" / slug / "dados.js"
    C = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))

    provas, novas = {}, []
    for f in fontes:
        f = Path(f).resolve()
        sys.path.insert(0, str(f.parent))
        mod = runpy.run_path(str(f))
        provas.update(mod["PROVAS"])
        novas += mod["Q"]

    C["provas"].update(provas)
    # alfabética, com as inéditas por último
    C["provas"] = {k: C["provas"][k] for k in
                   sorted(C["provas"], key=lambda k: (bool(C["provas"][k].get("inedita")), k))}
    C["questoes"] = [q for q in C["questoes"] if q["prova"] not in provas]

    for q in novas:
        assert q["prova"] in C["provas"] and q["topic"] in C["topicos"], q["pos"]
        nova = {"type": "card" if q.get("tipo") == "card" else "mc",
                "id": f"{q['prova']}-{q['pos']}", "prova": q["prova"], "pos": q["pos"],
                "ord": q.get("ord", int(re.match(r"\d+", q["pos"]).group())),
                "topic": q["topic"], "enun": q["enun"], "com": q["com"]}
        if nova["type"] == "mc":
            assert len(q["opts"]) == 4 and LET[q["ans"]] == q["official"], q["pos"]
            nova.update(opts=q["opts"], ans=q["ans"], official=q["official"])
        else:
            nova["answer"] = q["answer"]
        for extra in ("warn", "note", "img", "imp"):
            if q.get(extra):
                nova[extra] = q[extra]
        C["questoes"].append(nova)

    C["questoes"].sort(key=lambda q: (list(C["provas"]).index(q["prova"]), q["ord"], q["pos"]))
    arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    por_prova = {p: sum(1 for q in novas if q["prova"] == p) for p in provas}
    print(f"{len(novas)} questões: " + ", ".join(f"{k} {v}" for k, v in por_prova.items()))


if __name__ == "__main__":
    main()
