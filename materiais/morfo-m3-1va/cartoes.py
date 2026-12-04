"""Cartões extras de cada lâmina do atlas de Morfão M3.

O cartão de identificação é gerado do atlas. Aqui ficam os cartões do que as provas
pedem além de reconhecer a lâmina: o critério de malignidade, o diferencial com a
contraparte benigna, o agente carcinogênico e a pegadinha.
"""

CARDS = {
"t27-q11.jpg": [
 ("O que a pérola córnea indica, de uma vez?",
  "Três coisas: neoplasia <b>epitelial de revestimento</b>, de diferenciação <b>escamosa</b>, e <b>BEM diferenciada</b>. São camadas concêntricas de queratina produzidas pelos queratinócitos neoplásicos."),
 ("Por que o carcinoma escamoso é rosado e o basocelular é roxo?",
  "O <b>escamoso produz queratina</b>, que é <b>eosinofílica</b> (rosada). O <b>basocelular</b> vem da camada basal, com <b>núcleos grandes ocupando quase todo o citoplasma</b>, e por isso é <b>basofílico</b> (roxo)."),
],
"t29-q23.jpg": [
 ("O que separa carcinoma escamoso de papiloma na lâmina?",
  "A <b>INVASÃO da derme</b>. O papiloma é benigno, bem diferenciado, com projeções digitiformes e hiperqueratose, mas <b>não ultrapassa a membrana basal</b>."),
 ("Quando duas alternativas dão o mesmo diagnóstico, como decidir?",
  "Pare de pensar no diagnóstico e vá ler <b>exatamente o que a marcação aponta</b> — o retângulo, o círculo ou a seta. É aí que elas divergem."),
],
"t28-q25.jpg": [
 ("Quais lesões o HPV provoca no epitélio escamoso?",
  "<b>Verrugas cutâneas, papiloma de laringe, condiloma acuminado</b> e <b>tumores anogenitais</b>. O vírus tem tropismo pelo epitélio escamoso de pele e mucosas."),
],
"t27-q13.jpg": [
 ("Qual a clínica típica do carcinoma basocelular?",
  "Nódulo <b>perolado</b> com <b>telangiectasias</b> e bordas elevadas, em área fotoexposta, que <b>sangra com facilidade</b> (ao barbear). Cresce localmente e <b>raramente metastatiza</b>."),
 ("Qual o mecanismo de carcinogênese por trás dele?",
  "A radiação <b>ultravioleta</b> forma <b>dímeros de pirimidina</b> no DNA, corrigidos pelo <b>reparo por excisão de nucleotídeos</b>. A falha nesse reparo favorece carcinoma basocelular e espinocelular."),
],
"t27-q17.jpg": [
 ("Que achado define a malignidade no carcinoma urotelial?",
  "A <b>invasão da camada muscular</b>. Ela define o estadiamento <b>T2</b> e muda a conduta de ressecção transuretral para cistectomia."),
 ("Por que “invasão” não permite concluir adenocarcinoma?",
  "Porque <b>invasão define MALIGNIDADE</b>, não o tipo histológico. Adenocarcinoma exige <b>diferenciação glandular</b> — ductos, túbulos, ácinos ou mucina."),
 ("Qual a exposição ocupacional ligada ao câncer de bexiga?",
  "<b>Aminas aromáticas</b> (benzidina, β-naftilamina), usadas na indústria de <b>corantes</b> — têxtil, borracha, couro, tintas e impressão. O <b>tabagismo</b> soma risco."),
],
"t30-q19.jpg": [
 ("Quais critérios definem malignidade no adenocarcinoma colorretal?",
  "<b>Invasão da camada subjacente</b> (submucosa ou muscular), desorganização arquitetural, <b>pleomorfismo acentuado</b>, atividade mitótica aumentada e ruptura da membrana basal — não apenas a atipia celular."),
 ("Qual o padrão arquitetural mais comum no cólon?",
  "O <b>padrão TUBULAR</b>: glândulas neoplásicas que mimetizam as normais. O papilar é raro no cólon (mais comum em tireoide e ovário)."),
],
"t27-q21.jpg": [
 ("Como se classifica um pólipo macroscopicamente?",
  "Pela <b>base</b> (séssil = ampla · pediculado = com haste) e pela <b>superfície</b> (lisa × rugosa/verrucosa). O termo é descritivo e <b>não indica benignidade</b>."),
 ("O que torna um pólipo um adenocarcinoma?",
  "A <b>invasão do pedículo</b> ou da camada subjacente. Sem invasão e com glândulas bem diferenciadas, é <b>pólipo adenomatoso</b>."),
],
"t29-q11.jpg": [
 ("Associe cada arranjo mesenquimal ao seu tumor.",
  "<b>Espinha de peixe</b> → fibrossarcoma · <b>feixes entrecruzantes</b> → leiomiossarcoma · <b>estoriforme</b> (roda de carroça) → dermatofibrossarcoma · <b>paliçada</b> → schwannoma."),
 ("Quais os três critérios de classificação histológica de um sarcoma?",
  "<b>Celularidade aumentada, padrão arquitetural e grau de atipias celulares</b> — é com eles que se avalia a agressividade."),
],
"t27-q14.jpg": [
 ("Qual erro de formato celular as alternativas costumam trazer?",
  "Dizer <b>“mesenquimal; células poliédricas”</b>. Mesenquimal é <b>FUSIFORME</b>; <b>poliédrica</b> é formato de célula <b>epitelial</b>."),
],
"t27-q18.jpg": [
 ("O que define uma neoplasia produtora de matriz?",
  "Que a <b>própria célula tumoral produza a matriz</b>: óssea no <b>osteossarcoma</b>, condroide no <b>condrossarcoma</b>. Não basta a matriz estar por perto."),
 ("Qual a clínica típica do osteossarcoma?",
  "Adolescente, dor no joelho que <b>piora com exercício e não melhora com repouso</b>, massa na <b>metáfise distal do fêmur</b>, lesão lítica com invasão de partes moles."),
 ("Osteoma ou osteossarcoma: qual é o maligno?",
  "<b>Osteossarcoma</b>. O <b>osteoma</b> é benigno — o sufixo muda tudo."),
],
"t27-q19.jpg": [
 ("Como diferenciar lipoma de lipossarcoma?",
  "<b>Lipoma</b>: tecido adiposo <b>maduro</b>, arquitetura <b>lobular preservada</b>, <b>sem atipias</b>. <b>Lipossarcoma</b>: <b>lipoblastos</b> com vacúolos lipídicos, pleomorfismo, anisocariose, cariomegalia e binucleação."),
 ("Qual o sítio clássico do lipossarcoma?",
  "O <b>retroperitônio</b>, onde cresce muito antes de dar sintomas — daí a apresentação com aumento progressivo do volume abdominal."),
],
"t29-q08.jpg": [
 ("Como se decide entre hemangioma e hemangiossarcoma?",
  "Pelo <b>grau de atipia</b>. O tipo histológico é o mesmo (vascular): o <b>hemangioma</b> tem vasos bem diferenciados sem atipias; o <b>hemangiossarcoma</b> tem canais irregulares, pleomorfismo acentuado, mitoses atípicas e necrose."),
 ("Cite três pares benigno × maligno do mesmo tecido.",
  "<b>Lipoma × lipossarcoma</b> · <b>condroma × condrossarcoma</b> · <b>hemangioma × hemangiossarcoma</b>. Também <b>papiloma × carcinoma escamoso</b> e <b>nevo × melanoma</b>."),
],
"t30-q20.jpg": [
 ("Por que a histologia da metástase identifica o primário?",
  "Porque a <b>metástase conserva o tipo histológico do tumor primário</b>. Cartilagem atípica no pulmão aponta condrossarcoma; lipoblastos atípicos apontam lipossarcoma."),
 ("O que diferencia condroma de condrossarcoma?",
  "O condroma não tem atipias e preserva os <b>grupos isógenos</b> — a arquitetura ordenada da cartilagem normal. O condrossarcoma tem <b>condrócitos atípicos</b> em matriz condroide."),
],
"t27-q03.jpg": [
 ("O que é a cromatina em “sal com pimenta” e o que indica?",
  "Cromatina <b>finamente granular e heterogênea</b>, com alternância de pontos claros e escuros. É a marca das neoplasias <b>NEUROENDÓCRINAS</b> e praticamente não aparece em outro tipo."),
 ("Onde esse achado costuma aparecer como distrator?",
  "Em alternativas de <b>osteossarcoma</b> e de <b>blastoma</b>, só para derrubá-las. Em questões de “APENAS o que está presente”, basta esse item estranho para eliminar a alternativa."),
],
"t27-q24.jpg": [
 ("Associe cada achado ao seu tipo histológico.",
  "<b>Disceratose</b> → epitelial de revestimento · <b>pequenas, redondas e azuis com rosetas</b> → blastematosa · <b>estruturas ducto-tubulares</b> → epitelial glandular."),
 ("Por que as blastematosas são azuis?",
  "Por terem <b>alta relação núcleo:citoplasma</b> e <b>intensa basofilia nuclear</b>, o que faz a hematoxilina dominar o campo. São os “small round blue cell tumors” da infância."),
],
"t27-q09a.jpg": [
 ("Por que as neoplasias hematopoéticas formam lençóis?",
  "Porque as células do sangue <b>não aderem umas às outras</b> — não têm junções. Por isso não formam blocos, ductos nem feixes, e se espalham difusamente."),
 ("Qual achado sugere plasmócito no mieloma múltiplo?",
  "O <b>núcleo EXCÊNTRICO</b>, empurrado para a periferia pelo retículo endoplasmático abundante, em meio a lençóis celulares com cariomegalia."),
],
"t28-q12.jpg": [
 ("Por que o melanoma não é uma neoplasia epitelial?",
  "Porque os <b>melanócitos derivam da CRISTA NEURAL</b>, não do epitélio. O melanoma é <b>melanocítico</b> — e por isso não entra na família dos carcinomas."),
 ("Qual padrão de exposição solar se associa a cada tumor de pele?",
  "Exposição <b>CUMULATIVA</b> (trabalhador rural) → <b>carcinoma basocelular e espinocelular</b>. Exposição <b>INTENSA E INTERMITENTE</b> (bronzeamento, queimaduras) → <b>melanoma</b>."),
],
"t27-q12.jpg": [
 ("O que indica uma figura de mitose tripolar?",
  "<b>Instabilidade genômica</b> — é praticamente sinônimo de <b>malignidade</b>. Já a mitose <b>típica</b> existe em tecido normal em proliferação e não é atipia."),
 ("Separe as atipias em nucleares, citológicas e arquiteturais.",
  "<b>Nucleares</b>: cariomegalia, anisocariose, hipercromatismo, nucléolo evidente, multinucleação, mitoses. <b>Citológicas</b>: anisocitose, pleomorfismo, ↑ relação núcleo:citoplasma. <b>Arquiteturais</b>: perda de polaridade, desmoplasia, necrose, hemorragia, invasão."),
],
"t27-q23.jpg": [
 ("Descreva a macroscopia típica da metástase.",
  "<b>Nódulos múltiplos, bem delimitados, de tamanhos diversos</b>, na superfície e na intimidade do órgão, frequentemente com <b>umbilicação central</b> por necrose."),
 ("Por que o fígado é sítio tão comum de metástase?",
  "Por receber a <b>drenagem portal</b> de todo o trato gastrointestinal. Junto com o <b>pulmão</b>, é o sítio mais frequente."),
],
"t30-q10.jpg": [
 ("Qual a lição desta lâmina?",
  "Que <b>nódulos pulmonares em paciente oncológico não são automaticamente metástase</b>. Aqui o padrão é <b>inflamatório difuso com neutrófilos</b> — broncopneumonia. Deixe a lâmina decidir, não a história clínica."),
],
"t30-q21.jpg": [
 ("Diferencie quimioterapia neoadjuvante de adjuvante.",
  "<b>Neoadjuvante</b> vem <b>ANTES</b> da cirurgia, para reduzir o tumor e facilitar a ressecção. <b>Adjuvante</b> vem <b>DEPOIS</b>, para eliminar doença residual. Mnemônico: NEO = NOVO = antes."),
 ("Por que a quimioterapia clássica causa mielossupressão, mucosite e alopecia?",
  "Porque <b>não é seletiva</b>: ataca processos comuns a todas as células em divisão. A toxicidade recai sobre os tecidos de <b>alta renovação</b> — medula óssea, epitélio intestinal e folículos pilosos."),
 ("Os agentes cicloespecíficos agem em que fase?",
  "Em fases específicas do ciclo celular, <b>EXCETO G0</b>. Células em <b>G0</b> estão em repouso e são <b>menos sensíveis</b> — um dos motivos de recidiva."),
],
}
