"""Cria o caderno m3-1va-tutoria: tópicos e resumos.
Rodar antes de ferramentas/adicionar_prova.py. Rodar de novo reescreve os resumos
e preserva as questões já inseridas."""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "m3-1va-tutoria"
PREFIXO = "window.CADERNO = "
FONTE = "Robbins — Patologia: Bases Patológicas das Doenças · resumos dos problemas P1–P4 · INCA"

C = {
 "versao": 2, "slug": "m3-1va-tutoria",
 "titulo": "M3 · 1ª VA Tutoria",
 "disciplina": "Módulo 3 · Tutoria",
 "periodo": "4º período",
 "dataProva": "2026-11-26",
 "topicos": {
  "P1": {"nome": "P1 · Mutantes", "descricao": "Ciclo celular, pontos de checagem e os genes do câncer"},
  "P2": {"nome": "P2 · Benigno ou maligno?", "descricao": "Conceitos, nomenclatura, anaplasia, carcinoma in situ e metástase"},
  "P3": {"nome": "P3 · Câncer mata", "descricao": "Epidemiologia do INCA, fatores de risco e agentes carcinogênicos"},
  "P4": {"nome": "P4 · Estágio na França", "descricao": "Câncer e genética, biomarcadores tumorais e síndromes paraneoplásicas"},
 },
 "provas": {}, "questoes": [], "conteudo": {},
}

