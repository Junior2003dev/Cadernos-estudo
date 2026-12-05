"""Cria o caderno morfo-m3-1va: tópicos e resumos.
Rodar antes de ferramentas/adicionar_prova.py. Rodar de novo reescreve os resumos
e preserva as questões, o atlas e o baralho já inseridos."""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "morfo-m3-1va"
PREFIXO = "window.CADERNO = "
FONTE = "Robbins — Patologia · Bogliolo — Patologia Geral · aulas de Microscopia das Neoplasias 1–3 e Mecanismos de Metástase · provas T27 a T30"

C = {
 "versao": 2, "slug": "morfo-m3-1va",
 "titulo": "Morfão M3 · 1ª VA",
 "disciplina": "Módulo 3 · Morfofuncional",
 "periodo": "4º período",
 "dataProva": "2026-12-08",
 "topicos": {
  "CON": {"nome": "Conceitos e nomenclatura", "descricao": "Neoplasia, cisto, pólipo, hamartoma, benigno × maligno e como se nomeia um tumor"},
  "MIC": {"nome": "Microscopia e tipos histológicos", "descricao": "Reconhecer o tipo pela lâmina: epitelial, mesenquimal, blastematosa, neuroendócrina e as atipias"},
  "CAR": {"nome": "Carcinogênese", "descricao": "Carcinógenos químicos, físicos e virais; oncogenes, supressores e epigenética"},
  "MET": {"nome": "Metástase", "descricao": "TEM, MMPs, anoiquia, nicho pré-metastático e as vias de disseminação"},
  "IMU": {"nome": "Imunologia e terapia", "descricao": "Antígenos tumorais, evasão imune, imunoedição, checkpoints e quimioterapia"},
 },
 "provas": {}, "questoes": [], "conteudo": {},
}

# ------------------------------------------------------------------ CON
C["conteudo"]["CON"] = {
 "titulo": "Conceitos e nomenclatura das neoplasias",
 "fonte": FONTE,
 "essencial": [
  "<b>Nódulo</b> = lesão sólida de <b>até 3 cm</b>; acima disso, <b>massa</b>. <b>Cisto</b> = cavidade <b>COM</b> revestimento epitelial; <b>pseudocisto</b> = <b>SEM</b> epitélio.",
  "<b>Pólipo</b> é termo <b>macroscópico</b>: projeção acima de uma mucosa. <b>Séssil</b> (base ampla) × <b>pediculado</b> (haste). Com tecido glandular, é <b>pólipo adenomatoso</b>.",
  "<b>Hamartia</b> = tecido do próprio órgão, desorganizado; vira <b>HAMARTOMA</b> quando forma nódulo. <b>Coristia</b> = tecido em lugar errado; vira <b>CORISTOMA</b>.",
  "<b>Benigna</b>: expansiva, encapsulada, limites nítidos, bem diferenciada, lenta, sem metástase. <b>Maligna</b>: infiltrativa, sem cápsula, limites imprecisos, rápida, metastatiza.",
  "O sufixo <b>“-oma” NÃO garante benignidade</b>: linfoma, melanoma, seminoma, mesotelioma, glioblastoma e os <b>blastomas</b> são malignos.",
  "<b>Carcinoma</b> = maligno <b>epitelial</b> · <b>sarcoma</b> = maligno <b>mesenquimal</b> · <b>adeno-</b> = glandular · <b>papiloma</b> = benigno de epitélio de revestimento · <b>adenoma</b> = benigno glandular.",
  "<b>Melanoma</b> é <b>melanocítico</b> (crista neural) e <b>glioblastoma</b> é <b>glial</b> — nenhum dos dois é mesenquimal.",
 ],
 "html": """
<h3>1. Termos macroscópicos</h3>
<table>
<tr><th>Termo</th><th>Definição</th></tr>
<tr><td><b>Nódulo</b></td><td>Lesão sólida de <b>até 3 cm</b></td></tr>
<tr><td><b>Massa / tumoração</b></td><td>Lesão sólida <b>acima de 3 cm</b></td></tr>
<tr><td><b>Cisto</b></td><td>Cavidade <b>revestida por epitélio</b>, com conteúdo líquido, pastoso ou gasoso</td></tr>
<tr><td><b>Pseudocisto</b></td><td>Cavidade <b>SEM revestimento epitelial</b></td></tr>
<tr><td><b>Pólipo</b></td><td>Projeção acima de uma superfície mucosa, para dentro da luz</td></tr>
<tr><td><b>Úlcera</b></td><td>Perda de substância que ultrapassa a membrana basal</td></tr>
</table>
<p>O pólipo se descreve em duas dimensões: <b>base</b> (séssil = ampla · pediculado = com haste) e <b>superfície</b> (lisa × rugosa/verrucosa).</p>
<p class="nota">“Pólipo” não diz nada sobre benignidade. Quem decide isso é a microscopia: pólipo hiperplásico, pólipo adenomatoso ou adenocarcinoma polipoide.</p>

<h3>2. Hamartoma e coristoma</h3>
<pre class="flow">  tecido do PRÓPRIO órgão, desorganizado
        │ sem nódulo → HAMARTIA
        └ com nódulo → HAMARTOMA

  tecido em LUGAR ERRADO (ex.: cartilagem no parênquima pulmonar)
        │ sem nódulo → CORISTIA
        └ com nódulo → CORISTOMA</pre>
<p>Mnemônico: <b>HAmartoma = tecido da casa</b> · <b>COristoma = tecido COlocado fora do lugar</b>.</p>

<h3>3. Benigno × maligno</h3>
<table>
<tr><th></th><th>Benigna</th><th>Maligna</th></tr>
<tr><td><b>Crescimento</b></td><td><b>Expansivo</b>, lento</td><td><b>Infiltrativo</b>, rápido</td></tr>
<tr><td><b>Limites</b></td><td>Bem definidos, com <b>cápsula</b></td><td>Imprecisos, <b>sem cápsula</b></td></tr>
<tr><td><b>Diferenciação</b></td><td>Bem diferenciada</td><td>Variável, até anaplásica</td></tr>
<tr><td><b>Atipias</b></td><td>Poucas ou ausentes</td><td>Marcantes</td></tr>
<tr><td><b>Metástase</b></td><td>Nunca</td><td>Pode ocorrer</td></tr>
</table>
<p>A <b>cápsula fibrosa</b> da neoplasia benigna não é um órgão novo: ela se forma porque o tumor cresce <b>empurrando</b> o parênquima vizinho, que atrofia e deposita colágeno ao redor.</p>
<p class="nota">Atenção à pegadinha mais frequente deste tópico: as provas trocam os adjetivos de lado, dizendo que a benigna é infiltrativa ou que a maligna forma cápsula. Leia qual palavra está ligada a qual.</p>

<h3>4. Como se nomeia um tumor</h3>
<pre class="flow">  TECIDO (raiz)  +  COMPORTAMENTO (sufixo)

  epitelial glandular  → adeno-      benigno: adenoma
                                     maligno: adenocarcinoma
  epitelial revestim.  →             benigno: papiloma
                                     maligno: carcinoma (escamoso, basocelular, urotelial)
  mesenquimal          → lipo-/leiomio-/osteo-/condro-/fibro-/angio-/linfangio-
                                     benigno: -oma   (lipoma, leiomioma)
                                     maligno: -sarcoma (lipossarcoma, leiomiossarcoma)</pre>
<p><b>Exceções malignas em “-oma”</b>, que caem sempre: <b>linfoma · melanoma · mesotelioma · seminoma · glioblastoma</b> e os <b>blastomas</b> (nefro-, neuro-, retino-, hepato-).</p>
<p>E os prefixos que descrevem o padrão: <b>cisto-</b> (com cavidades), <b>papilífero</b> (com projeções), <b>-cístico</b>. Assim, <b>cistoadenocarcinoma</b> = maligno + glandular + cístico.</p>

<h3>5. Origens que fogem do par epitelial/mesenquimal</h3>
<ul>
<li><b>Melanócito</b> (crista neural) → melanoma; benigno: <b>nevo</b></li>
<li><b>Glia</b> (neuroectoderma) → glioblastoma</li>
<li><b>Células germinativas</b> totipotentes → teratoma, seminoma, coriocarcinoma</li>
<li><b>Células blastematosas</b> (embrionárias) → nefro-, neuro-, retinoblastoma</li>
<li><b>Hematopoética</b> → linfoma (massa sólida) e leucemia (medula e sangue)</li>
</ul>
<p class="nota">Essas cinco origens são a fonte dos “intrusos” nas questões de lista: a prova monta três tumores mesenquimais corretos e acrescenta um melanoma ou um glioblastoma para ver se você lê a lista inteira.</p>
""",
 "comoCai": [
  {"tema": "Nódulo, cisto, pseudocisto e pólipo", "secao": 1,
   "dica": "Cisto TEM epitélio; pseudocisto NÃO tem. Nódulo é até 3 cm. Pólipo séssil = base ampla.",
   "ids": ["T28-1", "T28-5", "T27-21", "T30-24", "T31-19"]},
  {"tema": "Benigno × maligno", "secao": 3,
   "dica": "Expansivo e encapsulado = benigno. Infiltrativo e sem cápsula = maligno. As provas trocam os adjetivos de lado.",
   "ids": ["T28-3"]},
  {"tema": "Nomenclatura e origem tecidual", "secao": 4,
   "dica": "Melanoma é melanocítico e glioblastoma é glial — nenhum é mesenquimal. “-oma” não garante benignidade.",
   "ids": ["T29-7", "T28-6", "T30-24", "T31-11", "T32-27"]},
  {"tema": "Hamartoma e coristoma", "secao": 2,
   "dica": "Tecido do próprio órgão = hamartoma. Tecido fora do lugar = coristoma. Com nódulo vira “-oma”.",
   "ids": ["T29-18"]},
 ],
 "pegadinhas": [
  "“Pseudocisto apresenta revestimento epitelial”: <b>errado</b> — é justamente o que <b>não</b> tem. O <b>cisto</b> é que tem.",
  "“Nódulo é lesão sólida com mais de três centímetros”: <b>errado</b>, é com <b>até</b> 3 cm.",
  "“Neoplasias malignas têm crescimento expansivo e formam cápsula”: <b>invertido</b> — isso é da <b>benigna</b>.",
  "“Melanoma é tumor maligno de origem mesenquimal”: <b>errado</b>, é <b>MELANOCÍTICO</b> (crista neural).",
  "“Glioblastoma é mesenquimal”: <b>errado</b>, é <b>GLIAL</b>.",
  "“A terminação -oma indica benignidade”: <b>errado</b> quando o radical já indica malignidade (adenocarcinoma, linfoma, melanoma, blastoma).",
 ],
 "flash": [
  {"p": "Diferencie cisto de pseudocisto.", "r": "<b>Cisto</b>: cavidade patológica <b>revestida por epitélio</b>, com conteúdo líquido, pastoso ou gasoso. <b>Pseudocisto</b>: cavidade <b>sem</b> revestimento epitelial."},
  {"p": "Qual o limite de tamanho entre nódulo e massa?", "r": "<b>Nódulo</b> é a lesão sólida de <b>até 3 cm</b>; acima disso usa-se <b>massa</b> ou tumoração."},
  {"p": "Como se classifica um pólipo macroscopicamente?", "r": "Pela <b>base</b> (séssil = ampla · pediculado = com haste) e pela <b>superfície</b> (lisa × rugosa/verrucosa). O termo é descritivo e não indica benignidade."},
  {"p": "Diferencie hamartoma de coristoma.", "r": "<b>Hamartoma</b>: crescimento focal desorganizado de tecido <b>do próprio órgão</b>. <b>Coristoma</b>: tecido normal crescendo <b>em sítio onde não deveria existir</b>."},
  {"p": "Liste cinco características que separam neoplasia benigna de maligna.", "r": "<b>Crescimento</b> (expansivo × infiltrativo), <b>limites</b> (nítidos com cápsula × imprecisos sem cápsula), <b>diferenciação</b> (boa × variável), <b>atipias</b> (poucas × marcantes) e <b>metástase</b> (nunca × possível)."},
  {"p": "Quais neoplasias malignas terminam em “-oma”?", "r": "<b>Linfoma, melanoma, mesotelioma, seminoma, glioblastoma</b> e os <b>blastomas</b> (nefro-, neuro-, retino-, hepatoblastoma)."},
  {"p": "Qual a origem do melanoma e do glioblastoma?", "r": "<b>Melanoma</b>: melanocítica, de células da <b>crista neural</b>. <b>Glioblastoma</b>: <b>glial</b>, neuroectodérmica. Nenhum dos dois é mesenquimal."},
  {"p": "Decomponha o nome “cistoadenocarcinoma”.", "r": "<b>Cisto-</b> (com cavidades) + <b>adeno-</b> (glandular) + <b>carcinoma</b> (maligno epitelial) = neoplasia maligna epitelial glandular com formação de cistos."},
 ],
}

