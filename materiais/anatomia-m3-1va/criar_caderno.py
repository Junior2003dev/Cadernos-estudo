"""Cria o caderno anatomia-m3-1va: tópicos e resumos.
Rodar antes de ferramentas/adicionar_prova.py. Rodar de novo reescreve os resumos
e preserva as questões já inseridas."""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "anatomia-m3-1va"
PREFIXO = "window.CADERNO = "
FONTE = "Machado — Neuroanatomia Funcional · Netter · provas de Anatomia M3 das turmas XXVIII a XXXII"

C = {
 "versao": 2, "slug": "anatomia-m3-1va",
 "titulo": "Anatomia M3 · 1ª VA",
 "disciplina": "Módulo 3 · Anatomia",
 "periodo": "4º período",
 "dataProva": "2026-12-01",
 "topicos": {
  "CEB": {"nome": "Cerebelo", "descricao": "Divisões, folhas do vermis, núcleos, circuitos e síndromes cerebelares"},
  "TRO": {"nome": "Tronco encefálico", "descricao": "Bulbo, ponte e mesencéfalo: núcleos, vias e síndromes alternas"},
  "MEN": {"nome": "Meninges, líquor e cisternas", "descricao": "Meninges, ventrículos, trajeto do líquor, cisternas e hérnias"},
  "VEN": {"nome": "Drenagem venosa", "descricao": "Seios da dura-máter, sistema superficial e profundo"},
  "ART": {"nome": "Irrigação arterial", "descricao": "Polígono de Willis, segmentos arteriais e síndromes vasculares"},
 },
 "provas": {}, "questoes": [], "conteudo": {},
}

# ------------------------------------------------------------------ CEB
C["conteudo"]["CEB"] = {
 "titulo": "Cerebelo — divisões, circuitos e síndromes",
 "fonte": FONTE,
 "essencial": [
  "<b>Divisão filogenética</b>: <b>arquicerebelo</b> = lobo flóculo-nodular · <b>paleocerebelo</b> = lobo anterior <b>+ pirâmide e úvula</b> · <b>neocerebelo</b> = lobo posterior. O ponto que decide a questão é que <b>pirâmide e úvula são paleocerebelo</b>.",
  "<b>Síndromes</b>: arqui → <b>base alargada e ataxia de tronco</b> · paleo → <b>marcha ebriosa</b>, ataxia de membros inferiores, hipotonia · neo → <b>tremor de intenção</b>, dismetria, disdiadococinesia.",
  "Folhas do vermis, de cima para baixo: <b>língula · lóbulo central · cúlmen · [FISSURA PRIMA] · declive · folium · [FISSURA HORIZONTAL] · tuber · pirâmide · úvula · nódulo</b>.",
  "<b>Logo abaixo</b> da fissura prima está o <b>declive</b>; logo abaixo da horizontal está o <b>tuber</b>.",
  "<b>Circuito</b>: entram fibras <b>trepadeiras</b> (oliva inferior) e <b>musgosas</b> (núcleos pontinos e vestibulares), ambas <b>GLUTAMATÉRGICAS</b>. Sai só a <b>Purkinje</b>, sempre <b>GABAérgica</b>.",
  "<b>Saídas dos núcleos</b> (de medial para lateral): <b>fastigial → núcleos vestibulares</b> · <b>interpósito (globoso + emboliforme) → núcleo rubro</b> · <b>denteado → tálamo → córtex</b>.",
  "Sinais cerebelares são <b>IPSILATERAIS</b> à lesão.",
 ],
 "html": """
<h3>1. As três divisões, em três olhares</h3>
<p class="lead">O cerebelo é cobrado por três divisões diferentes que descrevem a mesma estrutura. Saber qual delas a questão está usando resolve metade do tópico.</p>
<table>
<tr><th>Filogenética</th><th>Morfofuncional</th><th>Anatômica</th><th>Núcleo</th><th>Função</th></tr>
<tr><td>Arquicerebelo</td><td>Vestibulocerebelo</td><td>Lobo flóculo-nodular</td><td>Fastigial</td><td>Equilíbrio, tônus axial</td></tr>
<tr><td>Paleocerebelo</td><td>Espinocerebelo</td><td>Lobo anterior + pirâmide e úvula</td><td>Interpósito</td><td>Tônus, marcha</td></tr>
<tr><td>Neocerebelo</td><td>Cerebrocerebelo</td><td>Lobo posterior</td><td>Denteado</td><td>Coordenação fina dos membros</td></tr>
</table>
<p>Os núcleos seguem a mesma ordem <b>de medial para lateral</b>: fastigial, interpósito (globoso e emboliforme), denteado. O <b>denteado</b> é o maior e o mais lateral.</p>
<p class="nota">A questão da divisão filogenética cai em <b>todas as turmas</b>, sempre com as mesmas quatro alternativas embaralhadas. A única coisa em disputa entre elas é <b>onde vão os números 7 e 8</b> (pirâmide e úvula) — e eles são <b>paleocerebelo</b>.</p>

<h3>2. Folhas do vermis e as duas fissuras</h3>
<pre class="flow">  ANTERIOR   língula
             lóbulo central
             cúlmen
  ═══════════ FISSURA PRIMA ═══════════
  POSTERIOR  declive
             folium
  ─────────── fissura horizontal ───────
             tuber
             pirâmide
             úvula
  ─────────── fissura póstero-lateral ──
  FLÓCULO-NODULAR  nódulo</pre>
<p>A <b>fissura prima</b> separa o lobo anterior do posterior (paleo do neo). A <b>fissura póstero-lateral</b> separa o lobo posterior do flóculo-nodular.</p>
<p>Quando a questão pede a folha “logo <b>abaixo</b>” de uma fissura, responda a que vem <b>depois</b> dela na lista: prima → <b>declive</b>; horizontal → <b>tuber</b>. As alternativas com <b>folium</b> erram porque ele está <b>acima</b> da horizontal.</p>

<h3>3. O circuito cerebelar</h3>
<p class="lead">Em uma frase: <b>entra glutamato, sai GABA</b>.</p>
<pre class="flow">  AFERÊNCIAS (glutamatérgicas)
    fibras trepadeiras ── oliva inferior, medula ──┐
    fibras musgosas ──── núcleos pontinos, ────────┤──► CÓRTEX CEREBELAR
                         vestibulares              │
                                                   ▼
                              células granulares (únicos EXCITATÓRIOS do córtex)
                                                   │ glutamato
                                                   ▼
                              células de PURKINJE (única SAÍDA do córtex)
                                                   │ GABA
                                                   ▼
                              NÚCLEOS PROFUNDOS ──► eferências</pre>
<ul>
<li><b>Fastigial → núcleos vestibulares</b> (vias vestíbulo-espinhais, equilíbrio)</li>
<li><b>Interpósito → núcleo rubro</b> (via rubro-espinhal)</li>
<li><b>Denteado → tálamo → córtex cerebral</b> (movimento fino planejado)</li>
</ul>
<p class="nota">As cinco afirmações sobre circuitos circulam em todas as provas com <b>uma ou duas palavras trocadas</b>, e a resposta muda junto. Os dois pontos manipulados são sempre: (1) o neurotransmissor das aferências — <b>glutamato</b>, nunca GABA; (2) a troca entre <b>fastigial</b> e <b>interpósito</b> nos destinos. Confira essas duas coisas e você resolve qualquer versão.</p>

<h3>4. As três síndromes cerebelares</h3>
<table>
<tr><th>Divisão</th><th>Quadro clínico</th><th>Como a prova descreve</th></tr>
<tr><td><b>Arquicerebelo</b></td><td>Equilíbrio</td><td>“Base alargada (membros inferiores afastados)” + “ataxia de tronco”</td></tr>
<tr><td><b>Paleocerebelo</b></td><td>Tônus e marcha</td><td>“Dificuldade para andar”, “ataxia de membro inferior”, “marcha ebriosa”</td></tr>
<tr><td><b>Neocerebelo</b></td><td>Coordenação fina</td><td>“Tremor de intenção de membro superior”, dismetria</td></tr>
</table>
<p>Atalho: <b>tronco → arqui · perna → paleo · braço fino → neo</b>.</p>
<p>Não decore a sequência de letras: as afirmações I, II e III <b>mudam de ordem</b> entre as turmas, e a sequência correta muda com elas. Resolva sempre pelo conteúdo.</p>
<p class="nota">Os sinais cerebelares são <b>ipsilaterais</b> porque a via cruza <b>duas vezes</b> (no pedúnculo cerebelar superior e depois na via corticoespinhal). Tremor de intenção no membro superior <b>esquerdo</b> indica lesão do hemisfério cerebelar <b>esquerdo</b>.</p>

<h3>5. Pedúnculos cerebelares</h3>
<ul>
<li><b>Inferior</b> (corpo restiforme) — entrada: fibras trepadeiras da <b>oliva inferior</b>, trato espinocerebelar posterior, fibras vestibulares.</li>
<li><b>Médio</b> (braço da ponte) — o maior; entrada das <b>fibras musgosas</b> dos núcleos pontinos (via cortico-ponto-cerebelar).</li>
<li><b>Superior</b> (braço conjuntival) — principal <b>SAÍDA</b>: denteado → tálamo. Decussa no mesencéfalo.</li>
</ul>
""",
 "comoCai": [
  {"tema": "Divisão filogenética (arqui, paleo, neo)", "secao": 1,
   "dica": "Pirâmide e úvula (7 e 8) são PALEOcerebelo. É a única diferença entre as quatro alternativas.",
   "ids": ["T28-4", "T29-12", "T30-22", "T31-2", "T32-25"]},
  {"tema": "Síndromes cerebelares", "secao": 4,
   "dica": "Tronco → arqui · perna → paleo · braço fino → neo. A ordem das afirmações muda entre as turmas.",
   "ids": ["T28-17", "T29-19", "T30-20", "T31-24", "T32-1"]},
  {"tema": "Circuitos cerebelares (trepadeiras, musgosas, Purkinje)", "secao": 3,
   "dica": "Aferências são glutamatérgicas; Purkinje é GABAérgica. Fastigial vai para o vestibular, interpósito para o rubro.",
   "ids": ["T28-21", "T29-6", "T30-8", "T31-15", "T32-9"]},
  {"tema": "Flóculo, nódulo e a síndrome de Wallenberg", "secao": 1,
   "dica": "O ponto 1 é o PEDÚNCULO do flóculo, não o flóculo. E a síndrome pedida é a vascular do bulbo lateral.",
   "ids": ["T28-20", "T29-10", "T30-14", "T32-4"]},
  {"tema": "Folhas do vermis e fissuras", "secao": 2,
   "dica": "Logo abaixo da prima = declive; logo abaixo da horizontal = tuber. Folium fica acima da horizontal.",
   "ids": ["T28-12", "T30-7", "T31-1"]},
 ],
 "pegadinhas": [
  "“Pirâmide e úvula são neocerebelo”: <b>errado</b>, são <b>paleocerebelo</b>. É o que separa as alternativas da questão filogenética.",
  "“As aferências cerebelares são GABAérgicas”: <b>errado</b>, são <b>glutamatérgicas</b>. Só a <b>Purkinje</b> é GABAérgica.",
  "“Do fastigial saem fibras para o núcleo rubro”: <b>invertido</b>. <b>Fastigial → vestibular</b>; <b>interpósito → rubro</b>.",
  "“Logo abaixo da fissura horizontal está o folium”: <b>errado</b>, o folium está <b>acima</b> dela; abaixo está o <b>tuber</b>.",
  "“1 — flóculo”: nas imagens dessa questão o ponto 1 é o <b>pedúnculo do flóculo</b>. Leia as alternativas em pares procurando a palavra diferente.",
  "“Sinal cerebelar é contralateral”: <b>errado</b>, é <b>ipsilateral</b>.",
 ],
 "flash": [
  {"p": "Quais estruturas compõem o arquicerebelo, o paleocerebelo e o neocerebelo?", "r": "<b>Arqui</b> = lobo flóculo-nodular (flóculo + nódulo). <b>Paleo</b> = lobo anterior (língula, lóbulo central, cúlmen) <b>+ pirâmide e úvula</b>. <b>Neo</b> = lobo posterior (declive, folium, tuber)."},
  {"p": "Correlacione as três síndromes cerebelares com seus quadros.", "r": "<b>Arqui</b>: base alargada, ataxia de <b>tronco</b>. <b>Paleo</b>: marcha ebriosa, ataxia de <b>membros inferiores</b>, hipotonia. <b>Neo</b>: <b>tremor de intenção</b>, dismetria, disdiadococinesia."},
  {"p": "Qual o neurotransmissor das fibras trepadeiras, musgosas e das células de Purkinje?", "r": "Trepadeiras e musgosas: <b>glutamato</b> (excitatórias). Purkinje: <b>GABA</b> (inibitória) — é a única via de saída do córtex cerebelar."},
  {"p": "Para onde projeta cada núcleo cerebelar?", "r": "<b>Fastigial → núcleos vestibulares</b> (vias vestíbulo-espinhais) · <b>Interpósito → núcleo rubro</b> · <b>Denteado → tálamo → córtex cerebral</b>."},
  {"p": "Quais folhas do vermis ficam logo abaixo da fissura prima e da horizontal?", "r": "Abaixo da <b>prima</b>: <b>declive</b>. Abaixo da <b>horizontal</b>: <b>tuber</b>. (O folium fica entre as duas, acima da horizontal.)"},
  {"p": "O que passa por cada pedúnculo cerebelar?", "r": "<b>Inferior</b>: fibras trepadeiras da oliva, espinocerebelar posterior, vestibulares. <b>Médio</b>: fibras musgosas dos núcleos pontinos. <b>Superior</b>: principal <b>saída</b> (denteado → tálamo)."},
  {"p": "Por que os sinais cerebelares são ipsilaterais?", "r": "Porque a via cerebelar <b>cruza duas vezes</b>: no pedúnculo cerebelar superior e depois na via corticoespinhal — as duas decussações se anulam."},
  {"p": "O que é a tonsila do cerebelo e qual sua importância clínica?", "r": "A massa arredondada de cada hemisfério junto à linha média, acima do <b>forame magno</b>. Na hipertensão da fossa posterior ela <b>hernia pelo forame magno e comprime o bulbo</b>, causando parada respiratória."},
 ],
}

