"""Cria o caderno mfc-1va: tópicos e resumos. Rodar antes de ferramentas/adicionar_prova.py.
Rodar de novo reescreve os resumos e preserva as questões já inseridas."""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "mfc-1va"
PREFIXO = "window.CADERNO = "

TOPICOS = {
 "ENV":   {"nome": "Envelhecimento e longevidade", "descricao": "Transição demográfica, envelhecimento ativo, autonomia e independência"},
 "PNSPI": {"nome": "PNSPI", "descricao": "Política Nacional de Saúde da Pessoa Idosa (Portaria 2.528/2006)"},
 "AVAL":  {"nome": "Avaliação e estratificação", "descricao": "IVCF-20, avaliação multidimensional e estratos de risco"},
 "VIOL":  {"nome": "Violência e cuidador", "descricao": "Violência contra a pessoa idosa, negligência, notificação e sobrecarga do cuidador"},
 "APS":   {"nome": "APS, SUS e determinantes", "descricao": "Atributos da atenção primária, princípios do SUS e determinantes sociais"},
 "EQUI":  {"nome": "Políticas de equidade", "descricao": "LGBT, população negra, indígena, do campo, em situação de rua, privada de liberdade, cigana e migrante"},
}

FONTE = "Provas anteriores de MFC, PNSPI (Portaria 2.528/2006), Política Nacional de Atenção Básica e políticas de equidade do SUS"

C = {
 "versao": 2, "slug": "mfc-1va",
 "titulo": "MFC · 1ª VA",
 "disciplina": "Medicina de Família e Comunidade",
 "periodo": "4º período",
 "dataProva": "2026-11-09",
 "topicos": TOPICOS,
 "provas": {},
 "questoes": [],
 "conteudo": {},
}

# ------------------------------------------------------------------ ENV
C["conteudo"]["ENV"] = {
 "titulo": "Envelhecimento e longevidade",
 "fonte": FONTE,
 "essencial": [
  "<b>Autonomia = decidir</b> · <b>Independência = executar</b>. Dá para ter uma sem a outra: o idoso com Alzheimer inicial que faz tudo sozinho é <b>independente sem autonomia</b>; quem decide tudo mas não consegue cozinhar é <b>autônomo e dependente</b>.",
  "<b>Envelhecimento ativo</b> = processo de otimização das oportunidades de <b>saúde, participação e segurança</b>. A palavra “ativo” <b>não</b> quer dizer fisicamente ativo nem trabalhar: é <b>participação contínua</b> nas questões sociais, econômicas, culturais, espirituais e civis.",
  "Os <b>três pilares</b>: saúde, participação e segurança. Os <b>quatro desafios</b>: carga dupla de doenças, maior risco de deficiência, provisão de cuidado e <b>feminização do envelhecimento</b>.",
  "<b>Cultura e gênero</b> são determinantes <b>transversais</b>: atravessam todos os outros. E <b>nunca é tarde demais</b> para adotar hábitos saudáveis — eles previnem doença <b>e</b> declínio funcional mesmo nos últimos anos de vida.",
  "<b>Senescência</b> = envelhecer normal. <b>Senilidade</b> = envelhecer com doença. Confundir as duas é <b>etarismo</b>, e é o que faz o serviço deixar de investigar um sintoma tratável.",
 ],
 "html": """
<h3>1. Transição demográfica e desafios do envelhecimento</h3>
<p class="lead">O Brasil envelhece <b>rápido</b> e em contexto de <b>desigualdade</b> — é essa combinação que gera o problema, não o envelhecimento em si.</p>
<ul>
<li>Pela OMS, o envelhecimento populacional é, antes de tudo, uma <b>história de sucesso</b> das políticas de saúde pública e do desenvolvimento social.</li>
<li>Nos países em desenvolvimento ele acontece <b>mais depressa</b> e com menos tempo de preparação do que aconteceu nos países ricos.</li>
<li>Dados que as provas citam: <b>23 milhões de idosos (11,8%)</b> no Censo 2010 e <b>mais de 30,2 milhões em 2017</b>; expectativa de vida de <b>74 anos</b> (77,7 para mulheres e 70,6 para homens).</li>
</ul>
<table><tr><th>Desafio</th><th>Do que se trata</th></tr>
<tr><td><b>Carga dupla de doenças</b></td><td>Ainda há infecções, desnutrição e complicações puerperais, e já crescem as <b>doenças não transmissíveis</b>. Dois problemas disputando os mesmos recursos escassos.</td></tr>
<tr><td><b>Maior risco de deficiência</b></td><td>Limitações físicas ou mentais ameaçam a <b>independência</b> nas atividades cotidianas.</td></tr>
<tr><td><b>Provisão de cuidado</b></td><td>Equilibrar <b>autocuidado</b>, <b>apoio informal</b> (família e amigos) e <b>cuidado formal</b> (serviços). Não é concentrar em instituição.</td></tr>
<tr><td><b>Feminização do envelhecimento</b></td><td>As mulheres vivem mais, mas chegam à velhice <b>mais pobres</b>, mais sozinhas e com mais deficiência — desvantagens que se acumulam a vida toda.</td></tr></table>
<div class="key">A <b>iatrogenia</b> é parte do problema: no idoso ela é <b>frequente</b> mesmo em tratamentos bem conduzidos, por causa de polifarmácia, alterações de farmacocinética e interações. Não depende de erro grave.</div>

<h3>2. Envelhecimento ativo: conceito, pilares e determinantes</h3>
<p><b>Definição da OMS:</b> processo de otimização das oportunidades de <b>saúde, participação e segurança</b>, com o objetivo de melhorar a qualidade de vida à medida que as pessoas ficam mais velhas.</p>
<div class="key">A palavra <b>“ativo”</b> refere-se à <b>participação contínua</b> nas questões sociais, econômicas, culturais, espirituais e civis — e <b>não</b> à capacidade de estar fisicamente ativo ou de fazer parte da força de trabalho. É a pegadinha mais cobrada de toda a disciplina.</div>
<table><tr><th>Pilar</th><th>Exemplos de ação</th></tr>
<tr><td><b>Saúde</b></td><td>Atividade física, alimentação, vacinação, controle de doenças crônicas, prevenção de quedas, acesso aos serviços, uso racional de medicamentos.</td></tr>
<tr><td><b>Participação</b></td><td>Grupos de convivência, voluntariado, educação ao longo da vida, inclusão digital, trabalho, conselhos de saúde.</td></tr>
<tr><td><b>Segurança</b></td><td>Renda e previdência, moradia, ambientes e calçadas acessíveis, proteção contra violência e abuso financeiro.</td></tr></table>
<p>Aplica-se tanto a <b>indivíduos</b> quanto a <b>grupos populacionais</b>, e vale para <b>todas</b> as pessoas idosas — inclusive as robustas, não só as frágeis.</p>
<p>Baseia-se nos <b>cinco princípios da ONU</b>: <b>independência, participação, dignidade, assistência e autorrealização</b>.</p>
<h4>Determinantes do envelhecimento ativo</h4>
<ul>
<li><b>Transversais</b>: <b>cultura</b> e <b>gênero</b> — atravessam e influenciam todos os demais.</li>
<li>Sociais, econômicos, comportamentais, pessoais, ambientais (moradia e vizinhança seguras, proximidade de família, serviços e transporte) e de serviços de saúde.</li>
</ul>
<div class="key"><b>O mito do “é tarde demais”</b>: adotar atividade física, alimentação saudável e abstinência de fumo e álcool <b>nos últimos anos de vida</b> ainda previne doenças <b>e o declínio funcional</b>, aumenta a longevidade e melhora a qualidade de vida.</div>
<p>O <b>envelhecimento bem-sucedido</b> (Rowe e Kahn) tem três componentes: <b>menor probabilidade de doença e incapacidade</b>, <b>alta capacidade funcional física e mental</b> e <b>engajamento ativo com a vida</b>.</p>
<p class="muted">Responsabilidade compartilhada: nem só do Estado, nem só do indivíduo. Dizer que a saúde é “somente” questão individual é errado; dizer que a responsabilidade pessoal “não está envolvida” também.</p>

<h3>3. Autonomia, independência e capacidade funcional</h3>
<table><tr><th></th><th>Autonomia</th><th>Independência</th></tr>
<tr><td>Definição</td><td>Habilidade de <b>controlar, lidar e tomar decisões</b> sobre como viver, segundo as próprias regras e preferências</td><td>Capacidade de <b>realizar as atividades</b> da vida diária sem auxílio de terceiros</td></tr>
<tr><td>Verbo</td><td><b>Decidir</b></td><td><b>Executar</b></td></tr>
<tr><td>Afetada por</td><td>Quadros <b>cognitivos e de humor</b>: demência, depressão</td><td>Quadros <b>motores e sensoriais</b>: artrose, fratura, AVC, baixa visão</td></tr></table>
<div class="key">As quatro combinações caem como caso clínico:<br>• <b>Autônomo e independente</b> — idoso robusto.<br>• <b>Autônomo e dependente</b> — decide tudo, mas precisa de ajuda para cozinhar e limpar (ex.: artrose grave).<br>• <b>Independente sem autonomia</b> — faz tudo sozinho, mas já não gerencia dinheiro nem medicação (ex.: Alzheimer inicial).<br>• <b>Nem autônomo nem independente</b> — demência avançada.</div>
<ul>
<li><b>Capacidade funcional</b> é a dimensão da independência: a habilidade de executar as atividades do dia a dia.</li>
<li><b>Incapacidade funcional</b> compromete a qualidade de vida, mas em boa parte é <b>reversível ou compensável</b> com plano de cuidados, adaptação do ambiente e mudança de hábitos. Tratá-la como definitiva é erro.</li>
<li><b>Expectativa de vida saudável</b> = anos vividos <b>sem incapacidade funcional</b> (não é “sem transtorno psíquico”).</li>
<li><b>Longevidade não é automaticamente qualidade de vida</b>: viver mais não garante viver bem. Por isso o indicador relevante é a expectativa de vida saudável.</li>
</ul>

<h3>4. Senescência, senilidade e etarismo</h3>
<ul>
<li><b>Senescência</b>: envelhecimento <b>natural</b>, com as alterações fisiológicas esperadas.</li>
<li><b>Senilidade</b>: envelhecimento <b>com doença</b>, com alterações patológicas.</li>
<li><b>Etarismo</b> (ageísmo): discriminação por idade. Na clínica, ele aparece quando se atribui um sintoma à idade e, por isso, deixa-se de investigar e tratar. Sociedades que fazem isso <b>oferecem menos</b> prevenção, detecção precoce e tratamento.</li>
</ul>
<div class="key">Dor, fraqueza muscular e desequilíbrio <b>não</b> são “esperados para a idade”: são achados que exigem avaliação. Em caso clínico, a alternativa que normaliza o sintoma pela idade está sempre errada.</div>
<h4>Fórum Internacional da Longevidade e a Década do Envelhecimento Saudável</h4>
<ul>
<li>Os <b>quatro pilares da OPAS/OMS</b>: (1) mudar como pensamos, sentimos e agimos em relação à idade; (2) comunidades que promovam a capacidade das pessoas idosas; (3) <b>atenção primária</b> e cuidados integrados adequados; (4) <b>cuidados de longo prazo</b> para quem precisa.</li>
<li>A pandemia escancarou o etarismo e a vulnerabilidade da população idosa.</li>
<li>Reduzir impactos sociais da longevidade exige atuar na <b>economia</b>, na <b>aprendizagem ao longo da vida</b> e nas <b>oportunidades de trabalho</b>.</li>
<li>A <b>população idosa negra</b> é numerosa e há desigualdades marcantes entre envelhecimento e raça. Qualquer alternativa que negue isso é falsa.</li>
</ul>
<p class="muted">No Plano de Doenças Crônicas Não Transmissíveis (2011–2022), as ações de autonomia, independência, autocuidado e uso racional de medicamentos estão no eixo de <b>envelhecimento ativo</b>.</p>
""",
 "comoCai": [
  {"tema": "Envelhecimento ativo: definição e pilares", "secao": 2,
   "dica": "O distrator é sempre o mesmo: dizer que “ativo” significa estar fisicamente ativo ou trabalhar. Guarde a definição exata da OMS.",
   "ids": ["T26-5", "T26-8", "T26-18", "T26-20", "T28-9", "T28-12", "T29-13", "T32-19"]},
  {"tema": "Autonomia × independência", "secao": 3,
   "dica": "Caso clínico em que você precisa dizer se a pessoa decide e se executa. Cognitivo tira autonomia; motor tira independência.",
   "ids": ["T26-7", "T28-13", "T29-11", "T29-14", "T32-12"]},
  {"tema": "Desafios do envelhecimento", "secao": 1,
   "dica": "Lista de quatro assertivas. Quando as quatro vierem completas, costuma ser “todas”.",
   "ids": ["T26-4", "T28-14", "T29-12", "T32-6"]},
  {"tema": "Longevidade, etarismo e desigualdade", "secao": 4,
   "dica": "Fórum da Longevidade e Kalache. Alternativa que nega desigualdade racial ou de gênero é sempre falsa.",
   "ids": ["T25-1", "T25-2", "T25-4", "T28-17"]},
  {"tema": "Determinantes do envelhecimento ativo", "secao": 2,
   "dica": "Procure o “mito do é tarde demais” e a transversalidade de cultura e gênero.",
   "ids": ["T26-6", "T28-15"]},
  {"tema": "Eixos do plano de DCNT", "secao": 2, "ids": ["T25-13"]},
 ],
 "pegadinhas": [
  "“Ativo significa estar fisicamente ativo ou fazer parte da força de trabalho”: <b>errado</b>. É participação contínua nas questões sociais, econômicas, culturais, espirituais e civis.",
  "“Adotar hábitos saudáveis nos últimos anos de vida pouco contribui para o declínio funcional”: <b>errado</b>. Contribui, e muito. É o mito do “é tarde demais”.",
  "“O envelhecimento ativo prioriza os idosos frágeis e incapacitados”: <b>errado</b>. Vale para todos, inclusive os robustos.",
  "“Cultura e gênero não interferem no envelhecimento”: <b>errado</b>. São os determinantes <b>transversais</b>, que influenciam todos os outros.",
  "“Autonomia é a capacidade de executar os atos da vida diária”: <b>errado</b>. Isso é independência. Autonomia é <b>decidir</b>.",
  "“Expectativa de vida saudável é viver sem transtornos psíquicos”: <b>errado</b>. É viver <b>sem incapacidade funcional</b>.",
  "“Longevidade e qualidade de vida são necessariamente proporcionais”: <b>errado</b>. Viver mais não garante viver bem.",
  "“O cuidado de longo prazo deve se concentrar em instituições e hospitais”: <b>errado</b>. O desafio é <b>equilibrar</b> autocuidado, apoio informal e cuidado formal.",
  "“A iatrogenia só ocorre quando há erro grave de medicação”: <b>errado</b>. No idoso ela é frequente mesmo em tratamentos bem conduzidos.",
  "“Nos países em desenvolvimento o envelhecimento é mais lento”: <b>errado</b>. É mais <b>rápido</b>, e em contexto de maior vulnerabilidade.",
  "“A saúde é somente uma questão individual” e “o envelhecimento ativo não envolve responsabilidade pessoal”: os <b>dois extremos</b> são falsos. É responsabilidade compartilhada.",
 ],
 "flash": [
  {"p": "Qual a definição exata de envelhecimento ativo, pela OMS?", "r": "Processo de otimização das oportunidades de <b>saúde, participação e segurança</b>, com o objetivo de melhorar a qualidade de vida à medida que as pessoas ficam mais velhas."},
  {"p": "O que a palavra “ativo” significa no envelhecimento ativo?", "r": "<b>Participação contínua</b> nas questões sociais, econômicas, culturais, espirituais e civis. Não é estar fisicamente ativo nem fazer parte da força de trabalho."},
  {"p": "Quais são os três pilares do envelhecimento ativo?", "r": "<b>Saúde, participação e segurança.</b>"},
  {"p": "Quais são os quatro desafios do envelhecimento?", "r": "Carga dupla de doenças; maior risco de deficiência; provisão de cuidado (equilíbrio entre autocuidado, apoio informal e cuidado formal); e feminização do envelhecimento."},
  {"p": "Diferencie autonomia de independência.", "r": "<b>Autonomia</b> é a habilidade de controlar, lidar e <b>tomar decisões</b> sobre a própria vida. <b>Independência</b> é a capacidade de <b>executar</b> as atividades da vida diária sem auxílio de terceiros."},
  {"p": "Um idoso com Alzheimer inicial faz tudo sozinho em casa, mas já não gerencia dinheiro nem medicação. Como classificá-lo?", "r": "<b>Apenas independente</b>: executa, mas já perdeu autonomia para decidir."},
  {"p": "Quais são os determinantes transversais do envelhecimento ativo?", "r": "<b>Cultura e gênero</b> — influenciam todos os outros determinantes."},
  {"p": "O que é a feminização do envelhecimento?", "r": "As mulheres vivem mais e são maioria entre os idosos, mas acumulam desvantagens e chegam à velhice mais pobres, mais sozinhas e com mais deficiência."},
  {"p": "Diferencie senescência de senilidade.", "r": "<b>Senescência</b> é o envelhecimento natural, fisiológico. <b>Senilidade</b> é o envelhecimento acompanhado de doença."},
  {"p": "Quais são os três componentes do envelhecimento bem-sucedido?", "r": "Menor probabilidade de doença e incapacidade; alta capacidade funcional física e mental; engajamento ativo com a vida."},
  {"p": "Quais são os cinco princípios da ONU para as pessoas idosas?", "r": "<b>Independência, participação, dignidade, assistência e autorrealização.</b>"},
  {"p": "O que é expectativa de vida saudável?", "r": "Os anos vividos <b>sem incapacidade funcional</b>. Não é o mesmo que expectativa de vida, nem significa ausência de transtorno psíquico."},
 ],
}