# ------------------------------------------------------------------ MIC
C["conteudo"]["MIC"] = {
 "titulo": "Microscopia — reconhecer o tipo histológico na lâmina",
 "fonte": FONTE,
 "essencial": [
  "<b>O ARRANJO revela a família</b>: blocos justapostos = <b>epitelial</b> · ductos e ácinos = <b>epitelial glandular</b> · fusiformes e matriz = <b>mesenquimal</b> · lençóis de células soltas = <b>hematopoética</b>.",
  "<b>Achados patognomônicos</b>: <b>sal com pimenta</b> → neuroendócrina · <b>pequenas, redondas e azuis com rosetas</b> → blastematosa · <b>pérola córnea e disceratose</b> → escamosa · <b>paliçada periférica</b> → basocelular.",
  "<b>Precisou de imuno-histoquímica para definir o tipo</b> → <b>ANAPLÁSICA</b>. É o gatilho da questão.",
  "<b>Atipias nucleares</b>: cariomegalia, anisocariose, hipercromatismo, nucléolo evidente, multinucleação, mitoses atípicas.",
  "<b>Atipias citológicas</b>: anisocitose, pleomorfismo, ↑ relação núcleo:citoplasma. <b>Arquiteturais</b>: perda de polaridade, desmoplasia, necrose, invasão.",
  "<b>Mesenquimais pelo arranjo</b>: espinha de peixe → fibrossarcoma · feixes entrecruzantes → leiomiossarcoma · estoriforme → dermatofibrossarcoma · paliçada → schwannoma.",
  "<b>Produtoras de matriz</b>: osteossarcoma (matriz óssea) · condrossarcoma (condroide) · lipossarcoma (vacúolos lipídicos).",
  "<b>Basocelular é roxo</b> (núcleos grandes, pouco citoplasma); <b>escamoso e papiloma são rosados</b> (produzem queratina).",
 ],
 "html": """
<h3>1. O método: olhe o arranjo antes da célula</h3>
<p class="lead">A maioria das questões desta prova se resolve em duas perguntas, nesta ordem: <b>como as células estão arranjadas?</b> e <b>há atipias?</b> A primeira dá o tipo histológico; a segunda, o comportamento biológico.</p>
<pre class="flow">  As células estão...
   ├ justapostas, em BLOCOS/ninhos ──────── EPITELIAL
   │    ├ formando ductos, túbulos, ácinos, mucina → GLANDULAR
   │    └ com queratina, pérolas, disceratose      → DE REVESTIMENTO
   ├ separadas por MATRIZ, fusiformes ───── MESENQUIMAL
   ├ soltas, em LENÇÓIS, sem coesão ─────── HEMATOPOÉTICA
   ├ pequenas, redondas, azuis, ROSETAS ─── BLASTEMATOSA
   ├ com cromatina SAL COM PIMENTA ──────── NEUROENDÓCRINA
   ├ com MELANINA, ninhos na derme ──────── MELANOCÍTICA
   ├ tecidos de VÁRIOS folhetos ─────────── GERMINATIVA
   └ sem padrão reconhecível (precisa IHQ) ─ ANAPLÁSICA</pre>

<h3>2. Os achados que fecham o diagnóstico sozinhos</h3>
<table>
<tr><th>Achado</th><th>Tipo histológico</th></tr>
<tr><td><b>Cromatina em “sal com pimenta”</b></td><td>Neuroendócrina</td></tr>
<tr><td><b>Células pequenas, redondas e azuis + rosetas</b></td><td>Blastematosa</td></tr>
<tr><td><b>Pérola córnea</b> / disceratose / pontes intercelulares</td><td>Epitelial de revestimento, escamoso</td></tr>
<tr><td><b>Células basaloides em paliçada periférica</b></td><td>Carcinoma basocelular</td></tr>
<tr><td><b>Ductos, túbulos, ácinos, mucina</b></td><td>Epitelial glandular</td></tr>
<tr><td><b>Lençóis de células com núcleo excêntrico</b></td><td>Hematopoética (plasmócito)</td></tr>
<tr><td><b>Matriz óssea / condroide / vacúolos lipídicos</b></td><td>Osteo- / condro- / lipossarcoma</td></tr>
<tr><td><b>“Precisou de imuno-histoquímica”</b></td><td>Anaplásica</td></tr>
</table>

<h3>3. Os arranjos mesenquimais</h3>
<ul>
<li><b>Espinha de peixe</b> (<i>herringbone</i>) — feixes em ângulo agudo → <b>fibrossarcoma</b></li>
<li><b>Feixes entrecruzantes</b> — em ângulo reto → <b>leiomiossarcoma</b></li>
<li><b>Estoriforme</b> — roda de carroça → <b>dermatofibrossarcoma</b></li>
<li><b>Paliçada</b> — núcleos alinhados → <b>schwannoma</b></li>
<li><b>Canais vasculares irregulares</b> → <b>hemangiossarcoma</b></li>
</ul>
<p class="nota">Cuidado com o formato celular nas alternativas: <b>fusiforme</b> é mesenquimal; <b>poliédrica</b> é epitelial. Várias questões acertam “mesenquimal” e erram o formato — ou o contrário.</p>

<h3>4. As três categorias de atipia</h3>
<table>
<tr><th>Nuclear</th><th>Citológica</th><th>Arquitetural</th></tr>
<tr><td>Cariomegalia<br>Anisocariose<br>Hipercromatismo<br>Nucléolo evidente<br>Multinucleação<br>Mitoses (típicas e atípicas)<br>Cromatina alterada</td>
<td>Anisocitose<br>Pleomorfismo<br>↑ relação núcleo:citoplasma</td>
<td>Perda de polaridade<br>Desmoplasia<br>Necrose<br>Hemorragia<br>Invasão<br>↑ celularidade</td></tr>
</table>
<p>Essa separação é cobrada diretamente (“uma nuclear, uma citológica e uma arquitetural, respectivamente”) e indiretamente, nas questões que pedem “características CITOLÓGICAS da imagem”.</p>
<p class="nota">A <b>mitose atípica</b> (tripolar, multipolar) é praticamente sinônimo de <b>malignidade</b> — indica instabilidade genômica. Já a mitose <b>típica</b> existe em tecido normal em proliferação e não é atipia.</p>

<h3>5. Pares benigno × maligno do mesmo tecido</h3>
<table>
<tr><th>Tecido</th><th>Benigno</th><th>Maligno</th></tr>
<tr><td>Adiposo</td><td>Lipoma (maduro, lobular, sem atipias)</td><td>Lipossarcoma (lipoblastos atípicos)</td></tr>
<tr><td>Cartilagem</td><td>Condroma (grupos isógenos preservados)</td><td>Condrossarcoma (condrócitos atípicos)</td></tr>
<tr><td>Vaso</td><td>Hemangioma (vasos bem diferenciados)</td><td>Hemangiossarcoma (canais irregulares, atipias)</td></tr>
<tr><td>Epitélio escamoso</td><td>Papiloma (não invade a derme)</td><td>Carcinoma escamoso (invade)</td></tr>
<tr><td>Melanócito</td><td>Nevo</td><td>Melanoma</td></tr>
</table>
<p class="lead">O <b>tipo histológico é o mesmo</b> nos dois lados de cada linha. O que muda é a presença de <b>atipias</b> e de <b>invasão</b>. Identifique primeiro o tecido, depois procure as atipias.</p>

<h3>6. As três lesões de pele que mais caem</h3>
<table>
<tr><th></th><th>Carcinoma basocelular</th><th>Carcinoma escamoso</th><th>Papiloma</th></tr>
<tr><td><b>Clínica</b></td><td>Nódulo <b>perolado</b>, telangiectasias, sangra fácil</td><td>Úlcera de <b>bordas elevadas</b>, endurecida</td><td>Lesão <b>verrucosa</b>, lento, assintomático</td></tr>
<tr><td><b>Cor na lâmina</b></td><td><b>Roxa</b> (basofílica)</td><td><b>Rosada</b> (queratina)</td><td><b>Rosada</b> (queratina)</td></tr>
<tr><td><b>Achado</b></td><td>Células basaloides em <b>paliçada</b></td><td><b>Pérola córnea</b>, disceratose</td><td>Projeções <b>digitiformes</b></td></tr>
<tr><td><b>Invade a derme?</b></td><td>Sim</td><td>Sim</td><td><b>Não</b></td></tr>
</table>
<p class="nota">O atalho de cor funciona no pequeno aumento: se a lesão é <b>roxa</b>, pense basocelular; se é <b>rosada</b>, pense escamoso ou papiloma — e aí a <b>invasão</b> separa os dois.</p>
""",
 "comoCai": [
  {"tema": "Identificar o tipo histológico pela lâmina", "secao": 1,
   "dica": "Olhe o ARRANJO primeiro: blocos = epitelial, matriz/fusiformes = mesenquimal, lençóis = hematopoética.",
   "ids": ["T27-3", "T27-9", "T27-14", "T27-20", "T28-8", "T28-10", "T28-15", "T29-1", "T29-11", "T29-17", "T29-20", "T30-2", "T30-11", "T30-16", "T31-16", "T31-24", "T31-25", "T32-3", "T32-18"]},
  {"tema": "Lesões de pele: basocelular, escamoso e papiloma", "secao": 6,
   "dica": "Roxo e em paliçada = basocelular. Rosado com pérola córnea = escamoso. Sem invadir a derme = papiloma.",
   "ids": ["T27-11", "T27-13", "T28-7", "T28-12", "T29-9", "T29-23", "T29-25", "T30-8", "T31-4", "T32-17", "T32-25"]},
  {"tema": "Categorias de atipia (nuclear, citológica, arquitetural)", "secao": 4,
   "dica": "Desmoplasia e necrose são arquiteturais; anisocitose e pleomorfismo são citológicas; cariomegalia é nuclear.",
   "ids": ["T27-12", "T28-9", "T28-19", "T30-6"]},
  {"tema": "Pares benigno × maligno do mesmo tecido", "secao": 5,
   "dica": "O tipo histológico é o mesmo; procure atipias e invasão para decidir o comportamento.",
   "ids": ["T27-19", "T28-14", "T29-8", "T29-24", "T32-1"]},
  {"tema": "Blastematosas, neuroendócrinas e germinativas", "secao": 2,
   "dica": "Pequenas, redondas e azuis com rosetas = blastematosa. Sal com pimenta = neuroendócrina. Tecidos de vários folhetos, todos maduros = teratoma maduro.",
   "ids": ["T27-1", "T27-24", "T29-15", "T30-17", "T31-5", "T31-9", "T31-13", "T31-18", "T32-2"]},
  {"tema": "Neoplasias produtoras de matriz", "secao": 3,
   "dica": "A célula tumoral PRODUZ a matriz: óssea (osteossarcoma), condroide (condrossarcoma), lipídica (lipossarcoma).",
   "ids": ["T27-18", "T28-20", "T30-5", "T31-12"]},
  {"tema": "Epitelial glandular × de revestimento", "secao": 2,
   "dica": "Ductos, túbulos e ácinos = glandular. Blocos, queratina e pérolas = revestimento.",
   "ids": ["T27-17", "T30-1", "T30-19", "T31-1", "T31-21", "T32-7", "T32-23"]},
 ],
 "pegadinhas": [
  "“Alto grau de diferenciação garante benignidade”: <b>errado</b>. Existem carcinomas bem diferenciados e claramente malignos.",
  "“A invasão define adenocarcinoma”: <b>errado</b>. Invasão define <b>malignidade</b>; adenocarcinoma exige <b>diferenciação glandular</b>.",
  "“Mesenquimal; células poliédricas”: <b>errado</b> — poliédrica é formato <b>epitelial</b>. Mesenquimal é <b>fusiforme</b>.",
  "“Sal com pimenta” aparecendo em alternativa de osteossarcoma ou de blastoma: é de <b>neuroendócrina</b> e serve só para derrubar a alternativa.",
  "“Centro germinativo” (do linfonodo) não tem relação com <b>neoplasia germinativa</b> (da gônada) — a semelhança de nomes é proposital.",
  "Quando duas alternativas trazem o <b>mesmo diagnóstico</b>, pare de pensar no diagnóstico: a diferença está no que a <b>marcação da imagem</b> aponta (círculo, retângulo, seta).",
 ],
 "flash": [
  {"p": "Como o arranjo celular revela a família do tumor?", "r": "<b>Blocos justapostos</b> → epitelial · <b>ductos/ácinos</b> → epitelial glandular · <b>fusiformes com matriz</b> → mesenquimal · <b>lençóis sem coesão</b> → hematopoética."},
  {"p": "O que significa cromatina em “sal com pimenta”?", "r": "Cromatina <b>finamente granular e heterogênea</b> — a marca das neoplasias <b>NEUROENDÓCRINAS</b>. Praticamente não aparece em outro tipo."},
  {"p": "Qual o gatilho que indica neoplasia anaplásica?", "r": "A frase <b>“necessidade de imuno-histoquímica para definir o tipo celular”</b>, ou a descrição de células <b>ora isoladas, ora em agrupamentos</b>, sem padrão reconhecível."},
  {"p": "Separe as atipias em nucleares, citológicas e arquiteturais.", "r": "<b>Nucleares</b>: cariomegalia, anisocariose, hipercromatismo, nucléolo evidente, multinucleação, mitoses. <b>Citológicas</b>: anisocitose, pleomorfismo, ↑ relação núcleo:citoplasma. <b>Arquiteturais</b>: perda de polaridade, desmoplasia, necrose, invasão."},
  {"p": "Associe cada arranjo mesenquimal ao seu tumor.", "r": "<b>Espinha de peixe</b> → fibrossarcoma · <b>feixes entrecruzantes</b> → leiomiossarcoma · <b>estoriforme</b> → dermatofibrossarcoma · <b>paliçada</b> → schwannoma."},
  {"p": "Como diferenciar carcinoma basocelular de escamoso na lâmina?", "r": "O <b>basocelular</b> é <b>roxo</b> (células basaloides, núcleos grandes, pouco citoplasma) e se dispõe <b>em paliçada</b>. O <b>escamoso</b> é <b>rosado</b> porque produz <b>queratina</b>, com <b>pérolas córneas</b> e disceratose."},
  {"p": "O que caracteriza as neoplasias blastematosas?", "r": "Células <b>pequenas, redondas e azuis</b> formando <b>estruturas rosetoides</b>, de origem embrionária. São os “small round blue cell tumors” da infância: retino-, neuro-, nefroblastoma."},
  {"p": "O que define uma neoplasia produtora de matriz?", "r": "Que a <b>própria célula tumoral produza a matriz</b> — óssea no <b>osteossarcoma</b>, condroide no <b>condrossarcoma</b>, lipídica no <b>lipossarcoma</b>."},
  {"p": "Por que as hematopoéticas formam lençóis?", "r": "Porque as células do sangue <b>não aderem umas às outras</b> — não têm junções. Por isso não formam blocos, ductos nem feixes, e se espalham difusamente."},
  {"p": "O que distingue papiloma de carcinoma escamoso?", "r": "A <b>INVASÃO da derme</b>. O papiloma é benigno, bem diferenciado, com projeções digitiformes e hiperqueratose, mas <b>não ultrapassa a membrana basal</b>."},
 ],
}