# ------------------------------------------------------------------ P1
C["conteudo"]["P1"] = {
 "titulo": "P1 · Mutantes — ciclo celular e os genes do câncer",
 "fonte": FONTE,
 "essencial": [
  "Ciclo: <b>G1 → S → G2 → M</b>. Quem está fora do ciclo (quiescente) está em <b>G0</b>, não em G1. A <b>síntese de DNA é na fase S</b>.",
  "Dois checkpoints: <b>G1/S</b> confere o DNA <b>antes</b> de duplicar; <b>G2/M</b> confere se a replicação foi correta <b>antes</b> da mitose.",
  "<b>Ciclinas</b> se acumulam e ativam as <b>CDKs</b>. Os <b>CDKIs</b> freiam: família <b>INK4</b> (p15, p16, p18, p19) age na ciclina D-CDK4/6; família <b>p21, p27, p57</b> inibe todas as CDKs.",
  "<b>Proto-oncogene</b> mutado vira <b>oncogene</b> — ganho de função, basta <b>um alelo</b> (dominante). <b>Supressor de tumor</b> exige perda dos <b>dois alelos</b> (hipótese de Knudson, <i>two-hit</i>).",
  "<b>TP53 é supressor</b>, não oncogene: regula ciclo, reparo, senescência e apoptose. O <b>HPV degrada a p53</b> pela E6 e inativa o <b>RB</b> pela E7 — perda de função <b>sem mutação no gene</b>.",
  "<b>BRCA1/2</b> = reparo de <b>quebras de fita dupla por recombinação homóloga</b>. <b>BCL2</b> é antiapoptótica: ganho de função favorece o tumor.",
 ],
 "html": """
<h3>1. Ciclo celular e pontos de checagem</h3>
<p class="lead">A prova cobra a sequência e o que cada checkpoint vigia. Decore os dois e você resolve metade das questões de P1.</p>
<pre class="flow">        ┌─────────── ponto de restrição G1 ───────────┐
  G0 ⇄ G1 ──────► S ──────► G2 ──────► M ──────► G1 ...
        │                    │
   checkpoint G1/S     checkpoint G2/M
   "o DNA está íntegro  "a replicação foi
    ANTES de duplicar?"  correta ANTES da mitose?"</pre>
<table><tr><th>Fase</th><th>O que acontece</th></tr>
<tr><td><b>G1</b></td><td>Crescimento pré-síntese. Contém o <b>ponto de restrição</b>, a partir do qual a célula já não depende do sinal de crescimento que iniciou a divisão.</td></tr>
<tr><td><b>S</b></td><td><b>Síntese (replicação) do DNA.</b> Cuidado: a prova troca isso para G2.</td></tr>
<tr><td><b>G2</b></td><td>Crescimento pré-mitótico.</td></tr>
<tr><td><b>M</b></td><td>Mitose.</td></tr>
<tr><td><b>G0</b></td><td><b>Fora do ciclo</b> — é onde ficam as células quiescentes. Não é G1.</td></tr></table>
<div class="key"><b>G1/S</b>: avalia se o ambiente é favorável e se o <b>DNA está íntegro antes da duplicação</b>. Se há dano, para o ciclo para reparar, ou manda para senescência/apoptose.<br><b>G2/M</b>: garante que o <b>DNA foi replicado corretamente</b> e que a célula está pronta para a mitose. Se falha, a célula entra em mitose com DNA danificado → <b>instabilidade genômica</b> e células-filhas aberrantes.</div>
<p class="muted">Quanto à capacidade de proliferar: tecidos <b>lábeis</b> (epiderme, trato gastrointestinal) ciclam continuamente; <b>estáveis</b> (hepatócitos) são quiescentes mas voltam ao ciclo; <b>permanentes</b> (neurônios, miócitos cardíacos) perderam essa capacidade.</p>

<h3>2. Ciclinas, CDKs e inibidores de CDK</h3>
<ul>
<li>As <b>ciclinas</b> se acumulam e ativam as <b>CDKs</b> (quinases dependentes de ciclina), que fosforilam os alvos e empurram a célula para a fase seguinte. As CDKs <b>só são ativas quando ligadas à ciclina</b>.</li>
<li>Os <b>CDKIs</b> (inibidores) são os freios.</li>
</ul>
<table><tr><th>Complexo</th><th>Transição</th></tr>
<tr><td><b>Ciclina D-CDK4</b> e <b>ciclina D-CDK6</b></td><td>G1 → S, por fosforilação da <b>pRb</b></td></tr>
<tr><td><b>Ciclina E-CDK2</b></td><td>G1 → S</td></tr>
<tr><td>Ciclina A-CDK2 / ciclina A-CDK1</td><td>fase S</td></tr>
<tr><td><b>Ciclina B-CDK1</b></td><td>G2 → M</td></tr></table>
<table><tr><th>Família de CDKI</th><th>Membros</th><th>Alvo</th></tr>
<tr><td><b>INK4</b></td><td>p15, <b>p16</b>, p18, p19</td><td>Ciclina D-CDK4 e D-CDK6</td></tr>
<tr><td><b>Cip/Kip</b></td><td><b>p21</b>, <b>p27</b>, p57</td><td><b>Todas</b> as CDKs</td></tr></table>
<div class="key">A via que mais cai: <b>p16 (gene CDKN2A) inibe CDK4/6 → mantém a pRb hipofosforilada → a pRb segura o E2F → o ciclo não avança</b>. Se o CDKN2A é inativado, falta p16, a ciclina D-CDK4/6 fica hiperativa, a pRb é hiperfosforilada, o <b>E2F é liberado</b> e a célula passa de G1 para S sem controle.</div>
<p>Repare na direção: <b>Rb hipofosforilada = freio ligado</b> (bloqueia); <b>Rb hiperfosforilada = freio solto</b> (libera E2F). A prova inverte isso com frequência.</p>

<h3>3. Proto-oncogenes, oncogenes e genes supressores de tumor</h3>
<table><tr><th></th><th>Proto-oncogene → oncogene</th><th>Supressor de tumor</th></tr>
<tr><td>Função normal</td><td>Estimular a proliferação de forma <b>controlada</b></td><td><b>Frear</b> o ciclo e garantir que célula com DNA danificado não se divida</td></tr>
<tr><td>Efeito da mutação</td><td><b>Ganho de função</b> — sinal contínuo de divisão</td><td><b>Perda de função</b></td></tr>
<tr><td>Alelos necessários</td><td><b>Um</b> alelo basta (dominante)</td><td><b>Os dois</b> alelos (hipótese de Knudson, <i>two-hit</i>)</td></tr>
<tr><td>Exemplos</td><td><b>RAS</b> (KRAS, HRAS, NRAS), <b>EGFR</b>, <b>HER2</b>, MYC, ABL, RET, ALK, ciclina D1</td><td><b>TP53</b>, <b>RB</b>, <b>APC</b>, <b>BRCA1/2</b>, <b>CDKN2A (p16)</b>, PTEN, VHL, STK11</td></tr></table>
<div class="key">Na <b>herança</b>, a pessoa recebe <b>um alelo já inativado em todas as células</b> e o tumor aparece quando o alelo normal sofre a segunda mutação (somática). É isso que explica a <b>PAF</b> (gene <b>APC</b>) e o retinoblastoma. A <b>perda de heterozigosidade</b> é justamente esse segundo golpe.</div>
<ul>
<li><b>RAS</b> mutado fica preso na forma ativa e sinaliza pelas vias <b>MAPK</b> e <b>PI3K/AKT</b> mesmo sem fator de crescimento. É a base das terapias-alvo (ex.: KRAS G12C).</li>
<li><b>Genes de reparo do DNA</b> são uma terceira categoria: não controlam o ciclo diretamente, mas sua perda gera <b>instabilidade genômica</b> (BRCA1/2, MLH1, MSH2).</li>
</ul>

<h3>4. TP53 e RB</h3>
<p class="lead">A p53 é a <b>guardiã do genoma</b>: quando há dano no DNA, ela decide entre <b>parar o ciclo, induzir senescência ou mandar para a apoptose</b>.</p>
<ul>
<li><b>TP53 é gene supressor de tumor</b>, com mutação de <b>perda de função</b> e necessidade de inativar <b>os dois alelos</b>. Qualquer alternativa que o chame de oncogene, ou que fale em “ganho de função potencializando o controle do ciclo”, está errada.</li>
<li>Mecanismo: dano no DNA → p53 ativa → induz <b>p21</b> → p21 inibe as CDKs → pRb fica hipofosforilada → E2F bloqueado → ciclo parado em G1 para reparo.</li>
<li>A <b>MDM2</b> degrada a p53. Amplificação de MDM2 = menos p53 funcional, sem mutar o gene.</li>
<li>Mutação germinativa de TP53 causa a <b>síndrome de Li-Fraumeni</b>: cânceres múltiplos e precoces (mama, sarcomas, tumores de SNC, adrenocortical).</li>
</ul>
<div class="key"><b>Vírus de DNA inativam supressores sem mutar o gene.</b> No HPV de alto risco: a oncoproteína <b>E6 liga e degrada a p53</b>; a <b>E7 liga a RB e desloca o E2F</b>, além de inativar p21 e p27. Por isso o laudo mostra perda da função com gene íntegro.</div>

<h3>5. Reparo do DNA e apoptose</h3>
<ul>
<li><b>BRCA1 e BRCA2</b>: reparo de <b>quebras de fita dupla por recombinação homóloga</b>. Perda de função → acúmulo de dano → risco alto de câncer de <b>mama e ovário</b>.</li>
<li><b>Família BCL2</b>: as <b>antiapoptóticas</b> (BCL2, BCL-XL, MCL1) protegem a célula da morte. <b>Ganho de função</b> delas (ex.: translocação do BCL2 no linfoma folicular) permite que células danificadas sobrevivam.</li>
<li>As <b>pró-apoptóticas</b> são <b>BAX e BAK</b>; as <b>BH3-only</b> (BIM, BAD, PUMA, NOXA) deslocam o equilíbrio <b>a favor da apoptose</b>, inibindo as antiapoptóticas. Perda delas favorece o tumor.</li>
</ul>
<div class="key">Direção que a prova inverte o tempo todo: <b>BAX e BAK são PRÓ-apoptóticas</b>; <b>BCL2 é ANTI-apoptótica</b>; as <b>BH3-only INIBEM</b> as antiapoptóticas (não as induzem). E a <b>MDM2 inibe a p53</b> — induzir MDM2 nunca aumenta a função da p53.</div>
""",
 "comoCai": [
  {"tema": "Proto-oncogenes, oncogenes e supressores", "secao": 3,
   "dica": "Alternativa que diz “oncogene inativado por mutação atua como freio” ou “supressor mutado vira proto-oncogene” está trocando os conceitos.",
   "ids": ["T28-4", "T29-2", "T30-5", "T31-4", "T32-2", "T32-3"]},
  {"tema": "Ciclo celular, fases e pontos de checagem", "secao": 1,
   "dica": "Decore: síntese é na S (não em G2) e quiescente é G0 (não G1). G1/S confere antes de duplicar; G2/M antes da mitose.",
   "ids": ["T28-1", "T29-1", "T29-3", "T30-1", "T32-19"]},
  {"tema": "TP53, a guardiã do genoma", "secao": 4,
   "dica": "TP53 é supressor, perda de função, dois alelos. No HPV a perda é por degradação pela E6, sem mutação no gene.",
   "ids": ["T28-2", "T29-4", "T30-4", "T31-3", "T32-4"]},
  {"tema": "Ciclinas, CDKs e inibidores (CDKI)", "secao": 2,
   "dica": "Guarde a cadeia p16 → inibe CDK4/6 → Rb hipofosforilada → E2F preso. Inverter hipo e hiperfosforilação é o erro clássico.",
   "ids": ["T30-2", "T30-3", "T31-1", "T31-2", "T32-1"]},
  {"tema": "BRCA1 e genes de reparo", "secao": 5,
   "dica": "BRCA1 = recombinação homóloga para quebras de fita dupla. Nada de ciclina D nem de caspase.",
   "ids": ["T30-6", "T31-5"]},
  {"tema": "Genes reguladores da apoptose", "secao": 5, "ids": ["T30-7"]},
 ],
 "pegadinhas": [
  "“As células quiescentes estão em G1”: <b>errado</b>. Estão em <b>G0</b>.",
  "“Durante a fase G2 ocorre a síntese do DNA”: <b>errado</b>. A síntese é na fase <b>S</b>.",
  "“O checkpoint G1/S verifica se o DNA foi duplicado corretamente”: <b>errado</b>. Isso é o <b>G2/M</b>. O G1/S confere <b>antes</b> da duplicação.",
  "“TP53 é um proto-oncogene” ou “age como oncogene e supressor”: <b>errado</b>. É <b>supressor de tumor</b>.",
  "“A mutação em TP53 superestimula o gene, potencializando o controle do ciclo”: <b>errado</b>. É mutação de <b>perda</b> de função.",
  "“Oncogenes, quando inativados por mutação, levam à formação de tumores, atuando como freios”: <b>errado</b> — isso descreve os <b>supressores</b>.",
  "“Supressores mutados ganham função de oncogene”: <b>errado</b>. Eles <b>perdem</b> função.",
  "“Os inibidores de CDK ajudam a ativar as ciclinas”: <b>errado</b>. Eles <b>inibem</b>.",
  "“A proteína Rb ajuda a célula a entrar na multiplicação quando ligada à ciclina”: <b>errado</b>. A Rb <b>freia</b>; é a fosforilação pela ciclina D-CDK4/6 que a desliga.",
  "“BAX e BAK são antiapoptóticas”: <b>errado</b>. São <b>pró</b>-apoptóticas. A antiapoptótica é a família <b>BCL2</b>.",
  "“As proteínas BH3-only induzem as ações das antiapoptóticas”: <b>errado</b>. Elas <b>inibem</b> as antiapoptóticas, deslocando o equilíbrio para a apoptose.",
  "“Indutores de MDM2 aumentam a função da p53”: <b>errado</b>. A MDM2 <b>degrada</b> a p53.",
  "“A mutação em BRCA1 ativa a ciclina D” ou “ativa a caspase-3”: <b>errado</b>. BRCA1 é <b>reparo por recombinação homóloga</b>.",
 ],
 "flash": [
  {"p": "Quais são as fases do ciclo celular e onde fica a célula quiescente?", "r": "<b>G1 → S → G2 → M</b>. A célula quiescente, fora do ciclo, está em <b>G0</b> — nunca em G1."},
  {"p": "O que cada checkpoint vigia?", "r": "<b>G1/S</b>: se o ambiente é favorável e se o DNA está íntegro <b>antes da duplicação</b>. <b>G2/M</b>: se o DNA foi replicado corretamente <b>antes da mitose</b>."},
  {"p": "Qual complexo ciclina-CDK comanda a transição G1→S e qual comanda G2→M?", "r": "G1→S: <b>ciclina D-CDK4/CDK6</b> e <b>ciclina E-CDK2</b>. G2→M: <b>ciclina B-CDK1</b>."},
  {"p": "Quais são as duas famílias de CDKI e sobre o que cada uma age?", "r": "<b>INK4</b> (p15, p16, p18, p19) age sobre ciclina D-CDK4/6. <b>Cip/Kip</b> (p21, p27, p57) inibe <b>todas</b> as CDKs."},
  {"p": "Descreva a cadeia p16 → E2F.", "r": "p16 inibe CDK4/6 → a <b>pRb fica hipofosforilada</b> → a pRb segura o <b>E2F</b> → o ciclo não avança. Sem p16, a Rb é hiperfosforilada, o E2F é liberado e a célula entra em S."},
  {"p": "Quantos alelos precisam ser atingidos num oncogene e num supressor de tumor?", "r": "Oncogene: <b>um</b> alelo basta (ganho de função, dominante). Supressor: <b>os dois</b> (perda de função) — hipótese de Knudson, <i>two-hit</i>."},
  {"p": "O que é perda de heterozigosidade?", "r": "É o <b>segundo golpe</b> num gene supressor: o alelo normal remanescente é perdido, completando a inativação."},
  {"p": "Quais as quatro funções da p53?", "r": "Regular a <b>progressão do ciclo</b>, o <b>reparo do DNA</b>, a <b>senescência</b> e a <b>apoptose</b>."},
  {"p": "Como o HPV de alto risco inativa p53 e Rb sem mutar os genes?", "r": "A oncoproteína <b>E6</b> liga e <b>degrada a p53</b>; a <b>E7</b> liga a <b>Rb e desloca o E2F</b>, além de inativar p21 e p27."},
  {"p": "Qual a função do BRCA1 e o que a perda dela causa?", "r": "Reparo de <b>quebras de fita dupla por recombinação homóloga</b>. A perda gera instabilidade genômica e eleva o risco de câncer de mama e ovário."},
  {"p": "Na família BCL2, quem é pró e quem é antiapoptótico?", "r": "<b>Pró</b>: BAX e BAK, e as <b>BH3-only</b> (BIM, BAD, PUMA, NOXA). <b>Anti</b>: BCL2, BCL-XL, MCL1 — ganho de função delas favorece o tumor."},
  {"p": "Qual proteína degrada a p53?", "r": "A <b>MDM2</b>. Amplificação de MDM2 reduz a p53 funcional sem que o gene TP53 esteja mutado."},
 ],
}

