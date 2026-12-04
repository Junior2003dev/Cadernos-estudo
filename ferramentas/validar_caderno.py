"""Confere um caderno contra o PADRAO-CADERNO.md (seção 4).

Uso: python3 ferramentas/validar_caderno.py m2-2va-tutoria
     python3 ferramentas/validar_caderno.py --todos
Erros impedem o caderno de funcionar; avisos apontam resumos fora do padrão.
"""
import json, re, sys
from pathlib import Path

CADERNOS = Path(__file__).resolve().parent.parent / "site" / "cadernos"
PREFIXO = "window.CADERNO = "
LET = "ABCDEFGH"


def validar(slug):
    pasta = CADERNOS / slug
    erros, avisos = [], []
    try:
        t = (pasta / "dados.js").read_text(encoding="utf-8").strip()
        assert t.startswith(PREFIXO), f"o arquivo precisa começar com `{PREFIXO}`"
        C = json.loads(t[len(PREFIXO):].rstrip(";"))
    except Exception as e:
        return [f"dados.js ilegível: {e}"], []

    for campo in ("titulo", "topicos", "provas", "questoes", "conteudo"):
        if campo not in C:
            erros.append(f"falta o campo `{campo}`")
    if erros:
        return erros, avisos
    if C.get("slug") and C["slug"] != slug:
        avisos.append(f"slug interno `{C['slug']}` difere da pasta `{slug}`")

    vistos, por_topico = set(), {}
    for i, q in enumerate(C["questoes"]):
        qid = q.get("id", f"#{i}")
        if qid in vistos:
            erros.append(f"{qid}: id repetido")
        vistos.add(qid)
        if q.get("topic") not in C["topicos"]:
            erros.append(f"{qid}: tópico `{q.get('topic')}` não existe")
        if q.get("prova") not in C["provas"]:
            erros.append(f"{qid}: prova `{q.get('prova')}` não existe")
        if not q.get("inedita"):  # inéditas não entram no "Como cai na prova"
            por_topico.setdefault(q.get("topic"), []).append(qid)
        if q.get("type") == "mc":
            opts, ans = q.get("opts") or [], q.get("ans")
            if not isinstance(ans, int) or not 0 <= ans < len(opts):
                erros.append(f"{qid}: `ans` fora das alternativas")
            elif q.get("official") and q["official"].strip().upper() != LET[ans]:
                avisos.append(f"{qid}: ans={ans} ({LET[ans]}) mas official={q['official']}")
            if not q.get("com"):
                avisos.append(f"{qid}: sem gabarito comentado")
        elif q.get("type") != "card":
            erros.append(f"{qid}: type deve ser `mc` ou `card`")
        img = q.get("img")
        for f in img if isinstance(img, list) else [img] if img else []:
            src = f if isinstance(f, str) else f.get("src", "")
            if not src.startswith("data:") and not (pasta / src).exists():
                erros.append(f"{qid}: imagem {src} não encontrada")

    for k in C["topicos"]:
        c = C["conteudo"].get(k)
        if not c:
            avisos.append(f"{k}: sem resumo")
            continue
        html = c.get("html", "")
        for src in re.findall(r'<img[^>]*\ssrc="([^"]+)"', html):
            if not src.startswith(("data:", "http")) and not (pasta / src).exists():
                erros.append(f"{k}: imagem do resumo {src} não encontrada")
        faltam = [f for f in ("essencial", "comoCai", "pegadinhas", "flash") if not c.get(f)]
        if faltam:
            avisos.append(f"{k}: resumo sem {', '.join(faltam)} (formato antigo)")
            continue
        secoes = {int(n) for n in re.findall(r"<h3[^>]*>\s*(\d+)[.)]", html)}
        cobertos = set()
        for item in c["comoCai"]:
            cobertos.update(item.get("ids", []))
            if item.get("secao") and item["secao"] not in secoes:
                avisos.append(f"{k}: comoCai `{item.get('tema')}` aponta para a seção {item['secao']}, que não existe")
            for qid in item.get("ids", []):
                if qid not in vistos:
                    erros.append(f"{k}: comoCai cita {qid}, que não existe")
        fora = [q for q in por_topico.get(k, []) if q not in cobertos]
        if fora:
            avisos.append(f"{k}: questões fora do comoCai: {', '.join(fora)}")
    return erros, avisos


def main():
    alvos = sorted(p.parent.name for p in CADERNOS.glob("*/dados.js")) if "--todos" in sys.argv else sys.argv[1:]
    if not alvos:
        sys.exit(__doc__)
    falhou = False
    for slug in alvos:
        erros, avisos = validar(slug)
        print(f"\n{slug}: {len(erros)} erro(s), {len(avisos)} aviso(s)")
        for e in erros:
            print("  ERRO ", e)
        for a in avisos:
            print("  aviso", a)
        falhou |= bool(erros)
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
