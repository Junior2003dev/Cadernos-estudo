"""Cartões extras de cada figura do atlas de Anatomia M3.

O cartão de identificação ("o que é cada marca?") é gerado automaticamente a partir
das legendas do atlas. Aqui ficam os cartões do que as provas pedem ALÉM do nome:
função, sequela se lesar, síndrome, de onde nasce o vaso, onde desemboca e a pegadinha.

Chave = nome do arquivo da imagem, como aparece no atlas.
"""

CARDS = {
# ------------------------------------------------------------------ CEREBELO
"t28-q04.jpg": [
 ("Nesta figura, a pirâmide e a úvula (7 e 8) pertencem a qual divisão?",
  "Ao <b>paleocerebelo</b>. É exatamente aqui que as quatro alternativas se diferenciam — todas as outras partes elas acertam."),
 ("Qual a função de cada divisão filogenética?",
  "<b>Arquicerebelo</b> → equilíbrio e tônus axial. <b>Paleocerebelo</b> → tônus e marcha. <b>Neocerebelo</b> → coordenação fina dos membros."),
],
"t28-q20.jpg": [
 ("Que síndrome resulta da lesão da estrutura nº 3 e quais seus sinais?",
  "<b>Síndrome de Wallenberg</b> (bulbo lateral, território da <b>PICA</b>): disfagia e disfonia pelo núcleo ambíguo, <b>Horner</b> e ataxia ipsilaterais, vertigem, e perda de <b>dor e temperatura na face ipsilateral e no corpo contralateral</b>."),
 ("Por que a alternativa “1 — Flóculo” está errada?",
  "Porque a seta aponta o <b>pedúnculo do flóculo</b>, o pedículo que o liga ao nódulo. O <b>flóculo</b> é a massa arredondada mais lateral."),
],
"t28-q12.jpg": [
 ("Qual folha do vermis fica logo abaixo da fissura prima? E da horizontal?",
  "Abaixo da <b>prima</b>: o <b>declive</b>. Abaixo da <b>horizontal</b>: o <b>tuber</b>. O <b>folium</b> fica entre as duas, acima da horizontal — por isso as alternativas com folium caem."),
 ("O que a fissura prima separa?",
  "O <b>lobo anterior do lobo posterior</b> do cerebelo — ou seja, o <b>paleocerebelo do neocerebelo</b>."),
],
"t31-q01.jpg": [
 ("Qual a importância clínica da estrutura nº 2 (tonsila do cerebelo)?",
  "É ela que <b>hernia pelo forame magno</b> na hipertensão da fossa posterior, comprimindo o <b>bulbo</b> — o que leva a parada respiratória e morte."),
],
"t31-q02.jpg": [
 ("A que divisão pertence cada núcleo cerebelar?",
  "<b>Fastigial</b> → arquicerebelo · <b>interpósito</b> (globoso e emboliforme) → paleocerebelo · <b>denteado</b> → neocerebelo. Seguem a ordem de <b>medial para lateral</b>."),
 ("Para onde projeta cada núcleo cerebelar?",
  "<b>Fastigial → núcleos vestibulares</b> (vias vestíbulo-espinhais) · <b>interpósito → núcleo rubro</b> · <b>denteado → tálamo → córtex cerebral</b>."),
],
"t31-q24.jpg": [
 ("Que sintoma esperar de um tumor nesta localização?",
  "<b>Tremor de intenção</b> nos membros superiores, com dismetria e disdiadococinesia — é o <b>lobo posterior</b> (neocerebelo), da coordenação fina. E os sinais são <b>ipsilaterais</b> à lesão."),
 ("Por que “base alargada e ataxia de tronco” não serve como resposta aqui?",
  "Porque esse é o quadro do <b>arquicerebelo</b> (lobo flóculo-nodular), e a massa está no hemisfério lateral, no lobo posterior."),
],

# ------------------------------------------------------------------ TRONCO
"t28-q03.jpg": [
 ("Qual núcleo motor está profundamente ao colículo facial, e por quê?",
  "O <b>núcleo do ABDUCENTE (VI)</b>. O relevo é formado pelas <b>fibras do nervo facial (VII)</b> fazendo o joelho interno ao <b>contornar</b> esse núcleo — o nome engana, mas quem está embaixo é o VI."),
 ("Ordene as estruturas da face posterior do bulbo, de medial para lateral.",
  "<b>Fascículo grácil · fascículo cuneiforme · pedúnculo cerebelar inferior</b>. Grácil = medial = membro inferior; cuneiforme = lateral = membro superior."),
],
"t28-q13.jpg": [
 ("Qual a sequela de lesar o nº 3 nesta figura?",
  "É o <b>nervo hipoglosso (XII)</b>: <b>diminuem os movimentos da língua</b>, que desvia <b>para o lado da lesão</b> ao ser protraída."),
 ("Por que a resposta é “núcleo cuneiforme” e não “fascículo cuneiforme”?",
  "Porque o enunciado aponta a <b>massa cinzenta</b> onde as fibras fazem sinapse. Abaixo são <b>fascículos</b> (substância branca); ao subirem terminam nos <b>núcleos</b> grácil e cuneiforme, de onde partem as fibras que decussam e formam o lemnisco medial."),
],
"t29-q04.jpg": [
 ("Qual a sequela de lesar o nº 3 nesta figura?",
  "É o <b>nervo facial (VII)</b>, fibras gustativas: <b>diminui o paladar</b> nos <b>2/3 anteriores</b> da língua, conduzido pelo <b>corda do tímpano</b>."),
 ("Quem leva paladar, salivação, faringe/laringe e movimento da língua?",
  "<b>Paladar</b>: 2/3 anteriores → VII; 1/3 posterior → IX. <b>Salivação</b>: submandibular e sublingual → VII; parótida → IX. <b>Faringe e laringe</b> (motor) → IX e X, pelo núcleo ambíguo. <b>Língua</b> (motor) → XII."),
],
"t28-q11.jpg": [
 ("Qual a sequela de lesar cada uma das três regiões?",
  "<b>1</b> — nervo abducente (VI): perde a <b>abdução do olho ipsilateral</b>. <b>2</b> — trato corticoespinhal: <b>hemiplegia contralateral</b>. <b>3</b> — lemnisco medial e via auditiva: <b>tato fino e vibração contralaterais</b> + queda da audição."),
 ("Por que a hemiplegia é contralateral mas a paralisia do olho é ipsilateral?",
  "Porque o <b>trato corticoespinhal</b> ainda não decussou nesse nível — a decussação das pirâmides é mais abaixo, no <b>bulbo</b>. Já o <b>nervo craniano</b> sai do seu próprio lado, sempre <b>ipsilateral</b>."),
],
"t28-q09.jpg": [
 ("O que caracteriza a síndrome da área A (base da ponte)?",
  "<b>Millard-Gubler</b>: <b>VI</b> (estrabismo convergente, por perder a abdução) e <b>VII</b> (paralisia facial periférica) <b>ipsilaterais</b> + <b>hemiplegia contralateral</b>."),
 ("O que caracteriza a síndrome da área B (base do mesencéfalo)?",
  "<b>Weber</b>: <b>III ipsilateral</b> — ptose, midríase e olho “para baixo e para fora” — + <b>hemiplegia contralateral</b>."),
 ("Diferencie Weber de Benedikt.",
  "Ambas pegam o <b>III ipsilateral</b>. A <b>Weber</b> é na <b>base</b> do mesencéfalo e soma <b>hemiplegia</b> contralateral; a <b>Benedikt</b> é no <b>tegmento</b> e soma <b>tremor e ataxia</b> contralaterais, por acometer o <b>núcleo rubro</b>."),
],
"t28-q15.jpg": [
 ("Que nível do tronco esta figura mostra e como você sabe?",
  "O <b>colículo inferior</b>, identificado pelo <b>núcleo do troclear (IV)</b>. Se fosse o colículo superior, o núcleo seria o do <b>oculomotor (III)</b>."),
 ("Qual a função do lemnisco lateral e como não confundi-lo com o medial?",
  "O <b>lemnisco LATERAL</b> é a via <b>AUDITIVA</b> e termina no colículo inferior. O <b>lemnisco MEDIAL</b> leva <b>tato fino, vibração e propriocepção</b>. Par que ajuda: colículo superior = visão = III; colículo inferior = audição = IV e lemnisco lateral."),
],
"t28-q16.jpg": [
 ("Quais nervos ocupam o ângulo ponto-cerebelar e em que ordem são atingidos?",
  "<b>V, VII e VIII</b>. O <b>schwannoma vestibular</b> começa pelo <b>VIII</b> (zumbido, surdez, vertigem) e, crescendo, atinge o <b>VII</b> (desvio da rima labial) e depois o <b>V</b> (anestesia facial, desvio da mandíbula)."),
 ("O que decide se a resposta é “VII e VIII” ou “V, VII e VIII”?",
  "Os <b>sinais do trigêmeo</b> no enunciado. Havendo <b>anestesia facial</b> e <b>desvio da mandíbula</b>, entra o <b>V</b> e são três nervos; só com zumbido, surdez e desvio da rima labial, são apenas <b>VII e VIII</b>."),
],
"t29-q24.jpg": [
 ("Qual a sequela de lesar o nº 3 nesta figura?",
  "É o <b>trato espinotalâmico</b>: perda de <b>dor, temperatura e tato grosseiro (protopático) CONTRALATERAIS</b>."),
 ("Qual a diferença entre fossa e cisterna interpeduncular?",
  "A <b>fossa</b> é a <b>depressão anatômica</b> entre os pedúnculos cerebrais; a <b>cisterna</b> é o <b>espaço cheio de líquor</b> contido nela. O assoalho é a <b>substância perfurada posterior</b>."),
 ("Qual a função do pedúnculo cerebelar superior?",
  "É a principal via de <b>SAÍDA</b> do cerebelo, levando as fibras do <b>núcleo denteado ao tálamo</b>. Decussa no mesencéfalo."),
],
"t31-q06.jpg": [
 ("Qual a sequela de lesar cada uma das três estruturas?",
  "<b>1 — substância negra</b>: tremor de repouso, bradicinesia e rigidez (tríade parkinsoniana). <b>2 — base do pedúnculo</b>: <b>hemiplegia contralateral</b>. <b>3 — colículo superior</b>: perda da <b>mobilidade vertical</b> do globo ocular."),
 ("Por que a lesão do colículo superior afeta o olhar vertical e não a audição?",
  "Porque o <b>colículo superior</b> é o centro dos <b>reflexos visuais e do olhar vertical</b> (sua lesão dá a síndrome de Parinaud). A <b>audição</b> é do <b>colículo inferior</b>."),
],
"t31-q07.jpg": [
 ("Qual a sequela de lesar o lemnisco medial (nº 3)?",
  "Perda do <b>tato epicrítico, vibração e propriocepção consciente CONTRALATERAIS</b> — ele já é a via pós-decussação da coluna dorsal."),
 ("Qual o distrator clássico dessa questão?",
  "Atribuir ao lemnisco medial <b>dor, temperatura e tato protopático</b>, que são do <b>trato espinotalâmico</b>. Guarde: <b>coluna dorsal → lemnisco medial</b> decussa no <b>bulbo</b>; <b>espinotalâmico</b> decussa na <b>medula</b>."),
],
"t31-q09.jpg": [
 ("Qual nervo tem núcleo nesta localização e o que sua lesão causa?",
  "O <b>troclear (IV)</b>, no nível do <b>colículo inferior</b>. Ele inerva o <b>oblíquo superior</b> (olho para baixo e para dentro), e sua lesão dá <b>diplopia vertical</b>, pior ao olhar para baixo."),
 ("Quais as duas particularidades do nervo troclear?",
  "É o <b>único que emerge pela face DORSAL</b> do tronco encefálico e o <b>único que decussa completamente</b> antes de sair."),
],
"t31-q10.jpg": [
 ("Qual a função da substância cinzenta periaquedutal (nº 3)?",
  "É o centro da <b>analgesia endógena</b>: pelos <b>núcleos da rafe</b> e pelo <b>locus ceruleus</b>, envia fibras descendentes que <b>inibem a transmissão da dor</b> no corno posterior da medula. É o sítio de ação central dos <b>opioides</b>."),
],
"t31-q11.jpg": [
 ("Qual neurotransmissor é produzido na região nº 3?",
  "<b>NORADRENALINA</b> — é o <b>locus ceruleus</b>, na parte dorsal da ponte, junto ao IV ventrículo. Está envolvido em alerta, atenção e resposta ao estresse."),
 ("Associe cada região à sua monoamina.",
  "<b>Locus ceruleus</b> (ponte) → noradrenalina · <b>substância negra</b> (mesencéfalo) → dopamina, via nigroestriatal · <b>área tegmentar ventral</b> → dopamina, via mesolímbica · <b>núcleos da rafe</b> → serotonina."),
],
"t31-q21.jpg": [
 ("Ordene o assoalho do IV ventrículo, de medial para lateral.",
  "Na porção bulbar: <b>trígono do hipoglosso · trígono do vago · área vestibular</b>. Mais acima, na porção pontina, está o <b>colículo facial</b>."),
 ("O que é o véu medular superior?",
  "A lâmina fina de substância branca que forma o <b>teto da metade superior do IV ventrículo</b>, estendida entre os dois <b>pedúnculos cerebelares superiores</b>."),
],
"t31-q23.jpg": [
 ("Grácil ou cuneiforme: qual é medial e o que cada um conduz?",
  "<b>Grácil</b> é <b>medial</b> e conduz o <b>membro inferior</b>; <b>cuneiforme</b> é <b>lateral</b> e conduz o <b>membro superior</b>. Os dois fazem sinapse nos núcleos homônimos antes de decussar."),
],

# ------------------------------------------------------------------ MENINGES
"t28-q01.jpg": [
 ("Descreva o trajeto completo do líquor a partir desta figura.",
  "Ventrículos laterais → <b>forame de Monro</b> → III ventrículo → <b>aqueduto de Sylvius</b> → IV ventrículo → <b>Magendie (mediana) e Luschka (laterais)</b> → espaço subaracnóideo → <b>granulações aracnóideas</b> → seio sagital superior."),
 ("Magendie ou Luschka: qual é mediana e qual é lateral?",
  "<b>Magendie = Mediana</b> (uma só) · <b>Luschka = Lateral</b> (duas). E cuidado: <b>Monro</b> é o forame interventricular, não uma veia — a veia é a de <b>Galeno</b>."),
],
"t29-q21.jpg": [
 ("A que estrutura o plexo coroide do IV ventrículo está preso?",
  "Ao <b>véu medular inferior</b> (tela coroidea), que forma o teto da metade inferior do ventrículo. <b>Não</b> “ao cerebelo”, e ele não se define pela proximidade com Magendie ou Luschka."),
],
"t28-q22.jpg": [
 ("O que passa por cada uma das três cisternas marcadas?",
  "<b>Ambiens</b>: artéria cerebral <b>posterior</b> e veia basal de Rosenthal. <b>Interpeduncular</b>: <b>III nervo</b>, topo da basilar e origem da cerebral posterior. <b>Quadrigêmea (superior)</b>: <b>veia cerebral magna de Galeno</b> e pineal."),
 ("Por que esta questão troca de gabarito entre as turmas?",
  "Porque a afirmação sobre a <b>cisterna ambiens</b> muda de artéria. Escrito “cerebral <b>posterior</b>”, está <b>certa</b>; escrito “cerebral <b>média</b>”, está <b>errada</b> — a média corre na cisterna do sulco lateral."),
],
"t29-q05.jpg": [
 ("Nesta versão, qual afirmação é a falsa e por quê?",
  "A <b>II</b>: diz que o <b>forame de Magendie</b> é a abertura <b>lateral</b>, quando ele é a <b>MEDIANA</b>. Aqui a afirmação I está certa, porque escreve “artéria cerebral posterior”."),
],
"t31-q05.jpg": [
 ("Qual a função da granulação aracnoide (nº 2)?",
  "<b>Devolver o líquor ao sangue venoso</b>: é a projeção da aracnoide para dentro do <b>seio sagital superior</b>. Também chamada corpúsculo de Pacchioni."),
 ("Em que cisterna fica a veia cerebral magna?",
  "Na <b>cisterna superior</b>, também chamada <b>quadrigêmea</b> — os dois nomes são a mesma cisterna, acima dos colículos."),
],
"t31-q08.jpg": [
 ("Que artéria causa esse sangramento e de onde ela vem?",
  "A <b>artéria meníngea média</b>, ramo da <b>artéria MAXILAR</b>, que vem da <b>carótida EXTERNA</b>. Entra no crânio pelo <b>forame espinhoso</b> e corre <b>entre o osso e a dura-máter</b>."),
 ("Por que o trauma temporal é tão perigoso?",
  "Porque o <b>ptério</b> — encontro do frontal, parietal, temporal e esfenoide — é o ponto <b>mais fino</b> do crânio e fica exatamente sobre o sulco da meníngea média. Resulta em <b>hematoma extradural</b>, arterial e rápido, com intervalo lúcido."),
 ("Diferencie hematoma extradural de subdural.",
  "<b>Extradural</b>: <b>artéria meníngea média</b>, entre o osso e a dura, jovem, intervalo lúcido, evolução rápida. <b>Subdural</b>: <b>veias-ponte</b>, sob a dura, idoso ou alcoolista, trauma leve, evolução insidiosa."),
],
"t31-q16.jpg": [
 ("Que estruturas passam pela cisterna interpeduncular?",
  "O <b>III nervo (oculomotor)</b>, o topo da <b>artéria basilar</b> e a origem da <b>artéria cerebral posterior</b>. Por isso um aneurisma aí comprime o oculomotor."),
 ("Quais os sinônimos que a prova usa para as cisternas?",
  "<b>Superior = quadrigêmea</b> (acima dos colículos, com a veia de Galeno). <b>Magna = cerebelo-bulbar = posterior</b> (a maior, entre cerebelo e bulbo, onde desemboca o forame de Magendie)."),
],

# ------------------------------------------------------------------ VENOSA
"t28-q08.jpg": [
 ("O que forma o seio reto e para onde ele vai?",
  "É formado pelo <b>seio sagital inferior</b> somado à <b>veia cerebral magna de Galeno</b>, e segue para a <b>confluência dos seios</b>."),
 ("Qual a diferença de posição entre os seios sagital superior e inferior?",
  "O <b>superior</b> fica na margem <b>FIXA</b> da foice, colado à calvária. O <b>inferior</b> fica na margem <b>LIVRE</b>, logo acima do corpo caloso."),
],
"t30-q05.jpg": [
 ("Por onde corre o seio occipital e onde ele termina?",
  "Sobe pela <b>crista occipital interna</b>, desde a margem do forame magno, e termina na <b>confluência dos seios</b>."),
],
"t28-q07.jpg": [
 ("Para onde drena cada uma das três veias superficiais?",
  "<b>Trolard</b> (anastomótica superior) → <b>seio sagital superior</b>. <b>Veia cerebral superficial média</b> → <b>seio esfenoparietal ou cavernoso</b>. <b>Labbé</b> (anastomótica inferior) → <b>seio transverso</b>."),
 ("Como identificar a afirmação falsa nessa questão?",
  "Duas afirmações sempre descrevem <b>a mesma veia (a nº 2)</b> com <b>destinos diferentes</b> — logo, uma delas é falsa. A verdadeira é a que manda para o <b>seio esfenoparietal ou cavernoso</b>."),
],
"t28-q02.jpg": [
 ("Onde desemboca o seio sigmoide?",
  "Na <b>veia jugular interna</b>, atravessando o <b>forame jugular</b>. É o fim da linha de toda a drenagem venosa encefálica."),
 ("Qual o caminho completo da drenagem venosa?",
  "<b>Sagital superior + reto → confluência dos seios → transverso → sigmoide → veia jugular interna</b>."),
 ("Qual segmento da carótida interna atravessa o seio cavernoso?",
  "O <b>C2</b> na maior parte das provas (a T31 adota C3). O que importa é reconhecer que a carótida faz ali o seu <b>sifão</b>, <b>dentro</b> do seio."),
],
"t28-q18.jpg": [
 ("Como diferenciar o seio marginal do occipital nas imagens?",
  "O <b>marginal</b> contorna a <b>margem do forame magno</b> e comunica com o plexo venoso vertebral. O <b>occipital</b> sobe pela <b>crista occipital interna</b> até a confluência. Olhe onde a seta encosta."),
],
"t29-q13.jpg": [
 ("O que passa dentro e na parede lateral do seio cavernoso?",
  "<b>Dentro</b>: a <b>carótida interna</b> e o <b>VI (abducente)</b>, solto junto a ela. Na <b>parede lateral</b>: <b>III, IV, V1 e V2</b>. Por isso o <b>VI</b> é o primeiro a ser afetado."),
 ("Por que infecções da face podem causar trombose do seio cavernoso?",
  "Porque as <b>veias oftálmicas não têm válvulas</b>, permitindo fluxo retrógrado da face para o seio. O quadro dá <b>oftalmoplegia, proptose e dor ocular</b>."),
 ("Quais as saídas do seio cavernoso?",
  "<b>Petroso superior → seio transverso</b> e <b>petroso inferior → veia jugular interna</b>. O <b>plexo basilar</b>, sobre o clivo, liga os dois lados e comunica com o plexo vertebral."),
],
"t29-q03.jpg": [
 ("Por que esse meningioma causa déficit que começa na perna e é bilateral?",
  "Porque é <b>parassagital</b>, na foice do cérebro: comprime os <b>dois lobos paracentrais</b> ao mesmo tempo, que é a área da <b>perna</b> na face medial. O vaso comprimido é a <b>cerebral anterior A4 (supracalosa)</b>."),
],
"t31-q04.jpg": [
 ("Qual o cuidado de leitura nessa questão?",
  "Ela pede <b>ONDE DESEMBOCA</b> cada estrutura, e não o <b>nome</b> dela. O destino final de quase toda a drenagem é a <b>veia jugular interna</b>."),
],
"t31-q19.jpg": [
 ("De onde vem a artéria meníngea média?",
  "Da <b>artéria MAXILAR</b>, que é ramo da <b>carótida EXTERNA</b> — e não da circulação encefálica. Entra no crânio pelo <b>forame espinhoso</b>."),
],
"t31-q22.jpg": [
 ("O que acontece se a carótida se romper dentro do seio cavernoso?",
  "Forma-se uma <b>fístula carótido-cavernosa</b>, com <b>exoftalmia pulsátil</b> e sopro — porque sangue arterial passa direto para o sistema venoso."),
],

# ------------------------------------------------------------------ ARTERIAL
"t28-q06.jpg": [
 ("Que déficit resulta da oclusão de cada um desses três vasos?",
  "<b>Cerebral anterior</b>: déficit <b>crural</b> contralateral (a artéria da perna). <b>Corióidea anterior</b>: <b>hemiplegia + hemianestesia + hemianopsia</b>. <b>AICA</b>: vertigem e <b>surdez</b>, pela artéria labiríntica."),
 ("De onde nascem AICA, PICA e cerebelar superior?",
  "<b>AICA</b> e <b>cerebelar superior</b> da <b>basilar</b>; <b>PICA</b> da <b>vertebral</b>. Mnemônico: <b>AICA vem da bAsilar</b>."),
],
"t29-q25.jpg": [
 ("Qual o cuidado para não errar essa questão de memória?",
  "O terceiro vaso <b>muda entre as turmas</b>: aqui (T29 e T32) é a <b>cerebelar superior</b>; na T28 e T30 a mesma pergunta usa outra imagem e a resposta é a <b>AICA</b>. Confira qual <b>face do cerebelo</b> está marcada."),
 ("Qual face do cerebelo cada artéria irriga?",
  "<b>SCA (cerebelar superior)</b>: face <b>superior</b>. <b>AICA</b>: face <b>ântero-inferior</b> (e emite a labiríntica). <b>PICA</b>: face <b>póstero-inferior</b> e o <b>bulbo lateral</b> — daí a síndrome de Wallenberg."),
],
"t28-q14.jpg": [
 ("Quais são os segmentos da cerebral média e da cerebral anterior?",
  "<b>ACM</b>: M1 esfenoidal · M2 insular · M3 opercular · M4 cortical. <b>ACA</b>: A1 pré-comunicante · A2 pós-comunicante · A3 pré-calosa (joelho) · A4 supracalosa · A5 pós-calosa (esplênio)."),
],
"t28-q24.jpg": [
 ("Nesta figura, o que diferencia a alternativa certa das erradas?",
  "Os itens <b>2</b> e <b>4</b>: se é <b>AICA</b> (da basilar) ou PICA (da vertebral), e se a cerebral anterior está em <b>A5 pós-calosa</b> (esplênio) ou A4 supracalosa (corpo)."),
],
"t28-q23.jpg": [
 ("Que nervo passa entre a cerebelar superior e a cerebral posterior?",
  "O <b>III nervo (oculomotor)</b>. É essa relação que explica a paralisia do oculomotor em aneurismas da comunicante posterior e na <b>hérnia de úncus</b>."),
],
"t29-q07.jpg": [
 ("O que a obstrução da artéria labiríntica causa, e por quê?",
  "<b>Vertigem e surdez súbita</b> ipsilaterais, porque ela irriga o <b>labirinto</b> — a <b>cóclea</b> (audição) e o <b>aparelho vestibular</b> (equilíbrio). Costuma ser ramo da <b>AICA</b>."),
],
"t28-q05.jpg": [
 ("Qual neurotransmissor é produzido na área nº 3?",
  "<b>NORADRENALINA</b> — a área é o <b>locus ceruleus</b>, na parte dorsal da ponte."),
],
"t28-q19.jpg": [
 ("Que artéria está acima do quiasma e qual está abaixo do trato óptico?",
  "<b>Acima</b>: cerebral anterior <b>A1</b> (pré-comunicante), que cruza por cima do nervo óptico. <b>Abaixo</b> do trato óptico: <b>corióidea anterior</b>."),
 ("Que déficit visual resulta de um aneurisma da comunicante anterior?",
  "<b>Hemianopsia bitemporal</b>, por compressão do <b>quiasma óptico</b> — são as fibras nasais cruzadas que se perdem."),
],
"t31-q13.jpg": [
 ("Qual o território da artéria cerebral posterior?",
  "<b>Lobo occipital</b> (córtex visual primário) e a face <b>inferior e medial do lobo temporal</b>, além de tálamo e mesencéfalo pelos ramos perfurantes."),
 ("Que déficit resulta da oclusão da cerebral posterior?",
  "<b>Hemianopsia homônima contralateral com preservação macular</b> — a mácula escapa porque tem suprimento duplo, recebendo também ramos da cerebral média."),
],
"t31-q18.jpg": [
 ("O que são os espaços de Virchow-Robin e ao redor de que vaso aparecem?",
  "São <b>espaços perivasculares</b> formados quando o vaso mergulha da superfície arrastando uma bainha de pia-máter. São mais visíveis ao redor das <b>artérias lentículo-estriadas</b>, nos núcleos da base."),
 ("Com o que não confundir esse achado?",
  "Com <b>infartos lacunares</b>. Os espaços de Virchow-Robin seguem o trajeto do vaso e têm <b>sinal idêntico ao do líquor</b> em todas as sequências. São em geral benignos e aumentam com idade e hipertensão."),
],
}