# ------------------------------------------------------------------ TRO
C["conteudo"]["TRO"] = {
 "titulo": "Tronco encefálico — núcleos, vias e síndromes",
 "fonte": FONTE,
 "essencial": [
  "<b>Núcleos por andar</b>: mesencéfalo <b>III e IV</b> · ponte <b>V, VI, VII</b> · bulbo <b>IX, X, XI, XII</b>. O <b>trigêmeo</b> é o único com núcleo nos três andares.",
  "<b>Colículo facial</b> = fibras do <b>VII</b> contornando o <b>núcleo do ABDUCENTE (VI)</b>. O nome é facial, o núcleo por baixo é do VI.",
  "<b>Colículo superior = visão = III</b> · <b>colículo inferior = audição = IV e lemnisco lateral</b>.",
  "<b>Lemnisco medial</b> = tato epicrítico, vibração e propriocepção (já decussou → contralateral). <b>Espinotalâmico</b> = dor, temperatura e tato grosseiro.",
  "Divisão do mesencéfalo: <b>tecto</b> (colículos) → <b>tegmento</b> (núcleos III e IV, rubro, substância negra) → <b>base do pedúnculo</b> (cortico-espinhal, cortico-nuclear, cortico-pontino).",
  "<b>Síndromes alternas</b>: o <b>nervo craniano marca o lado e o andar</b> da lesão; a via longa aponta o lado oposto.",
  "Face posterior do bulbo, de medial para lateral: <b>grácil · cuneiforme · pedúnculo cerebelar inferior</b>. Grácil = <b>membro inferior</b>; cuneiforme = <b>membro superior</b>.",
 ],
 "html": """
<h3>1. Os três andares e seus núcleos</h3>
<pre class="flow">  MESENCÉFALO ── III (oculomotor) · IV (troclear)
                 colículo superior = VISÃO
                 colículo inferior = AUDIÇÃO
  ──────────────────────────────────────────────
  PONTE ──────── V (trigêmeo) · VI (abducente) · VII (facial)
                 colículo facial (VII contorna o núcleo do VI)
  ──────────────────────────────────────────────
  BULBO ──────── IX · X · XI · XII
                 núcleo ambíguo (IX e X motor) · núcleo do trato solitário
                 decussação das pirâmides</pre>
<p>O <b>trigêmeo</b> é a exceção: seu complexo nuclear sensitivo vai do <b>mesencéfalo até a medula cervical</b>, atravessando os três andares.</p>

<h3>2. O colículo facial — a pegadinha que mais cai</h3>
<p class="lead">No assoalho do IV ventrículo há uma elevação chamada <b>colículo facial</b>. Ela é formada pelas <b>fibras do nervo facial (VII)</b> fazendo o seu joelho interno ao <b>contornar o núcleo do abducente (VI)</b>.</p>
<p>Por isso, quando a questão pergunta “qual <b>núcleo motor</b> está localizado profundamente a essa região”, a resposta é o <b>núcleo do VI</b>, e não o do VII. O facial só passa por cima.</p>
<p class="nota">Essa questão aparece, com a mesma imagem, em <b>quatro das cinco provas</b>. Vale garantir.</p>

<h3>3. Vista posterior do bulbo</h3>
<pre class="flow">        linha média
            │
   fascículo GRÁCIL ──── medial ──── membro INFERIOR
   fascículo CUNEIFORME ─ lateral ── membro SUPERIOR
   pedúnculo cerebelar inferior ── mais lateral ainda

   assoalho do IV ventrículo (de medial para lateral):
   trígono do HIPOGLOSSO · trígono do VAGO · ÁREA VESTIBULAR</pre>
<p>Diferença de nomes que a prova explora: abaixo são <b>fascículos</b> (substância branca); ao subirem, terminam nos <b>núcleos</b> grácil e cuneiforme, onde fazem sinapse antes de decussar e formar o <b>lemnisco medial</b>.</p>

<h3>4. As duas vias sensitivas — não troque</h3>
<table>
<tr><th></th><th>Coluna dorsal → lemnisco medial</th><th>Espinotalâmico</th></tr>
<tr><td><b>Modalidades</b></td><td>Tato <b>epicrítico</b> (fino), vibração, propriocepção consciente</td><td><b>Dor</b>, <b>temperatura</b>, tato <b>protopático</b> (grosseiro)</td></tr>
<tr><td><b>Onde decussa</b></td><td><b>Bulbo</b> (decussação dos lemniscos)</td><td><b>Medula</b>, segmento a segmento</td></tr>
<tr><td><b>Lesão no tronco</b></td><td>Déficit <b>contralateral</b></td><td>Déficit <b>contralateral</b></td></tr>
</table>
<p class="nota">A troca entre essas duas vias é o distrator mais usado em todas as questões de “qual a sequela se lesar a estrutura nº 3”. Leia a modalidade antes do lado.</p>

<h3>5. O mesencéfalo em três camadas</h3>
<pre class="flow">  posterior
  ┌──────────────────────────────┐
  │ TECTO — colículos sup. e inf.│  ← só a lâmina quadrigêmea
  ├──────────────────────────────┤
  │ TEGMENTO — núcleos III e IV, │  ← aqui ficam os NÚCLEOS
  │ núcleo rubro, subst. negra,  │
  │ subst. cinzenta periaquedutal│
  ├──────────────────────────────┤
  │ BASE (pé do pedúnculo) —     │  ← tratos descendentes
  │ cortico-espinhal, -nuclear,  │
  │ -pontino                     │
  └──────────────────────────────┘
  anterior</pre>
<p>Essa divisão sozinha explica as síndromes: lesão da <b>base</b> → <b>Weber</b>; lesão do <b>tegmento</b> → <b>Benedikt</b> (pega o núcleo rubro, daí o tremor).</p>
<p class="nota">Duas afirmações falsas se repetem nas provas: “os núcleos do III e IV ficam no <b>tecto</b>” (é no <b>tegmento</b>) e “o troclear é dorsal ao fascículo longitudinal <b>lateral</b>” (é o <b>medial</b>).</p>

<h3>6. As síndromes alternas</h3>
<table>
<tr><th>Síndrome</th><th>Local</th><th>Ipsilateral</th><th>Contralateral</th></tr>
<tr><td><b>Weber</b></td><td>Base do mesencéfalo</td><td>III (ptose, midríase, olho “para baixo e para fora”)</td><td>Hemiplegia</td></tr>
<tr><td><b>Benedikt</b></td><td>Tegmento do mesencéfalo</td><td>III</td><td>Tremor / ataxia (núcleo rubro)</td></tr>
<tr><td><b>Millard-Gubler</b></td><td>Base da ponte</td><td>VI (estrabismo convergente) e VII (paralisia facial periférica)</td><td>Hemiplegia</td></tr>
<tr><td><b>Wallenberg</b></td><td>Bulbo lateral (PICA)</td><td>Horner, ataxia, dor/temperatura na <b>face</b>, disfagia e disfonia</td><td>Dor/temperatura no <b>corpo</b></td></tr>
</table>
<p>Regra geral: o <b>nervo craniano</b> indica o <b>lado e o andar</b> da lesão; a <b>via longa</b> (corticoespinhal, lemnisco) indica o <b>lado oposto</b>.</p>

<h3>7. Ângulo ponto-cerebelar</h3>
<p>Recesso entre a ponte, o bulbo e o cerebelo, por onde passam os nervos <b>V, VII e VIII</b>. O <b>schwannoma vestibular</b> começa pelo <b>VIII</b> (zumbido, surdez, vertigem, nistagmo) e, ao crescer, atinge o <b>VII</b> (desvio da rima labial) e o <b>V</b> (anestesia facial, desvio da mandíbula).</p>
<p class="nota">O mesmo caso aparece em duas versões: com <b>anestesia facial e desvio da mandíbula</b> a resposta é <b>V + VII + VIII</b>; sem esses sinais, é só <b>VII e VIII</b>. Conte os nervos pelos <b>sinais descritos</b>, não pela região.</p>

<h3>8. Monoaminas do tronco</h3>
<ul>
<li><b>Locus ceruleus</b> (dorsal da ponte) → <b>noradrenalina</b></li>
<li><b>Substância negra</b> (mesencéfalo) → <b>dopamina</b> (via nigroestriatal — Parkinson)</li>
<li><b>Área tegmentar ventral</b> (mesencéfalo) → <b>dopamina</b> (via mesolímbica — recompensa)</li>
<li><b>Núcleos da rafe</b> (linha média) → <b>serotonina</b></li>
<li><b>Substância cinzenta periaquedutal</b> → centro da <b>analgesia endógena</b>, sítio dos opioides</li>
</ul>
""",
 "comoCai": [
  {"tema": "Colículo facial e o núcleo do abducente", "secao": 2,
   "dica": "O relevo chama-se facial, mas o núcleo profundo é o do ABDUCENTE (VI).",
   "ids": ["T28-3", "T29-15", "T30-4", "T32-18"]},
  {"tema": "Sequela por estrutura na ponte (abducente, piramidal, lemnisco)", "secao": 4,
   "dica": "Nervo craniano = ipsilateral; via longa = contralateral. Lemnisco medial é tato fino, não dor.",
   "ids": ["T28-11", "T29-17", "T30-2", "T32-7"]},
  {"tema": "Síndromes alternas (Weber, Benedikt, Millard-Gubler, Wallenberg)", "secao": 6,
   "dica": "Identifique primeiro o nervo craniano afetado: ele dá o andar e o lado da lesão.",
   "ids": ["T28-9", "T29-14", "T30-18", "T32-24"]},
  {"tema": "Tumor do ângulo ponto-cerebelar", "secao": 7,
   "dica": "Com desvio de mandíbula e anestesia facial entra o V. Sem eles, só VII e VIII.",
   "ids": ["T28-16", "T29-9", "T30-3", "T32-13"]},
  {"tema": "Mesencéfalo: tecto, tegmento e base", "secao": 5,
   "dica": "Os núcleos do III e IV ficam no TEGMENTO. O troclear é dorsal ao fascículo longitudinal MEDIAL.",
   "ids": ["T29-23", "T31-6", "T31-10", "T32-12"]},
  {"tema": "Núcleos dos nervos cranianos por andar", "secao": 1,
   "dica": "Mesencéfalo III e IV · ponte V, VI, VII · bulbo IX a XII. Só o trigêmeo ocupa os três.",
   "ids": ["T28-10", "T28-15", "T30-12", "T30-24", "T31-9", "T31-23"]},
  {"tema": "Face posterior do bulbo: grácil, cuneiforme e nervos", "secao": 3,
   "dica": "Grácil é medial (perna), cuneiforme é lateral (braço). Fascículo embaixo, núcleo em cima.",
   "ids": ["T28-13", "T29-4", "T30-16", "T31-7", "T31-21", "T32-3"]},
  {"tema": "Fossa/cisterna interpeduncular e espinotalâmico", "secao": 4,
   "dica": "Fossa é a depressão, cisterna é o líquor dentro dela. Espinotalâmico = dor, temperatura e tato grosseiro.",
   "ids": ["T29-24", "T32-14"]},
  {"tema": "Monoaminas: locus ceruleus, substância negra, rafe", "secao": 8,
   "dica": "Locus ceruleus = noradrenalina. Substância negra e área tegmentar ventral = dopamina. Rafe = serotonina.",
   "ids": ["T31-11"]},
 ],
 "pegadinhas": [
  "“O núcleo profundo ao colículo facial é o do nervo facial”: <b>errado</b>, é o do <b>ABDUCENTE</b>.",
  "“Os núcleos do III e IV ficam no tecto do mesencéfalo”: <b>errado</b>, ficam no <b>TEGMENTO</b>. O tecto é só a lâmina quadrigêmea.",
  "“O troclear é dorsal ao fascículo longitudinal lateral”: <b>errado</b>, é o <b>MEDIAL</b>.",
  "“Lesão do lemnisco medial causa perda de dor e temperatura”: <b>errado</b>, causa perda de <b>tato fino, vibração e propriocepção</b>. Dor e temperatura são do <b>espinotalâmico</b>.",
  "“Lesão do VI dá déficit contralateral”: <b>errado</b>. Nervo craniano é sempre <b>ipsilateral</b>; a via longa é que é contralateral.",
  "“O colículo inferior se relaciona à visão”: <b>invertido</b>. <b>Superior = visão</b>; <b>inferior = audição</b>.",
 ],
 "flash": [
  {"p": "Qual núcleo está profundamente ao colículo facial?", "r": "O <b>núcleo do nervo ABDUCENTE (VI)</b>. O relevo é formado pelas fibras do <b>facial</b> contornando esse núcleo — por isso o nome engana."},
  {"p": "Distribua os núcleos dos nervos cranianos por andar do tronco.", "r": "<b>Mesencéfalo</b>: III e IV. <b>Ponte</b>: V, VI e VII. <b>Bulbo</b>: IX, X, XI e XII. O <b>trigêmeo</b> é o único cujo complexo nuclear atravessa os três andares."},
  {"p": "Diferencie lemnisco medial de trato espinotalâmico.", "r": "<b>Lemnisco medial</b>: tato epicrítico, vibração e propriocepção; decussa no <b>bulbo</b>. <b>Espinotalâmico</b>: dor, temperatura e tato grosseiro; decussa na <b>medula</b>. Ambos dão déficit contralateral no tronco."},
  {"p": "Descreva a síndrome de Weber.", "r": "Lesão da <b>base do mesencéfalo</b>: <b>III ipsilateral</b> (ptose, midríase, olho para baixo e para fora) + <b>hemiplegia contralateral</b>."},
  {"p": "Descreva a síndrome de Millard-Gubler.", "r": "Lesão da <b>base da ponte</b>: <b>VI</b> (estrabismo convergente) e <b>VII</b> (paralisia facial periférica) <b>ipsilaterais</b> + <b>hemiplegia contralateral</b>."},
  {"p": "Descreva a síndrome de Wallenberg.", "r": "Lesão do <b>bulbo lateral</b> (PICA): disfagia e disfonia (núcleo ambíguo), <b>Horner</b> e ataxia ipsilaterais, e perda de <b>dor e temperatura na face ipsilateral e no corpo contralateral</b>."},
  {"p": "Quais nervos ocupam o ângulo ponto-cerebelar?", "r": "<b>V, VII e VIII</b>. O schwannoma vestibular começa pelo <b>VIII</b> e, crescendo, atinge o VII e depois o V."},
  {"p": "Por que a paralisia do III deixa o olho “para baixo e para fora”?", "r": "Porque restam apenas os dois músculos não inervados por ele: o <b>reto lateral (VI)</b>, que leva o olho para fora, e o <b>oblíquo superior (IV)</b>, que o leva para baixo."},
  {"p": "O que faz o nervo troclear e o que sua lesão causa?", "r": "Inerva o <b>oblíquo superior</b> (olho para baixo e para dentro). Sua lesão dá <b>diplopia vertical</b>, pior ao olhar para baixo. É o único nervo que emerge pela face <b>dorsal</b> do tronco e o único que <b>decussa completamente</b>."},
  {"p": "Divida o mesencéfalo em três camadas e diga o que há em cada uma.", "r": "<b>Tecto</b>: colículos superiores (visão) e inferiores (audição). <b>Tegmento</b>: núcleos do III e IV, núcleo rubro, substância negra, substância cinzenta periaquedutal. <b>Base</b>: tratos cortico-espinhal, cortico-nuclear e cortico-pontino."},
  {"p": "Qual a função da substância cinzenta periaquedutal?", "r": "Centro da <b>analgesia endógena</b>: pelos núcleos da rafe e locus ceruleus, envia fibras descendentes que <b>inibem a dor</b> no corno posterior da medula. É o sítio de ação central dos <b>opioides</b>."},
  {"p": "Grácil ou cuneiforme: qual é medial e o que cada um conduz?", "r": "<b>Grácil</b> é <b>medial</b> e conduz o <b>membro inferior</b>; <b>cuneiforme</b> é <b>lateral</b> e conduz o <b>membro superior</b>."},
 ],
}