# ------------------------------------------------------------------ P2
C["conteudo"]["P2"] = {
 "titulo": "P2 · Benigno ou maligno? — conceitos, nomenclatura e metástase",
 "fonte": FONTE,
 "essencial": [
  "<b>Neoplasia</b> = distúrbio <b>genético</b> do crescimento, com proliferação autônoma e clonal que persiste após cessar o estímulo. <b>Neoplasma/tumor</b> = a massa (células + estroma). <b>Câncer</b> = neoplasia <b>maligna</b>. <b>Oncologia</b> = estudo das neoplasias.",
  "Todo tumor tem <b>parênquima</b> (as células neoplásicas, que definem o nome e o comportamento) e <b>estroma reativo</b> (não neoplásico: vasos, tecido conjuntivo, células inflamatórias). Estroma fibroso abundante = <b>desmoplasia</b>.",
  "<b>-oma</b> = benigno · <b>carcinoma</b> = maligno epitelial · <b>sarcoma</b> = maligno mesenquimal. <b>Exceções malignas com cara de benigno</b>: linfoma, melanoma, mesotelioma, seminoma e os <b>blastomas</b>.",
  "<b>Metaplasia</b> = troca de um tipo celular maduro por outro (adaptação). <b>Displasia</b> = crescimento desordenado com perda de uniformidade e de polaridade. <b>Anaplasia</b> = <b>ausência de diferenciação</b>, marca de malignidade.",
  "<b>Carcinoma in situ</b> = displasia grave em <b>toda a espessura</b> do epitélio, <b>sem ultrapassar a membrana basal</b>. Atravessou a basal → <b>invasivo</b>.",
  "Vias de disseminação: <b>implante em cavidades</b>, <b>linfática</b> (típica dos carcinomas) e <b>hematogênica</b> (típica dos sarcomas). A <b>metástase é o marcador mais confiável de malignidade</b> e o principal determinante de prognóstico.",
 ],
 "html": """
<h3>1. Neoplasia, tumor, câncer e oncologia</h3>
<table><tr><th>Termo</th><th>Definição que a prova cobra</th></tr>
<tr><td><b>Neoplasia</b></td><td>Distúrbio <b>genético</b> do crescimento celular, causado por mutações adquiridas ou herdadas, com proliferação <b>excessiva, autônoma e clonal</b>, que <b>persiste mesmo após cessar o estímulo</b> que a desencadeou.</td></tr>
<tr><td><b>Neoplasma / tumor</b></td><td>A <b>coleção de células e estroma</b> que compõem o novo crescimento. Originalmente “tumor” significava o edema da inflamação, mas hoje é usado como <b>sinônimo de neoplasma</b> — e abrange <b>benignos e malignos</b>.</td></tr>
<tr><td><b>Câncer</b></td><td>Termo para as neoplasias <b>malignas</b>. Não é sinônimo de tumor.</td></tr>
<tr><td><b>Oncologia</b></td><td>Do grego <i>oncos</i> (tumor): o <b>estudo das neoplasias</b>, e não apenas dos tumores.</td></tr></table>
<div class="key">A posição da banca é constante nas cinco provas: <b>tumor ≡ neoplasma</b>. São erradas tanto “tumor é qualquer inchaço, inclusive inflamatório” quanto “tumor é usado exclusivamente para neoplasias malignas”.</div>

<h3>2. Benigno × maligno</h3>
<table><tr><th>Critério</th><th>Benigno</th><th>Maligno</th></tr>
<tr><td><b>Diferenciação</b></td><td>Bem diferenciado, parecido com o tecido de origem</td><td>Variável, até <b>anaplásico</b> (sem diferenciação)</td></tr>
<tr><td><b>Mitoses</b></td><td>Raras e de configuração <b>normal</b></td><td>Frequentes e <b>atípicas</b> (fusos tripolares, formas bizarras)</td></tr>
<tr><td><b>Crescimento</b></td><td><b>Expansivo</b>: desloca e comprime os tecidos vizinhos, com <b>margens bem definidas</b>; a compressão forma uma <b>cápsula fibrosa</b></td><td><b>Infiltrativo</b>: invade sem plano de clivagem, sem cápsula</td></tr>
<tr><td><b>Metástase</b></td><td>Ausente</td><td>Presente ou possível</td></tr>
<tr><td><b>Outros</b></td><td>Costuma crescer devagar</td><td>Necrose e hemorragia centrais são comuns</td></tr></table>
<div class="key">Dois alertas importantes:<br>• A <b>velocidade de crescimento não é critério isolado confiável</b> — existe câncer indolente de crescimento lento.<br>• <b>Tumor benigno pode matar</b>: um meningioma ou um tumor cerebral benigno comprime estruturas vitais; um adenoma funcionante pode causar distúrbio hormonal grave. “Benigno nunca oferece risco” é sempre falso.</div>

<h3>3. Nomenclatura dos tumores</h3>
<table><tr><th>Origem</th><th>Benigno</th><th>Maligno</th></tr>
<tr><td>Tecido fibroso</td><td>Fibroma</td><td>Fibrossarcoma</td></tr>
<tr><td>Gordura</td><td>Lipoma</td><td>Lipossarcoma</td></tr>
<tr><td>Cartilagem</td><td>Condroma</td><td>Condrossarcoma</td></tr>
<tr><td>Osso</td><td>Osteoma</td><td>Osteossarcoma</td></tr>
<tr><td>Músculo liso</td><td>Leiomioma</td><td>Leiomiossarcoma</td></tr>
<tr><td>Músculo estriado</td><td>Rabdomioma</td><td>Rabdomiossarcoma</td></tr>
<tr><td>Vaso sanguíneo</td><td>Hemangioma</td><td>Angiossarcoma</td></tr>
<tr><td>Glândula / ducto</td><td>Adenoma</td><td><b>Adenocarcinoma</b> (padrão glandular)</td></tr>
<tr><td>Epitélio escamoso</td><td>Papiloma escamoso</td><td>Carcinoma de células escamosas</td></tr>
<tr><td>Melanócito</td><td>Nevo</td><td>Melanoma</td></tr>
<tr><td>Células gliais</td><td>—</td><td><b>Glioblastoma</b> e demais gliomas</td></tr>
<tr><td>Epitélio placentário</td><td>Mola hidatiforme</td><td>Coriocarcinoma</td></tr>
<tr><td>Broto renal (criança)</td><td>—</td><td>Tumor de Wilms / <b>nefroblastoma</b></td></tr></table>
<div class="key"><b>Exceções que caem sempre</b>: terminam em “-oma” mas são <b>malignos</b> — <b>linfoma, melanoma, mesotelioma, seminoma, glioblastoma</b> e os <b>blastomas</b> (neuroblastoma, nefroblastoma, retinoblastoma).</div>
<p><b>Tumores mistos</b>: derivam de <b>uma única linhagem</b> (origem monoclonal) que sofre <b>diferenciação divergente</b> em mais de um tipo celular. O exemplo clássico é o <b>adenoma pleomórfico</b> da parótida, com componente epitelial e focos condroides/mixoides, cujas progenitoras são as <b>células mioepiteliais</b>.</p>
<p><b>Teratomas</b>: originam-se de <b>células germinativas totipotentes</b> e contêm tecidos de <b>mais de um folheto embrionário</b> (pele, dente, cartilagem, tecido neural). Podem ser <b>benignos (maduro, cisto dermoide) ou malignos (imaturo, teratocarcinoma)</b>.</p>

<h3>4. Parênquima e estroma</h3>
<ul>
<li><b>Parênquima</b>: as <b>células neoplásicas transformadas</b>. É ele que determina o <b>nome</b> e o <b>comportamento biológico</b> do tumor.</li>
<li><b>Estroma reativo</b>: <b>não é neoplásico</b> — vem do hospedeiro. Formado por tecido conjuntivo, <b>vasos sanguíneos</b> e células inflamatórias. Fornece <b>suporte mecânico, vascularização e sinais bioquímicos</b> indispensáveis ao crescimento do tumor.</li>
<li><b>Desmoplasia</b>: estroma fibroso e colagenoso abundante que torna o tumor <b>duro, pétreo</b> (ex.: carcinoma ductal invasivo da mama). O que dá a consistência rígida é o <b>estroma</b>, não o parênquima.</li>
</ul>
<div class="key">Sem estroma o tumor não cresce: ele depende de <b>angiogênese</b> e suporte. Alternativa que diz que o crescimento “não depende do estroma” ou que o estroma “é barreira que impede o suprimento sanguíneo” está errada.</div>

<h3>5. Anaplasia, displasia e metaplasia</h3>
<table><tr><th>Conceito</th><th>Definição</th><th>Reversível?</th></tr>
<tr><td><b>Metaplasia</b></td><td><b>Substituição</b> de um tipo celular maduro por outro, como <b>adaptação</b> a uma agressão. Ex.: epitélio colunar ciliado do brônquio → <b>escamoso</b> no tabagista; esôfago escamoso → <b>colunar</b> no refluxo (Barrett).</td><td>Sim, ao remover a causa</td></tr>
<tr><td><b>Displasia</b></td><td><b>Crescimento desordenado</b>, sobretudo em epitélios: perda da <b>uniformidade</b> das células e da <b>orientação arquitetural</b> (polaridade), pleomorfismo, hipercromasia, aumento da relação núcleo:citoplasma.</td><td>Leve e moderada, em geral sim; grave, dificilmente</td></tr>
<tr><td><b>Anaplasia</b></td><td><b>Ausência de diferenciação</b> — “crescer para trás”. Pleomorfismo acentuado, núcleos grandes, hipercromáticos e irregulares, nucléolos proeminentes, relação núcleo:citoplasma muito aumentada, <b>mitoses bizarras</b> (fusos tripolares).</td><td><b>Não</b> — é marca de malignidade</td></tr></table>
<div class="key">A sequência típica do tabagista: epitélio normal → <b>metaplasia</b> escamosa → <b>displasia</b> → <b>carcinoma in situ</b> → carcinoma invasivo. Mas atenção: a displasia <b>pode</b> surgir em tecido metaplásico, e <b>nem toda metaplasia progride</b>. “Toda metaplasia evolui para displasia” é sempre falso.</div>

<h3>6. Carcinoma in situ × invasivo</h3>
<ul>
<li><b>Carcinoma in situ</b>: displasia grave que acomete <b>toda a espessura do epitélio</b>, com características citológicas de malignidade, mas <b>sem ultrapassar a membrana basal</b>. Tem <b>alta probabilidade</b> de progredir para invasão, mas pode <b>permanecer nesse estado por muitos anos</b>. Como não atravessa a basal, <b>não metastatiza</b> e o tratamento costuma ser <b>curativo</b>.</li>
<li><b>Carcinoma invasivo</b>: as células <b>atravessam a membrana basal</b> e invadem o tecido circundante — passa a existir risco de metástase.</li>
</ul>
<div class="key">A <b>membrana basal</b> é a linha que separa os dois. Toda alternativa que diga que o in situ “invadiu a membrana basal”, ou que ele “é mais agressivo que o invasivo”, está errada.</div>

<h3>7. Vias de disseminação</h3>
<table><tr><th>Via</th><th>Características</th></tr>
<tr><td><b>Implante em cavidades e superfícies</b></td><td>Semeadura direta na cavidade peritoneal, pleural, pericárdica ou articular. Exemplo clássico: <b>carcinoma de ovário</b> revestindo o omento.</td></tr>
<tr><td><b>Linfática</b></td><td>Via <b>inicial mais comum dos carcinomas</b>. Segue a drenagem regional. Os tumores <b>não contêm vasos linfáticos funcionais</b>: as células usam os linfáticos <b>da periferia</b> do tumor.</td></tr>
<tr><td><b>Hematogênica</b></td><td>Típica dos <b>sarcomas</b>, mas também ocorre em carcinomas. Alvos frequentes: <b>fígado e pulmões</b>, pela drenagem portal e cava.</td></tr></table>
<ul>
<li><b>Linfonodo sentinela</b>: o <b>primeiro linfonodo da cadeia regional</b> a receber a drenagem do tumor. A biópsia dele indica se houve disseminação linfática e orienta tratamento e prognóstico.</li>
<li><b>Metástase saltada (<i>skip metastasis</i>)</b>: linfonodo sentinela negativo e linfonodos mais distantes positivos, por variação nos padrões de drenagem ou por metástases microscópicas não detectadas. Por isso o sentinela negativo <b>não exclui completamente</b> a disseminação.</li>
<li>O aumento de um linfonodo pode ser apenas <b>hiperplasia reativa</b> ao tumor, e não metástase.</li>
</ul>

<h3>8. Metástase: cascata e prognóstico</h3>
<p class="lead">A <b>metástase é o marcador mais confiável de malignidade</b> e o <b>principal determinante de prognóstico</b>: sua presença reduz de forma importante a chance de cura.</p>
<p>Etapas da invasão da matriz extracelular, nesta ordem:</p>
<pre class="flow">1. Afrouxamento das junções intercelulares  →  ↓ E-caderina
2. Degradação da MEC                        →  metaloproteinases (MMPs), gelatinases
3. Fixação a novos componentes da MEC
4. Migração e invasão                        →  citoesqueleto de actina
5. Disseminação vascular (êmbolos com plaquetas)
6. Extravasamento e colonização              →  quimiocinas e tropismo de órgão</pre>
<ul>
<li><b>Transição epitélio-mesenquimal (TEM)</b>: as células perdem <b>E-caderina</b> e polaridade, ganham morfologia alongada e marcadores mesenquimais como a <b>vimentina</b>, sob fatores de transcrição <b>SNAIL e TWIST</b>. É o que confere capacidade migratória.</li>
<li>As <b>MMPs</b> não só abrem caminho na membrana basal e no conjuntivo: também <b>liberam fatores</b> que contribuem para o comportamento maligno.</li>
<li>Na circulação, as células formam <b>êmbolos com plaquetas</b>, que favorecem a adesão ao endotélio e a sobrevivência, e precisam <b>evadir o sistema imune</b>.</li>
<li>As <b>quimiocinas</b> explicam o <b>tropismo</b> por determinados órgãos.</li>
<li><b>Dormência tumoral</b>: a célula chega ao sítio distante, sobrevive, mas não cresce — pode despertar anos depois.</li>
<li>Não existe um “<b>gene da metástase</b>” único: o fenótipo metastático exige <b>acúmulo de alterações complementares</b>, às vezes com colaboração entre subclones.</li>
</ul>
<div class="key">Casos especiais que caem: os <b>gliomas</b> (incluindo o glioblastoma) são malignos e muito invasivos, mas <b>raramente metastatizam</b> para fora do SNC. E a metástase pode ocorrer <b>desde fases precoces</b> do desenvolvimento do tumor.</div>
""",
 "comoCai": [
  {"tema": "Metástase: etapas e prognóstico", "secao": 8,
   "dica": "Guarde a ordem da cascata e o papel de cada peça: E-caderina, MMPs, plaquetas, quimiocinas. E que a metástase é o principal fator prognóstico.",
   "ids": ["T28-7", "T28-13", "T28-14", "T29-12", "T29-13", "T29-17", "T30-17", "T30-18", "T31-15", "T32-12"]},
  {"tema": "Anaplasia, displasia e metaplasia", "secao": 5,
   "dica": "A banca adora embaralhar os três num caso ou num poema. Metaplasia = troca; displasia = desordem; anaplasia = sem diferenciação.",
   "ids": ["T28-11", "T29-9", "T29-10", "T29-14", "T30-13", "T30-20", "T31-11", "T31-12", "T32-9"]},
  {"tema": "Nomenclatura dos tumores", "secao": 3,
   "dica": "Saiba o sufixo e, principalmente, as exceções malignas em “-oma”: linfoma, melanoma, mesotelioma, seminoma e blastomas.",
   "ids": ["T28-6", "T29-6", "T30-10", "T31-7", "T31-8", "T31-10", "T32-6", "T32-7"]},
  {"tema": "Benigno × maligno: critérios", "secao": 2,
   "dica": "Crescimento expansivo com cápsula e margens nítidas é benigno; infiltrativo sem plano de clivagem é maligno. Velocidade isolada não decide.",
   "ids": ["T28-9", "T28-15", "T29-8", "T30-9", "T30-11", "T30-12", "T31-6"]},
  {"tema": "Carcinoma in situ × invasivo", "secao": 6,
   "dica": "A pergunta sempre gira em torno da membrana basal: atravessou ou não.",
   "ids": ["T28-12", "T29-11", "T29-15", "T30-15", "T31-13", "T32-10"]},
  {"tema": "Neoplasia, tumor, câncer e oncologia", "secao": 1,
   "dica": "Para esta banca, tumor = neoplasma (benigno ou maligno). Nem “qualquer inchaço”, nem “só maligno”.",
   "ids": ["T28-5", "T28-8", "T29-5", "T30-8", "T32-5"]},
  {"tema": "Vias de disseminação e linfonodo sentinela", "secao": 7,
   "dica": "Linfática = carcinomas; hematogênica = sarcomas; implante = cavidades. Sentinela negativo não exclui metástase saltada.",
   "ids": ["T28-10", "T29-16", "T30-16", "T31-14", "T32-11"]},
  {"tema": "Parênquima e estroma", "secao": 4,
   "dica": "Parênquima = células neoplásicas, define o nome. Estroma = suporte do hospedeiro, não neoplásico. Desmoplasia dá a dureza.",
   "ids": ["T28-3", "T29-7", "T31-9", "T32-8"]},
 ],
 "pegadinhas": [
  "“A classificação dos tumores baseia-se no estroma”: <b>errado</b>. Baseia-se no <b>parênquima</b>, que são as células neoplásicas.",
  "“O crescimento do tumor não depende do estroma”: <b>errado</b>. Sem vascularização e suporte o tumor não cresce.",
  "“O parênquima é composto por vasos e fibras colágenas do hospedeiro”: <b>errado</b> — isso é o <b>estroma</b>.",
  "“Tumores benignos nunca representam risco à vida”: <b>errado</b>. Dependendo da localização (SNC) ou da função hormonal, podem ser fatais.",
  "“A velocidade de crescimento é o critério mais decisivo entre benigno e maligno”: <b>errado</b>. Não é critério isolado confiável.",
  "“Tumores benignos são mais propensos a se disseminar”: <b>errado</b>, é o inverso.",
  "“Carcinoma in situ é caracterizado pela invasão da membrana basal”: <b>errado</b>. Ele <b>não</b> ultrapassa a basal.",
  "“O carcinoma in situ nunca persiste muito tempo antes de invadir”: <b>errado</b>. Pode permanecer anos nesse estado.",
  "“Toda metaplasia progride para displasia”: <b>errado</b>. Pode surgir displasia no tecido metaplásico, mas não é obrigatório.",
  "“Os tumores contêm vasos linfáticos funcionais”: <b>errado</b>. As células usam os linfáticos <b>da periferia</b> do tumor.",
  "“A disseminação linfática é exclusiva dos carcinomas e não ocorre em sarcomas”: <b>errado</b>. É <b>mais típica</b> dos carcinomas, não exclusiva.",
  "“Linfonodo sentinela negativo exclui completamente a disseminação linfática”: <b>errado</b>. Existe a <b>metástase saltada</b>.",
  "“Gliomas apresentam alta taxa de metástase para outras partes do corpo”: <b>errado</b>. São invasivos, mas <b>raramente metastatizam</b> para fora do SNC.",
  "“Metástase e invasão são fenômenos equivalentes”: <b>errado</b>. Há invasão sem metástase; a invasão é <b>pré-requisito</b>, não sinônimo.",
  "“Leucemias não são malignas por já estarem disseminadas”: <b>errado</b>. São neoplasias malignas de células hematopoéticas.",
  "“A superexpressão de E-caderina facilita a invasão”: <b>errado</b>. É a <b>redução</b> da E-caderina que afrouxa as junções e permite a invasão.",
 ],
 "flash": [
  {"p": "Defina neoplasia, tumor e câncer.", "r": "<b>Neoplasia</b>: distúrbio genético do crescimento, com proliferação autônoma e clonal que persiste após cessar o estímulo. <b>Tumor/neoplasma</b>: a massa de células + estroma (benigna ou maligna). <b>Câncer</b>: neoplasia <b>maligna</b>."},
  {"p": "Quais são os dois componentes básicos de qualquer tumor e o que cada um faz?", "r": "<b>Parênquima</b> — células neoplásicas transformadas; define o nome e o comportamento. <b>Estroma reativo</b> — não neoplásico, do hospedeiro; dá suporte mecânico, vascularização e sinais bioquímicos."},
  {"p": "O que é desmoplasia?", "r": "Estroma fibroso e colagenoso abundante, que deixa o tumor duro e pétreo. É o estroma, não o parênquima, que dá a consistência."},
  {"p": "Cite cinco tumores malignos cujo nome termina em “-oma”.", "r": "<b>Linfoma, melanoma, mesotelioma, seminoma, glioblastoma</b> — e os <b>blastomas</b> (neuroblastoma, nefroblastoma, retinoblastoma)."},
  {"p": "O que é um tumor misto e qual o exemplo clássico?", "r": "Tumor de <b>origem monoclonal</b> que sofre <b>diferenciação divergente</b> em mais de uma linhagem. Exemplo: <b>adenoma pleomórfico</b> da parótida, com células mioepiteliais como progenitoras."},
  {"p": "E o teratoma, do que se origina?", "r": "De <b>células germinativas totipotentes</b>, com tecidos de <b>mais de um folheto embrionário</b>. Pode ser benigno (maduro, cisto dermoide) ou maligno (imaturo, teratocarcinoma)."},
  {"p": "Diferencie metaplasia, displasia e anaplasia.", "r": "<b>Metaplasia</b>: substituição adaptativa de um tipo celular maduro por outro. <b>Displasia</b>: crescimento desordenado, com perda de uniformidade e de polaridade. <b>Anaplasia</b>: ausência de diferenciação — marca de malignidade."},
  {"p": "O que define o carcinoma in situ?", "r": "Displasia grave em <b>toda a espessura</b> do epitélio, com citologia maligna, mas <b>sem ultrapassar a membrana basal</b> — por isso não metastatiza e o tratamento costuma ser curativo."},
  {"p": "Quais as três vias de disseminação e a qual tumor cada uma se associa?", "r": "<b>Implante</b> em cavidades e superfícies; <b>linfática</b>, inicial mais comum dos <b>carcinomas</b>; <b>hematogênica</b>, típica dos <b>sarcomas</b> (fígado e pulmões)."},
  {"p": "O que é linfonodo sentinela e o que é metástase saltada?", "r": "<b>Sentinela</b>: o primeiro linfonodo regional a receber a drenagem do tumor. <b>Metástase saltada</b>: sentinela negativo com linfonodos mais distantes positivos, por variação da drenagem ou metástases microscópicas."},
  {"p": "Qual a ordem das etapas da invasão da matriz extracelular?", "r": "1) Afrouxamento das junções (↓ <b>E-caderina</b>); 2) degradação da MEC pelas <b>MMPs</b>; 3) fixação a novos componentes; 4) migração e invasão; depois disseminação vascular, extravasamento e colonização."},
  {"p": "O que caracteriza a transição epitélio-mesenquimal?", "r": "Perda de <b>E-caderina</b> e de polaridade, morfologia alongada, ganho de marcadores mesenquimais como a <b>vimentina</b>, sob os fatores <b>SNAIL e TWIST</b>. Confere capacidade migratória."},
  {"p": "O que é dormência tumoral?", "r": "A célula metastática chega ao tecido distante e sobrevive, mas não consegue crescer — podendo despertar anos depois."},
  {"p": "Por que o glioblastoma é uma exceção quanto à metástase?", "r": "É altamente maligno e invasivo, mas <b>raramente metastatiza</b> para fora do sistema nervoso central — o dano é local e expansivo."},
 ],
}