# ------------------------------------------------------------------ PNSPI
C["conteudo"]["PNSPI"] = {
 "titulo": "PNSPI · Política Nacional de Saúde da Pessoa Idosa",
 "fonte": FONTE,
 "essencial": [
  "<b>Portaria 2.528, de 2006.</b> Alvo: <b>todo brasileiro com 60 anos ou mais</b> — sem recorte de renda, de região ou de idade maior.",
  "<b>Finalidade</b>: recuperar, manter e promover a <b>autonomia e a independência</b> da pessoa idosa.",
  "<b>Porta de entrada: Atenção Básica/Saúde da Família</b>, tendo a rede especializada como <b>referência</b>. Alternativa que desloca o cuidado para o especialista costuma ser falsa.",
  "Diretrizes que mais caem: <b>promoção do envelhecimento ativo e saudável</b>; <b>atenção integral e integrada</b>; <b>estímulo às ações intersetoriais visando à integralidade</b>; <b>participação e controle social</b>; formação e educação permanente.",
  "A <b>articulação intersetorial</b> é responsabilidade das <b>três esferas</b> de gestão, e envolve assistência social, transporte, justiça e direitos humanos, previdência e educação.",
 ],
 "html": """
<h3>1. O que é a PNSPI e quais são suas diretrizes</h3>
<p class="lead">Instituída pela <b>Portaria GM nº 2.528, de 19 de outubro de 2006</b>. Alvo: <b>todo cidadão e cidadã brasileiros com 60 anos ou mais</b>.</p>
<div class="key"><b>Finalidade</b>: recuperar, manter e promover a <b>autonomia</b> e a <b>independência</b> dos indivíduos idosos, em consonância com os princípios e diretrizes do SUS.</div>
<p>Ela nasceu de um diagnóstico: população idosa crescendo rápido, com <b>baixo nível socioeconômico e educacional</b>, <b>alta prevalência de doenças crônicas</b> e de limitações funcionais. A resposta foi <b>reorganizar o SUS</b> para essa população.</p>
<table><tr><th>Diretriz</th><th>O que significa</th></tr>
<tr><td><b>Promoção do envelhecimento ativo e saudável</b></td><td>Preparar o indivíduo para envelhecer mantendo capacidade funcional e autonomia, incentivando também a responsabilidade pessoal.</td></tr>
<tr><td><b>Atenção integral e integrada à saúde da pessoa idosa</b></td><td>Dois eixos: <b>enfrentamento de fragilidades</b> (da pessoa idosa, da família e do sistema de saúde) e <b>promoção da saúde e integração social</b> em todos os níveis de atenção.</td></tr>
<tr><td><b>Estímulo às ações intersetoriais</b></td><td>Visando à <b>integralidade</b> da atenção, considerando as características e necessidades <b>locais</b>.</td></tr>
<tr><td><b>Participação e fortalecimento do controle social</b></td><td>Garantir a presença da pessoa idosa nos <b>conselhos de saúde</b> em todos os níveis de governo.</td></tr>
<tr><td><b>Formação e educação permanente</b></td><td>Capacitar os profissionais do SUS para as especificidades da pessoa idosa.</td></tr>
<tr><td>Provimento de recursos · Divulgação e informação · Estudos e pesquisas · Cooperação nacional e internacional</td><td>Completam a lista das diretrizes.</td></tr></table>
<p class="muted">A <b>promoção da saúde</b> no envelhecimento baseia-se no reconhecimento dos direitos das pessoas idosas e nos cinco princípios da ONU: <b>independência, participação, dignidade, assistência e autorrealização</b>.</p>

<h3>2. Articulação intersetorial</h3>
<p>A saúde da pessoa idosa não se resolve dentro do setor saúde. A PNSPI prevê articulação <b>permanente</b>, e ela é responsabilidade das <b>três esferas</b> de gestão — não apenas do gestor federal.</p>
<table><tr><th>Setor</th><th>Exemplo previsto na política</th></tr>
<tr><td><b>Assistência social</b> (SUAS)</td><td>Benefícios, serviços de convivência, proteção social.</td></tr>
<tr><td><b>Transporte</b></td><td>Mobilidade e acesso aos serviços.</td></tr>
<tr><td><b>Justiça e direitos humanos</b></td><td>Enfrentamento da violência, Estatuto do Idoso.</td></tr>
<tr><td><b>Previdência social</b></td><td>Estudos e pesquisas epidemiológicas junto aos segurados sobre doenças e agravos mais prevalentes.</td></tr>
<tr><td><b>Educação</b></td><td>Inclusão nos <b>currículos escolares</b> de disciplinas sobre o processo de envelhecimento, desmistificando a senescência como algo diferente de doença ou incapacidade.</td></tr></table>

<h3>3. Organização do cuidado e incapacidade funcional</h3>
<div class="key">A atenção à saúde da pessoa idosa tem como <b>porta de entrada a Atenção Básica/Saúde da Família</b>, tendo como <b>referência</b> a rede de serviços especializada de média e alta complexidade. A APS <b>coordena</b> o cuidado.</div>
<ul>
<li>A política define uma <b>linha de cuidados estruturada</b>, com promoção, prevenção, tratamento e reabilitação — não é atendimento avulso em qualquer unidade da rede.</li>
<li>A abordagem é <b>interdisciplinar e multidimensional</b>: médico, enfermeiro, fisioterapeuta, psicólogo, assistente social e demais profissionais.</li>
<li><b>Não existe corte de idade dentro da política</b>: ela vale a partir dos <b>60 anos</b>. Alternativas que restringem ações a “idosos a partir de 75 anos” são falsas.</li>
</ul>
<h4>Incapacidade funcional</h4>
<ul>
<li>É a dificuldade ou impossibilidade de realizar as atividades da vida diária, e compromete autonomia e independência.</li>
<li><b>Pode levar à dependência, mas não é um destino</b>: plano de cuidados individualizado, adaptações no ambiente e mudança de hábitos de vida recuperam funcionalidade.</li>
</ul>
<div class="key">Nos casos clínicos de incapacidade funcional, a alternativa correta é sempre a que <b>reconhece o problema e age</b>. As três erradas costumam ser: <b>subestimar</b> (“não precisa de ajuda”), <b>desistir</b> (“é irreversível, nada adianta”) e <b>normalizar pela idade</b> (“é esperado para quem tem mais de 70”).</div>
""",
 "comoCai": [
  {"tema": "Diretrizes da PNSPI", "secao": 1,
   "dica": "Lista de assertivas. A falsa costuma restringir: tirar o cuidado da APS, criar corte de idade ou limitar o público-alvo.",
   "ids": ["T25-9", "T26-1", "T26-3", "T28-7", "T29-16"]},
  {"tema": "Finalidade e princípios", "secao": 1,
   "dica": "A finalidade é recuperar, manter e promover autonomia e independência. Lembre dos cinco princípios da ONU.",
   "ids": ["T25-6", "T25-7"]},
  {"tema": "Articulação intersetorial", "secao": 2,
   "dica": "Lista de setores — quase sempre “todas”. Cuidado com “cabe exclusivamente ao gestor federal”.",
   "ids": ["T25-8", "T26-2"]},
  {"tema": "Incapacidade funcional em caso clínico", "secao": 3,
   "dica": "Marque a alternativa que reconhece a incapacidade e propõe plano de cuidados. Descarte a que subestima, a fatalista e a etarista.",
   "ids": ["T28-8", "T29-17"]},
  {"tema": "APS como porta de entrada", "secao": 3, "ids": ["T29-15"]},
 ],
 "pegadinhas": [
  "“A PNSPI atende idosos residentes das áreas de maior vulnerabilidade”: <b>errado</b>. É universal, para todo brasileiro com <b>60 anos ou mais</b>.",
  "“Ações de prevenção devem ser incorporadas somente a partir dos 75 anos”: <b>errado</b>. Não há corte de idade dentro da política.",
  "“A PNSPI estimula ações setoriais visando à fragmentação da atenção”: <b>errado</b> duas vezes. São ações <b>intersetoriais</b> visando à <b>integralidade</b>.",
  "“Cabe exclusivamente ao gestor federal a articulação intersetorial”: <b>errado</b>. É responsabilidade das três esferas de gestão.",
  "“A atenção integral não necessita de uma linha de cuidados estruturada”: <b>errado</b>. A política define sim uma linha de cuidados.",
  "“A reabilitação deve ocorrer preferencialmente em centros especializados e hospitais”: <b>errado</b>. A porta de entrada e a coordenação são da <b>Atenção Básica</b>.",
  "“Deve-se priorizar acompanhamento geriátrico especializado para maiores de 75 anos”: <b>errado</b>. A APS acompanha; o especialista é referência quando necessário.",
 ],
 "flash": [
  {"p": "Qual portaria instituiu a PNSPI, em que ano, e quem é o público-alvo?", "r": "<b>Portaria GM nº 2.528, de 2006.</b> Alvo: todo cidadão e cidadã brasileiros com <b>60 anos ou mais</b>."},
  {"p": "Qual é a finalidade da PNSPI?", "r": "Recuperar, manter e promover a <b>autonomia e a independência</b> dos indivíduos idosos, em consonância com os princípios e diretrizes do SUS."},
  {"p": "Qual é a porta de entrada da atenção à saúde da pessoa idosa, segundo a PNSPI?", "r": "A <b>Atenção Básica/Saúde da Família</b>, tendo como referência a rede especializada de média e alta complexidade."},
  {"p": "Quais são os dois eixos norteadores da diretriz de atenção integral e integrada?", "r": "O <b>enfrentamento de fragilidades</b> (da pessoa idosa, da família e do sistema de saúde) e a <b>promoção da saúde e da integração social</b> em todos os níveis de atenção."},
  {"p": "Cite quatro setores com os quais a PNSPI prevê articulação intersetorial.", "r": "Assistência social (SUAS), transporte, justiça e direitos humanos, previdência social — e também educação."},
  {"p": "O que a PNSPI propõe na articulação com a educação?", "r": "Inclusão nos <b>currículos escolares</b> de disciplinas sobre o processo de envelhecimento, desmistificando a senescência como diferente de doença ou incapacidade."},
  {"p": "A incapacidade funcional é irreversível?", "r": "Não. Ela compromete a qualidade de vida, mas plano de cuidados individualizado, adaptações no ambiente e mudança de hábitos podem recuperar autonomia e independência."},
  {"p": "Nos casos clínicos de incapacidade funcional, quais são os três erros típicos das alternativas?", "r": "<b>Subestimar</b> (“não precisa de ajuda de terceiros”), ser <b>fatalista</b> (“é definitiva, nada adianta”) e ser <b>etarista</b> (“é esperado para a idade”)."},
 ],
}

