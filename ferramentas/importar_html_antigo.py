"""Converte uma página no formato antigo (um único index.html com `const DATA = {...}`)
em um caderno do site: cadernos/<slug>/dados.js + cadernos/<slug>/img/*.

Uso:
  python3 ferramentas/importar_html_antigo.py Modelobasico/index.html m2-2va-tutoria \
      --titulo "M2 · 2ª VA Tutoria" --disciplina "Módulo 2" --periodo "4º período"

Depois rode: python3 ferramentas/atualizar_lista.py
"""
import argparse, base64, hashlib, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = RAIZ / "site"

DATA_URI = re.compile(r'data:image/(png|jpe?g|gif|webp|svg\+xml);base64,([A-Za-z0-9+/=]+)')


def salvar_imagem(m, pasta_img, nomes):
    ext = {"jpeg": "jpg", "svg+xml": "svg"}.get(m.group(1), m.group(1))
    bruto = base64.b64decode(m.group(2))
    nome = hashlib.sha1(bruto).hexdigest()[:12] + "." + ext
    if nome not in nomes:
        (pasta_img / nome).write_bytes(bruto)
        nomes.add(nome)
    return "img/" + nome


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("slug")
    ap.add_argument("--titulo", required=True)
    ap.add_argument("--disciplina", default="")
    ap.add_argument("--periodo", default="")
    ap.add_argument("--data-prova", default="", help="AAAA-MM-DD, opcional")
    a = ap.parse_args()

    texto = Path(a.html).read_text(encoding="utf-8")
    m = re.search(r"const DATA = (\{.*?\});\n", texto, re.S)
    if not m:
        sys.exit("Não encontrei `const DATA = {...};` nesse HTML.")
    data = json.loads(m.group(1))

    destino = SITE / "cadernos" / a.slug
    pasta_img = destino / "img"
    pasta_img.mkdir(parents=True, exist_ok=True)
    nomes = set()
    troca = lambda s: DATA_URI.sub(lambda mm: salvar_imagem(mm, pasta_img, nomes), s) if isinstance(s, str) else s

    questoes = []
    for q in data["questions"]:
        q = {k: troca(v) for k, v in q.items() if v is not None}
        if "imgsrc" in q:
            q["img"] = q.pop("imgsrc")
        elif isinstance(q.get("img"), str) and not q["img"].startswith("img/"):
            q.pop("img")  # rótulo sem arquivo (ex.: "q9") no formato antigo
        questoes.append(q)

    caderno = {
        "versao": 2,
        "slug": a.slug,
        "titulo": a.titulo,
        "disciplina": a.disciplina,
        "periodo": a.periodo,
        "dataProva": a.data_prova,
        "topicos": {k: {"nome": v[0], "descricao": v[1]} for k, v in data["topics"].items()},
        "provas": {k: {"nome": v[0], "descricao": v[1]} for k, v in data["provas"].items()},
        "questoes": questoes,
        "conteudo": {k: {**c, "html": troca(c["html"])} for k, c in data["content"].items()},
    }
    js = "window.CADERNO = " + json.dumps(caderno, ensure_ascii=False, indent=1) + ";\n"
    (destino / "dados.js").write_text(js, encoding="utf-8")
    print(f"OK: {destino/'dados.js'} · {len(questoes)} questões · {len(nomes)} imagens")


if __name__ == "__main__":
    main()