# ------------------------------------------------------------------ MEN
C["conteudo"]["MEN"] = {
 "titulo": "Meninges, líquor, cisternas e hérnias",
 "fonte": FONTE,
 "essencial": [
  "Trajeto do líquor: ventrículos laterais → <b>forame de MONRO</b> → III ventrículo → <b>aqueduto de SYLVIUS</b> → IV ventrículo → <b>MAGENDIE (mediana) + LUSCHKA (laterais)</b> → espaço subaracnóideo → <b>granulações aracnóideas</b> → seio sagital superior.",
  "<b>Magendie = Mediana</b> (uma só) · <b>Luschka = Lateral</b> (duas). <b>Monro</b> é forame, <b>Galeno</b> é veia.",
  "<b>Cisterna ambiens</b>: artéria cerebral <b>POSTERIOR</b> + veia basal de Rosenthal + IV nervo.",
  "<b>Cisterna interpeduncular</b>: <b>III nervo</b>, topo da basilar, origem da cerebral posterior. Assoalho = <b>substância perfurada posterior</b>.",
  "<b>Cisterna superior = quadrigêmea</b>: <b>veia cerebral magna de Galeno</b> e glândula pineal.",
  "<b>Cisterna magna = cerebelo-bulbar</b>: a maior; recebe o forame de Magendie.",
  "<b>Extradural</b> = artéria <b>meníngea média</b> (trauma no ptério). <b>Subdural</b> = <b>veias-ponte</b> (idoso, trauma leve).",
  "<b>Hérnias</b>: supratentorial → <b>subfalcina</b> e <b>uncal</b> · infratentorial → <b>tonsilar</b>.",
 ],
 "html": """
<h3>1. As três meninges e os espaços</h3>
<pre class="flow">  CRÂNIO
  ──────────────────────── ← espaço EXTRADURAL (virtual)  → hematoma ARTERIAL
  DURA-MÁTER  (periosteal + meníngea)                        (a. meníngea média)
  ──────────────────────── ← espaço SUBDURAL (virtual)    → hematoma VENOSO
  ARACNOIDE                                                   (veias-ponte)
  ──────────────────────── ← espaço SUBARACNÓIDEO (real, com LÍQUOR)
  PIA-MÁTER
  ENCÉFALO</pre>
<p>Os espaços extradural e subdural são <b>virtuais</b>: só existem quando há sangue dentro deles. O único espaço real é o <b>subaracnóideo</b>, onde circula o líquor e <b>correm as artérias e veias cerebrais</b>.</p>
<p class="nota">Daí vem uma afirmação falsa recorrente: “as veias superficiais se localizam no espaço <b>subdural</b>”. Elas correm no <b>subaracnóideo</b> e apenas <b>atravessam</b> o subdural no trecho final, como <b>veias-ponte</b> — justamente o trecho que se rompe no hematoma subdural.</p>

<h3>2. Os dois hematomas que caem</h3>
<table>
<tr><th></th><th>Extradural (epidural)</th><th>Subdural</th></tr>
<tr><td><b>Vaso</b></td><td><b>A. meníngea média</b> (ramo da maxilar ← carótida EXTERNA)</td><td><b>Veias-ponte</b></td></tr>
<tr><td><b>Mecanismo</b></td><td>Trauma no <b>ptério</b>, com fratura</td><td>Trauma leve, desaceleração</td></tr>
<tr><td><b>Perfil</b></td><td>Jovem; <b>intervalo lúcido</b>; rápido</td><td>Idoso, alcoolista; insidioso</td></tr>
<tr><td><b>Local</b></td><td><b>Entre</b> o crânio e a dura</td><td><b>Sob</b> a dura</td></tr>
</table>
<p>O <b>ptério</b> — encontro do frontal, parietal, temporal e esfenoide — é o ponto mais <b>fino</b> do crânio e fica exatamente sobre o sulco da meníngea média. Por isso o trauma temporal é tão temido.</p>

<h3>3. Trajeto do líquor</h3>
<pre class="flow">  plexos coroides (ventrículos laterais)
        │
  VENTRÍCULOS LATERAIS
        │  forame interventricular de MONRO
        ▼
  III VENTRÍCULO
        │  aqueduto mesencefálico de SYLVIUS
        ▼
  IV VENTRÍCULO
        │  MAGENDIE (mediana, 1) + LUSCHKA (laterais, 2)
        ▼
  ESPAÇO SUBARACNÓIDEO / CISTERNAS
        │  granulações aracnóideas (Pacchioni)
        ▼
  SEIO SAGITAL SUPERIOR → sangue venoso</pre>
<p>O <b>plexo coroide do IV ventrículo</b> está preso ao <b>véu medular inferior</b> (tela coroidea), que forma o teto da metade inferior do ventrículo — não “ao cerebelo”.</p>

<h3>4. As cisternas e o que passa dentro</h3>
<table>
<tr><th>Cisterna</th><th>Localização</th><th>Conteúdo</th></tr>
<tr><td><b>Ambiens</b></td><td>Contorna lateralmente o mesencéfalo</td><td>A. cerebral <b>posterior</b>, cerebelar superior, <b>veia basal de Rosenthal</b>, IV nervo</td></tr>
<tr><td><b>Interpeduncular</b></td><td>Entre os pedúnculos cerebrais</td><td><b>III nervo</b>, topo da basilar, origem da cerebral posterior</td></tr>
<tr><td><b>Superior (quadrigêmea)</b></td><td>Acima dos colículos</td><td><b>Veia cerebral magna de Galeno</b>, pineal</td></tr>
<tr><td><b>Magna (cerebelo-bulbar)</b></td><td>Entre cerebelo e bulbo</td><td>A maior; recebe o <b>forame de Magendie</b></td></tr>
</table>
<p class="nota">A afirmação sobre a <b>cisterna ambiens</b> muda entre as turmas e com ela o gabarito: quando o texto diz “artéria cerebral <b>posterior</b>”, está <b>certa</b>; quando diz “artéria cerebral <b>média</b>”, está <b>errada</b>. Leia qual artéria está escrita antes de marcar.</p>

<h3>5. As hérnias cerebrais</h3>
<table>
<tr><th>Hérnia</th><th>O que hernia</th><th>O que comprime</th><th>Sinal</th></tr>
<tr><td><b>Subfalcina</b></td><td>Giro do cíngulo sob a foice</td><td>Corpo caloso, a. cerebral anterior</td><td>Déficit <b>crural</b></td></tr>
<tr><td><b>Uncal (transtentorial)</b></td><td>Úncus pela incisura da tenda</td><td><b>Mesencéfalo</b>, III nervo</td><td><b>Sonolência→coma</b>, midríase ipsilateral</td></tr>
<tr><td><b>Tonsilar</b></td><td>Tonsila do cerebelo pelo forame magno</td><td><b>Bulbo</b></td><td>Parada respiratória, morte</td></tr>
</table>
<p>Por compartimento: lesão <b>supratentorial</b> → hérnias <b>subfalcina</b> e <b>uncal</b>. Lesão <b>infratentorial</b> (fossa posterior) → hérnia <b>tonsilar</b>.</p>
<p class="nota">Quando a questão pergunta o que explica a <b>sonolência</b>, a resposta é a <b>hérnia uncal</b>: ela comprime o mesencéfalo, onde fica o <b>sistema reticular ativador ascendente</b>, responsável pela consciência.</p>
""",
 "comoCai": [
  {"tema": "Cisternas subaracnóideas e seu conteúdo", "secao": 4,
   "dica": "Ambiens = cerebral POSTERIOR. Se o texto disser 'média', a afirmação é falsa. Magendie é MEDIANO.",
   "ids": ["T28-22", "T29-5", "T30-6", "T31-16", "T32-2"]},
  {"tema": "Trajeto do líquor, ventrículos e forames", "secao": 3,
   "dica": "Monro é forame, Galeno é veia. Magendie = mediana (1); Luschka = laterais (2).",
   "ids": ["T28-1", "T29-21", "T30-11", "T32-10"]},
  {"tema": "Hérnias cerebrais e hipertensão intracraniana", "secao": 5,
   "dica": "Supratentorial: subfalcina e uncal. Tonsilar é da fossa posterior. Sonolência = hérnia uncal (SRAA).",
   "ids": ["T29-22", "T31-12", "T32-17"]},
  {"tema": "Hematoma extradural e a artéria meníngea média", "secao": 2,
   "dica": "Trauma temporal (ptério) + hemorragia = meníngea média, ramo da MAXILAR (carótida externa).",
   "ids": ["T31-8"]},
  {"tema": "Meninges, espaços e granulações aracnóideas", "secao": 1,
   "dica": "As veias superficiais correm no subaracnóideo, não no subdural. Granulação aracnoide devolve o líquor ao seio sagital superior.",
   "ids": ["T31-5"]},
 ],
 "pegadinhas": [
  "“Forame de Magendie é a abertura lateral”: <b>errado</b>, é a <b>MEDIANA</b>. As laterais são os <b>Luschka</b>.",
  "“Veia cerebral magna de Monro”: <b>errado</b>. <b>Monro</b> é o forame interventricular; a veia é a de <b>GALENO</b>.",
  "“Pela cisterna ambiens passa a artéria cerebral média”: <b>errado</b>, passa a <b>POSTERIOR</b>. Mas confira o texto: algumas turmas já escrevem 'posterior', e aí a afirmação é verdadeira.",
  "“O plexo coroide do IV ventrículo está ligado ao cerebelo”: <b>errado</b>, está preso ao <b>véu medular inferior</b>.",
  "“As veias superficiais ficam no espaço subdural”: <b>errado</b>, ficam no <b>subaracnóideo</b> — só atravessam o subdural como veias-ponte.",
  "“Hérnia de tonsila é complicação aguda típica de lesão supratentorial”: <b>errado</b>, é da <b>fossa posterior</b> ou de fase tardia.",
 ],
 "flash": [
  {"p": "Descreva o trajeto completo do líquor.", "r": "Ventrículos laterais → <b>forame de Monro</b> → III ventrículo → <b>aqueduto de Sylvius</b> → IV ventrículo → <b>Magendie (mediana) e Luschka (laterais)</b> → espaço subaracnóideo → <b>granulações aracnóideas</b> → seio sagital superior."},
  {"p": "Magendie ou Luschka: qual é mediana e qual é lateral?", "r": "<b>Magendie = Mediana</b> (uma só). <b>Luschka = Lateral</b> (duas). Mnemônico pela inicial."},
  {"p": "O que passa pela cisterna interpeduncular?", "r": "O <b>III nervo (oculomotor)</b>, o topo da <b>artéria basilar</b> e a origem da <b>cerebral posterior</b>. Seu assoalho é a <b>substância perfurada posterior</b>."},
  {"p": "O que passa pela cisterna ambiens e pela quadrigêmea?", "r": "<b>Ambiens</b>: a. cerebral <b>posterior</b>, cerebelar superior, <b>veia basal de Rosenthal</b> e IV nervo. <b>Quadrigêmea (superior)</b>: <b>veia cerebral magna de Galeno</b> e glândula pineal."},
  {"p": "Qual a diferença entre fossa e cisterna interpeduncular?", "r": "A <b>fossa</b> é a <b>depressão anatômica</b> entre os pedúnculos cerebrais; a <b>cisterna</b> é o <b>espaço de líquor</b> contido nela."},
  {"p": "Hematoma extradural: qual artéria e qual mecanismo?", "r": "<b>Artéria meníngea média</b>, ramo da <b>maxilar</b> (carótida <b>externa</b>), que entra pelo <b>forame espinhoso</b>. Rompe-se em trauma no <b>ptério</b>, o ponto mais fino do crânio."},
  {"p": "Qual hérnia explica a sonolência progressiva e por quê?", "r": "A <b>hérnia de úncus (transtentorial)</b>: comprime o <b>mesencéfalo</b>, onde fica o <b>sistema reticular ativador ascendente</b>, responsável pela consciência. Comprime também o <b>III nervo</b> (midríase ipsilateral)."},
  {"p": "Quais hérnias são típicas de lesão supratentorial e qual é da fossa posterior?", "r": "Supratentorial: <b>subfalcina</b> (giro do cíngulo) e <b>uncal</b>. Fossa posterior: <b>tonsilar</b>, pelo forame magno, comprimindo o bulbo."},
  {"p": "O que é uma granulação aracnoide?", "r": "Projeção da aracnoide para dentro do <b>seio sagital superior</b>, por onde o <b>líquor retorna ao sangue venoso</b>. Também chamada corpúsculo de Pacchioni."},
 ],
}