# ------------------------------------------------------------------ AVAL
C["conteudo"]["AVAL"] = {
 "titulo": "Avaliação e estratificação da pessoa idosa",
 "fonte": FONTE,
 "essencial": [
  "<b>A escada da perda funcional</b>: perdem-se primeiro as <b>AAVD</b> (vida social, trabalho, lazer), depois as <b>AIVD</b> (dinheiro, medicação, compras, telefone, transporte) e por último as <b>ABVD</b> (banho, vestir, alimentar, higiene, transferência).",
  "<b>IVCF-20</b>: multidimensional, leva <b>5 a 10 minutos</b> e pode ser aplicado por <b>qualquer profissional</b> treinado da APS — não é exclusivo de geriatra. Sempre complementado por avaliação multiprofissional.",
  "Faixas clássicas: <b>0–6 baixo risco</b>, <b>7–14 risco moderado</b>, <b>≥ 15 alto risco</b>. Mas uma das provas (T32) usa <b>≥ 10 = alta vulnerabilidade</b>. Na dúvida, decida pela <b>conduta</b> descrita na alternativa.",
  "<b>Estratos</b>: 1–3 <b>robusto</b>; 4–5 <b>em risco de fragilização</b>; 6–10 <b>frágil</b>. O que define o estrato é a <b>funcionalidade</b>, não a doença.",
  "Marcadores de risco que independem de como a pessoa está hoje: <b>idade ≥ 80</b>, <b>internação recente</b>, <b>polifarmácia (≥ 5 medicamentos)</b>, polipatologia, <b>morar só</b> e viver em <b>ILPI</b>.",
  "Depois de um IVCF-20 alterado, a resposta certa é quase sempre <b>intervir agora, de forma proporcional e pela própria APS</b> — nem “nada a fazer”, nem internar ou institucionalizar.",
 ],
 "html": """
<h3>1. Avaliação multidimensional do idoso (AMI)</h3>
<p class="lead">Avaliar o idoso só pelo diagnóstico não funciona. O que organiza o cuidado é a <b>funcionalidade</b>.</p>
<p>A AMI avalia em conjunto os aspectos <b>clínicos, funcionais, sociais e psicológicos</b>. Seus itens centrais: <b>risco de quedas, cognição e capacidade funcional (AVD)</b>, somados a humor, mobilidade, comunicação, nutrição, polifarmácia e suporte social.</p>
<table><tr><th>Dimensão</th><th>O que avalia</th></tr>
<tr><td><b>Cognição</b></td><td>Memória, orientação, capacidade de decidir. Afeta a <b>autonomia</b>. Rastreada mesmo <b>sem queixa</b> de memória.</td></tr>
<tr><td><b>Humor</b></td><td>Depressão, perda de interesse, isolamento. Também afeta a autonomia.</td></tr>
<tr><td><b>Mobilidade</b></td><td>Alcance e preensão, capacidade aeróbia e muscular, marcha, continência. Afeta a <b>independência</b>.</td></tr>
<tr><td><b>Comunicação</b></td><td><b>Visão e audição</b> (órgãos sensoriais) somadas à <b>ausência de déficits cognitivos</b>. Sem os dois não há comunicação.</td></tr>
<tr><td><b>Comorbidades múltiplas</b></td><td>Polipatologia, polifarmácia e internação recente.</td></tr></table>
<div class="key"><b>Escada da perda funcional</b> — a ordem em que as atividades se perdem:<br><b>AAVD</b> (avançadas): integração social, atividades produtivas, recreativas e sociais. <i>São as primeiras a se perder.</i><br><b>AIVD</b> (instrumentais): manejar dinheiro, medicação, compras, telefone, transporte, tarefas domésticas.<br><b>ABVD</b> (básicas): banho, vestir-se, alimentar-se, higiene, transferência, continência. <i>São as últimas.</i></div>
<h4>Caderneta da Pessoa Idosa</h4>
<p>Instrumento que <b>fica com a pessoa</b> e reúne registros <b>clínicos, funcionais, psicossociais e vacinais</b>. Garante <b>continuidade do cuidado</b> quando ela é atendida por outra equipe ou em outro ponto da rede — e por isso <b>não é substituída pelo prontuário eletrônico</b> da unidade.</p>
<p class="muted">O <b>Manual de Avaliação Multidimensional da Pessoa Idosa para a APS</b> (CONASS, 2023) é fruto de parceria entre CONASS, CONASEMS, SBMFC e SBGG, com o Ministério da Saúde. Usa o <b>IVCF-20</b> para estratificar risco e incorpora as ferramentas do <b>ICOPE</b>, da OMS.</p>

<h3>2. IVCF-20</h3>
<p>Índice de Vulnerabilidade Clínico-Funcional, desenvolvido e <b>validado no Brasil</b>, reconhecido como um dos quatro melhores instrumentos do mundo para reconhecer o idoso frágil.</p>
<ul>
<li><b>Multidimensional</b>: avalia dimensões preditoras de <b>declínio funcional e óbito</b>.</li>
<li><b>Simples e rápido</b>: leva de <b>5 a 10 minutos</b>.</li>
<li>Pode ser aplicado por <b>qualquer profissional de saúde treinado</b> da atenção primária, inclusive em visita domiciliar. <b>Não é exclusivo</b> de geriatras e gerontólogos.</li>
<li>Tem <b>duas funções</b>: <b>avaliação de risco</b> (identificar o idoso frágil) e <b>manejo clínico</b> (apontar o domínio alterado que merece intervenção, como suspeita de demência).</li>
<li>O rastreamento <b>sempre</b> deve ser complementado pela avaliação <b>multiprofissional, interdisciplinar e sociofamiliar</b>.</li>
</ul>
<p>As <b>oito dimensões</b>: idade · autopercepção da saúde · atividades de vida diária (AAVD, AIVD, ABVD) · cognição · humor · mobilidade · comunicação · comorbidades múltiplas.</p>
<table><tr><th>Item</th><th>Pontos</th></tr>
<tr><td>Idade 75 a 84 anos</td><td>1</td></tr>
<tr><td>Idade ≥ 85 anos (ou ≥ 75, conforme a versão)</td><td>2 a 3</td></tr>
<tr><td>Autopercepção de saúde ruim</td><td>1</td></tr>
<tr><td><b>Limitação para AIVD</b></td><td><b>4</b> (o item de maior peso)</td></tr>
<tr><td>Quedas no último ano</td><td>2</td></tr>
<tr><td>Polifarmácia (≥ 5 medicamentos)</td><td>1</td></tr></table>
<div class="key"><b>Faixas de pontuação.</b> A versão clássica do instrumento usa <b>0–6 baixo risco · 7–14 risco moderado · ≥ 15 alto risco</b>. Mas a prova da <b>T32</b> adota <b>≥ 10 = alta vulnerabilidade</b>, e o gabarito dela diz isso expressamente. Como as duas faixas circulam, use a <b>conduta</b> da alternativa como critério de desempate: a certa nunca é “sem necessidade de intervenção adicional” nem “internar/institucionalizar”.</div>

<h3>3. Estratificação de risco</h3>
<table><tr><th>Grupo</th><th>Estratos</th><th>Perfil</th></tr>
<tr><td><b>Robusto</b></td><td>1 a 3</td><td>Independente para AAVD, AIVD e ABVD. Pode ter doença crônica, inclusive de maior complexidade clínica, desde que mantenha a funcionalidade.</td></tr>
<tr><td><b>Em risco de fragilização</b></td><td>4 a 5</td><td>Ainda independente para AIVD e ABVD, mas com <b>limitação nas AAVD</b> e redução da capacidade aeróbia: <b>VM-4m ≤ 0,8 m/s</b> ou <b>TUG ≥ 20 s</b>. Ou independente com marcadores de risco acumulados.</td></tr>
<tr><td><b>Frágil</b></td><td>6 a 10</td><td>Já há <b>dependência</b> — começando pelas AIVD e avançando para as ABVD — ou condição clínica de alta complexidade com perda funcional.</td></tr></table>
<p><b>Marcadores de risco</b> que valem independentemente de como a pessoa está no momento da consulta:</p>
<ul>
<li><b>Idade ≥ 80 anos</b></li>
<li><b>Internação recente</b> (últimos 6 a 12 meses)</li>
<li><b>Polifarmácia</b>: uso contínuo de <b>5 ou mais</b> medicamentos</li>
<li><b>Polipatologia</b>: 5 ou mais diagnósticos</li>
<li><b>Morar sozinho</b> e <b>rede de apoio frágil</b></li>
<li>Viver em <b>Instituição de Longa Permanência (ILPI)</b></li>
</ul>
<div class="key">A estratificação existe para <b>dosar</b> a conduta. Tratar risco moderado como se fosse alto é erro, e tratar risco moderado como se fosse baixo também. A resposta certa é sempre <b>proporcional</b> — e conduzida pela <b>APS</b>, que coordena mesmo quando encaminha.</div>

<h3>4. Sinais de alerta, visita domiciliar e fatores sociofamiliares</h3>
<p><b>Sinais de alerta na APS</b>: polifarmácia · quedas · perda de peso não intencional · declínio cognitivo · incontinência · imobilidade · isolamento social · <b>suspeita de violência</b>.</p>
<h4>Visita domiciliar</h4>
<p>Serve para <b>identificar a condição de fragilidade</b>: mostra o que a consulta não mostra — o ambiente da casa (tapetes soltos, iluminação, degraus, banheiro sem barra), a organização dos medicamentos, a rede de apoio e a dinâmica familiar. Também é o momento de investigar <b>violência e negligência</b>.</p>
<h4>Fatores de risco sociofamiliares</h4>
<table><tr><th>Ambiente</th><th>Rede</th></tr>
<tr><td>Ambiente domiciliar inadequado · risco de queda · idoso acamado</td><td>Isolamento social · morar sozinho · família distante · rede de apoio frágil · sobrecarga do cuidador</td></tr></table>
<p>Somam-se <b>baixa renda</b>, <b>baixa escolaridade</b>, <b>suspeita de violência ou negligência</b> e <b>hospitalização recente</b>.</p>
<div class="key">Erro frequente em caso clínico: diante de um idoso que cai, <b>restringir as atividades</b>. A conduta certa é o contrário — <b>fortalecimento muscular, treino de equilíbrio</b> (exercício supervisionado), <b>revisão da polifarmácia</b> e <b>adaptação do ambiente</b>. Restringir acelera o declínio.</div>
""",
 "comoCai": [
  {"tema": "IVCF-20: pontuação e conduta", "secao": 2,
   "dica": "Caso com pontuação e quatro condutas. Elimine “sem intervenção adicional”, “internar” e “institucionalizar”; sobra a conduta proporcional feita na APS.",
   "ids": ["T29-2", "T29-3", "T32-4", "T32-8", "T32-9", "T32-20"]},
  {"tema": "Avaliação multidimensional: dimensões", "secao": 1,
   "dica": "A palavra “multidimensional” no enunciado entrega a resposta: clínico + funcional + social + psicológico.",
   "ids": ["T25-10", "T28-11", "T32-3", "T32-7", "T32-18"]},
  {"tema": "IVCF-20: o que é e como se aplica", "secao": 2,
   "dica": "O distrator é sempre a exclusividade: “só geriatra aplica” ou “dispensa avaliação multiprofissional”.",
   "ids": ["T25-11", "T26-9", "T26-10", "T28-18"]},
  {"tema": "Estratificação: robusto, risco de fragilização e frágil", "secao": 3,
   "dica": "Veja primeiro se há dependência para ABVD e para AIVD; depois conte os marcadores de risco.",
   "ids": ["T25-14", "T26-11", "T29-4", "T32-13"]},
  {"tema": "Visita domiciliar e sinais de alerta", "secao": 4,
   "dica": "Quedas de repetição e escoriações: identificar fragilidade e investigar violência na mesma visita.",
   "ids": ["T25-12", "T28-19", "T32-10"]},
  {"tema": "Fatores de risco sociofamiliares", "secao": 4, "ids": ["T25-19", "T28-20"]},
  {"tema": "Caderneta da Pessoa Idosa", "secao": 1, "ids": ["T32-16"]},
 ],
 "pegadinhas": [
  "“O IVCF-20 é aplicado exclusivamente por geriatras e gerontólogos” ou “pelo médico ou enfermeiro”: <b>errado</b>. Qualquer profissional treinado da APS aplica.",
  "“Aplicado o IVCF-20, não há necessidade de avaliação multiprofissional e sociofamiliar”: <b>errado</b>. O rastreamento sempre é complementado.",
  "“Fatores de risco, doenças e comorbidades estão excluídos do IVCF-20”: <b>errado</b>. Comorbidades múltiplas são uma das dimensões.",
  "“A alta pontuação reflete exclusivamente doenças crônicas”: <b>errado</b>. O instrumento é multidimensional e pontua também funcionalidade, cognição, humor, mobilidade, comunicação e idade.",
  "“A avaliação cognitiva só deve ser feita se houver queixa de memória”: <b>errado</b>. É rastreamento, feito mesmo sem queixa.",
  "“O MEEM avalia a dimensão social”: <b>errado</b>. O MEEM avalia <b>cognição</b>.",
  "“A integridade do sistema locomotor compõe a dimensão comunicação”: <b>errado</b>. Isso é <b>mobilidade</b>. Comunicação = órgãos sensoriais + cognição.",
  "“O prontuário eletrônico substitui a Caderneta da Pessoa Idosa”: <b>errado</b>. A caderneta acompanha a pessoa por toda a rede.",
  "Idoso que caiu: <b>restringir atividades</b> é erro. O certo é fortalecer, treinar equilíbrio e adaptar o ambiente.",
  "Vulnerabilidade moderada tratada com a mesma intensidade da alta: <b>errado</b>. A conduta é proporcional ao estrato.",
  "Ser independente para as AVD aparece como “fator de risco” em algumas listas: <b>errado</b>. Independência é <b>proteção</b>.",
 ],
 "flash": [
  {"p": "Em que ordem as atividades se perdem no declínio funcional?", "r": "Primeiro as <b>AAVD</b> (sociais, produtivas, recreativas), depois as <b>AIVD</b> (dinheiro, medicação, compras, telefone) e por último as <b>ABVD</b> (banho, vestir, alimentar)."},
  {"p": "Quanto tempo leva o IVCF-20 e quem pode aplicá-lo?", "r": "<b>5 a 10 minutos</b>, e pode ser aplicado por <b>qualquer profissional de saúde treinado</b> da atenção primária — não é exclusivo de geriatra."},
  {"p": "Quais são as duas funções do IVCF-20?", "r": "<b>Avaliação de risco</b> (identificar o idoso frágil) e <b>manejo clínico</b> (apontar o domínio alterado que merece intervenção específica)."},
  {"p": "Quais são as faixas de pontuação do IVCF-20?", "r": "Versão clássica: <b>0–6 baixo</b>, <b>7–14 moderado</b>, <b>≥ 15 alto</b>. Atenção: a prova da T32 usa <b>≥ 10 = alta vulnerabilidade</b>."},
  {"p": "Qual item do IVCF-20 tem o maior peso?", "r": "A <b>limitação para atividades instrumentais (AIVD)</b>, que vale <b>4 pontos</b>."},
  {"p": "Como se dividem os estratos de risco?", "r": "<b>1 a 3 robusto</b>; <b>4 a 5 em risco de fragilização</b>; <b>6 a 10 frágil</b>. O que define é a funcionalidade."},
  {"p": "Quais os dois pontos de corte de mobilidade que marcam o risco de fragilização?", "r": "Velocidade de marcha <b>VM-4m ≤ 0,8 m/s</b> ou <b>TUG ≥ 20 segundos</b>."},
  {"p": "Cite cinco marcadores de risco que independem do estado atual da pessoa.", "r": "Idade ≥ 80 anos, internação recente, polifarmácia (≥ 5 medicamentos), polipatologia, morar sozinho e viver em ILPI."},
  {"p": "A partir de quantos medicamentos se fala em polifarmácia?", "r": "<b>Cinco ou mais</b> medicamentos de uso contínuo."},
  {"p": "Quais os sinais de alerta da pessoa idosa na APS?", "r": "Polifarmácia, quedas, perda de peso não intencional, declínio cognitivo, incontinência, imobilidade, isolamento social e suspeita de violência."},
  {"p": "Para que serve a visita domiciliar na avaliação do idoso?", "r": "Para <b>identificar a condição de fragilidade</b>: mostra o ambiente da casa, a organização dos medicamentos, a rede de apoio e eventuais sinais de violência ou negligência."},
  {"p": "Idoso com duas quedas no último ano e cansaço. Qual a intervenção de melhor evidência?", "r": "<b>Exercício supervisionado de fortalecimento muscular e equilíbrio</b>, com revisão da medicação e adaptação do ambiente. Restringir atividades é erro."},
  {"p": "O que é a Caderneta da Pessoa Idosa e por que o prontuário não a substitui?", "r": "Reúne registros clínicos, funcionais, psicossociais e vacinais e <b>fica com a pessoa</b>, garantindo continuidade do cuidado em qualquer ponto da rede — o que o prontuário da unidade não faz."},
 ],
}

