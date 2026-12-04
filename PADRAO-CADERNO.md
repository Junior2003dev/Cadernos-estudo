# Padrão de caderno de estudo

Instruções para transformar provas antigas (PDF) em um caderno do site. Valem tanto para o Claude Chat quanto para o Claude Code.

O resultado é **um único arquivo `dados.js`** que começa com `window.CADERNO = ` seguido de um JSON e termina com `;`. Nada de HTML de página: o site já tem o visual pronto.

---

## 1. Estrutura do arquivo

```js
window.CADERNO = {
 "versao": 2,
 "slug": "m3-1va-tutoria",              // minúsculas, números e hífen. Vira o nome da pasta
 "titulo": "M3 · 1ª VA Tutoria",
 "disciplina": "Módulo 3 · Tutoria",
 "periodo": "4º período",
 "dataProva": "2026-11-20",              // AAAA-MM-DD ou ""
 "topicos": {                            // um por problema/tema da disciplina
  "P1": {"nome": "P1 · Título curto do problema", "descricao": "Temas em uma linha"}
 },
 "provas": {                             // uma por PDF de prova
  "T25": {"nome": "T25", "descricao": "Tutoria T25 · 4º P · M3 · 1ª VA"}
 },
 "questoes": [ ... ],                    // seção 2
 "conteudo": { "P1": { ... } }           // seção 3, uma entrada por tópico
};
```

## 2. Questões

### Objetiva (`"type": "mc"`)

```json
{"type":"mc","id":"T25-1","prova":"T25","pos":"1","ord":0,"topic":"P1",
 "enun":"Enunciado completo, com <br> entre as afirmativas I, II, III…",
 "opts":["texto da A","texto da B","texto da C","texto da D"],
 "ans":2, "official":"C",
 "com":"Gabarito comentado (regras abaixo)",
 "warn":null, "note":null, "imp":null, "img":null}
```

- `id` = `<prova>-<pos>`. `ord` = posição numérica na prova (0, 1, 2…), usada para ordenar.
- `ans` é o **índice** (0 = A) da alternativa correta. `official` é a letra do gabarito do PDF.
- `opts` sem a letra na frente ("A)", "a."). O site embaralha e coloca as letras.
- `img`: caminho relativo, como `"img/t25-q9.png"`. A imagem fica em `cadernos/<slug>/img/`. No Claude Chat, se não der para gerar o arquivo, use um data URI (`data:image/png;base64,...`). O conversor do projeto separa depois.
- `imp`: quando o PDF não traz a pergunta de forma explícita, escreva aqui qual é a pergunta implícita.
- `warn`: use **só** quando o gabarito oficial parecer errado ou discutível. Diga por quê, com a fonte, e não troque o `ans`. O `ans` segue o gabarito oficial.
- `note`: observação útil que não é correção (ex.: "questão anulada na turma XXX").

### Aberta / discursiva (`"type": "card"`)

```json
{"type":"card","id":"T25-20b","prova":"T25","pos":"20b","ord":20,"topic":"P8",
 "enun":"…","answer":"Resposta oficial, se houver","com":"O que escrever para garantir a nota toda"}
```

### Regras do gabarito comentado (`com`)

1. Comece pelo **porquê** da correta em uma ou duas frases, com o mecanismo (causa → efeito).
2. Depois, uma linha por distrator: **qual o erro exato** de cada alternativa errada. "A está errada" sem motivo não serve.
3. Em questões de afirmativas (I, II, III), julgue cada uma.
4. Cite a letra **do PDF** (o site mostra a etiqueta "PDF A/B/C" depois da resposta).
5. Sem frases de enchimento ("Essa é uma questão clássica…", "Vamos analisar…").

## 3. Resumo por tópico (`conteudo`)

O resumo existe para **resolver as questões daquele tópico**. Não é um capítulo de livro. Siga esta ordem de trabalho antes de escrever:

1. **Mapa de cobrança.** Para cada questão do tópico, anote em uma linha o conceito exato necessário para acertar e o distrator que mais engana.
2. **Agrupe** essas linhas em temas e conte quantas questões caem em cada tema. Isso vira o `comoCai`.
3. **Escreva as seções na ordem da lógica do assunto**, mas gaste espaço proporcional à frequência: tema que caiu 4 vezes merece mais detalhe que tema que caiu 1 vez.
4. **Confira a cobertura.** Releia cada questão e confirme que o resumo tem a informação para acertá-la *e* para descartar cada distrator. Se faltar algo, acrescente.

### Campos

```json
"P6": {
 "titulo": "P6 · Alergia grave: hipersensibilidade tipo I, anafilaxia e antialérgicos",
 "fonte": "Robbins, Golan, Katzung",
 "essencial": ["5 a 7 itens", "..."],
 "html": "<h3>1. Primeira seção</h3> ...",
 "comoCai": [{"tema":"...","secao":1,"dica":"...","ids":["T27-1","T30-4"]}],
 "pegadinhas": ["...", "..."],
 "flash": [{"p":"pergunta","r":"resposta"}]
}
```

**`essencial`** · O que ler na véspera se não houver tempo para mais nada. 5 a 7 itens, cada um com o fato e o mecanismo, não só o nome. Ruim: "Anafilaxia é grave." Bom: "Histamina + NO → vasodilatação sistêmica → ↓ RVP → choque distributivo."