# ------------------------------------------------------------------ CAR
C["conteudo"]["CAR"] = {
 "titulo": "Carcinogênese — químicos, físicos, virais e os genes",
 "fonte": FONTE,
 "essencial": [
  "<b>Proto-oncogene</b> → mutado vira <b>oncogene</b>: <b>ganho de função, DOMINANTE, um alelo basta</b>. <b>Supressor tumoral</b>: <b>perda de função, RECESSIVO, dois alelos</b> (<i>two-hit</i>).",
  "<b>Terceira classe</b>: <b>genes de mobilidade</b> (adesão, motilidade, MMPs). Sem alterá-los o tumor cresce <b>expansivo</b>; com eles, torna-se <b>invasivo</b>.",
  "<b>p53 é SUPRESSOR</b>, não oncogene — é a troca mais cobrada. Ela induz <b>p21</b> (CDKI, freio em G1/S), estimula <b>reparo</b> e as pró-apoptóticas <b>BAX e BAK</b>.",
  "<b>Benzopireno</b> (tabaco) → adutos de DNA → <b>transversão G:T</b>. <b>Aminas aromáticas</b> → <b>bexiga</b>. <b>Alquilantes</b> → adição de grupos alquila. <b>Aflatoxina B1</b> → TP53 <b>códon 249</b>.",
  "<b>UV</b> → <b>dímeros de pirimidina</b> → reparo por excisão de nucleotídeos. Exposição <b>cumulativa</b> → carcinomas; <b>intermitente e intensa</b> → melanoma.",
  "<b>HPV</b>: <b>E6 degrada p53</b> (e ativa telomerase) · <b>E7 inativa Rb</b> (libera E2F). <b>EBV</b>: LMP1 = CD40 sempre ativo → mitógeno policlonal → <b>t(8;14) do MYC</b>.",
  "<b>HBV/HCV e H. pylori</b>: mecanismo <b>indireto</b> — inflamação crônica, ERO e regeneração compensatória.",
  "<b>Epigenética</b>: <b>hipermetilação de supressor</b> o silencia; <b>hipometilação de proto-oncogene</b> o ativa. <b>MicroRNAs</b> são <b>não codantes</b> e bloqueiam a tradução.",
 ],
 "html": """
<h3>1. As três classes de genes do câncer</h3>
<table>
<tr><th></th><th>Proto-oncogene</th><th>Supressor tumoral</th><th>Genes de mobilidade</th></tr>
<tr><td><b>Função normal</b></td><td>Acelerar proliferação</td><td>Frear ciclo, reparar DNA, induzir apoptose</td><td>Adesão, motilidade, matriz</td></tr>
<tr><td><b>Mutação</b></td><td><b>Ganho</b> de função</td><td><b>Perda</b> de função</td><td>Perda de adesão, ganho de MMP</td></tr>
<tr><td><b>Herança celular</b></td><td><b>Dominante</b> (1 alelo)</td><td><b>Recessiva</b> (2 alelos)</td><td>—</td></tr>
<tr><td><b>Exemplos</b></td><td>RAS, MYC, EGFR, HER2</td><td>TP53, RB, APC, BRCA</td><td>Caderinas, integrinas, MMPs</td></tr>
</table>
<p class="lead">Regra que resolve a maioria das questões: <b>ganhou alguma capacidade → oncogene</b>; <b>perdeu alguma função → supressor</b>.</p>
<p class="nota">A terceira classe explica uma questão clássica: uma célula com Rb, p53 e RAS alterados, mas com <b>genes de mobilidade intactos</b>, é <b>neoplásica com crescimento EXPANSIVO</b> — prolifera, mas não invade.</p>

<h3>2. As vias de APC e TP53</h3>
<pre class="flow">  APC (via Wnt)
    normal:  APC → degrada β-catenina → sem sinal proliferativo
    mutado:  β-catenina ACUMULA → núcleo → genes de proliferação
             (polipose adenomatosa familiar, câncer colorretal)

  TP53 ("guardiã do genoma")
    dano no DNA → p53 ↑ → p21 (CDKI) → trava G1/S
                        → reparo do DNA
                        → BAX e BAK → apoptose
    mutado/degradado: sem freio, sem reparo, sem apoptose</pre>

<h3>3. Carcinógenos químicos</h3>
<table>
<tr><th>Agente</th><th>Mecanismo</th><th>Neoplasia</th></tr>
<tr><td><b>Benzopireno</b> (HPA, tabaco)</td><td>Ativação pelo P-450 → epóxidos → <b>adutos de DNA</b> → <b>transversão G:T</b> no TP53</td><td>Pulmão</td></tr>
<tr><td><b>Aminas aromáticas</b> (β-naftilamina, benzidina)</td><td>Ativação hepática → glicuronidação → <b>glicuronidase urinária</b> libera o metabólito</td><td><b>Bexiga</b></td></tr>
<tr><td><b>Alquilantes</b> (ciclofosfamida)</td><td><b>Adição covalente de grupos alquila</b> ao DNA; ação <b>direta</b></td><td>Leucemias e linfomas secundários</td></tr>
<tr><td><b>Aflatoxina B1</b></td><td>Mutação no <b>códon 249 do TP53</b></td><td>Hepatocarcinoma</td></tr>
<tr><td><b>Asbesto</b></td><td>Inflamação crônica</td><td>Mesotelioma, pulmão</td></tr>
</table>
<p class="nota">O mecanismo das aminas aromáticas é cobrado porque explica <b>por que o tumor é na bexiga</b>: a substância é ativada no fígado, inativada por conjugação, e <b>reativada na urina</b> pela glicuronidase.</p>

<h3>4. Carcinógenos físicos</h3>
<ul>
<li><b>Radiação ultravioleta</b> (não ionizante) → <b>dímeros de pirimidina</b> → reparados pela <b>excisão de nucleotídeos</b>. Falha nesse reparo = <b>xeroderma pigmentoso</b>.</li>
<li><b>Radiação ionizante</b> → <b>quebras de fita dupla</b> e radicais livres → leucemias, tireoide.</li>
</ul>
<p>Padrão de exposição solar: <b>cumulativa</b> (trabalhador rural) → carcinoma <b>basocelular e espinocelular</b> · <b>intensa e intermitente</b> (bronzeamento, queimaduras) → <b>melanoma</b>.</p>

<h3>5. Carcinógenos virais</h3>
<table>
<tr><th>Vírus</th><th>Mecanismo</th><th>Neoplasia</th></tr>
<tr><td><b>HPV</b></td><td><b>Integração</b> do genoma → perde E2 → <b>E6 degrada p53</b> (+ telomerase) e <b>E7 inativa Rb</b></td><td>Colo do útero, anogenital, orofaringe; papilomas</td></tr>
<tr><td><b>EBV</b></td><td><b>LMP1</b> = CD40 constitutivamente ativo → <b>mitógeno policlonal</b> de células B → favorece a <b>t(8;14)</b> do MYC</td><td>Burkitt, nasofaríngeo</td></tr>
<tr><td><b>HBV / HCV</b></td><td><b>Inflamação crônica</b> → ERO → regeneração compensatória → dano genômico</td><td>Hepatocarcinoma</td></tr>
<tr><td><b>HTLV-1</b></td><td>Proteína <b>TAX</b></td><td>Leucemia/linfoma de células T</td></tr>
<tr><td><b>H. pylori</b> (bactéria)</td><td>Inflamação crônica + gene <b>CagA</b>; proliferação policlonal de células B</td><td>Adenocarcinoma gástrico e <b>linfoma MALT</b></td></tr>
</table>
<p class="nota">Separe os dois modos: <b>DIRETO</b> (HPV, EBV, HTLV — proteínas virais que mexem no ciclo) × <b>INDIRETO</b> (HBV, HCV, H. pylori — inflamação crônica que cria o ambiente).</p>

<h3>6. Translocações: dois mecanismos diferentes</h3>
<pre class="flow">  TROCA DE PROMOTOR                  GENE DE FUSÃO
  o proto-oncogene cai sob um        dois genes se fundem e geram
  promotor forte → superexpressão    uma proteína quimérica NOVA
  a proteína continua NORMAL

  t(8;14) MYC + IgH                  t(9;22) BCR-ABL
  → linfoma de Burkitt               → leucemia mieloide crônica</pre>

<h3>7. Epigenética</h3>
<ul>
<li><b>Metilação SILENCIA</b>. Logo: <b>hipermetilação de supressor</b> = o desliga = câncer; <b>hipometilação de proto-oncogene</b> = o liberta = câncer.</li>
<li><b>MicroRNAs</b> são <b>RNAs NÃO CODANTES</b> de 21–23 <b>nucleotídeos</b> (não aminoácidos). Ligam-se ao RNAm e <b>bloqueiam a tradução</b>.</li>
<li>Alterações epigenéticas <b>não mudam a sequência do DNA</b> e são <b>reversíveis</b> — por isso são alvo terapêutico.</li>
</ul>
""",
 "comoCai": [
  {"tema": "Oncogene × supressor × gene de mobilidade", "secao": 1,
   "dica": "Ganhou função = oncogene (dominante). Perdeu = supressor (recessivo). p53 é SUPRESSOR.",
   "ids": ["T27-6", "T27-7", "T28-21", "T28-22", "T29-16", "T30-4", "T30-12", "T31-2", "T31-6", "T31-8", "T31-10", "T32-10", "T32-13", "T32-14", "T32-26"]},
  {"tema": "HPV: E6 e E7", "secao": 5,
   "dica": "E6 degrada p53 (perde apoptose e reparo, ganha telomerase). E7 inativa Rb (solta E2F).",
   "ids": ["T27-15", "T28-11", "T28-25"]},
  {"tema": "Carcinógenos químicos e seus órgãos-alvo", "secao": 3,
   "dica": "Benzopireno → adutos e transversão G:T. Amina aromática → bexiga. Alquilante → grupos alquila.",
   "ids": ["T27-2", "T28-2", "T29-5", "T29-10"]},
  {"tema": "Vírus oncogênicos", "secao": 5,
   "dica": "Direto: HPV (E6/E7), EBV (LMP1), HTLV (TAX). Indireto: HBV, HCV e H. pylori (inflamação crônica).",
   "ids": ["T27-5", "T27-25", "T29-22"]},
  {"tema": "Translocações e MYC", "secao": 6,
   "dica": "Burkitt é troca de promotor (MYC superexpresso); LMC é gene de fusão (BCR-ABL).",
   "ids": ["T29-21", "T30-18", "T31-17", "T32-24"]},
  {"tema": "UV, dímeros de pirimidina e pele", "secao": 4,
   "dica": "UV forma dímeros de pirimidina. Exposição cumulativa → carcinomas; intermitente → melanoma.",
   "ids": ["T27-16", "T28-17"]},
  {"tema": "Epigenética e microRNA", "secao": 7,
   "dica": "Metilação silencia. MicroRNA é não codante e bloqueia a tradução.",
   "ids": ["T30-22", "T32-11"]},
 ],
 "pegadinhas": [
  "“O oncogene mais associado a neoplasias é o p53”: <b>errado</b> — a <b>p53 é SUPRESSOR TUMORAL</b>. O dado dos 50% está certo, o rótulo não.",
  "“Oncogenes estão associados a duplicação e reparo do DNA”: <b>errado</b> — reparo é função de <b>supressores</b> e genes de reparo.",
  "“MicroRNAs codificam proteínas de 21 a 23 aminoácidos”: <b>errado</b> — são <b>não codantes</b>, de 21 a 23 <b>nucleotídeos</b>.",
  "“Sem p53 há diminuição de Bcl-2, que é pró-apoptótica”: <b>duas trocas</b> — quem diminui são <b>BAX e BAK</b>, e a <b>Bcl-2 é ANTI-apoptótica</b>.",
  "“A mutação do EGFR é de gene de mobilidade porque há células nos linfonodos”: <b>errado</b> — EGFR é <b>receptor de crescimento</b>, proto-oncogene.",
  "“Hipometilação de proto-oncogene reduz o risco de câncer”: <b>invertido</b> — ela <b>aumenta</b> a expressão do proto-oncogene.",
  "Aflatoxina B1 no códon 249 do TP53 aparece como distrator nas questões de <b>HBV</b>: os dois causam hepatocarcinoma, mas por mecanismos diferentes.",
 ],
 "flash": [
  {"p": "Diferencie oncogene de gene supressor tumoral.", "r": "<b>Oncogene</b>: ganho de função, <b>dominante</b>, basta <b>um alelo</b>. <b>Supressor</b>: perda de função, <b>recessivo</b>, precisa dos <b>dois alelos</b> (hipótese dos dois golpes de Knudson)."},
  {"p": "O que são genes de mobilidade e por que importam?", "r": "São os genes de <b>adesão, motilidade e degradação da matriz</b> (caderinas, integrinas, MMPs). Sem alterá-los o tumor cresce <b>expansivo</b>; com eles, torna-se <b>invasivo</b> e metastatiza."},
  {"p": "Qual a via do APC e o que acontece quando ele é mutado?", "r": "O APC atua na via <b>Wnt</b>, facilitando a <b>degradação da β-catenina</b>. Mutado, a <b>β-catenina se acumula</b>, vai ao núcleo e ativa genes de proliferação — base do câncer colorretal e da PAF."},
  {"p": "Quais as quatro funções da p53?", "r": "Travar o ciclo em <b>G1/S</b> (induzindo a <b>p21</b>, uma CDKI), estimular o <b>reparo do DNA</b>, induzir <b>senescência</b> e disparar <b>apoptose</b> (via BAX e BAK)."},
  {"p": "Qual o mecanismo do benzopireno?", "r": "É um <b>hidrocarboneto policíclico aromático</b> de ação <b>indireta</b>: ativado pelo <b>citocromo P-450</b> em epóxidos, forma <b>adutos de DNA</b> e causa <b>transversão G:T</b>, com alvo no TP53."},
  {"p": "Por que as aminas aromáticas causam câncer de bexiga?", "r": "São ativadas no <b>fígado</b> e inativadas por <b>glicuronidação</b>; na urina, a <b>glicuronidase</b> as <b>desconjuga</b>, liberando o metabólito reativo em contato direto com o <b>urotélio</b>."},
  {"p": "O que fazem as oncoproteínas E6 e E7 do HPV?", "r": "<b>E6</b> degrada a <b>p53</b> (perda de reparo e apoptose) e ativa a <b>telomerase</b>. <b>E7</b> inativa a <b>Rb</b>, liberando o <b>E2F</b>, e bloqueia p21 e p27."},
  {"p": "Como o EBV contribui para o linfoma de Burkitt?", "r": "A <b>LMP1</b> mimetiza um <b>CD40 constitutivamente ativo</b>, funcionando como <b>mitógeno policlonal</b> de células B. Essa proliferação favorece a <b>t(8;14)</b>, que superexpressa o <b>MYC</b>."},
  {"p": "Qual a diferença entre o mecanismo do HPV e o do HBV?", "r": "O <b>HPV</b> age de forma <b>DIRETA</b>, com oncoproteínas que inativam p53 e Rb. O <b>HBV</b> age de forma <b>INDIRETA</b>: inflamação crônica, espécies reativas de oxigênio e regeneração compensatória."},
  {"p": "Distinga os dois tipos de translocação oncogênica.", "r": "<b>Troca de promotor</b>: o proto-oncogene cai sob promotor forte e é superexpresso, com proteína normal — <b>t(8;14) do MYC</b>. <b>Gene de fusão</b>: dois genes se fundem gerando proteína quimérica — <b>BCR-ABL</b>."},
  {"p": "Como a metilação do DNA participa da oncogênese?", "r": "<b>Metilação silencia</b>. Assim, <b>hipermetilar um supressor</b> o desliga, e <b>hipometilar um proto-oncogene</b> o ativa — ambos favorecem o câncer, sem alterar a sequência do DNA."},
 ],
}