# ------------------------------------------------------------------ VIOL
C["conteudo"]["VIOL"] = {
 "titulo": "Violência contra a pessoa idosa e cuidado ao cuidador",
 "fonte": FONTE,
 "essencial": [
  "A violência contra a pessoa idosa ocorre, na maioria das vezes, <b>dentro da família</b>, praticada por um familiar.",
  "A <b>negligência</b> é a forma mais frequente, e <b>não deixa marca</b>: higiene inadequada, perda de peso, medicação irregular, ausência de cuidador.",
  "<b>Ausência de lesão física não afasta violência.</b> Negligência, abandono, violência psicológica e financeira são invisíveis ao exame.",
  "A notificação é <b>compulsória</b> e feita na <b>suspeita</b>, sem necessidade de confirmação jurídica. E <b>não é só</b> para a autoridade policial: também Ministério Público e Conselhos do Idoso (municipal, estadual ou nacional).",
  "<b>Fatores de risco</b>: dependência, deterioração cognitiva, dependência financeira e <b>estresse do cuidador</b>. <b>Proteção</b>: autonomia preservada e participação em atividades comunitárias.",
  "Precisar de ajuda para <b>executar</b> não retira a autonomia: a conduta é <b>apoiar</b> a decisão da pessoa idosa, nunca substituí-la pela da família.",
 ],
 "html": """
<h3>1. Tipos e fatores de risco</h3>
<p class="lead">A maior parte da violência contra a pessoa idosa acontece <b>no contexto familiar</b>, praticada por um membro da própria família — e raramente há lesão visível.</p>
<table><tr><th>Tipo</th><th>Como se manifesta</th></tr>
<tr><td><b>Negligência</b> <i>(a mais frequente)</i></td><td>Deixar de prover cuidado, higiene, alimentação, medicação e supervisão. Aparece como perda de peso, higiene inadequada, uso irregular de remédios, casa desorganizada, ausência de cuidador.</td></tr>
<tr><td><b>Física</b></td><td>Escoriações, hematomas, fraturas — sobretudo quando <b>se repetem</b> e a explicação não combina com a lesão.</td></tr>
<tr><td><b>Psicológica</b></td><td>Gritos, humilhação, ameaça, isolamento imposto, infantilização.</td></tr>
<tr><td><b>Financeira / patrimonial</b></td><td>Uso indevido de dinheiro, aposentadoria e bens. Ligada à <b>dependência financeira</b>.</td></tr>
<tr><td><b>Abandono</b> e <b>autonegligência</b></td><td>Ausência de quem deveria cuidar; ou a própria pessoa deixando de cuidar de si.</td></tr></table>
<table><tr><th>Fatores de risco</th><th>Fatores de proteção</th></tr>
<tr><td>Deterioração das capacidades <b>cognitivas</b><br><b>Estresse e sobrecarga do cuidador</b><br><b>Dependência financeira</b> do idoso<br>Dependência funcional · isolamento · morar com o agressor</td><td><b>Autonomia</b> para as atividades da vida diária<br><b>Participação em atividades comunitárias</b><br>Rede de apoio ampla · renda própria</td></tr></table>
<div class="key">A regra que resolve as questões: <b>o que aumenta dependência e isolamento é risco; o que preserva autonomia e convívio é proteção</b>. Quem circula e convive é visto por outras pessoas e tem a quem recorrer.</div>
<p>Sinais de uma situação velada: <b>isolamento + dependência + silêncio</b>. A pessoa evita falar de conflitos familiares, diz que “não gosta de incomodar”, deixa de frequentar o que frequentava.</p>

<h3>2. Notificação e conduta</h3>
<ul>
<li>A notificação é <b>compulsória</b> e feita na <b>suspeita</b> — não se exige confirmação jurídica nem prova.</li>
<li>Os casos de suspeita ou confirmação de maus-tratos devem ser comunicados a <b>qualquer um</b> destes: <b>autoridade policial, Ministério Público, Conselho Municipal, Estadual ou Nacional do Idoso</b>. Dizer que é “exclusivamente à autoridade policial” é errado.</li>
<li>A notificação em saúde segue também para a <b>vigilância epidemiológica</b>.</li>
<li>A conduta é <b>ampliada</b>: avaliação multidimensional, incentivo ao autocuidado, fortalecimento da rede de apoio, notificação e <b>articulação intersetorial</b> (assistência social, conselho do idoso, Ministério Público).</li>
</ul>
<p>Pelo <b>Estatuto do Idoso</b>, são infrações que motivam notificação, entre outras: obstar o acesso a cargo público por motivo de idade; <b>recusar, retardar ou dificultar atendimento</b> de saúde sem justa causa; e <b>exibir ou veicular imagem ou informação depreciativa</b> da pessoa idosa.</p>
<div class="key">Em questões de notificação, as palavras <b>“exclusivamente”, “apenas”, “somente”</b> e a exigência de <b>confirmação prévia</b> marcam a alternativa errada.</div>

<h3>3. O cuidador</h3>
<ul>
<li>A <b>sobrecarga do cuidador</b> é um dos principais gatilhos de violência e negligência. Cuidar de quem cuida faz parte da conduta.</li>
<li>O estresse decorre da <b>situação de cuidar</b>, e não de uma suposta fragilidade pessoal do cuidador. <b>Culpabilizá-lo é erro.</b></li>
<li><b>Grupos de apoio entre cuidadores</b> estão entre as intervenções mais eficazes. Orientar que ele <b>evite</b> o contato com outros cuidadores é erro.</li>
<li>Condutas recomendadas: encorajar a <b>reavaliação constante</b> da situação e o <b>replanejamento da rotina</b>; fortalecer os <b>recursos pessoais</b> para manejo do estresse; orientar sobre a doença; organizar <b>rodízio</b> e períodos de descanso; acionar a rede.</li>
</ul>
<div class="key">Dependência parcial para AIVD — manejo de medicamentos e finanças — <b>não</b> autoriza substituir as decisões da pessoa idosa por decisões da família. A conduta é <b>apoiar</b> a decisão: simplificar a prescrição, usar organizador de comprimidos, envolver a pessoa na escolha.</div>
""",
 "comoCai": [
  {"tema": "Fatores de risco e sinais de violência", "secao": 1,
   "dica": "Sequências V/F ou caso clínico com isolamento, tristeza e dependência. Autonomia e convívio são proteção, não risco.",
   "ids": ["T25-15", "T32-2"]},
  {"tema": "Negligência e notificação", "secao": 2,
   "dica": "Procure “ausência de lesão afasta violência”, “só após confirmação jurídica” e “exclusivamente à autoridade policial”. Todas erradas.",
   "ids": ["T25-17", "T32-5"]},
  {"tema": "Cuidado ao cuidador", "secao": 3,
   "dica": "Descarte o que culpabiliza o cuidador e o que manda evitar contato com outros cuidadores.",
   "ids": ["T25-16"]},
 ],
 "pegadinhas": [
  "“A ausência de lesões físicas afasta a hipótese de violência”: <b>errado</b>. Negligência, abandono e violência psicológica e financeira não deixam marca.",
  "“A intervenção só deve ocorrer após confirmação jurídica da violência”: <b>errado</b>. A notificação é feita na <b>suspeita</b>.",
  "“Os casos devem ser comunicados exclusivamente à autoridade policial”: <b>errado</b>. Também ao Ministério Público e aos Conselhos do Idoso.",
  "“Basta orientar o cuidador, sem registro formal”: <b>errado</b>. A notificação é <b>compulsória</b>.",
  "“A autonomia do idoso para as AVD é fator de risco para violência”: <b>errado</b>. É fator de <b>proteção</b>.",
  "“A participação em atividades comunitárias é fator de risco”: <b>errado</b>. Também é <b>proteção</b>.",
  "“O estresse do cuidador decorre da própria vulnerabilidade dele, e não da situação do paciente”: <b>errado</b>, e culpabiliza o cuidador.",
  "“Evitar o contato com outros cuidadores para não sobrecarregar”: <b>errado</b>. Grupos de apoio entre cuidadores são das intervenções mais eficazes.",
  "“A dependência para AIVD justifica substituir as decisões da pessoa idosa pelas da família”: <b>errado</b>. Precisar de ajuda para executar não retira a autonomia para decidir.",
  "“Isolamento e medo de sair de casa são adaptações esperadas do envelhecimento”: <b>errado</b>, e é etarismo. São sinais de alerta.",
 ],
 "flash": [
  {"p": "Onde e por quem a violência contra a pessoa idosa ocorre na maioria das vezes?", "r": "No <b>contexto familiar</b>, praticada por um membro da própria família."},
  {"p": "Qual é a forma mais frequente de violência contra a pessoa idosa?", "r": "A <b>negligência</b>: deixar de prover cuidado, higiene, alimentação, medicação e supervisão."},
  {"p": "A ausência de lesões físicas afasta a hipótese de violência?", "r": "Não. Negligência, abandono, violência psicológica e violência financeira <b>não deixam marca</b>."},
  {"p": "A quem devem ser comunicados os casos de suspeita de maus-tratos contra a pessoa idosa?", "r": "À <b>autoridade policial, ao Ministério Público ou aos Conselhos Municipal, Estadual ou Nacional do Idoso</b> — não exclusivamente à polícia. E a notificação em saúde é compulsória."},
  {"p": "É preciso confirmar a violência antes de notificar?", "r": "Não. A notificação é feita na <b>suspeita</b>, sem necessidade de confirmação jurídica."},
  {"p": "Cite três fatores de risco e dois de proteção para violência contra a pessoa idosa.", "r": "<b>Risco</b>: deterioração cognitiva, estresse do cuidador, dependência financeira (e dependência funcional, isolamento). <b>Proteção</b>: autonomia para as AVD e participação em atividades comunitárias."},
  {"p": "Qual a tríade que sugere violência velada?", "r": "<b>Isolamento + dependência + silêncio</b> — a pessoa evita falar de conflitos familiares e deixa de frequentar o que frequentava."},
  {"p": "Por que é errado orientar o cuidador a evitar contato com outros cuidadores?", "r": "Porque <b>grupos de apoio entre cuidadores</b> estão entre as intervenções mais eficazes contra a sobrecarga."},
  {"p": "Idoso dependente para manejo de medicação e finanças: a família deve decidir por ele?", "r": "Não. Precisar de ajuda para <b>executar</b> não retira a <b>autonomia</b> para decidir. A conduta é apoiar a decisão, não substituí-la."},
 ],
}