# ------------------------------------------------------------------ VEN
C["conteudo"]["VEN"] = {
 "titulo": "Drenagem venosa — seios da dura-máter e veias",
 "fonte": FONTE,
 "essencial": [
  "Caminho principal: <b>sagital superior + reto → confluência → transverso → sigmoide → veia jugular interna</b>.",
  "<b>Sagital inferior + veia de Galeno → seio reto</b>. O sagital inferior fica na margem <b>livre</b> da foice; o superior, na margem <b>fixa</b>.",
  "<b>Trolard</b> (anastomótica superior) → <b>sagital superior</b> · <b>veia cerebral média superficial</b> → <b>esfenoparietal/cavernoso</b> · <b>Labbé</b> (anastomótica inferior) → <b>transverso</b>.",
  "<b>Seio cavernoso</b>: atravessado pela <b>carótida interna</b> e pelo <b>VI por dentro</b>; na parede lateral vão <b>III, IV, V1 e V2</b>.",
  "Saídas do cavernoso: <b>petroso superior → transverso</b> · <b>petroso inferior → jugular interna</b>. O <b>plexo basilar</b> (sobre o clivo) liga os dois lados.",
  "<b>Marginal</b> contorna o forame magno · <b>occipital</b> sobe pela crista occipital interna até a confluência.",
  "A <b>veia cerebral magna (de Galeno)</b> é a principal da drenagem <b>profunda</b>: formada pelas veias cerebrais internas e basais, fica sob o esplênio e vai para o <b>seio reto</b>.",
 ],
 "html": """
<h3>1. O mapa da drenagem</h3>
<pre class="flow">  SUPERFICIAL                          PROFUNDA
  veias corticais                      vv. cerebrais internas + basais
       │                                        │
       ▼                                        ▼
  SEIO SAGITAL SUPERIOR            VEIA CEREBRAL MAGNA (GALENO)
       │                                        │
       │        SEIO SAGITAL INFERIOR ──────────┤
       │                                        ▼
       │                                  SEIO RETO
       │                                        │
       └──────────► CONFLUÊNCIA DOS SEIOS ◄─────┘
                    (tórcula de Herófilo)
                           │
                    SEIOS TRANSVERSOS
                           │
                    SEIOS SIGMOIDES
                           │  forame jugular
                           ▼
                    VEIAS JUGULARES INTERNAS</pre>
<p>Entram também na confluência, vindos de baixo, o <b>seio occipital</b> (pela crista occipital interna) e o <b>marginal</b> (do anel do forame magno).</p>

<h3>2. Onde fica cada seio na foice e na tenda</h3>
<ul>
<li><b>Sagital superior</b> — margem <b>fixa</b> (superior) da foice, colada à calvária.</li>
<li><b>Sagital inferior</b> — margem <b>livre</b> (inferior) da foice, acima do corpo caloso.</li>
<li><b>Reto</b> — na <b>junção</b> da foice com a tenda do cerebelo; recebe sagital inferior + Galeno.</li>
<li><b>Transverso</b> — na margem de inserção da <b>tenda</b>, correndo horizontalmente.</li>
<li><b>Sigmoide</b> — o trecho em <b>S</b>, já descendo para o forame jugular.</li>
</ul>
<p class="nota">O erro mais comum nas imagens é trocar <b>transverso</b> por <b>reto</b>. O <b>reto é MEDIANO</b>, na linha média; o <b>transverso é LATERAL</b>, de cada lado.</p>

<h3>3. As três veias superficiais</h3>
<pre class="flow">            seio sagital superior
                    ▲
                    │ v. anastomótica SUPERIOR (TROLARD)
                    │
   seio cavernoso ◄─── v. cerebral média superficial
   / esfenoparietal   (no sulco lateral)
                    │
                    │ v. anastomótica INFERIOR (LABBÉ)
                    ▼
             seio transverso</pre>
<p>As três se <b>anastomosam entre si</b> — é por isso que a afirmação “a nº 1 pode drenar para o sagital superior <b>ou</b> em direção às veias nº 2 e nº 3” é verdadeira.</p>
<p class="nota">Nas questões de afirmativas, duas delas sempre descrevem <b>a mesma veia</b> (a nº 2) com <b>destinos diferentes</b>. Quando isso acontece, uma das duas é necessariamente falsa — e a verdadeira é a que manda para o <b>seio esfenoparietal ou cavernoso</b>.</p>
<p>Mnemônico: <b>Trolard sobe</b> (superior → sagital superior) · <b>Labbé desce</b> (inferior → transverso).</p>

<h3>4. O seio cavernoso</h3>
<pre class="flow">  parede lateral          interior
  ┌──────────┐      ┌─────────────────┐
  │ III      │      │                 │
  │ IV       │      │  CARÓTIDA       │
  │ V1       │      │  INTERNA        │
  │ V2       │      │  + VI           │
  └──────────┘      └─────────────────┘</pre>
<p>Três consequências clínicas que explicam por que ele cai tanto:</p>
<ul>
<li>O <b>VI</b> corre <b>solto no interior</b>, junto à carótida — por isso é o <b>primeiro a ser afetado</b> em processos do seio.</li>
<li>As <b>veias oftálmicas não têm válvulas</b>: infecções da face podem subir e causar <b>trombose do seio cavernoso</b> (oftalmoplegia, proptose, dor).</li>
<li>Uma ruptura da carótida dentro do seio cria <b>fístula carótido-cavernosa</b>, com exoftalmia pulsátil e sopro.</li>
</ul>
<p>Saídas: <b>petroso superior → seio transverso</b> · <b>petroso inferior → jugular interna</b> · <b>plexo basilar</b> (sobre o clivo) comunicando os dois lados e o plexo vertebral.</p>

<h3>5. No assoalho do crânio</h3>
<ul>
<li><b>Esfenoparietal</b> — ao longo da pequena asa do esfenoide; recebe a veia cerebral média superficial.</li>
<li><b>Cavernoso</b> — de cada lado da sela turca.</li>
<li><b>Marginal</b> — contorna a <b>margem do forame magno</b>; comunica com o plexo venoso vertebral.</li>
<li><b>Occipital</b> — sobe pela <b>crista occipital interna</b> até a confluência.</li>
</ul>
<p class="nota">Para separar <b>marginal</b> de <b>occipital</b> nas imagens: olhe onde a seta encosta — no <b>anel do forame magno</b> (marginal) ou na <b>crista</b> que sobe dele (occipital).</p>
""",
 "comoCai": [
  {"tema": "Veias superficiais: Trolard, cerebral média e Labbé", "secao": 3,
   "dica": "Trolard sobe para o sagital superior; Labbé desce para o transverso. A afirmação falsa é a que dá outro destino à veia nº 2.",
   "ids": ["T28-7", "T29-8", "T30-23", "T31-14", "T32-6"]},
  {"tema": "Seios na imagem: sigmoide, marginal e confluência", "secao": 5,
   "dica": "Marginal contorna o forame magno; occipital sobe pela crista occipital interna.",
   "ids": ["T28-18", "T29-16", "T30-21", "T32-21"]},
  {"tema": "Seios sagitais, reto e tenda do cerebelo", "secao": 2,
   "dica": "O reto é mediano (junção foice/tenda); o transverso é lateral. Sagital inferior fica na margem livre.",
   "ids": ["T28-2", "T28-8", "T29-20", "T30-5", "T30-17", "T32-5"]},
  {"tema": "Seio cavernoso e plexo basilar", "secao": 4,
   "dica": "Carótida e VI por dentro; III, IV, V1 e V2 na parede lateral. Plexo basilar fica sobre o clivo.",
   "ids": ["T29-13", "T31-22", "T32-20"]},
  {"tema": "Para onde cada estrutura desemboca", "secao": 1,
   "dica": "Leia se a pergunta é o NOME ou ONDE DESEMBOCA. O destino final é quase sempre a veia jugular interna.",
   "ids": ["T31-4", "T31-19", "T32-11", "T29-3"]},
 ],
 "pegadinhas": [
  "“Seio reto” onde está o <b>transverso</b>: o <b>reto é MEDIANO</b> (junção foice/tenda); o <b>transverso é LATERAL</b>.",
  "“A veia cerebral média drena para as veias profundas e basais”: <b>errado</b>, drena para o <b>seio esfenoparietal ou cavernoso</b>.",
  "“Seio occipital” onde está o <b>marginal</b>: o marginal contorna o <b>forame magno</b>; o occipital sobe pela <b>crista occipital interna</b>.",
  "“As veias superficiais ficam no espaço subdural”: <b>errado</b>, ficam no <b>subaracnóideo</b>.",
  "“A artéria meníngea média vem da carótida interna”: <b>errado</b>, vem da <b>maxilar</b>, ramo da carótida <b>EXTERNA</b>.",
  "Confundir a pergunta: algumas questões pedem <b>onde desemboca</b>, não o <b>nome</b> da estrutura. Releia antes de marcar.",
 ],
 "flash": [
  {"p": "Descreva o caminho principal da drenagem venosa encefálica.", "r": "<b>Seio sagital superior + seio reto → confluência dos seios → transverso → sigmoide → veia jugular interna</b> (pelo forame jugular)."},
  {"p": "O que forma o seio reto e onde ele fica?", "r": "É formado pelo <b>seio sagital inferior</b> + a <b>veia cerebral magna de Galeno</b>, e fica na <b>junção da foice do cérebro com a tenda do cerebelo</b>."},
  {"p": "Para onde drena cada uma das três veias superficiais?", "r": "<b>Trolard</b> (anastomótica superior) → <b>seio sagital superior</b>. <b>Veia cerebral média superficial</b> → <b>seio esfenoparietal ou cavernoso</b>. <b>Labbé</b> (anastomótica inferior) → <b>seio transverso</b>."},
  {"p": "O que passa dentro e na parede lateral do seio cavernoso?", "r": "<b>Dentro</b>: a <b>carótida interna</b> e o <b>VI (abducente)</b>. Na <b>parede lateral</b>: <b>III, IV, V1 e V2</b>."},
  {"p": "Quais as saídas do seio cavernoso?", "r": "<b>Petroso superior → seio transverso</b> e <b>petroso inferior → veia jugular interna</b>. O <b>plexo basilar</b>, sobre o clivo, liga os dois lados e comunica com o plexo venoso vertebral."},
  {"p": "Por que infecções da face podem causar trombose do seio cavernoso?", "r": "Porque as <b>veias oftálmicas não têm válvulas</b>, permitindo fluxo retrógrado da face para o seio. O quadro dá oftalmoplegia, proptose e dor ocular."},
  {"p": "Diferencie seio marginal de seio occipital.", "r": "O <b>marginal</b> contorna a <b>margem do forame magno</b> e comunica com o plexo venoso vertebral. O <b>occipital</b> sobe pela <b>crista occipital interna</b> até a confluência dos seios."},
  {"p": "Como se forma a veia cerebral magna de Galeno e para onde vai?", "r": "Forma-se pela confluência das <b>veias cerebrais internas e basais</b>, fica <b>sob o esplênio do corpo caloso</b> (na cisterna quadrigêmea) e desemboca no <b>seio reto</b>."},
 ],
}