**`html`** · O resumo em si.
- Cada seção começa com `<h3>N. Título</h3>` (o número N é o que `comoCai.secao` referencia, e o site monta o sumário a partir disso).
- Abra cada seção com a ideia central em 1 ou 2 frases. Depois os detalhes.
- Mecanismos como cadeia: `A → B → C`. Use `<pre class="flow">` para vias com ramificações (ex.: cascata do ácido araquidônico).
- Sempre que houver 2 ou mais coisas parecidas (classes de fármacos, tipos de hipersensibilidade, gerações), faça **tabela comparativa** (`<table>`). Coluna = item, linha = critério que as provas cobram.
- Números, doses, tempos e classificações exatos, como aparecem nas provas ou no livro.
- `<div class="key">` para o bloco que decide a questão (conduta, diferencial). No máximo um ou dois por seção.
- `<b>` só no termo que a prova cobra. Se tudo está em negrito, nada está.
- `<figure><img src="img/…" alt="descrição"><figcaption>…</figcaption></figure>` para esquemas úteis.
- Classes disponíveis: `lead`, `key`, `muted`, `two` (duas colunas), `flow`.

**`comoCai`** · Uma entrada por tema cobrado, com os `ids` das questões, a `secao` do html que explica o tema e uma `dica` de uma frase sobre **como** a banca pergunta (formato do caso, distrator típico). Todas as questões do tópico precisam aparecer em algum item.

**`pegadinhas`** · Tiradas dos distratores reais das provas. Formato: a afirmação errada entre aspas, depois por que está errada. 6 a 12 itens.

**`flash`** · 8 a 15 perguntas de recordação ativa. Perguntas que pedem **explicação ou comparação**, não só nome ("Por que…?", "Qual a diferença entre…?", "O que fazer quando…?"). A resposta cabe em 1 a 3 frases.

### Proibido no resumo

- Introduções genéricas ("A inflamação é um processo complexo e fascinante…").
- Conteúdo que nenhuma questão cobra e que não ajuda a entender o que é cobrado.
- Inventar dados, doses ou referências. Se não tiver certeza, diga que não tem.
- Emojis.
- Repetir o mesmo fato em três lugares. Diga uma vez, no lugar certo.

## 4. Verificação final (faça antes de entregar)

- [ ] O JSON é válido (aspas duplas, sem vírgula sobrando) e o arquivo começa com `window.CADERNO = `.
- [ ] Toda questão tem `id` único, `topic` existente e `prova` existente.
- [ ] `ans` bate com `official` (índice 2 = letra C).
- [ ] Cada tópico tem `essencial`, `html`, `comoCai`, `pegadinhas` e `flash`.
- [ ] Soma dos `ids` em `comoCai` de cada tópico = número de questões do tópico.
- [ ] Cada `secao` de `comoCai` existe como `<h3>N.` no html.
- [ ] Toda imagem citada em `img` ou `<img src>` foi entregue.

## 5. Questões inéditas

Questões criadas a partir dos resumos da tutoria, sobre pontos que **nunca caíram** nas provas, imitando o estilo dos professores. Ficam na aba **Simulado → Inéditas** e no fim de cada problema, com a etiqueta "Inédita".

### Processo

1. **Perfil do estilo.** Conte nas questões reais: número de alternativas, proporção de caso clínico, asserção-razão (I PORQUE II), afirmativas I a IV e questões diretas, e o tamanho típico do enunciado. Dê mais peso às provas mais recentes.
2. **Mapa do que já caiu.** Use o `comoCai` de cada tópico.
3. **Leia o material da tutoria inteiro**, objetivo por objetivo, e liste os pontos que não aparecem no mapa. Priorize:
   - o que é objetivo explícito da tutoria;
   - pares fáceis de confundir (granulação × granulomatoso, VanA × VanB);
   - casos que dá para montar em cima do texto do próprio problema (Carlota, Suzineide, Crodoaldo).
4. **Quantidade proporcional ao peso** do tópico nas provas reais (cerca de 1/3 do número de questões reais, no mínimo 5).
5. **Escreva** no formato abaixo. Gabarito comentado segue as regras da seção 2, mas cite as alternativas pelo conteúdo, não pela letra (o site embaralha e não existe "letra do PDF").
6. **Nenhum fato fora do material.** Se o distrator precisa de um fato, ele deve estar no resumo; se for uma pegadinha inventada, deixe claro no comentário por que está errado.

### Formato

Um arquivo `.py` em `materiais/<slug>/` com uma lista `Q`:

```python
dict(topic='P6', ang='Triptase sérica como marcador de anafilaxia', pag='28',
     enun="Caso... <b>Pergunta?</b>",
     opts=["...", "...", "...", "..."], ans=0,
     com="Por que a certa está certa.<br>Distratores: erro de cada uma.")
```

Depois:

```bash
python3 ferramentas/adicionar_ineditas.py <slug> materiais/<slug>/ineditas_*.py
```

O script substitui as inéditas anteriores (pode rodar quantas vezes quiser). Depois rode o validador e o `atualizar_lista.py`.