# ------------------------------------------------------------------ APS
C["conteudo"]["APS"] = {
 "titulo": "APS, princípios do SUS e determinantes sociais",
 "fonte": FONTE,
 "essencial": [
  "<b>Longitudinalidade</b> = acompanhamento <b>ao longo do tempo</b> pela mesma equipe, com vínculo. É o atributo mais cobrado, e tido como o mais exclusivo da APS.",
  "Princípios do SUS: <b>universalidade</b> (todos), <b>integralidade</b> (o cuidado completo) e <b>equidade</b> (mais a quem mais precisa). Organização: descentralização, regionalização, hierarquização e <b>participação popular</b>.",
  "<b>Equidade não é igualdade</b>: tratar todos igualmente quando partem de condições desiguais <b>mantém</b> a desigualdade.",
  "<b>Determinantes sociais</b> (Dahlgren e Whitehead): a camada fixa (idade, sexo, hereditariedade) não orienta intervenção — o que orienta é habitação, renda, educação, trabalho e ambiente.",
  "<b>Rastreamento</b> é em <b>assintomáticos</b>; <b>diagnóstico precoce</b> é em quem já tem sintoma. <b>Oportunístico</b> = a pessoa veio por outro motivo e o serviço aproveitou.",
 ],
 "html": """
<h3>1. Atributos da atenção primária</h3>
<table><tr><th>Atributo</th><th>Definição</th></tr>
<tr><td><b>Acesso / primeiro contato</b></td><td>A APS é a <b>porta de entrada</b> do sistema.</td></tr>
<tr><td><b>Longitudinalidade</b></td><td>Acompanhamento <b>ao longo do tempo</b>, com o mesmo médico e a mesma equipe, baseado em <b>vínculo e confiança</b>. A pessoa é acompanhada por quem a conhece bem e com quem se sente à vontade para relatar seus problemas.</td></tr>
<tr><td><b>Integralidade</b></td><td>Oferta de ações de promoção, prevenção, cura e reabilitação, respondendo ao conjunto das necessidades.</td></tr>
<tr><td><b>Coordenação do cuidado</b></td><td>A APS organiza o percurso da pessoa pela <b>rede</b>, inclusive quando encaminha.</td></tr></table>
<div class="key"><b>Longitudinalidade</b> é <b>tempo e vínculo</b>; <b>coordenação</b> é <b>rede</b>. Essa distinção resolve o atributo mais cobrado da disciplina. A longitudinalidade produz diagnósticos e tratamentos mais precisos e reduz encaminhamentos desnecessários.</div>
<p class="muted">Atributos derivados: orientação familiar, orientação comunitária e competência cultural.</p>

<h3>2. Princípios e diretrizes do SUS</h3>
<table><tr><th>Princípio</th><th>Significado</th></tr>
<tr><td><b>Universalidade</b></td><td>Saúde é direito de <b>todos</b> e dever do Estado. Vale para qualquer pessoa em território nacional, <b>independentemente de documentação</b>, nacionalidade ou endereço.</td></tr>
<tr><td><b>Integralidade</b></td><td>Cuidado completo em todos os níveis — da promoção à reabilitação, da UBS à alta complexidade.</td></tr>
<tr><td><b>Equidade</b></td><td>Tratar <b>desigualmente os desiguais</b>, ofertando mais a quem mais precisa.</td></tr></table>
<p><b>Diretrizes de organização</b>: descentralização, regionalização, hierarquização e <b>participação da comunidade</b> (controle social, por meio de conselhos e conferências de saúde).</p>
<div class="key"><b>Igualdade × equidade</b>: dar o mesmo a todos é igualdade; dar mais a quem precisa de mais é <b>equidade</b>. Protocolos homogêneos “para garantir o mesmo acesso a todos” soam justos, mas <b>mantêm</b> a desigualdade — por isso são alternativa errada nas questões de equidade.</div>
<p>Na estratificação de risco da pessoa idosa, os dois princípios aparecem juntos: <b>equidade</b> (mais cuidado para quem tem maior vulnerabilidade, com distribuição proporcional dos recursos) e <b>integralidade</b> (abordagem biológica, funcional e social, integrando promoção, prevenção e cuidado).</p>

<h3>3. Determinantes sociais da saúde</h3>
<p>Modelo de <b>Dahlgren e Whitehead</b>, em camadas:</p>
<ul>
<li><b>Camada fixa</b>: idade, sexo e fatores hereditários. Não se modifica e <b>não orienta plano de intervenção</b>.</li>
<li><b>Estilo de vida</b> dos indivíduos.</li>
<li><b>Redes sociais e comunitárias</b>.</li>
<li><b>Condições de vida e de trabalho</b>: habitação, educação, emprego, saneamento, serviços de saúde.</li>
<li><b>Condições socioeconômicas, culturais e ambientais gerais</b>.</li>
</ul>
<div class="key">Quando o caso descreve um contexto social marcante (casa superlotada, desemprego, baixa escolaridade, violência no território, baixa renda), a resposta é a que <b>reconhece os determinantes sociais</b> — nunca a que responsabiliza o indivíduo por seus hábitos.</div>
<p>Exemplos que a disciplina usa: o <b>racismo institucional</b> como determinante social; a associação entre <b>baixa escolaridade e renda</b> e doenças crônicas nas populações do campo; e a cadeia <b>isolamento social → redução da participação → declínio funcional → fragilidade</b> na pessoa idosa.</p>

<h3>4. Linha de cuidado e sinais de alerta</h3>
<ul>
<li>O <b>acolhimento</b> é um dos primeiros passos da <b>Linha de Cuidado Integral à Pessoa Idosa no SUS</b> (BRASIL, 2018).</li>
<li>A APS, como porta de entrada, faz a <b>estratificação</b> entre idosos independentes e dependentes funcionalmente e atua na promoção da saúde e qualidade de vida.</li>
<li>A equipe deve identificar <b>precocemente</b> os sinais de alerta, entre eles a <b>polifarmácia</b> e a <b>suspeita de violência</b>.</li>
</ul>
<p><b>Intervenções para adequar os serviços aos idosos na UBS</b> (Nota Técnica da rede de atenção à pessoa idosa):</p>
<table><tr><th>Nível</th><th>Exemplos</th></tr>
<tr><td><b>Promoção</b></td><td>Programas de hábitos saudáveis: atividade física regular, alimentação balanceada, prevenção de doenças, grupos de convivência.</td></tr>
<tr><td><b>Prevenção e avaliação</b></td><td>Acolhimento e estratificação de risco, avaliação multidimensional com IVCF-20, revisão da polifarmácia, atualização vacinal, Caderneta da Pessoa Idosa, visita domiciliar.</td></tr>
<tr><td><b>Reabilitação</b></td><td>Serviços que ajudem a recuperar funcionalidade após quedas ou agravos de doenças crônicas.</td></tr>
<tr><td><b>Estrutura</b></td><td>Acessibilidade física da UBS: corrimão, piso antiderrapante, sinalização, prioridade no atendimento.</td></tr></table>
<p class="muted">Instrumentos de organização: <b>plano terapêutico singular</b>, <b>coordenação pela APS</b> e <b>articulação em rede (RAS)</b>.</p>

<h3>5. Prevenção e rastreamento</h3>
<table><tr><th>Conceito</th><th>Definição</th></tr>
<tr><td><b>Prevenção primária</b></td><td>Evitar que a doença ocorra: vacinação contra HPV, preservativo, educação em saúde.</td></tr>
<tr><td><b>Rastreamento</b></td><td>Buscar a doença em pessoas <b>assintomáticas</b>.<br>• <b>Organizado</b>: o serviço <b>convoca</b> a população-alvo por faixa etária e intervalo definidos.<br>• <b>Oportunístico</b>: a pessoa procurou o serviço por <b>outro motivo</b> e a equipe aproveita para ofertar o exame.</td></tr>
<tr><td><b>Diagnóstico precoce</b></td><td>Identificar a doença em estágio inicial em quem já apresenta <b>sintomas ou sinais</b>.</td></tr>
<tr><td><b>Diagnóstico definitivo</b></td><td>Confirmação por exame complementar (no colo do útero, a colposcopia com biópsia).</td></tr></table>
<div class="key">A diferença entre <b>rastreamento</b> e <b>diagnóstico precoce</b> é a presença de sintoma: rastreamento é em <b>assintomático</b>. E “oportunístico” indica que o serviço <b>aproveitou</b> um contato feito por outra razão.</div>
""",
 "comoCai": [
  {"tema": "Determinantes sociais da saúde", "secao": 3,
   "dica": "Caso com contexto social forte. Elimine a camada fixa (idade, sexo, hereditariedade) e a alternativa que culpa o estilo de vida.",
   "ids": ["T26-17", "T29-1", "T32-11"]},
  {"tema": "Atributos da APS", "secao": 1,
   "dica": "O enunciado descreve “mesmo médico, mesma equipe, ao longo do tempo”: é longitudinalidade. Caiu em duas provas com texto idêntico.",
   "ids": ["T25-3", "T28-16"]},
  {"tema": "Princípios do SUS", "secao": 2,
   "dica": "Universalidade, integralidade e equidade. Cuidado para não confundir participação popular com integralidade.",
   "ids": ["T25-5", "T32-14"]},
  {"tema": "Linha de cuidado e sinais de alerta", "secao": 4,
   "dica": "Polifarmácia e suspeita de violência SÃO sinais de alerta. Alternativas que negam isso estão erradas.",
   "ids": ["T25-18", "T25-20"]},
  {"tema": "Prevenção e rastreamento", "secao": 5, "ids": ["T28-10"]},
 ],
 "pegadinhas": [
  "Confundir <b>longitudinalidade</b> (tempo e vínculo) com <b>coordenação</b> (organizar o percurso na rede). É a troca mais cobrada.",
  "“A polifarmácia não é sinal de alerta” e “as suspeitas de violência não são sinais de alerta”: <b>ambas erradas</b>. As duas são sinais de alerta clássicos.",
  "Tratar <b>participação popular</b> como sinônimo de integralidade: participação popular é <b>controle social</b> (conselhos e conferências).",
  "“Protocolos homogêneos para todas as populações garantem o mesmo acesso”: soa justo, mas é <b>igualdade</b>, não equidade — e mantém a desigualdade.",
  "Marcar <b>idade, sexo e fatores hereditários</b> como determinantes a considerar num plano de intervenção: é a camada <b>fixa</b>, que não se modifica.",
  "Começar a resposta por <b>estilo de vida</b> num caso de pobreza e desemprego: culpabiliza a família e ignora os determinantes estruturais.",
  "Confundir <b>rastreamento</b> com <b>diagnóstico precoce</b>: rastreamento é em <b>assintomáticos</b>.",
  "Exigir documento, CPF ou comprovante de residência para atender: fere a <b>universalidade</b>.",
 ],
 "flash": [
  {"p": "Qual atributo da APS corresponde ao acompanhamento ao longo do tempo pela mesma equipe?", "r": "<b>Longitudinalidade</b> — baseada em vínculo e confiança, é tida como a característica central e mais exclusiva da APS."},
  {"p": "Diferencie longitudinalidade de coordenação do cuidado.", "r": "<b>Longitudinalidade</b> é tempo e vínculo com a mesma equipe. <b>Coordenação</b> é organizar o percurso da pessoa pela rede, inclusive quando encaminha."},
  {"p": "Quais são os três princípios doutrinários do SUS?", "r": "<b>Universalidade</b> (todos têm direito), <b>integralidade</b> (cuidado completo) e <b>equidade</b> (mais a quem mais precisa)."},
  {"p": "Qual a diferença entre igualdade e equidade?", "r": "<b>Igualdade</b> é dar o mesmo a todos. <b>Equidade</b> é dar mais a quem precisa de mais. Tratar igualmente quem parte de condições desiguais mantém a desigualdade."},
  {"p": "Como a estratificação de risco se relaciona com os princípios do SUS?", "r": "Com a <b>equidade</b> (mais cuidado para quem tem maior vulnerabilidade, com distribuição proporcional de recursos) e com a <b>integralidade</b> (abordagem biológica, funcional e social integrada)."},
  {"p": "No modelo de Dahlgren e Whitehead, qual camada não orienta plano de intervenção?", "r": "A camada <b>fixa</b>: idade, sexo e fatores hereditários — não se modifica."},
  {"p": "Diferencie rastreamento de diagnóstico precoce.", "r": "<b>Rastreamento</b> busca a doença em pessoas <b>assintomáticas</b>. <b>Diagnóstico precoce</b> identifica a doença em estágio inicial em quem já tem sintomas ou sinais."},
  {"p": "O que é rastreamento oportunístico?", "r": "Quando a pessoa procura o serviço <b>por outro motivo</b> e a equipe aproveita o contato para ofertar o exame. No organizado, o serviço <b>convoca</b> a população-alvo."},
  {"p": "Cite duas intervenções da UBS para adequar os serviços à pessoa idosa.", "r": "Uma de <b>promoção</b> (programas de atividade física, alimentação saudável, grupos de convivência) e uma de <b>reabilitação</b> (recuperar funcionalidade após quedas ou agravos). Valem também acolhimento com estratificação, revisão da polifarmácia, vacinação e visita domiciliar."},
 ],
}

