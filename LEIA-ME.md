# Cadernos de estudo

Site com vários cadernos de prova online ao mesmo tempo. Cada caderno tem questões por problema, simulado por prova, resumo e uma aba de erros. O progresso fica salvo no navegador.

## Pastas

```
site/                      ← é isto que vai para a internet
  index.html               o site inteiro: lista os cadernos e abre cada um
  vercel.json              regras de cache
  app/                     visual e lógica, compartilhados por todos
  cadernos/
    lista.js               gerado pelo script, não edite
    m2-2va-tutoria/
      dados.js             questões + resumos
      img/                 imagens
materiais/                 PDFs das provas e resumos, por caderno
ferramentas/               scripts Python
PADRAO-CADERNO.md          formato e padrão de qualidade dos resumos
PROMPT-CLAUDE-CHAT.md      prompt para gerar um caderno no Claude Chat
Modelobasico/              seu modelo antigo (pode apagar quando quiser)
```

## Adicionar um caderno

**Pelo Claude Chat:** siga `PROMPT-CLAUDE-CHAT.md`. Salve o `dados.js` em `site/cadernos/<slug>/` e depois rode:

```bash
python3 ferramentas/validar_caderno.py --todos
```

```bash
python3 ferramentas/atualizar_lista.py
```

**Pelo Claude Code (aqui):** coloque os PDFs numa pasta e peça "monte um caderno com estas provas". A skill `novo-caderno` faz tudo, incluindo recortar as imagens.

**De um HTML antigo:**

```bash
python3 ferramentas/importar_html_antigo.py caminho/index.html m1-1va --titulo "M1 · 1ª VA" --periodo "3º período"
```

Para tirar um caderno da página inicial sem apagar, ponha `"arquivado": true` no `dados.js`. Para apagar, apague a pasta. Nos dois casos, rode `atualizar_lista.py` depois.

## Ver no computador

```bash
python3 -m http.server 8765 --directory site
```

Depois abra http://localhost:8765.

## Publicar

O site está na Vercel: **https://cadernos-estudo.vercel.app** (projeto `cadernos-estudo`).

Depois de adicionar ou mudar um caderno, publique de novo com:

```bash
cd site && npx vercel deploy --prod --yes
```

O link continua o mesmo. Cada caderno tem endereço próprio: `https://cadernos-estudo.vercel.app/#<slug>`.

## Analytics

O site usa o **Vercel Web Analytics**: conta visitas sem cookies e sem identificar ninguém. Veja em https://vercel.com/juniors-projects-a69227ad/cadernos-estudo/analytics

Como a navegação é por `#`, cada tela é informada ao Analytics pelo próprio app (`registrarVisita`, em `site/app/app.js`). No painel aparecem caminhos legíveis:

- `/` — página inicial
- `/m2-2va-tutoria` — caderno aberto
- `/m2-2va-tutoria/resumo/P7` — resumo de um problema
- `/m2-2va-tutoria/topico/P8` — questões de um problema
- `/m2-2va-tutoria/prova/T29` — um simulado
- `/m2-2va-tutoria/erros` — a aba de erros

Rolar até uma seção do resumo não conta como visita nova. No servidor local o Analytics não carrega, então nada do seu teste entra na conta.

O `site/vercel.json` controla o cache: código e dados são sempre revalidados (quem já visitou recebe a versão nova), e as imagens ficam em cache por um ano, já que o nome do arquivo muda quando o conteúdo muda.

A pasta `site/.vercel/` e o arquivo `site/.env.local` foram criados pela Vercel e ligam a pasta ao seu projeto. Não apague, e não compartilhe o `.env.local` (tem uma credencial). Ele não vai para o site: está no `site/.vercelignore`.
