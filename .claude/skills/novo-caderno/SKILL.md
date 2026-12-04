---
name: novo-caderno
description: Monta ou melhora um caderno de estudo do site a partir de provas antigas em PDF (extrai questões e imagens, escreve gabarito comentado e resumo por tópico) e cria questões inéditas a partir dos resumos da tutoria. Use quando o usuário pedir para criar um caderno, adicionar provas, importar um HTML antigo, melhorar resumos ou criar questões que podem cair.
---

# Novo caderno

Leia `PADRAO-CADERNO.md` na raiz do projeto antes de qualquer coisa. Ele é a fonte de verdade para o formato do `dados.js` e para a qualidade de gabaritos e resumos.

## Estrutura do projeto

- `site/` é o que vai para a internet. `site/index.html` é o app inteiro: lista os cadernos e abre cada um em `index.html#<slug>`.
- `site/cadernos/<slug>/dados.js` + `img/` é um caderno.
- `site/cadernos/lista.js` é gerado. Nunca edite à mão.
- `ferramentas/` tem os scripts (`importar_html_antigo.py`, `atualizar_lista.py`, `validar_caderno.py`).

## Criar a partir de PDFs

1. Pergunte o que faltar: slug, título, disciplina, período, data da prova e a lista de tópicos (problemas). Se houver resumos do problema em PDF, peça também: são a fonte principal da teoria.
2. Extraia o texto de cada PDF (skill `pdf`, ou `pdftotext -layout`). Para figuras de questões, recorte a região da página (`pdftoppm -r 150` + recorte com Pillow) e salve em `site/cadernos/<slug>/img/<prova>-q<pos>.png`. Confira cada recorte abrindo a imagem.
3. Escreva as questões e os gabaritos comentados seguindo a seção 2 do padrão. Conserve o texto original do enunciado.
4. Para cada tópico, siga a seção 3 do padrão: mapa de cobrança → agrupamento → resumo → conferência de cobertura. Mostre o mapa de cobrança ao usuário em uma tabela curta.
5. Salve o `dados.js` com Python (`json.dumps(..., ensure_ascii=False, indent=1)`) para garantir JSON válido.
6. Rode `python3 ferramentas/validar_caderno.py <slug>` e corrija todo erro e aviso.
7. Rode `python3 ferramentas/atualizar_lista.py`.
8. Abra `site/index.html#<slug>` no navegador (servidor: `python3 -m http.server 8765` dentro de `site/`) e confira pelo menos uma questão com imagem e um resumo.
9. Pergunte se pode publicar. Com o sim, rode `cd site && npx vercel deploy --prod --yes` (o projeto `cadernos-estudo` já está ligado) e confira https://cadernos-estudo.vercel.app/#<slug>.

## Importar um HTML antigo

`python3 ferramentas/importar_html_antigo.py <arquivo.html> <slug> --titulo "…" --disciplina "…" --periodo "…"`, depois `atualizar_lista.py`. O resumo vem no formato antigo (só `html`); ofereça completar `essencial`, `comoCai`, `pegadinhas` e `flash`.

## Melhorar o resumo de um tópico existente

Leia as questões do tópico (id, enunciado, resposta certa, comentário), monte o mapa de cobrança e então:
- acrescente `essencial`, `comoCai`, `pegadinhas`, `flash` se faltarem;
- confira se o `html` permite acertar cada questão **e** descartar cada distrator; complete o que faltar na seção certa;
- corte o que nenhuma questão cobra e não ajuda a entender o que é cobrado.
Edite o `dados.js` carregando e salvando o JSON com Python, nunca com substituição de texto solta.

## Criar questões inéditas

Siga a seção 5 do `PADRAO-CADERNO.md`. Os resumos da tutoria ficam em `materiais/<slug>/` (peça ao usuário se não estiverem lá). Extraia o texto dos PDFs com pypdf num venv do scratchpad, leia o material inteiro e só use fatos que estejam nele. Exemplo pronto: `materiais/m2-2va-tutoria/ineditas_p5_p7.py`.