# ------------------------------------------------------------------ MET
C["conteudo"]["MET"] = {
 "titulo": "Metástase — a cascata, passo a passo",
 "fonte": FONTE,
 "essencial": [
  "Cascata: <b>↓E-caderina (TEM) → MMPs degradam a matriz → intravasamento → sobreviver na circulação → extravasamento → nicho pré-metastático</b>.",
  "<b>TEM</b>: <b>↓ E-caderina</b> e <b>↑ vimentina</b>, comandadas por <b>SNAIL, SLUG e TWIST</b>. A célula fica <b>móvel e invasiva</b>.",
  "<b>MMPs</b> degradam a matriz; os <b>TIMPs</b> são seus inibidores. O que favorece a invasão é <b>↑MMP com ↓TIMP</b>.",
  "<b>Membrana basal = colágeno tipo IV</b>. O conjuntivo intersticial é <b>tipo I</b>.",
  "<b>Anoiquia</b> = apoptose por <b>perda de ancoragem</b>. A célula metastática precisa <b>ESCAPAR</b> dela, não sofrê-la.",
  "<b>Nicho pré-metastático</b>: o tumor primário <b>prepara o órgão distante ANTES</b> de enviar as células — a versão moderna de “semente e solo”.",
  "<b>Carcinomas</b> preferem a via <b>linfática</b>; <b>sarcomas</b>, a <b>hematogênica</b> — mas as duas <b>coexistem</b>.",
  "Macroscopia da metástase: <b>nódulos múltiplos, bem delimitados, de tamanhos diversos</b>, na superfície e na intimidade do órgão.",
 ],
 "html": """
<h3>1. A cascata metastática</h3>
<pre class="flow">  1. PERDER ADESÃO ........ ↓ E-caderina (transição epitélio-mesenquimal)
  2. DEGRADAR A MATRIZ .... MMPs (↑) contra TIMPs (↓)
                            membrana basal = colágeno IV
                            interstício    = colágeno I
  3. INTRAVASAMENTO ....... entrar no vaso (ativo, com integrinas)
  4. SOBREVIVER ........... escapar da ANOIQUIA e das células NK
  5. EXTRAVASAMENTO ....... sair do vaso no órgão-alvo
  6. COLONIZAR ............ NICHO PRÉ-METASTÁTICO já preparado</pre>
<p class="lead">Cada etapa é um obstáculo, e a célula precisa vencer todos. É por isso que milhões de células tumorais circulam e pouquíssimas geram metástase.</p>

<h3>2. Transição epitélio-mesenquimal (TEM)</h3>
<table>
<tr><th></th><th>Antes (epitelial)</th><th>Depois (mesenquimal)</th></tr>
<tr><td><b>E-caderina</b></td><td>Alta</td><td><b>Baixa</b></td></tr>
<tr><td><b>Vimentina</b></td><td>Baixa</td><td><b>Alta</b></td></tr>
<tr><td><b>Forma</b></td><td>Poliédrica, polarizada</td><td>Alongada, fusiforme</td></tr>
<tr><td><b>Comportamento</b></td><td>Fixa, aderida</td><td><b>Móvel e invasiva</b></td></tr>
</table>
<p>Comandam o programa os fatores de transcrição <b>SNAIL, SLUG e TWIST</b>.</p>
<p class="nota">Nas questões de TEM, se a alternativa termina dizendo que o tumor fica <b>menos</b> invasivo ou <b>mais</b> aderido, pode descartar — ela inverteu o sentido.</p>

<h3>3. MMPs e TIMPs</h3>
<ul>
<li><b>MMPs</b> (metaloproteinases da matriz) — degradam <b>colágeno, laminina e fibronectina</b>, abrindo caminho pela membrana basal e pelo interstício.</li>
<li><b>TIMPs</b> — <b>inibidores teciduais</b> das MMPs, os freios fisiológicos.</li>
<li>O que importa é o <b>equilíbrio</b>: invasão agressiva = <b>↑ MMP</b> com <b>↓ TIMP</b>.</li>
</ul>
<p>Existe ainda o <b>movimento ameboide</b>: a célula muda de conformação e se insinua <b>entre</b> as fibras da matriz sem destruí-las, como fazem os leucócitos. É uma alternativa à degradação enzimática.</p>

<h3>4. Anoiquia e receptores de dependência</h3>
<p><b>Anoiquia</b> (do grego, “sem lar”) é a <b>apoptose desencadeada pela perda de ancoragem</b> à matriz. É um mecanismo de segurança: impede que células epiteliais sobrevivam fora do lugar.</p>
<p>Os <b>receptores de dependência</b> explicam o mecanismo: só mantêm a célula viva enquanto recebem seu ligante; sem ele, disparam apoptose. Clones que <b>deletaram ou inativaram</b> esses receptores — ou que <b>trocaram suas integrinas</b> — sobrevivem soltos e são justamente os que metastatizam.</p>
<p class="nota">Direção que a prova testa: a anoiquia <b>dificulta</b> a metástase. Toda alternativa que diga que ela a <b>favorece</b> está errada.</p>

<h3>5. Nicho pré-metastático</h3>
<p>O tumor primário <b>prepara o órgão-alvo antes</b> de enviar as células, por meio de fatores solúveis e vesículas extracelulares: recruta células mieloides, remodela a matriz e altera a vasculatura local.</p>
<p>É a versão moderna da hipótese <b>“semente e solo” (<i>seed and soil</i>)</b> de Paget, e explica o <b>tropismo</b> de cada tumor:</p>
<ul>
<li><b>Mama e próstata</b> → osso (esqueleto axial, pela medula vermelha e pelo plexo de Batson)</li>
<li><b>Colorretal</b> → fígado (drenagem portal)</li>
<li><b>Sarcomas</b> → pulmão (primeiro leito capilar após a cava)</li>
</ul>

<h3>6. Vias de disseminação e macroscopia</h3>
<table>
<tr><th>Via</th><th>Típica de</th></tr>
<tr><td><b>Linfática</b></td><td>Carcinomas (linfonodo sentinela, cadeias regionais)</td></tr>
<tr><td><b>Hematogênica</b></td><td>Sarcomas — e também carcinomas, como a metástase óssea da mama</td></tr>
<tr><td><b>Cavidades (transcelômica)</b></td><td>Ovário, estômago → peritônio</td></tr>
<tr><td><b>Perineural</b></td><td>Próstata, pâncreas, adenoide cístico</td></tr>
<tr><td><b>Contiguidade</b></td><td>Invasão local direta</td></tr>
</table>
<p>Na <b>macroscopia</b>, a metástase se apresenta como <b>nódulos múltiplos, bem delimitados, de tamanhos diversos</b>, na superfície e na intimidade do órgão — frequentemente com <b>umbilicação central</b> por necrose.</p>
<p class="nota">Duas afirmações absolutas que aparecem como distratores e são sempre falsas: que o envolvimento linfonodal <b>exclui</b> a via hematogênica (elas coexistem) e que a disseminação dos carcinomas é <b>sempre</b> perineural.</p>

<h3>7. A metástase conserva o tipo do primário</h3>
<p>Esse é o princípio que permite <b>rastrear o sítio primário</b> pela histologia da metástase: cartilagem atípica no pulmão aponta <b>condrossarcoma</b>; lipoblastos atípicos apontam <b>lipossarcoma</b>.</p>
<p class="nota">Mas atenção ao contraexemplo que a prova usa: nódulos pulmonares em paciente oncológico <b>podem não ser metástase</b>. Uma das questões traz a lâmina de <b>broncopneumonia</b> — infiltrado neutrofílico difuso — justamente para treinar o diferencial. Deixe a lâmina decidir, não a história.</p>
""",
 "comoCai": [
  {"tema": "TEM, E-caderina e caderinas", "secao": 2,
   "dica": "↓ E-caderina e ↑ vimentina. Toda alternativa que diga que a perda de caderina dificulta a metástase está invertida.",
   "ids": ["T27-4", "T28-18", "T28-24", "T30-15", "T32-6", "T32-22"]},
  {"tema": "MMPs, TIMPs e colágeno", "secao": 3,
   "dica": "MMP degrada, TIMP inibe. Invasão = ↑MMP com ↓TIMP. Membrana basal é colágeno tipo IV.",
   "ids": ["T29-3", "T29-4", "T30-15", "T31-23", "T32-15"]},
  {"tema": "Anoiquia e receptores de dependência", "secao": 4,
   "dica": "Anoiquia é apoptose por perda de ancoragem — a célula metastática precisa ESCAPAR dela.",
   "ids": ["T29-6", "T28-24"]},
  {"tema": "Nicho pré-metastático", "secao": 5,
   "dica": "O tumor primário prepara o órgão-alvo ANTES de enviar as células.",
   "ids": ["T29-12"]},
  {"tema": "Vias de disseminação e macroscopia", "secao": 6,
   "dica": "Linfática e hematogênica coexistem. Metástase macroscópica = nódulos múltiplos, bem delimitados, de tamanhos diversos.",
   "ids": ["T27-23", "T30-25", "T32-4", "T32-21"]},
  {"tema": "A metástase conserva o tipo histológico do primário", "secao": 7,
   "dica": "Mas confirme na lâmina: uma das questões traz broncopneumonia no lugar da metástase esperada.",
   "ids": ["T27-10", "T30-10", "T30-20"]},
 ],
 "pegadinhas": [
  "“Expressão aumentada de caderinas favorece a metástase”: <b>invertido</b> — é a <b>redução</b> que solta a célula.",
  "“Apoptose por anoiquia favorece a metástase”: <b>invertido</b> — a anoiquia <b>mata</b> a célula desgarrada; a metastática precisa escapar dela.",
  "“O aumento das MMPs inibe a degradação da matriz”: <b>invertido</b> — MMP <b>degrada</b>.",
  "“O aumento de TIMP favorece a metástase”: <b>errado</b> — TIMP é o <b>inibidor</b> das MMPs.",
  "“Membrana basal é colágeno tipo I”: <b>errado</b>, é <b>tipo IV</b>. O tipo I é do conjuntivo intersticial.",
  "“A presença de linfonodos acometidos exclui a disseminação hematogênica”: <b>errado</b> — as duas vias coexistem.",
  "“O extravasamento é fluxo passivo por fenestrações”: <b>errado</b> — é processo <b>ativo</b>, com integrinas e selectinas.",
 ],
 "flash": [
  {"p": "Descreva as seis etapas da cascata metastática.", "r": "<b>1</b> perda de adesão (↓E-caderina, TEM) · <b>2</b> degradação da matriz (MMPs) · <b>3</b> intravasamento · <b>4</b> sobrevivência na circulação (escapar da anoiquia e das NK) · <b>5</b> extravasamento · <b>6</b> colonização do nicho pré-metastático."},
  {"p": "Qual a assinatura molecular da TEM?", "r": "<b>↓ E-caderina</b> (perde adesão) e <b>↑ vimentina</b> (ganha fenótipo mesenquimal), comandadas por <b>SNAIL, SLUG e TWIST</b>. A célula fica móvel e invasiva."},
  {"p": "Qual a relação entre MMPs e TIMPs?", "r": "As <b>MMPs degradam</b> a matriz extracelular; os <b>TIMPs</b> são seus <b>inibidores</b> fisiológicos. O comportamento invasivo resulta de <b>↑MMP com ↓TIMP</b>."},
  {"p": "Que colágeno predomina na membrana basal?", "r": "<b>Tipo IV</b>. O conjuntivo intersticial é <b>tipo I</b>; a reticulina é <b>tipo III</b>; a cartilagem, <b>tipo II</b>."},
  {"p": "O que é anoiquia?", "r": "A <b>apoptose induzida pela perda de ancoragem</b> à matriz. Funciona como mecanismo de segurança, e a célula metastática só sobrevive porque consegue <b>escapar</b> dela."},
  {"p": "O que é o nicho pré-metastático?", "r": "O <b>preparo do órgão-alvo pelo tumor primário ANTES</b> da chegada das células, por fatores solúveis e vesículas. É a versão moderna da hipótese de “semente e solo” e explica o tropismo de cada tumor."},
  {"p": "Qual via de disseminação é típica de carcinomas e qual de sarcomas?", "r": "<b>Carcinomas</b> → preferencialmente <b>linfática</b>. <b>Sarcomas</b> → preferencialmente <b>hematogênica</b>. Mas as duas vias <b>coexistem</b>, como na metástase óssea do câncer de mama."},
  {"p": "Como a metástase se apresenta macroscopicamente?", "r": "Como <b>nódulos múltiplos, bem delimitados, de tamanhos diversos</b>, na superfície e na intimidade do órgão, muitas vezes com <b>umbilicação central</b> por necrose."},
  {"p": "Por que o esqueleto axial é sítio preferencial de metástase da mama?", "r": "Por conter <b>medula óssea vermelha</b> — rica em vasos e fatores de crescimento, um nicho favorável — e pelo <b>plexo venoso vertebral de Batson</b>, sem válvulas."},
 ],
}