# ------------------------------------------------------------------ EQUI
C["conteudo"]["EQUI"] = {
 "titulo": "Políticas de equidade em saúde",
 "fonte": FONTE,
 "essencial": [
  "Todas essas políticas seguem a mesma lógica: <b>equidade</b>. Qualquer alternativa que <b>restrinja, exclua, condicione ou imponha</b> está errada — elas existem para ampliar acesso.",
  "O <b>objetivo geral</b> tem sempre a forma “promover a saúde integral da população X, reduzindo desigualdades e combatendo a discriminação”. Os <b>específicos</b> descem ao detalhe (um indicador, um agravo, uma ação).",
  "<b>Monitorar indicadores desagregados</b> (raça/cor, território) é linha comum: sem o dado, a desigualdade fica invisível.",
  "Não confunda: <b>PNAISP</b> = adultos no sistema prisional (inclui os <b>provisórios</b>); <b>PNAISARI</b> = adolescentes em conflito com a lei.",
  "<b>Saúde indígena</b> é a exceção: subsistema <b>dentro do SUS</b>, mas com responsabilidade <b>preponderante da União</b> (SESAI e DSEI).",
 ],
 "html": """
<h3>1. Equidade: a lógica comum de todas essas políticas</h3>
<p class="lead">São políticas diferentes, mas o raciocínio da prova é sempre o mesmo. Se você entender o padrão, acerta mesmo sem lembrar o número da portaria.</p>
<div class="key"><b>A alternativa certa amplia; as erradas restringem.</b> Elimine de saída tudo que <b>restrinja</b> acesso, <b>exclua</b> um grupo ou um nível de atenção, <b>condicione</b> o atendimento a documento ou endereço, ou <b>imponha</b> algo à pessoa.</div>
<ul>
<li><b>Objetivo geral</b> × <b>objetivo específico</b>: o geral é o mais amplo (“promover a saúde integral da população X, eliminando a discriminação e reduzindo desigualdades”). Os específicos tratam de um indicador, um agravo ou uma ação concreta. A banca testa essa diferença.</li>
<li><b>Dados desagregados</b>: monitorar e avaliar indicadores por raça/cor e território é linha comum. Dizer que isso “estimula o preconceito” é sempre errado — sem medir, não se enfrenta.</li>
<li><b>Intersetorialidade</b>: a causa do adoecimento está fora do setor saúde (habitação, educação, emprego, saneamento).</li>
<li><b>Competência cultural</b>: formar e qualificar os profissionais, e adaptar a comunicação — não esperar que a população se adapte ao serviço.</li>
<li><b>Participação social</b>: envolver a própria população na concepção, execução e avaliação das ações.</li>
</ul>

<h3>2. População LGBT</h3>
<ul>
<li><b>Portaria nº 2.836, de 2011</b> — Política Nacional de Saúde Integral de Lésbicas, Gays, Bissexuais, Travestis e Transexuais.</li>
<li><b>Objetivo geral</b>: promover a saúde integral da população LGBT, <b>eliminando a discriminação e o preconceito institucional</b> e contribuindo para a redução das desigualdades e para a consolidação do SUS como sistema universal, integral e equitativo.</li>
<li><b>Objetivos específicos</b>, entre outros: monitorar, avaliar e difundir <b>indicadores</b> de saúde com recortes étnico-racial e territorial; ampliar o acesso com <b>acolhimento qualificado</b> e resolutividade; incluir ações <b>educativas</b> nas rotinas dos serviços; atender também <b>adolescentes e idosos</b> da população LGBT.</li>
<li><b>Nome social</b>: o uso é um <b>direito garantido</b> pela Carta dos Direitos dos Usuários da Saúde.</li>
<li>O <b>processo transexualizador</b> é garantido no SUS, e a APS participa dele acolhendo, acompanhando e encaminhando.</li>
<li><b>Educação permanente</b> dos profissionais sobre saúde LGBT é linha de ação — o despreparo da equipe é uma das principais barreiras de acesso.</li>
</ul>

<h3>3. População negra</h3>
<ul>
<li><b>Portaria nº 992, de 2009</b> — Política Nacional de Saúde Integral da População Negra (PNSIPN).</li>
<li><b>Objetivo geral</b>: promover a saúde integral da população negra, priorizando a <b>redução das desigualdades étnico-raciais</b> e o <b>combate ao racismo e à discriminação</b> nas instituições e serviços do SUS.</li>
<li><b>Marca da política</b>: reconhecimento do <b>racismo, das desigualdades étnico-raciais e do racismo institucional como determinantes sociais</b> das condições de saúde, com vistas à promoção da <b>equidade em saúde</b>.</li>
<li>Objetivos específicos: <b>garantir e ampliar o acesso</b>; <b>melhorar a qualidade dos sistemas de informação</b>, com coleta e análise de dados desagregados por <b>raça, cor e etnia</b>.</li>
<li>O preenchimento do campo <b>raça/cor</b> nos formulários é instrumento de <b>combate</b> ao racismo, não de estímulo ao preconceito.</li>
</ul>
<p class="muted">Dados usados nas provas: 37,8% da população adulta preta ou parda avalia a própria saúde como regular, ruim ou muito ruim, contra 29,7% entre brancos; pretos ou pardos estão 73,5% mais expostos a domicílios em condições precárias.</p>

<h3>4. Populações do campo, das florestas e das águas; população indígena</h3>
<h4>PNSIPCFA</h4>
<ul>
<li>Abrange <b>camponeses, agricultores familiares, assentados, acampados, assalariados e temporários</b>, além de comunidades tradicionais: <b>quilombolas, ribeirinhos, extrativistas</b> e <b>populações atingidas por barragens</b>.</li>
<li>Cerca de <b>30 milhões de pessoas</b>, aproximadamente <b>15,65%</b> da população brasileira (PNAD 2010).</li>
<li>Problemas característicos: <b>limitação de acesso</b> e de qualidade dos serviços e <b>deficiência de saneamento ambiental</b>.</li>
<li>Fator de risco mais típico: <b>uso indiscriminado de agrotóxicos</b>, sem qualificação para aplicação e sem EPI.</li>
<li>Endemias ligadas ao território e ao trabalho rural: <b>malária, leishmaniose, doença de Chagas, esquistossomose, febre amarela</b>, acidentes com animais peçonhentos e intoxicação por agrotóxicos.</li>
<li>A inclusão da política no <b>Plano Estadual de Saúde</b> é competência da <b>gestão estadual</b> — cada esfera responde pelo seu plano.</li>
</ul>
<h4>Saúde indígena</h4>
<ul>
<li><b>Lei 8.080/1990, Capítulo V</b>, incluído pela <b>Lei 9.836/1999</b> (Subsistema de Atenção à Saúde Indígena).</li>
<li>É <b>parte do SUS</b>, com responsabilidade <b>preponderante da União</b> — executado pela <b>SESAI</b> por meio dos <b>DSEI</b>.</li>
<li>Deve ser <b>descentralizado, hierarquizado e regionalizado</b>, como o SUS.</li>
<li>O SUS serve de <b>retaguarda e referência</b>, e <b>é o SUS que se adapta</b> nas regiões onde residem as populações indígenas.</li>
<li>Acesso garantido nos <b>três níveis</b> de atenção e <b>participação indígena</b> nos conselhos de saúde.</li>
</ul>

<h3>5. População em situação de rua; privadas de liberdade e adolescentes</h3>
<h4>População em situação de rua</h4>
<ul>
<li><b>Portaria Interministerial nº 2, de 2012</b>.</li>
<li><b>Consultório na Rua</b>: equipes multiprofissionais da atenção básica que levam o cuidado <b>in loco</b>, onde as pessoas vivem e transitam, em parceria com a UBS do território.</li>
<li>Atributos: <b>porta de entrada preferencial</b>, atenção <b>integral e longitudinal</b>, <b>coordenação do cuidado</b>.</li>
<li>Ações: <b>busca ativa</b> dos agravos mais prevalentes (tuberculose, IST, hepatites virais, dermatoses, uso abusivo de álcool e outras drogas), articulação com a rede e atendimento das demandas espontâneas e identificadas pela equipe.</li>
<li>A diretriz para álcool e outras drogas é a <b>redução de danos</b>. Encaminhar “todos” à reabilitação, como regra, é errado.</li>
</ul>
<h4>PNAISP e PNAISARI</h4>
<table><tr><th></th><th>PNAISP</th><th>PNAISARI</th></tr>
<tr><td>Quem</td><td><b>Adultos</b> (acima de 18 anos) no sistema prisional</td><td><b>Adolescentes</b> em conflito com a lei, em medida socioeducativa</td></tr>
<tr><td>Norma</td><td>Portaria Interministerial nº 1, de 2014</td><td>Portaria nº 3.390/2013 (citada nas provas)</td></tr>
<tr><td>Ponto central</td><td>Inclui os presos <b>provisórios</b>, não só os sentenciados. Cada <b>unidade de Atenção Primária Prisional (APPS)</b> passa a ser <b>ponto de atenção da RAS</b>.</td><td><b>Articulação entre saúde e Justiça</b>, com acesso contínuo e integral, incluindo saúde mental.</td></tr></table>

<h3>6. Povo cigano/romani e migrantes</h3>
<h4>Povo cigano/romani</h4>
<ul>
<li><b>Portaria nº 4.384, de 2018</b> — Política Nacional de Atenção Integral à Saúde do Povo Cigano/Romani.</li>
<li>Eixos: atenção integral em <b>todas as fases do curso de vida</b>; <b>saúde sexual e reprodutiva</b> com recorte cultural, de gênero e geracional; <b>saúde bucal</b>, com ampliação dos CEO; e produção de <b>informações sobre indicadores e determinantes sociais</b>.</li>
<li>Estratégias de intervenção: <b>intersetorialidade</b> (educação, habitação, emprego), <b>mediação intercultural</b> na formação dos profissionais, <b>comunicação adaptada</b> (não depender só de material escrito, dada a baixa escolaridade) e <b>participação</b> da comunidade em todas as etapas.</li>
</ul>
<h4>Migrantes, refugiados e apátridas</h4>
<ul>
<li>Pela <b>PNMRA</b> e pelos princípios do SUS, o atendimento é <b>universal</b>: acolher <b>independentemente de documentação</b>, nacionalidade ou situação migratória.</li>
<li>É errado exigir documentação regular, CPF ou comprovante de residência, ou condicionar consultas e vacinas à regularização prévia.</li>
<li>A <b>barreira linguística</b> pede mediação cultural e material na língua da pessoa, na mesma lógica das comunidades ciganas.</li>
</ul>
""",
 "comoCai": [
  {"tema": "População LGBT", "secao": 2,
   "dica": "Distinga objetivo geral de específico; e descarte o que restringe acesso, nega nome social ou nega educação permanente.",
   "ids": ["T26-12", "T28-2", "T29-5", "T32-1"]},
  {"tema": "População negra", "secao": 3,
   "dica": "Racismo institucional como determinante social e dados desagregados por raça/cor. “Não desagregar para evitar estigma” é sempre errado.",
   "ids": ["T26-15", "T28-4", "T29-8"]},
  {"tema": "Populações do campo, floresta e águas", "secao": 4,
   "dica": "Agrotóxico é o fator de risco típico. Cuidado com a lista de endemias trocada e com quem é responsável pelo Plano Estadual.",
   "ids": ["T28-3", "T29-9", "T32-17"]},
  {"tema": "População privada de liberdade e adolescentes", "secao": 5,
   "dica": "PNAISP é adulto e inclui o preso provisório; PNAISARI é adolescente. Não troque as duas.",
   "ids": ["T26-13", "T28-5", "T29-6"]},
  {"tema": "População indígena", "secao": 4,
   "dica": "Dentro do SUS, com responsabilidade preponderante da União. É o SUS que se adapta ao território.",
   "ids": ["T26-16", "T28-6"]},
  {"tema": "População em situação de rua", "secao": 5,
   "dica": "Consultório na Rua e redução de danos. Encaminhar “todos” os usuários à reabilitação é errado.",
   "ids": ["T26-14", "T29-7"]},
  {"tema": "Povo cigano/romani", "secao": 6,
   "dica": "Intersetorialidade, mediação intercultural, comunicação adaptada e participação — as quatro costumam estar certas.",
   "ids": ["T28-1", "T29-10"]},
  {"tema": "Migrantes e refugiados", "secao": 6, "ids": ["T32-15"]},
 ],
 "pegadinhas": [
  "Qualquer alternativa que <b>restrinja, exclua, condicione ou imponha</b> está errada nessas políticas. Elas existem para ampliar acesso.",
  "Confundir <b>objetivo geral</b> (amplo: promover saúde integral e reduzir desigualdades) com <b>objetivo específico</b> (um indicador, um agravo, uma ação).",
  "“Não desagregar dados por raça/cor para evitar estigmatização”: <b>errado</b>. Sem o dado não se enxerga nem se enfrenta a desigualdade.",
  "“Protocolos clínicos homogêneos garantem acesso igual para todas as raças”: <b>errado</b>. É igualdade, não equidade.",
  "“Não utilizar o nome social de travestis e transexuais”: <b>errado</b>. O uso é direito garantido pela Carta dos Direitos dos Usuários da Saúde.",
  "“Todos os usuários de drogas identificados devem ser encaminhados à reabilitação”: <b>errado</b>. A diretriz é <b>redução de danos</b>.",
  "Exigir <b>documento, CPF ou comprovante de residência</b> de migrante ou de pessoa em situação de rua: fere a universalidade.",
  "Trocar <b>PNAISP</b> (adultos, inclui presos provisórios) por <b>PNAISARI</b> (adolescentes em conflito com a lei).",
  "“A PNAISP cobre apenas os já sentenciados”: <b>errado</b>. Inclui os que estão sob custódia em <b>caráter provisório</b>.",
  "Colocar a saúde indígena <b>fora do SUS</b> ou sob a FUNAI: <b>errado</b>. É subsistema dentro do SUS, executado pela SESAI por meio dos DSEI.",
  "“Tuberculose, sífilis e sarampo” como as endemias típicas do campo e da floresta: <b>errado</b>. As típicas são malária, leishmaniose, Chagas, esquistossomose e intoxicação por agrotóxicos.",
  "“Atenção ao povo cigano considerando exclusivamente as necessidades dos adultos”: <b>errado</b>. É em todas as fases do curso de vida.",
 ],
 "flash": [
  {"p": "Qual é a forma típica do objetivo GERAL de uma política de equidade?", "r": "“Promover a saúde integral da população X, eliminando a discriminação e o preconceito institucional e contribuindo para a redução das desigualdades e a consolidação do SUS como universal, integral e equitativo.”"},
  {"p": "Qual portaria institui a Política Nacional de Saúde Integral LGBT e de que ano é?", "r": "<b>Portaria nº 2.836, de 2011.</b>"},
  {"p": "O uso do nome social por travestis e transexuais no SUS é garantido por quê?", "r": "Pela <b>Carta dos Direitos dos Usuários da Saúde</b>. Negar o nome social é alternativa sempre errada."},
  {"p": "Qual é a “marca” da Política Nacional de Saúde Integral da População Negra?", "r": "O reconhecimento do <b>racismo, das desigualdades étnico-raciais e do racismo institucional como determinantes sociais</b> das condições de saúde, com vistas à promoção da <b>equidade em saúde</b>."},
  {"p": "Por que preencher o campo raça/cor nos formulários do SUS?", "r": "Porque dados desagregados tornam a desigualdade <b>visível e mensurável</b>. É instrumento de combate ao racismo, não de estímulo ao preconceito."},
  {"p": "Quem é coberto pela PNSIPCFA?", "r": "Camponeses, agricultores familiares, assentados, acampados, assalariados e temporários, além de quilombolas, ribeirinhos, extrativistas e atingidos por barragens — cerca de 30 milhões de pessoas, 15,65% da população (PNAD 2010)."},
  {"p": "Qual o fator de risco mais característico das populações do campo?", "r": "O <b>uso indiscriminado de agrotóxicos</b>, sem qualificação para aplicação e sem uso de EPI."},
  {"p": "O Subsistema de Atenção à Saúde Indígena está dentro ou fora do SUS, e de quem é a responsabilidade?", "r": "<b>Dentro do SUS</b> (Lei 8.080, Capítulo V, incluído pela Lei 9.836/1999), com responsabilidade <b>preponderante da União</b>, executado pela SESAI por meio dos DSEI."},
  {"p": "O que é o Consultório na Rua e quais seus atributos?", "r": "Equipes multiprofissionais da atenção básica que levam o cuidado <b>in loco</b> à população em situação de rua. Atributos: porta de entrada preferencial, atenção integral e longitudinal e coordenação do cuidado."},
  {"p": "Diferencie PNAISP de PNAISARI.", "r": "<b>PNAISP</b>: adultos no sistema prisional, incluindo os <b>provisórios</b>, com cada unidade prisional de saúde como ponto da RAS. <b>PNAISARI</b>: adolescentes em conflito com a lei, com articulação entre saúde e Justiça."},
  {"p": "Quais as quatro estratégias de intervenção para as comunidades ciganas?", "r": "<b>Intersetorialidade</b>, <b>mediação intercultural</b> na formação dos profissionais, <b>comunicação adaptada</b> (não só material escrito) e <b>participação</b> da comunidade em todas as etapas."},
  {"p": "Migrante sem documentação procura a UBS. Qual a conduta?", "r": "<b>Acolher independentemente da documentação</b>, garantindo acesso universal, integral e equânime. Exigir CPF, comprovante de residência ou regularização prévia fere a universalidade."},
 ],
}

(DEST / "img").mkdir(parents=True, exist_ok=True)
arq = DEST / "dados.js"
if arq.exists():  # preserva questões já inseridas
    antigo = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))
    C["provas"], C["questoes"] = antigo["provas"], antigo["questoes"]
arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(f"{arq}: {len(C['topicos'])} tópicos, {len(C['conteudo'])} resumos, {len(C['questoes'])} questões")
