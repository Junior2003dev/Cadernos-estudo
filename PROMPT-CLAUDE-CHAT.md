# Prompt para o Claude Chat

Anexe na conversa: os PDFs das provas, os resumos/materiais dos problemas (se tiver) e o arquivo `PADRAO-CADERNO.md`. Depois cole o texto abaixo, trocando o que está entre colchetes.

---

Vou te passar provas antigas da minha faculdade de medicina para montar um caderno de estudo. Siga **à risca** o arquivo PADRAO-CADERNO.md anexado.

Dados do caderno:
- slug: [m3-1va-tutoria]
- título: [M3 · 1ª VA Tutoria]
- disciplina: [Módulo 3 · Tutoria]
- período: [4º período]
- data da prova: [2026-11-20]
- tópicos (problemas) e o que cada um cobre: [P1 · Nome — temas; P2 · Nome — temas; …]

Trabalhe nesta ordem:
1. Extraia **todas** as questões de todos os PDFs, completas e fiéis ao texto original, incluindo as imagens. Classifique cada uma em um tópico.
2. Escreva o gabarito comentado de cada questão seguindo as regras da seção 2 do padrão. Se o gabarito oficial parecer errado, mantenha o oficial e explique em `warn`.
3. Para cada tópico, faça o mapa de cobrança (seção 3, passos 1 e 2) e me mostre em uma tabela curta antes de escrever o resumo.
4. Escreva o `conteudo` de cada tópico. Use os materiais anexados como fonte principal.
5. Rode a verificação final da seção 4 e me diga o que não passou.
6. Entregue o `dados.js` completo em um único bloco de código (ou como arquivo para download). Se for grande demais, divida por tópico e eu junto.

---

Quando receber o arquivo:
1. Crie a pasta `site/cadernos/<slug>/` e salve o `dados.js` lá (e as imagens em `img/`, se vierem separadas).
2. Se as imagens vieram como data URI dentro do `dados.js`, tudo bem, funciona assim mesmo.
3. Rode `python3 ferramentas/atualizar_lista.py`.