# ------------------------------------------------------------------ P3
C["conteudo"]["P3"] = {
 "titulo": "P3 · Câncer mata — epidemiologia, fatores de risco e carcinógenos",
 "fonte": FONTE,
 "essencial": [
  "Excluindo pele não melanoma: nos <b>homens</b> — <b>próstata</b>, cólon e reto, pulmão, estômago, cavidade oral. Nas <b>mulheres</b> — <b>mama</b>, cólon e reto, colo do útero, pulmão, tireoide.",
  "<b>O 2º lugar é cólon e reto nos dois sexos.</b> É a pegadinha mais frequente do tópico.",
  "<b>Idade</b>: a maioria dos carcinomas ocorre após os <b>55 anos</b>, por <b>acúmulo de mutações somáticas</b> e <b>declínio da imunocompetência</b>. Na infância, predominam mutações <b>herdadas</b> e os tumores de células pequenas, redondas e azuis.",
  "<b>Obesidade</b>: resistência à insulina → ↑ <b>IGF-1</b> → ativa <b>PI3K/AKT</b> → proliferação e inibição da apoptose, somada a <b>inflamação crônica</b> e excesso de estrogênio.",
  "Carcinogênese = <b>iniciação</b> (dano permanente ao DNA) + <b>promoção</b> (expansão clonal das células iniciadas). O promotor <b>não é tumorigênico sozinho</b>.",
  "Químicos: <b>aminas aromáticas</b> → bexiga; <b>HPA/benzo[a]pireno</b> → pulmão; <b>aflatoxina B1</b> → fígado; <b>asbesto</b> → mesotelioma; <b>cloreto de vinila</b> → angiossarcoma hepático; <b>benzeno</b> → leucemia mieloide aguda.",
 ],
 "html": """
<h3>1. Cânceres mais incidentes no Brasil (INCA)</h3>
<p class="lead">O <b>câncer de pele não melanoma</b> é o mais comum em ambos os sexos, mas é apresentado <b>separadamente</b> por causa da alta incidência e baixa letalidade. Todas as listas abaixo já o excluem.</p>
<table><tr><th>Posição</th><th>Homens</th><th>Mulheres</th></tr>
<tr><td>1º</td><td><b>Próstata</b> (30,5%)</td><td><b>Mama</b> (30,0%)</td></tr>
<tr><td>2º</td><td><b>Cólon e reto</b> (10,3%)</td><td><b>Cólon e reto</b> (10,5%)</td></tr>
<tr><td>3º</td><td>Pulmão (7,3%)</td><td>Colo do útero (7,4%)</td></tr>
<tr><td>4º</td><td>Estômago (5,4%)</td><td>Pulmão (6,4%)</td></tr>
<tr><td>5º</td><td>Cavidade oral (4,8%)</td><td>Tireoide (5,1%)</td></tr></table>
<div class="key">Guarde o <b>2º lugar</b>: é <b>cólon e reto nos dois sexos</b>. E o 3º: <b>pulmão</b> nos homens, <b>colo do útero</b> nas mulheres.</div>
<p>O INCA estima cerca de <b>781 mil novos casos por ano</b> no Brasil entre 2026 e 2028 — <b>518 mil</b> sem contar o câncer de pele não melanoma.</p>
<h4>Diferenças regionais</h4>
<ul>
<li><b>Colo do útero</b> está entre os mais incidentes no <b>Norte e Nordeste</b>.</li>
<li><b>Estômago</b> tem maior incidência entre homens no <b>Norte e Nordeste</b>.</li>
<li>Tumores ligados ao <b>tabagismo</b> (pulmão e cavidade oral) são mais frequentes no <b>Sul e Sudeste</b> — nos mapas de incidência de traqueia, brônquios e pulmão por UF, os tons mais escuros concentram-se na <b>Região Sul</b>, em homens e mulheres.</li>
<li>As diferenças refletem desigualdades de comportamento e de <b>acesso</b> a prevenção, rastreamento e tratamento.</li>
</ul>
<p class="muted">Rastreamentos organizados no Brasil: <b>mama</b> (mamografia), <b>colo do útero</b> (Papanicolau, somado à vacina contra o <b>HPV em dose única</b>) e <b>colorretal</b>. Pâncreas e ovário <b>não</b> têm rastreamento populacional — propô-lo como prioridade é alternativa errada.</p>

<h3>2. Fatores que afetam o risco</h3>
<p>As influências <b>ambientais são os fatores de risco dominantes</b> na maioria dos cânceres — os casos esporádicos são cerca de <b>95%</b>. A variação geográfica da incidência é a evidência disso.</p>
<table><tr><th>Fator</th><th>O que a prova cobra</th></tr>
<tr><td><b>Idade</b></td><td>Maioria dos carcinomas após os <b>55 anos</b>. Explicação: <b>acúmulo de mutações somáticas</b> + <b>declínio da imunocompetência</b>. Na criança predominam mutações <b>herdadas</b>.</td></tr>
<tr><td><b>Tabagismo</b></td><td>Boca, faringe, laringe, esôfago, pâncreas, bexiga e <b>90% dos casos de pulmão</b>.</td></tr>
<tr><td><b>Álcool</b></td><td><b>Orofaringe</b> (excluindo lábios), <b>laringe</b> e <b>esôfago</b>; com cirrose, <b>carcinoma hepatocelular</b>. Com tabaco, o risco é <b>sinérgico</b>.</td></tr>
<tr><td><b>Obesidade</b></td><td>↑ 52% (homens) e 62% (mulheres) na mortalidade por câncer. Mecanismo: <b>resistência à insulina → ↑ IGF-1 → via PI3K/AKT</b> → proliferação e menos apoptose, somados a <b>inflamação crônica</b> e excesso de estrogênio (mama e endométrio).</td></tr>
<tr><td><b>Agentes infecciosos</b></td><td>Cerca de <b>15%</b> de todos os cânceres do mundo.</td></tr>
<tr><td><b>Histórico reprodutivo</b></td><td>Estimulação estrogênica contínua sem oposição de progesterona: <b>mama e endométrio</b>.</td></tr></table>
<p><b>Neoplasias da lactância e da infância</b>: tumores de <b>células pequenas, redondas e azuis</b> — <b>neuroblastoma, tumor de Wilms, retinoblastoma, leucemia linfoblástica aguda e rabdomiossarcoma</b>.</p>
<h4>Condições predisponentes adquiridas</h4>
<ul>
<li><b>Inflamação crônica</b>: mais proliferação para reparo, mais células-tronco expostas, EROs que danificam o DNA.</li>
<li><b>Lesões precursoras</b>: hiperplasia, metaplasia ou displasia (ex.: hiperplasia endometrial).</li>
<li><b>Imunodeficiência</b>: déficit de células T eleva o risco, sobretudo de tumores por <b>vírus oncogênicos</b>.</li>
</ul>

<h3>3. Agentes carcinogênicos</h3>
<div class="key"><b>Iniciação</b> = exposição a dose suficiente do carcinógeno, com <b>dano permanente ao DNA</b>. <b>Promoção</b> = expansão clonal das células já iniciadas. O <b>promotor não é tumorigênico por si só</b> e sua ação é reversível; a da iniciação não é.</div>
<h4>Químicos</h4>
<p>Todos os iniciadores químicos são <b>eletrófilos</b> altamente reativos, que atacam alvos nucleofílicos — principalmente o <b>DNA</b>.</p>
<ul>
<li><b>Ação direta</b>: não precisam de conversão metabólica. Em geral fracos; os <b>agentes alquilantes</b> usados em quimioterapia podem causar <b>leucemia mieloide aguda</b> secundária.</li>
<li><b>Ação indireta</b> (a maioria): exigem ativação metabólica pelas <b>mono-oxigenases do citocromo P-450</b>, gerando o <b>carcinógeno final</b>. O polimorfismo dessas enzimas explica por que a suscetibilidade varia entre pessoas.</li>
</ul>
<table><tr><th>Agente</th><th>Câncer associado</th></tr>
<tr><td><b>Aminas aromáticas</b> e corantes azo (anilina — indústria de borracha e corantes)</td><td><b>Bexiga</b> — ativação hepática, conjugação com ácido glicurônico e desconjugação na urina, liberando o metabólito ativo no epitélio vesical</td></tr>
<tr><td><b>Hidrocarbonetos policíclicos aromáticos</b> e benzo[a]pireno (cigarro, carne grelhada/defumada)</td><td><b>Pulmão</b> — ativados pelo P-450 (CYP1A1) em <b>epóxidos</b> reativos</td></tr>
<tr><td><b>Aflatoxina B1</b></td><td>Carcinoma <b>hepatocelular</b></td></tr>
<tr><td><b>Nitrosaminas</b> (de nitritos conservantes + aminas)</td><td>Trato gastrointestinal</td></tr>
<tr><td><b>Asbesto (amianto)</b></td><td><b>Mesotelioma</b>, carcinoma de pulmão, esôfago, estômago e cólon</td></tr>
<tr><td><b>Benzeno</b></td><td><b>Leucemia mieloide aguda</b></td></tr>
<tr><td><b>Cloreto de vinila</b></td><td><b>Angiossarcoma hepático</b></td></tr>
<tr><td>Arsênio · Cádmio · Cromo · Níquel · Radônio</td><td>Pulmão e pele (arsênio) · próstata (cádmio) · pulmão (cromo, níquel, radônio)</td></tr></table>
<h4>Físicos</h4>
<ul>
<li><b>Radiação ultravioleta</b>: forma <b>dímeros de pirimidina</b> (timina) que distorcem a hélice; o reparo é por <b>excisão de nucleotídeos</b>. O excesso satura o reparo e gera mutações, inclusive em <b>TP53</b>. Causa <b>carcinoma espinocelular, basocelular e melanoma</b>. O <b>UVB</b> é o mais preocupante (o UVC é mais mutagênico, mas é filtrado pela camada de ozônio).</li>
<li><b>Radiação ionizante</b> (raios X, γ, partículas): causa <b>quebras cromossômicas</b>. Mais frequentes: <b>leucemias mieloides</b>, depois <b>tireoide</b> (em jovens); intermediários: mama, pulmão e glândulas salivares. Pele, ossos e trato gastrointestinal são relativamente resistentes.</li>
</ul>
<h4>Biológicos</h4>
<table><tr><th>Agente</th><th>Câncer</th><th>Mecanismo</th></tr>
<tr><td><b>HPV</b> de alto risco (16 e 18)</td><td>Colo do útero, anogenital, cabeça e pescoço</td><td><b>Integração</b> do genoma viral rompe E1/E2 → ↑ <b>E6</b> (degrada p53) e <b>E7</b> (inativa Rb, p21, p27). Os tipos 6 e 11 causam verrugas e ficam <b>epissomais</b>.</td></tr>
<tr><td><b>EBV</b></td><td>Linfoma de Burkitt, carcinoma nasofaríngeo, linfomas em imunossuprimidos</td><td>Infecta células B pelo <b>CD21</b>; <b>LMP-1</b> simula CD40 e ativa NF-κB; <b>EBNA-2</b> simula Notch. No Burkitt há translocação do <b>MYC</b>.</td></tr>
<tr><td><b>HBV e HCV</b></td><td><b>Carcinoma hepatocelular</b></td><td><b>Inflamação crônica</b>, morte de hepatócitos, proliferação e EROs; o HBV tem ainda o gene <b>HBx</b>.</td></tr>
<tr><td><b>H. pylori</b></td><td>Adenocarcinoma gástrico e <b>linfoma MALT</b></td><td>Inflamação crônica e gene <b>CagA</b>. No MALT inicial, <b>erradicar a bactéria cura</b> o linfoma.</td></tr>
<tr><td><b>HTLV-1</b></td><td>Leucemia/linfoma de células T do adulto</td><td>Único <b>vírus de RNA</b> da lista; genes <b>tax</b> e <b>HBZ</b>; tropismo por <b>CD4+</b>.</td></tr></table>
""",
 "comoCai": [
  {"tema": "Cânceres mais incidentes (INCA)", "secao": 1,
   "dica": "Próstata e mama em 1º; cólon e reto em 2º nos dois sexos. Cuidado com as alternativas que colocam pulmão ou estômago na liderança.",
   "ids": ["T28-16", "T28-17", "T28-18", "T29-18", "T29-19", "T30-19", "T31-16", "T32-13"]},
  {"tema": "Obesidade e outros fatores de risco", "secao": 2,
   "dica": "O mecanismo pedido é sempre o mesmo: resistência à insulina → IGF-1 → PI3K/AKT, com inflamação crônica.",
   "ids": ["T28-20", "T30-14", "T31-18", "T32-14"]},
  {"tema": "Agentes carcinogênicos químicos, físicos e biológicos", "secao": 3,
   "dica": "Associe agente e órgão. Anilina/borracha = bexiga; UV = dímeros de timina e TP53; HPV = E6/E7.",
   "ids": ["T31-20", "T32-15", "T32-16"]},
  {"tema": "Idade e câncer", "secao": 2,
   "dica": "A explicação é dupla: acúmulo de mutações somáticas + declínio da imunocompetência.",
   "ids": ["T28-19", "T31-17"]},
  {"tema": "Álcool, tabagismo e dieta", "secao": 2,
   "dica": "Álcool: orofaringe, laringe e esôfago; com cirrose, fígado. Combinado ao tabaco, o efeito é sinérgico.",
   "ids": ["T29-20", "T31-19"]},
 ],
 "pegadinhas": [
  "“O câncer de pulmão é o mais incidente em homens” ou “o colo do útero é o segundo em mulheres”: <b>errado</b>. É <b>próstata</b> e <b>mama</b> em 1º, e <b>cólon e reto</b> em 2º nos dois sexos.",
  "“O envelhecimento não é fator relevante na incidência de câncer”: <b>errado</b>. A maioria dos carcinomas ocorre após os 55 anos.",
  "“O envelhecimento reduz o acúmulo de mutações por menor atividade metabólica”: <b>errado</b> e invertido.",
  "“O álcool só é fator de risco quando associado ao tabagismo”: <b>errado</b>. É fator por si só; a associação é que é <b>sinérgica</b>.",
  "“As infecções respondem por poucos casos de câncer”: <b>errado</b>. São cerca de <b>15%</b> no mundo.",
  "“Na obesidade há redução de IGF-1 e inibição da via PI3K/AKT”: <b>errado</b> e invertido. E o microambiente é <b>pró-inflamatório</b>, não anti-inflamatório.",
  "Priorizar <b>rastreamento de pâncreas e ovário</b> numa campanha populacional: <b>errado</b>. Não há rastreamento populacional recomendado para eles.",
  "Trocar os carcinógenos: quem causa câncer de <b>bexiga</b> em trabalhador de borracha é a <b>amina aromática</b>, não o hidrocarboneto policíclico nem o agente alquilante.",
  "“A radiação ultravioleta induz translocações cromossômicas típicas”: <b>errado</b>. UV forma <b>dímeros de pirimidina</b>; translocações e quebras são da radiação <b>ionizante</b>.",
  "“A integração do HPV não tem relevância oncogênica”: <b>errado</b>. É justamente a integração que rompe E1/E2 e dispara E6 e E7.",
  "“O promotor tumoral é tumorigênico por si só”: <b>errado</b>. Ele só expande clones de células já <b>iniciadas</b>.",
 ],
 "flash": [
  {"p": "Quais os cinco cânceres mais incidentes em homens no Brasil, excluindo pele não melanoma?", "r": "<b>Próstata</b> (30,5%), <b>cólon e reto</b> (10,3%), pulmão (7,3%), estômago (5,4%) e cavidade oral (4,8%)."},
  {"p": "E nas mulheres?", "r": "<b>Mama</b> (30,0%), <b>cólon e reto</b> (10,5%), colo do útero (7,4%), pulmão (6,4%) e tireoide (5,1%)."},
  {"p": "Por que o câncer de pele não melanoma é apresentado separadamente?", "r": "Porque tem <b>altíssima incidência e baixa letalidade</b>, o que distorceria as estatísticas se entrasse nas listas."},
  {"p": "Qual a explicação biológica para o aumento do risco de câncer com a idade?", "r": "<b>Acúmulo de mutações somáticas</b> ao longo da vida, somado ao <b>declínio da imunocompetência</b>, que reduz a eliminação de células anormais."},
  {"p": "Quais são as neoplasias comuns da lactância e da infância?", "r": "Os tumores de <b>células pequenas, redondas e azuis</b>: neuroblastoma, tumor de Wilms, retinoblastoma, leucemia linfoblástica aguda e rabdomiossarcoma."},
  {"p": "Qual o mecanismo molecular que liga obesidade e câncer?", "r": "Resistência à insulina → <b>↑ IGF-1</b> → ativação da via <b>PI3K/AKT</b> → proliferação celular e inibição da apoptose, somadas a <b>inflamação crônica</b> e excesso de estrogênio."},
  {"p": "Quais cânceres o álcool aumenta o risco?", "r": "<b>Orofaringe</b> (excluindo lábios), <b>laringe</b> e <b>esôfago</b>; com cirrose alcoólica, <b>carcinoma hepatocelular</b>. Com tabaco, o risco é <b>sinérgico</b>."},
  {"p": "Diferencie iniciação de promoção.", "r": "<b>Iniciação</b>: dano permanente e irreversível ao DNA por dose suficiente de carcinógeno. <b>Promoção</b>: expansão clonal das células já iniciadas — o promotor <b>não é tumorigênico sozinho</b> e sua ação é reversível."},
  {"p": "Qual carcinógeno está ligado ao câncer de bexiga e qual o mecanismo?", "r": "As <b>aminas aromáticas</b> (anilina, indústria de borracha e corantes): sofrem ativação hepática e conjugação, e a desconjugação no trato urinário libera o metabólito ativo no epitélio vesical."},
  {"p": "Como a radiação UV causa câncer?", "r": "Forma <b>dímeros de pirimidina (timina)</b> que distorcem a hélice; o reparo é por <b>excisão de nucleotídeos</b>, e o excesso o satura, gerando mutações inclusive em <b>TP53</b>. O <b>UVB</b> é o mais relevante."},
  {"p": "Quais cânceres a radiação ionizante causa com mais frequência?", "r": "<b>Leucemias mieloides</b> em primeiro lugar, depois <b>tireoide</b> (em jovens). Pele, ossos e trato gastrointestinal são relativamente resistentes."},
  {"p": "Como o HPV de alto risco transforma a célula?", "r": "A <b>integração</b> do genoma viral rompe E1/E2, elevando <b>E6</b> (degrada a <b>p53</b>) e <b>E7</b> (inativa <b>Rb</b>, p21 e p27). Nos tipos de baixo risco o genoma fica epissomal."},
  {"p": "Quais vírus e bactéria causam câncer, e quais?", "r": "<b>HPV</b> (colo do útero, cabeça e pescoço), <b>EBV</b> (Burkitt, nasofaríngeo), <b>HBV/HCV</b> (hepatocelular), <b>HTLV-1</b> (leucemia/linfoma T) e <b>H. pylori</b> (adenocarcinoma gástrico e linfoma MALT)."},
 ],
}