# ------------------------------------------------------------------ ART
C["conteudo"]["ART"] = {
 "titulo": "Irrigação arterial — Willis, segmentos e síndromes",
 "fonte": FONTE,
 "essencial": [
  "<b>ACM</b>: M1 esfenoidal · M2 insular · M3 opercular · M4 cortical. As <b>lenticuloestriadas</b> saem de <b>M1</b> para os núcleos da base.",
  "<b>ACA</b>: A1 pré-comunicante · A2 pós-comunicante · <b>A3 pré-calosa (joelho)</b> · A4 supracalosa · A5 pós-calosa (esplênio).",
  "<b>Carótida interna</b>: o segmento que atravessa o <b>seio cavernoso</b> é o cobrado (C2 na maioria das provas; a T31 adota C3).",
  "<b>ACA = perna</b> (face medial) · <b>ACM = braço e face</b> (convexidade) · <b>ACP = occipital e temporal inferior</b>.",
  "<b>Corióidea anterior</b> (ramo da carótida interna) → <b>perna posterior da cápsula interna</b> + trato óptico → <b>hemiplegia + hemianestesia + hemianopsia</b>.",
  "<b>AICA vem da bAsilar</b> · <b>PICA vem da vertebral</b> · <b>SCA</b> é o ramo alto da basilar. A <b>labiríntica</b> (ramo da AICA) → <b>surdez e vertigem</b>.",
  "Entre a <b>cerebelar superior</b> e a <b>cerebral posterior</b> passa o <b>III nervo</b>.",
 ],
 "html": """
<h3>1. Os dois sistemas e o polígono de Willis</h3>
<pre class="flow">  ANTERIOR (carotídeo)              POSTERIOR (vertebrobasilar)
  a. carótida interna               aa. vertebrais
       │                                 │  └─► PICA
       ├─► a. oftálmica                  ▼
       ├─► a. CORIÓIDEA ANTERIOR    a. BASILAR
       ├─► a. comunicante posterior ──┐      ├─► AICA ─► a. labiríntica
       ├─► a. cerebral ANTERIOR       │      ├─► a. cerebelar SUPERIOR
       └─► a. cerebral MÉDIA          └──────┴─► aa. cerebrais POSTERIORES

              a. comunicante ANTERIOR une as duas ACA</pre>
<p>Mnemônico que resolve várias questões: <b>AICA vem da bAsilar</b> · <b>PICA vem da vertebral</b>.</p>
<p>Entre a <b>cerebelar superior</b> e a <b>cerebral posterior</b> emerge o <b>III nervo</b> — relação que explica a paralisia do oculomotor em aneurismas da comunicante posterior e na hérnia uncal.</p>

<h3>2. Segmentos — o que separa as alternativas</h3>
<table>
<tr><th>Artéria</th><th>Segmentos</th></tr>
<tr><td><b>Cerebral média</b></td><td><b>M1</b> esfenoidal (horizontal, dá as <b>lenticuloestriadas</b>) · <b>M2</b> insular (o “candelabro”) · <b>M3</b> opercular · <b>M4</b> cortical</td></tr>
<tr><td><b>Cerebral anterior</b></td><td><b>A1</b> pré-comunicante · <b>A2</b> pós-comunicante (infracalosa) · <b>A3</b> pré-calosa (joelho) · <b>A4</b> supracalosa (corpo) · <b>A5</b> pós-calosa (esplênio)</td></tr>
<tr><td><b>Carótida interna</b></td><td>C1 cervical · <b>C2–C3 petroso/cavernoso</b> · C4 clinóideo/supraclinóideo</td></tr>
</table>
<p class="nota">Nas questões de angiografia, três das quatro alternativas erram apenas <b>um</b> item. Confira <b>número por número</b> — reconhecer a artéria não basta.</p>

<h3>3. Territórios e o que a oclusão causa</h3>
<table>
<tr><th>Artéria</th><th>Território</th><th>Déficit</th></tr>
<tr><td><b>Cerebral anterior</b></td><td>Face <b>medial</b>, lobo paracentral</td><td><b>Perna</b> contralateral</td></tr>
<tr><td><b>Cerebral média</b></td><td>Convexidade lateral</td><td><b>Braço e face</b>, afasia se dominante</td></tr>
<tr><td><b>Cerebral posterior</b></td><td>Occipital, temporal inferior, tálamo</td><td><b>Hemianopsia</b> com preservação macular</td></tr>
<tr><td><b>Corióidea anterior</b></td><td>Perna posterior da cápsula interna, trato óptico, globo pálido</td><td><b>Hemiplegia + hemianestesia + hemianopsia</b></td></tr>
<tr><td><b>Lenticuloestriadas</b> (de M1)</td><td>Núcleos da base, cápsula interna</td><td>Lacunas, AVC hipertensivo, <b>sintomas extrapiramidais</b></td></tr>
<tr><td><b>PICA</b></td><td>Bulbo <b>lateral</b>, cerebelo póstero-inferior</td><td><b>Wallenberg</b></td></tr>
<tr><td><b>AICA</b></td><td>Face ântero-inferior do cerebelo, labiríntica</td><td><b>Surdez e vertigem</b></td></tr>
<tr><td><b>Cerebelar superior</b></td><td>Face <b>superior</b> do cerebelo</td><td>Ataxia</td></tr>
</table>

<h3>4. Como localizar um AVC pela clínica</h3>
<p class="lead">As questões de caso seguem sempre o mesmo roteiro de três perguntas.</p>
<ol>
<li><b>Qual artéria?</b> Olhe <b>o que</b> está deficitário. Perna isolada → <b>ACA</b>. Braço, face e afasia → <b>ACM</b>. Hemianopsia isolada → <b>ACP</b>. Os três juntos (motor + sensitivo + visual) → <b>corióidea anterior</b>.</li>
<li><b>Qual lado?</b> Sintoma à direita → lesão à <b>esquerda</b>. Vias cruzadas.</li>
<li><b>Qual segmento?</b> Se houver <b>sintoma cortical + sintoma de núcleos da base</b> (extrapiramidal), a oclusão é <b>proximal (M1)</b>, porque só ali as <b>lenticuloestriadas</b> ainda não saíram. Para a perna, o segmento da ACA é o <b>A3</b>, que dá os ramos do lobo paracentral.</li>
</ol>
<p class="nota">Um déficit <b>bilateral de membros inferiores</b> aponta lesão <b>parassagital</b> (entre os dois hemisférios) — típico do <b>meningioma da foice</b> comprimindo as duas ACA.</p>

<h3>5. Relações com a via óptica</h3>
<ul>
<li><b>Acima</b> da junção nervo óptico/quiasma: <b>cerebral anterior A1</b>.</li>
<li><b>Abaixo</b> do trato óptico: <b>corióidea anterior</b>.</li>
<li>Aneurisma da <b>comunicante anterior</b> comprime o quiasma → <b>hemianopsia bitemporal</b>.</li>
</ul>

<h3>6. Espaços de Virchow-Robin</h3>
<p>São espaços perivasculares criados quando um vaso mergulha da superfície para dentro do encéfalo arrastando uma bainha de pia-máter. São mais visíveis ao redor das <b>artérias lentículo-estriadas</b>, nos núcleos da base. Achado geralmente <b>benigno</b>, que aumenta com idade e hipertensão, mas precisa ser diferenciado de <b>infartos lacunares</b>.</p>
""",
 "comoCai": [
  {"tema": "Segmentos da ACM e da ACA em angiografia", "secao": 2,
   "dica": "M2 insular, M3 opercular; A3 pré-calosa (joelho), A4 supracalosa, A5 pós-calosa (esplênio). Confira item por item.",
   "ids": ["T28-14", "T28-24", "T29-2", "T29-18", "T30-10", "T30-25", "T32-22", "T32-23"]},
  {"tema": "Corióidea anterior e a cápsula interna", "secao": 3,
   "dica": "Hemiplegia + hemianestesia + hemianopsia juntas = corióidea anterior, ramo da carótida interna.",
   "ids": ["T29-1", "T31-17", "T32-15"]},
  {"tema": "Artérias cerebelares: AICA, PICA e superior", "secao": 1,
   "dica": "AICA vem da bAsilar, PICA vem da vertebral. A labiríntica (ramo da AICA) dá surdez e vertigem.",
   "ids": ["T28-23", "T29-7", "T30-15", "T31-20", "T32-19"]},
  {"tema": "Territórios irrigados nas imagens de corte", "secao": 3,
   "dica": "Atenção: o terceiro item muda entre turmas — às vezes AICA, às vezes cerebelar superior. Confira a face do cerebelo marcada.",
   "ids": ["T28-6", "T29-25", "T30-1", "T31-13", "T32-16"]},
  {"tema": "Localizar o AVC pela clínica", "secao": 4,
   "dica": "Perna → ACA (A3). Braço, face e afasia → ACM. Extrapiramidal junto com cortical → M1 (lenticuloestriadas).",
   "ids": ["T28-25", "T30-19", "T31-3"]},
  {"tema": "Via óptica e suas artérias", "secao": 5,
   "dica": "Acima do quiasma, ACA A1. Abaixo do trato óptico, corióidea anterior.",
   "ids": ["T28-19", "T29-11", "T30-9", "T32-8"]},
  {"tema": "Locus ceruleus e vasos no mesmo corte", "secao": 3,
   "dica": "O locus ceruleus produz NORADRENALINA. Substância negra é dopamina.",
   "ids": ["T28-5", "T30-13"]},
  {"tema": "Espaços de Virchow-Robin", "secao": 6,
   "dica": "São mais visíveis ao redor das lentículo-estriadas, nos núcleos da base.",
   "ids": ["T31-18"]},
 ],
 "pegadinhas": [
  "“AICA vem da vertebral”: <b>errado</b>. <b>AICA vem da bAsilar</b>; <b>PICA vem da vertebral</b>.",
  "“A2 pré-calosa”: <b>errado</b>. A <b>A3</b> é a pré-calosa (joelho); A4 supracalosa; A5 pós-calosa.",
  "“A corióidea anterior é ramo da cerebral média”: <b>errado</b>, é ramo da <b>carótida interna</b>.",
  "“A artéria meníngea média vem da carótida interna”: <b>errado</b>, vem da <b>maxilar</b> (carótida <b>externa</b>).",
  "Responder o terceiro território de memória: nas questões de áreas irrigadas, <b>T28 e T30 pedem AICA</b> e <b>T29 e T32 pedem cerebelar superior</b>. A imagem é diferente.",
  "Em angiografia, reconhecer a artéria e ignorar o <b>número do segmento</b> — é exatamente nele que as alternativas diferem.",
 ],
 "flash": [
  {"p": "Liste os segmentos da artéria cerebral média e da anterior.", "r": "<b>ACM</b>: M1 esfenoidal, M2 insular, M3 opercular, M4 cortical. <b>ACA</b>: A1 pré-comunicante, A2 pós-comunicante, A3 pré-calosa, A4 supracalosa, A5 pós-calosa."},
  {"p": "Qual artéria causa hemiplegia + hemianestesia + hemianopsia contralaterais e por quê?", "r": "A <b>corióidea anterior</b>, ramo da <b>carótida interna</b>. Ela irriga a <b>perna posterior da cápsula interna</b> (corticoespinhal + tálamo-corticais) e o <b>trato óptico</b> — três déficits de um vaso pequeno."},
  {"p": "De onde nascem AICA, PICA e cerebelar superior?", "r": "<b>AICA</b> e <b>cerebelar superior</b> da <b>basilar</b>; <b>PICA</b> da <b>vertebral</b>. Mnemônico: AICA vem da bAsilar."},
  {"p": "A oclusão da artéria labiríntica causa o quê?", "r": "<b>Surdez súbita e vertigem</b> ipsilaterais, porque ela irriga o <b>labirinto</b> — cóclea (audição) e aparelho vestibular (equilíbrio). Costuma ser ramo da <b>AICA</b>."},
  {"p": "Qual artéria irriga a perna e qual irriga o braço e a face?", "r": "<b>Cerebral anterior</b> → <b>perna</b> (face medial, lobo paracentral). <b>Cerebral média</b> → <b>braço e face</b> (convexidade), além da afasia se no hemisfério dominante."},
  {"p": "Quando suspeitar de oclusão proximal em M1?", "r": "Quando há <b>sintoma cortical</b> (afasia, déficit de braço e face) <b>junto com sintoma de núcleos da base</b> (extrapiramidal) — só em M1 as <b>lenticuloestriadas</b> ainda não saíram."},
  {"p": "Que artéria está acima do quiasma e qual está abaixo do trato óptico?", "r": "<b>Acima</b>: cerebral anterior <b>A1</b>. <b>Abaixo</b> do trato óptico: <b>corióidea anterior</b>."},
  {"p": "Qual o território da cerebral posterior e que déficit sua oclusão causa?", "r": "<b>Lobo occipital</b> e face inferior/medial do <b>lobo temporal</b>, além de tálamo e mesencéfalo. Causa <b>hemianopsia homônima contralateral com preservação macular</b> (a mácula tem suprimento duplo)."},
  {"p": "Qual nervo passa entre a cerebelar superior e a cerebral posterior?", "r": "O <b>III nervo (oculomotor)</b> — relação que explica sua paralisia em aneurismas da comunicante posterior e na hérnia uncal."},
  {"p": "O que são os espaços de Virchow-Robin e onde são mais vistos?", "r": "Espaços <b>perivasculares</b> formados quando o vaso mergulha arrastando pia-máter. São mais visíveis ao redor das <b>artérias lentículo-estriadas</b>, nos núcleos da base. Achado em geral benigno."},
 ],
}

(DEST / "img").mkdir(parents=True, exist_ok=True)
arq = DEST / "dados.js"
if arq.exists():
    antigo = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))
    C["provas"], C["questoes"] = antigo["provas"], antigo["questoes"]
arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(f"{arq}: {len(C['topicos'])} tópicos, {len(C['conteudo'])} resumos, {len(C['questoes'])} questões")