# ------------------------------------------------------------------ IMU
C["conteudo"]["IMU"] = {
 "titulo": "Imunologia tumoral, microambiente e terapia",
 "fonte": FONTE,
 "essencial": [
  "<b>Antígenos exclusivos (específicos)</b>: só no tumor. <b>Associados</b>: existem em células normais, com expressão alterada — é o caso dos <b>oncofetais AFP e CEA</b> e do <b>PSA</b>.",
  "A defesa antitumoral é <b>CELULAR</b>: <b>linfócitos T CD8</b> e <b>células NK</b>. Anticorpos têm pouca eficácia, porque o tumor <b>altera seus epítopos</b> e <b>endocita</b> a imunoglobulina.",
  "<b>MHC-I apresenta para CD8</b>; <b>MHC-II para CD4</b>. Perder o MHC-I esconde do CD8, mas <b>expõe à NK</b>.",
  "<b>Imunoedição</b> e seus três “Es”: <b>Eliminação → Equilíbrio → Evasão (escape)</b>.",
  "<b>Evasão</b>: ↓MHC-I · <b>PD-L1</b> · citocinas <b>TGF-β e IL-10</b> · macrófagos <b>M2</b> · <b>Tregs</b> · <b>mascaramento antigênico</b> por mucinas.",
  "<b>PD-1</b> é o receptor (no linfócito T); <b>PD-L1</b> é o ligante (no tumor). A ligação causa <b>ANERGIA</b>, não apoptose — por isso o <b>anti-PD-1</b> consegue reativar.",
  "<b>Efeito Warburg</b>: glicólise mesmo com oxigênio → <b>lactato</b> → acidificação → <b>inibe linfócitos T e NK</b>. Reflete-se na <b>LDH</b> alta e no <b>PET-FDG</b>.",
  "<b>Quimioterapia</b>: <b>neoadjuvante</b> antes da cirurgia · <b>adjuvante</b> depois · <b>curativa</b> busca erradicar · <b>paliativa</b> controla sintomas.",
 ],
 "html": """
<h3>1. Antígenos tumorais</h3>
<table>
<tr><th></th><th>Exclusivos (específicos)</th><th>Associados</th></tr>
<tr><td><b>Onde existem</b></td><td><b>Só</b> na célula tumoral</td><td>Também em células normais</td></tr>
<tr><td><b>Origem</b></td><td>Mutações próprias do tumor, proteínas virais</td><td>Expressão alterada em quantidade, local ou momento</td></tr>
<tr><td><b>Exemplos</b></td><td>Antígenos de mutação, E6/E7 do HPV</td><td><b>AFP, CEA</b> (oncofetais), <b>PSA</b>, CA 125</td></tr>
</table>
<p class="nota">A troca mais cobrada: dizer que <b>AFP e CEA são específicos</b>. Eles são <b>oncofetais</b>, ou seja, proteínas do <b>feto</b> reexpressas pelo tumor — portanto <b>associados</b>.</p>
<p>Consequência prática: como os associados também aparecem em tecido normal, não servem para <b>diagnóstico</b> isolado nem para <b>rastreamento populacional</b> — servem para <b>monitorar</b> doença já conhecida.</p>

<h3>2. Quem defende e quem atrapalha</h3>
<table>
<tr><th>Antitumoral</th><th>Pró-tumoral</th></tr>
<tr><td>Linfócito <b>T CD8</b><br>Células <b>NK</b><br>Macrófagos <b>M1</b><br><b>IFN-γ</b>, <b>IL-12</b>, TNF-α</td>
<td><b>PD-L1</b><br><b>TGF-β</b>, <b>IL-10</b><br>Macrófagos <b>M2</b><br><b>Tregs</b><br>↓ MHC-I<br>Lactato (acidose)</td></tr>
</table>
<p>A defesa é <b>celular</b>. Os <b>anticorpos</b> têm pouca eficácia porque a célula tumoral <b>altera seus epítopos de superfície</b> e ainda <b>endocita</b> a imunoglobulina ligada — uma das razões da dificuldade em produzir vacinas antitumorais.</p>
<p class="nota">O dilema do MHC-I: perdê-lo esconde a célula do <b>CD8</b>, mas a expõe à <b>NK</b>, que ataca justamente quem não apresenta MHC-I. O tumor precisa resolver os dois problemas ao mesmo tempo.</p>

<h3>3. Imunoedição — os três “Es”</h3>
<pre class="flow">  ELIMINAÇÃO ──► EQUILÍBRIO ──► EVASÃO (escape)
  a vigilância    clones sobrevivem   emergem variantes
  funciona e      contidos sob        resistentes (↓MHC-I,
  destrói         pressão imune       PD-L1, TGF-β) e o
                                      tumor cresce</pre>
<p>O sistema imune não apenas <b>elimina</b>: ele também <b>“edita”</b> o tumor, selecionando os clones capazes de escapar. “Escape tumoral” é só a <b>terceira fase</b>, não o processo inteiro.</p>

<h3>4. O eixo PD-1 / PD-L1</h3>
<pre class="flow">  TUMOR                    LINFÓCITO T
  PD-L1  ──── liga-se ────► PD-1
  (ligante)                 (receptor)
                               │
                               ▼
                         ANERGIA / exaustão
                         (o linfócito fica VIVO, porém desligado)

  ANTI-PD-1 (pembrolizumabe, nivolumabe)
  bloqueia a ligação ──► o linfócito volta a funcionar</pre>
<p class="lead">O ponto conceitual: o PD-1 <b>não é um receptor de morte</b> (esses são o Fas e o TNFR). Ele é um <b>checkpoint inibitório</b> — desliga, não mata. É exatamente por isso que a imunoterapia funciona: há o que reativar.</p>
<p>Outros mecanismos de evasão que caem: <b>mascaramento antigênico</b> (mucinas e glicoproteínas cobrem o antígeno — típico do adenocarcinoma de pâncreas) e <b>perda do antígeno tumoral</b>.</p>

<h3>5. Efeito Warburg e o microambiente</h3>
<pre class="flow">  glicose ──► glicólise (mesmo COM oxigênio) ──► LACTATO
                                                   │
                                            acidificação do meio
                                                   │
                                   inibe linfócitos T e células NK</pre>
<p>É energeticamente ineficiente (2 ATP contra ~32), mas vantajoso: fornece <b>intermediários de biossíntese</b> para a célula que se divide rápido e <b>acidifica o microambiente</b>, dificultando a resposta imune.</p>
<p>Dois reflexos práticos: a <b>LDH sérica</b> elevada (marcador prognóstico no melanoma e em linfomas) e o <b>PET-CT com FDG</b>, que detecta tumores pelo consumo aumentado de glicose.</p>

<h3>6. Terapia antineoplásica</h3>
<p><b>Quimioterapia clássica</b> — não é seletiva: ataca processos comuns a todas as células em divisão. A toxicidade recai sobre os tecidos de <b>alta renovação</b>: medula óssea (mielossupressão), epitélio intestinal (mucosite) e folículos pilosos (alopecia). Os agentes <b>cicloespecíficos</b> agem em fases do ciclo, <b>exceto G0</b> — e células em G0 são menos sensíveis, o que ajuda a explicar recidivas.</p>
<table>
<tr><th>Finalidade</th><th>Quando</th><th>Objetivo</th></tr>
<tr><td><b>Curativa</b></td><td>Média a longa duração</td><td>Erradicação total</td></tr>
<tr><td><b>Neoadjuvante</b></td><td><b>ANTES</b> da cirurgia</td><td>Reduzir o tumor e facilitar a ressecção</td></tr>
<tr><td><b>Adjuvante</b></td><td><b>DEPOIS</b> da cirurgia</td><td>Eliminar doença residual, evitar recidiva</td></tr>
<tr><td><b>Paliativa</b></td><td>Doença avançada</td><td>Controle de sintomas e qualidade de vida</td></tr>
</table>
<p class="nota">Mnemônico: <b>NEO = NOVO = vem antes</b> · <b>ADjuvante = ADiciona depois</b>. As provas trocam as duas definições de lado.</p>
<p><b>Terapia-alvo e imunoterapia</b>: anticorpos contra receptores (<b>anti-EGFR</b>, <b>anti-HER2</b>), inibidores de tirosina-quinase e <b>inibidores de checkpoint</b> (anti-PD-1, anti-PD-L1, anti-CTLA-4).</p>
""",
 "comoCai": [
  {"tema": "Antígenos tumorais: exclusivos × associados", "secao": 1,
   "dica": "AFP e CEA são ONCOFETAIS, portanto associados — nunca específicos.",
   "ids": ["T27-8", "T28-23", "T29-2", "T32-8"]},
  {"tema": "Mecanismos de evasão imune", "secao": 2,
   "dica": "↓MHC-I, PD-L1, TGF-β, IL-10, M2, Tregs e mascaramento antigênico. Cuidado com CD1 no lugar de PD-1.",
   "ids": ["T27-22", "T28-13", "T28-16", "T30-13", "T30-23", "T32-19"]},
  {"tema": "Eixo PD-1 / PD-L1 e imunoterapia", "secao": 4,
   "dica": "PD-1 é receptor, PD-L1 é ligante. A ligação causa ANERGIA, não apoptose — por isso o anti-PD-1 reativa.",
   "ids": ["T28-4", "T29-13", "T30-9", "T30-14", "T31-7", "T32-16"]},
  {"tema": "Imunoedição e vigilância imunológica", "secao": 3,
   "dica": "Eliminação, equilíbrio e evasão. “Escape tumoral” é só a terceira fase, não o processo inteiro.",
   "ids": ["T29-14", "T31-3"]},
  {"tema": "Efeito Warburg e microambiente", "secao": 5,
   "dica": "Glicólise mesmo com oxigênio → lactato → acidose → inibe linfócitos T e NK. LDH alta é o reflexo laboratorial.",
   "ids": ["T29-19", "T30-7", "T31-14"]},
  {"tema": "Quimioterapia, classes e resistência", "secao": 6,
   "dica": "NEOadjuvante vem ANTES; adjuvante vem depois. Antimetabólito trava a fase S; alquilante age em qualquer fase. Resistência = efluxo + reparo aumentado.",
   "ids": ["T30-3", "T30-21", "T31-15", "T31-20", "T31-22", "T32-5", "T32-9", "T32-12", "T32-20"]},
 ],
 "pegadinhas": [
  "“AFP e CEA são antígenos tumorais específicos”: <b>errado</b> — são <b>oncofetais</b>, portanto <b>associados</b>.",
  "“Antígenos oncofetais são produzidos no adulto e no tumor, mas não no feto”: <b>invertido</b> — são do <b>feto</b>.",
  "“Ligante de CD1 promove anergia do linfócito T”: <b>errado</b> — é o ligante de <b>PD-1 (PD-L1)</b>. Uma sigla trocada derruba a alternativa inteira.",
  "“A ligação PD-1/PD-L1 promove apoptose do linfócito T”: <b>errado</b> — promove <b>ANERGIA</b>. O linfócito fica vivo, porém desligado.",
  "“A baixa expressão de MHC-I dificulta o reconhecimento pelos linfócitos CD4+”: <b>errado</b> — MHC-<b>I</b> apresenta para <b>CD8+</b>.",
  "“TNF-α, TGF-β e IFN-γ são essenciais para eliminar o tumor”: <b>errado</b> por causa do <b>TGF-β</b>, que é <b>imunossupressor</b>.",
  "“A quimioterapia neoadjuvante é usada após a cirurgia”: <b>invertido</b> — NEO vem <b>antes</b>.",
  "“Os cicloespecíficos agem em células em G0”: <b>errado</b> — agem em fases do ciclo <b>exceto G0</b>.",
 ],
 "flash": [
  {"p": "Diferencie antígenos tumorais exclusivos de associados.", "r": "<b>Exclusivos</b>: só na célula tumoral, de mutações próprias ou proteínas virais. <b>Associados</b>: existem em células normais, mas com expressão alterada em quantidade, local ou momento — como AFP, CEA e PSA."},
  {"p": "Por que os anticorpos têm pouca eficácia antitumoral?", "r": "Porque a célula tumoral <b>altera seus epítopos de superfície</b> e ainda <b>endocita</b> a imunoglobulina que se liga a ela. É um dos motivos da dificuldade em criar vacinas antitumorais."},
  {"p": "Qual o dilema do MHC-I para o tumor?", "r": "Reduzir o <b>MHC-I</b> esconde a célula do <b>linfócito T CD8</b>, mas a <b>expõe às células NK</b>, que atacam justamente quem não apresenta MHC-I."},
  {"p": "Quais são os três “Es” da imunoedição?", "r": "<b>Eliminação</b> (a vigilância destrói as células transformadas), <b>Equilíbrio</b> (clones sobrevivem contidos sob pressão imune) e <b>Evasão/escape</b> (emergem variantes resistentes e o tumor cresce)."},
  {"p": "Diferencie PD-1 de PD-L1 e explique o efeito da ligação.", "r": "<b>PD-1</b> é o <b>receptor</b> no linfócito T; <b>PD-L1</b> é o <b>ligante</b> expresso pelo tumor. A ligação causa <b>anergia (exaustão)</b> — o linfócito fica vivo, porém desligado."},
  {"p": "Por que o anti-PD-1 funciona?", "r": "Porque o linfócito está apenas <b>inibido</b>, não morto. Bloquear a interação <b>retira o freio</b> e restaura a atividade antitumoral. Exemplos: pembrolizumabe e nivolumabe."},
  {"p": "O que é mascaramento antigênico?", "r": "Uma <b>barreira física</b>: mucinas e glicoproteínas recobrem a membrana da célula tumoral e impedem o acesso do linfócito T ao antígeno, mesmo com o antígeno sendo expresso. Típico do adenocarcinoma de pâncreas."},
  {"p": "Explique o efeito Warburg e sua consequência imune.", "r": "A célula tumoral prefere a <b>glicólise mesmo com oxigênio</b>, produzindo <b>lactato</b>. Isso <b>acidifica o microambiente</b> e <b>inibe a função efetora de linfócitos T e NK</b>, favorecendo o escape imune."},
  {"p": "Diferencie quimioterapia neoadjuvante de adjuvante.", "r": "<b>Neoadjuvante</b> vem <b>ANTES</b> da cirurgia, para reduzir o tumor e facilitar a ressecção. <b>Adjuvante</b> vem <b>DEPOIS</b>, para eliminar doença residual e evitar recidiva."},
  {"p": "Por que a quimioterapia clássica causa mielossupressão, mucosite e alopecia?", "r": "Porque ela ataca processos <b>comuns a todas as células em divisão</b>, e a toxicidade recai sobre os tecidos de <b>alta taxa de renovação</b>: medula óssea, epitélio intestinal e folículos pilosos."},
  {"p": "Diferencie macrófagos M1 de M2 no tumor.", "r": "<b>M1</b> são <b>antitumorais</b>. <b>M2</b> são <b>pró-tumorais</b>: remodelam a matriz, estimulam a <b>angiogênese</b> e suprimem a resposta imune. Infiltrado de M2 indica <b>mau prognóstico</b>."},
 ],
}

(DEST / "img").mkdir(parents=True, exist_ok=True)
arq = DEST / "dados.js"
if arq.exists():
    antigo = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))
    C["provas"], C["questoes"] = antigo["provas"], antigo["questoes"]
    for extra in ("atlas", "baralho"):
        if extra in antigo: C[extra] = antigo[extra]
arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(f"{arq}: {len(C['topicos'])} tópicos, {len(C['conteudo'])} resumos, {len(C['questoes'])} questões")
