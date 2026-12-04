# Cadernos de estudo

Site estático com vários cadernos de prova ao mesmo tempo. Cada caderno traz as questões das provas antigas com gabarito comentado, resumo por tópico, simulado e aba de erros, e o progresso fica salvo no navegador.

No ar em **https://cadernos-estudo.vercel.app**

## Cadernos

| Caderno | Questões | Provas |
|---|---|---|
| M2 · 2ª VA Tutoria | 190 (147 das provas + 43 inéditas) | 7 |
| MFC · 1ª VA | 96 | 5 |
| M3 · 1ª VA Tutoria | 100 | 5 |
| Anatomia M3 · 1ª VA | 124 | 5 |
| Morfofuncional M3 · 1ª VA | em construção | 4 |

## O que o site tem

- **Por problema** — questões agrupadas por tópico da matéria
- **Simulado** — cada prova na ordem original, com as alternativas embaralhadas
- **Resumo** — teoria por tópico, com "como cai na prova", pegadinhas e teste rápido
- **Imagens** — atlas das figuras das provas, sem repetição, com o que é cada seta ou número (Anatomia)
- **Cartões** — flashcards de imagem com identificação, função e sequela (Anatomia)
- **Erros** — tudo o que você errou, para refazer até zerar

Nas questões objetivas dá para riscar uma alternativa (`×` à direita) enquanto resolve. As discursivas têm "Acertei / Errei" para entrarem no placar.

## Pastas

```
site/            o que vai para a internet (Vercel)
  app/           visual e lógica, compartilhados por todos os cadernos
  cadernos/      dados.js + img/ de cada caderno, e lista.js (gerado)
materiais/       PDFs das provas e scripts Python que geram cada caderno
ferramentas/     scripts de uso geral (criar, validar, listar)
```

Detalhes de como adicionar um caderno novo: [LEIA-ME.md](LEIA-ME.md).
Formato dos dados e padrão de qualidade dos resumos: [PADRAO-CADERNO.md](PADRAO-CADERNO.md).

## Gerar e publicar

```bash
python3 materiais/<caderno>/criar_caderno.py          # tópicos e resumos
python3 ferramentas/adicionar_prova.py <caderno> materiais/<caderno>/provas_x.py
python3 ferramentas/validar_caderno.py --todos        # checa ids, gabaritos, imagens
python3 ferramentas/atualizar_lista.py                # regera cadernos/lista.js
cd site && npx vercel deploy --prod                   # publica
```

## Aviso

As provas, imagens, gabaritos e resumos reunidos aqui são material das disciplinas da faculdade, de autoria dos professores, compilados apenas para estudo. Não são de minha autoria e não têm fins comerciais.