# ------------------------------------------------------------------ P4
C["conteudo"]["P4"] = {
 "titulo": "P4 · Estágio na França — genética, biomarcadores e paraneoplásicas",
 "fonte": FONTE + " · Tratado de Medicina Geral · arquivos do AVA",
 "essencial": [
  "Síndrome de câncer hereditário: <b>herança autossômica dominante</b>, <b>alta penetrância</b>, <b>diagnóstico precoce</b>, <b>mais de uma neoplasia</b> por pessoa e vários familiares com o mesmo tumor.",
  "Na <b>PAF</b>, a pessoa herda <b>um alelo do APC já inativado em todas as células</b>; o tumor aparece quando o alelo normal sofre a <b>mutação somática</b> (<i>two-hit</i>).",
  "<b>Biomarcador sérico não serve para diagnóstico nem para rastreamento populacional.</b> Serve para <b>prognóstico, monitorar resposta e detectar recidiva</b>.",
  "<b>PSA</b> próstata · <b>CEA</b> colorretal · <b>CA 125</b> ovário · <b>CA 19-9</b> pâncreas e vias biliares · <b>CA 15-3</b> mama · <b>AFP e β-hCG</b> tumor germinativo · <b>Tireoglobulina</b> tireoide · <b>Cromogranina A</b> neuroendócrino.",
  "<b>Síndrome paraneoplásica</b> = efeito à distância do tumor, <b>não causado por invasão direta nem por metástase</b>. Pode <b>preceder</b> o diagnóstico do câncer.",
  "<b>Hipercalcemia</b> é a mais comum: 80% por <b>PTHrP</b> secretado pelo tumor (carcinoma de células escamosas), 20% por <b>osteólise</b> de metástases. Com metástase óssea, deixa de ser paraneoplásica pura.",
 ],
 "html": """
<h3>1. Câncer e genética</h3>
<p class="lead">O câncer é uma <b>doença genética</b>, mas na maioria das vezes <b>não é hereditário</b>: as mutações são adquiridas ao longo da vida. Cerca de <b>95% dos casos são esporádicos</b>.</p>
<ul>
<li>As alterações surgem de três fontes: <b>erros aleatórios</b> da replicação, <b>carcinógenos</b> e <b>hereditariedade</b>. Cada alteração isolada costuma ser inofensiva — o que importa é o <b>acúmulo</b>.</li>
<li>Uma alteração só é <b>hereditária</b> se estiver nos <b>gametas</b>. Quem herda um gene mutado precisa de <b>menos mutações adicionais</b> para desenvolver o câncer.</li>
<li>Herdar a mutação <b>não significa</b> que a pessoa terá câncer — significa <b>maior probabilidade</b>.</li>
</ul>
<p>Tipos de alteração: <b>mutações pontuais</b> (ex.: KRAS), <b>rearranjos cromossômicos</b> (ex.: <b>BCR-ABL</b> na leucemia mieloide crônica), <b>mutações fora dos genes</b> (regiões reguladoras) e <b>alterações epigenéticas</b> (não mudam a sequência e são <b>reversíveis</b>).</p>
<div class="key"><b>Características do câncer hereditário</b> (as cinco que caem):<br>• <b>Transmissão vertical</b>, geração após geração<br>• <b>Herança autossômica dominante</b><br>• <b>Alta penetrância</b><br>• <b>Idade precoce</b> ao diagnóstico<br>• <b>Mais de uma neoplasia</b> por indivíduo e vários familiares com o mesmo tumor</div>
<table><tr><th>Síndrome</th><th>Gene</th><th>Tumores</th></tr>
<tr><td><b>Polipose adenomatosa familiar (PAF)</b></td><td><b>APC</b></td><td>Câncer colorretal</td></tr>
<tr><td><b>Síndrome de Lynch</b> (HNPCC)</td><td>MLH1, MSH2, MSH6 (reparo)</td><td>Colorretal sem polipose, endométrio</td></tr>
<tr><td>Câncer de mama e ovário hereditário</td><td><b>BRCA1</b>, <b>BRCA2</b></td><td>Mama, ovário</td></tr>
<tr><td><b>Li-Fraumeni</b></td><td><b>TP53</b></td><td>Mama, sarcomas, SNC, adrenocortical</td></tr>
<tr><td>Cowden</td><td>PTEN</td><td>Mama, tireoide, endométrio</td></tr>
<tr><td>Peutz-Jeghers</td><td>STK11/LKB1</td><td>Gastrointestinal, mama, reprodutivo</td></tr>
<tr><td><b>NEM 2</b> (MEN II)</td><td><b>RET</b> (proto-oncogene)</td><td>Carcinoma <b>medular</b> de tireoide — indica <b>tireoidectomia profilática</b></td></tr></table>
<p class="muted">Na <b>síndrome de Lynch</b>, a investigação começa pelo teste de <b>instabilidade de microssatélites (MSI)</b> e/ou imuno-histoquímica das proteínas de reparo; alterado, parte-se para o sequenciamento. O diagnóstico clínico usa os <b>critérios de Amsterdam</b> (≥ 3 casos na família, um parente de 1º grau, 2 gerações sucessivas, um caso abaixo de 50 anos, PAF excluída).</p>

<h3>2. Biomarcadores tumorais</h3>
<p>Podem ser <b>proteínas</b> produzidas pelo tumor, <b>DNA tumoral circulante (ctDNA)</b> ou <b>células tumorais circulantes</b>, no sangue, na urina, em fluidos e nos tecidos.</p>
<div class="key"><b>A regra que a prova cobra</b>: os biomarcadores <b>séricos não estabelecem o diagnóstico</b> de um tumor e <b>não servem para rastreamento populacional</b> — não são suficientemente tecido-específicos. Seu uso principal é <b>monitorar a doença metastática estabelecida</b>, avaliar <b>prognóstico</b>, detectar <b>recidiva</b> e acompanhar a <b>resposta ao tratamento</b>.</div>
<ul>
<li><b>Prognóstico</b> = risco do desfecho <b>independentemente</b> do tratamento. <b>Preditivo</b> = como o paciente vai <b>responder</b> a um tratamento.</li>
</ul>
<table><tr><th>Marcador</th><th>Associação</th><th>Observação</th></tr>
<tr><td><b>PSA</b></td><td>Próstata</td><td>Aumento de 25% em segunda medição indica progressão</td></tr>
<tr><td><b>CEA</b></td><td>Colorretal</td><td>Recidiva e resposta; <b>tabagista pode ter falso-positivo</b>; não serve para <i>screening</i></td></tr>
<tr><td><b>CA 125</b></td><td>Ovário</td><td>Queda ≥ 50% indica resposta; > 2× o nadir indica progressão</td></tr>
<tr><td><b>CA 19-9</b></td><td>Pâncreas e vias biliares</td><td><b>Colestase e hiperbilirrubinemia elevam</b> sem câncer</td></tr>
<tr><td><b>CA 15-3</b></td><td>Mama</td><td>Monitorar resposta</td></tr>
<tr><td><b>AFP e β-hCG</b></td><td>Tumor germinativo (testículo)</td><td>Meias-vidas curtas permitem calcular a taxa de declínio</td></tr>
<tr><td><b>Tireoglobulina</b></td><td>Câncer diferenciado de tireoide</td><td>Doença residual, recorrente ou metastática</td></tr>
<tr><td><b>Cromogranina A</b></td><td>Tumores neuroendócrinos</td><td><b>Inibidor de bomba de prótons</b> e gastrite atrófica dão falso-positivo</td></tr></table>
<p class="muted">Marcadores <b>teciduais/moleculares</b> com uso preditivo: <b>HER2</b> e receptores hormonais na mama, <b>KRAS</b> (se mutado, não usar anti-EGFR no colorretal), <b>EGFR, ALK e PD-L1</b> no pulmão, <b>MGMT</b> e <b>IDH1</b> no glioblastoma.</p>

<h3>3. Síndromes paraneoplásicas</h3>
<p class="lead">São manifestações associadas ao tumor que <b>não</b> decorrem da <b>invasão direta</b> do tecido-alvo nem de metástase.</p>
<p><b>Mecanismos</b>: produção de <b>hormônios ou peptídeos</b> pelas células tumorais; <b>redução</b> de substâncias normalmente presentes; e <b>resposta imune</b> contra o tumor com <b>reatividade cruzada</b> com tecidos do hospedeiro.</p>
<ul>
<li>Podem aparecer <b>antes, durante ou depois</b> do diagnóstico do tumor — na síndrome neurológica, precedem o diagnóstico em cerca de <b>70%</b> dos casos.</li>
<li>Tratar o tumor costuma resolver a síndrome; em alguns casos a síndrome é tratada mesmo sem tratamento do tumor.</li>
</ul>
<table><tr><th>Síndrome</th><th>Mecanismo</th><th>Tumor típico</th></tr>
<tr><td><b>Hipercalcemia</b></td><td><b>80%</b>: secreção de <b>PTHrP</b> pelo tumor · <b>20%</b>: osteólise em metástase óssea</td><td>Carcinoma de <b>células escamosas</b> do pulmão (PTHrP); mama, mieloma e linfoma (osteólise)</td></tr>
<tr><td><b>Síndrome de Cushing</b> ectópica</td><td>Produção ectópica de <b>ACTH</b></td><td><b>Carcinoma de pequenas células</b> do pulmão — sem o fenótipo clássico de Cushing, porque o paciente emagrece</td></tr>
<tr><td><b>SIADH</b></td><td>Produção de <b>ADH</b></td><td>Pequenas células do pulmão — <b>hiponatremia</b> hiposmótica e euvolêmica</td></tr>
<tr><td>Hipoglicemia</td><td>Insulina ou fatores semelhantes</td><td>Tumores de ilhotas e extrapancreáticos</td></tr>
<tr><td><b>Neurológicas</b></td><td><b>Anticorpos onconeurais</b> por reatividade cruzada</td><td>Pequenas células, linfoma, mieloma — degeneração cerebelar subaguda, neuropatia sensitiva, encefalite límbica</td></tr>
<tr><td>Eritrocitose</td><td>Produção de <b>eritropoietina</b></td><td>Carcinoma de células renais</td></tr>
<tr><td>Trombocitose e hipercoagulabilidade</td><td>Trombopoietina e IL-6</td><td>Vários — trombose pode ser a <b>primeira manifestação</b></td></tr>
<tr><td><b>Acantose nigricans</b> maligna</td><td>—</td><td><b>Adenocarcinoma gástrico</b></td></tr>
<tr><td>Dermatomiosite</td><td>Imunomediada</td><td>Mama, ovário, pulmão, próstata</td></tr>
<tr><td>Osteoartropatia hipertrófica</td><td>Periostose; <b>baqueteamento digital</b></td><td>Carcinoma broncogênico, Hodgkin</td></tr>
<tr><td>Sinal de Leser-Trélat</td><td>Surto súbito de <b>queratoses seborreicas</b></td><td>Vários</td></tr></table>
<div class="key"><b>Como reconhecer na prova</b>: há manifestação sistêmica (hipercalcemia, hiponatremia, fraqueza, confusão), <b>sem metástase</b> que a explique, e com <b>substância produzida pelo tumor</b> identificada. Na hipercalcemia por PTHrP, o enunciado costuma dizer expressamente que <b>não há metástases ósseas</b> — é isso que fecha o raciocínio.</div>
""",
 "comoCai": [
  {"tema": "Síndromes de câncer hereditário", "secao": 1,
   "dica": "PAF e APC: herda um alelo inativado, o tumor aparece quando o outro sofre mutação somática. É o two-hit de Knudson.",
   "ids": ["T32-17"]},
  {"tema": "Biomarcadores tumorais", "secao": 2,
   "dica": "A alternativa certa quase sempre diz que o marcador monitora doença estabelecida e NÃO substitui o diagnóstico nem serve de rastreamento.",
   "ids": ["T32-18"]},
  {"tema": "Síndromes paraneoplásicas", "secao": 3,
   "dica": "Manifestação sistêmica sem metástase que a explique, com substância produzida pelo tumor. PTHrP e hipercalcemia é o exemplo-padrão.",
   "ids": ["T32-20"]},
 ],
 "pegadinhas": [
  "“O câncer é hereditário”: <b>impreciso</b>. O câncer é <b>genético</b>, mas só é hereditário quando a alteração está nos <b>gametas</b> — cerca de 95% dos casos são esporádicos.",
  "“Herdar um gene mutado significa que a pessoa terá câncer”: <b>errado</b>. Significa <b>maior probabilidade</b>.",
  "“A PAF é causada pela herança de um proto-oncogene, bastando uma cópia defeituosa”: <b>errado</b>. O <b>APC é supressor de tumor</b> e é preciso o segundo golpe no alelo normal.",
  "“A predisposição hereditária resulta de silenciamento epigenético global ligado ao X”: <b>errado</b>. A herança é <b>autossômica dominante</b>.",
  "“Os marcadores tumorais têm como principal aplicabilidade o diagnóstico”: <b>errado</b>. Eles <b>não estabelecem diagnóstico</b>.",
  "“Os biomarcadores séricos servem para rastreamento de diversos cânceres por serem muito tecido-específicos”: <b>errado</b>. Não são específicos o bastante.",
  "“Um aumento isolado do marcador em paciente assintomático já indica progressão”: <b>errado</b>. Exige confirmação por outros exames.",
  "“A síndrome paraneoplásica decorre da invasão direta ou da metástase”: <b>errado</b>, é exatamente o contrário.",
  "“A hipercalcemia paraneoplásica é sempre por metástase óssea”: <b>errado</b>. <b>80%</b> é por <b>PTHrP</b> secretado pelo tumor; só 20% é osteólise — e, com metástase óssea, não é paraneoplásica pura.",
 ],
 "flash": [
  {"p": "O câncer é uma doença genética ou hereditária?", "r": "É <b>genética</b> (alterações em genes que controlam crescimento e proliferação), mas raramente <b>hereditária</b> — só quando a alteração está nos gametas. Cerca de 95% dos casos são esporádicos."},
  {"p": "Cite as cinco características do câncer hereditário.", "r": "Transmissão <b>vertical</b>; herança <b>autossômica dominante</b>; <b>alta penetrância</b>; <b>idade precoce</b> ao diagnóstico; <b>mais de uma neoplasia</b> por indivíduo e vários familiares com o mesmo tumor."},
  {"p": "Explique o mecanismo da Polipose Adenomatosa Familiar.", "r": "O <b>APC é um gene supressor de tumor</b>. A pessoa herda <b>um alelo inativado em todas as células</b>; a neoplasia surge quando o alelo normal remanescente sofre uma <b>mutação somática</b> (<i>two-hit</i>)."},
  {"p": "Qual gene está por trás da NEM 2 e qual a conduta?", "r": "O proto-oncogene <b>RET</b>. Pelo alto risco de <b>carcinoma medular de tireoide</b>, indica-se <b>tireoidectomia profilática</b> em portadores assintomáticos."},
  {"p": "Para que servem — e para que NÃO servem — os biomarcadores tumorais séricos?", "r": "<b>Servem</b> para prognóstico, monitorar resposta na doença estabelecida e detectar recidiva. <b>Não servem</b> para estabelecer diagnóstico nem para rastreamento populacional."},
  {"p": "Diferencie marcador prognóstico de preditivo.", "r": "<b>Prognóstico</b>: risco do desfecho <b>independentemente</b> do tratamento. <b>Preditivo</b>: como o paciente vai <b>responder</b> a um tratamento específico."},
  {"p": "Associe: PSA, CEA, CA 125, CA 19-9, AFP/β-hCG.", "r": "<b>PSA</b> próstata · <b>CEA</b> colorretal · <b>CA 125</b> ovário · <b>CA 19-9</b> pâncreas e vias biliares · <b>AFP e β-hCG</b> tumor germinativo testicular."},
  {"p": "Quais causas não malignas elevam CEA, CA 19-9 e cromogranina A?", "r": "<b>CEA</b>: tabagismo. <b>CA 19-9</b>: colestase e hiperbilirrubinemia. <b>Cromogranina A</b>: inibidor de bomba de prótons e gastrite atrófica crônica."},
  {"p": "O que define uma síndrome paraneoplásica?", "r": "Manifestação associada ao tumor que <b>não</b> decorre da <b>invasão direta</b> do tecido-alvo nem de metástase — resulta de hormônios/peptídeos produzidos pelo tumor, de redução de substâncias ou de resposta imune cruzada."},
  {"p": "Qual o mecanismo da hipercalcemia paraneoplásica?", "r": "<b>80%</b> por secreção de <b>PTHrP</b> pelo tumor (clássico no carcinoma de células escamosas do pulmão) e <b>20%</b> por <b>osteólise</b> em metástases (mama, mieloma, linfoma)."},
  {"p": "Quais síndromes paraneoplásicas se associam ao carcinoma de pequenas células do pulmão?", "r": "<b>Cushing ectópico</b> (ACTH), <b>SIADH</b> (ADH, com hiponatremia) e as <b>neurológicas</b> por anticorpos onconeurais."},
  {"p": "Qual síndrome paraneoplásica dermatológica se associa ao adenocarcinoma gástrico?", "r": "A <b>acantose nigricans maligna</b> — pele hiperpigmentada e espessa em pescoço e axilas, mais grave que a forma benigna e com envolvimento de mucosa em até metade dos casos."},
 ],
}

(DEST / "img").mkdir(parents=True, exist_ok=True)
arq = DEST / "dados.js"
if arq.exists():
    antigo = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))
    C["provas"], C["questoes"] = antigo["provas"], antigo["questoes"]
arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(f"{arq}: {len(C['topicos'])} tópicos, {len(C['conteudo'])} resumos, {len(C['questoes'])} questões")
