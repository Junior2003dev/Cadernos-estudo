"""Monta a aba Imagens do caderno de Anatomia M3.

Agrupa as figuras que se repetem entre as provas e escreve, para cada seta/número,
o que o gabarito oficial diz que ela é. Rodar depois de adicionar_prova.py.
As figuras só são agrupadas quando as LEGENDAS do gabarito coincidem — a mesma
imagem aparece em turmas diferentes com setas em pontos diferentes.
"""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "anatomia-m3-1va"
PREFIXO = "window.CADERNO = "

def f(img, titulo, topic, itens, ids, nota=""):
    return {"img": "img/" + img, "titulo": titulo, "topic": topic,
            "itens": [{"n": n, "t": t} for n, t in itens], "ids": ids, "nota": nota}

ATLAS = [
# ---------------------------------------------------------------- CEREBELO
f("t28-q04.jpg", "Divisão filogenética do cerebelo", "CEB",
  [("A", "Lobo posterior — <b>neocerebelo</b> (com os números 4, 5 e 6)"),
   ("B", "Lobo flóculo-nodular — <b>arquicerebelo</b>"),
   ("C", "Lobo anterior e verme inferior — <b>paleocerebelo</b>"),
   ("9", "Nódulo do vermis — <b>arquicerebelo</b>"),
   ("1, 2, 3", "Língula, lóbulo central e cúlmen — <b>paleocerebelo</b>"),
   ("7, 8", "Pirâmide e úvula — <b>paleocerebelo</b> (é aqui que as alternativas erram)"),
   ("4, 5, 6", "Declive, folium e tuber — <b>neocerebelo</b>")],
  ["T28-4", "T29-12", "T30-22", "T32-25"],
  "A única coisa em disputa entre as quatro alternativas é onde ficam o <b>7 e o 8</b>. Pirâmide e úvula são <b>paleocerebelo</b>."),

f("t28-q20.jpg", "Flóculo, nódulo e o bulbo póstero-lateral", "CEB",
  [("1", "<b>Pedúnculo do flóculo</b> — e não o flóculo, que é a massa mais lateral"),
   ("2", "<b>Nódulo do vermis</b>"),
   ("3", "Região <b>póstero-lateral do bulbo</b>, território da <b>PICA</b> → síndrome de <b>Wallenberg</b>")],
  ["T28-20", "T29-10", "T30-14", "T32-4"],
  "Flóculo + nódulo = lobo flóculo-nodular = arquicerebelo. A alternativa que diz “1-Flóculo” é a armadilha."),

f("t28-q12.jpg", "Folhas do vermis e as duas fissuras", "CEB",
  [("Fissura prima", "Logo <b>abaixo</b> dela está o <b>declive</b> (o cúlmen fica acima)"),
   ("Fissura horizontal", "Logo <b>abaixo</b> dela está o <b>tuber</b> (o folium fica acima)")],
  ["T28-12", "T30-7"],
  "Ordem completa: língula · lóbulo central · cúlmen · [PRIMA] · declive · folium · [HORIZONTAL] · tuber · pirâmide · úvula · nódulo."),

f("t31-q01.jpg", "Vermis, tonsila e fissura prima", "CEB",
  [("1 (amarelo)", "<b>Pirâmide do vermis</b>"),
   ("2 (azul)", "<b>Tonsila do cerebelo</b> — é ela que hernia pelo forame magno"),
   ("3 (branco)", "<b>Fissura prima</b> — separa o lobo anterior do posterior")],
  ["T31-1"]),

f("t31-q02.jpg", "Núcleo denteado, nódulo e lobo anterior", "CEB",
  [("1 (amarelo)", "<b>Núcleo denteado</b> — cerebrocerebelo (<b>neocerebelo</b>)"),
   ("2 (azul)", "<b>Nódulo do vermis</b> — vestibulocerebelo (<b>arquicerebelo</b>)"),
   ("3 (branco)", "<b>Lobo anterior</b> — espinocerebelo (<b>paleocerebelo</b>)")],
  ["T31-2"],
  "Os núcleos seguem a mesma ordem, de medial para lateral: fastigial (arqui) · interpósito (paleo) · denteado (neo)."),

f("t31-q24.jpg", "Massa tumoral no hemisfério cerebelar", "CEB",
  [("Seta", "Tumor no <b>lobo posterior</b> do hemisfério cerebelar = <b>neocerebelo</b> → <b>tremor de intenção</b> nos membros superiores")],
  ["T31-24"],
  "Sinais cerebelares são ipsilaterais à lesão."),


# ---------------------------------------------------------------- TRONCO
f("t28-q03.jpg", "Assoalho do IV ventrículo (vista posterior)", "TRO",
  [("1", "<b>Fascículo grácil</b> — o mais medial"),
   ("2", "<b>Trígono do vago</b>"),
   ("3", "<b>Colículo facial</b> — por baixo está o <b>núcleo do ABDUCENTE (VI)</b>")],
  ["T28-3", "T29-15", "T30-4", "T32-18"],
  "A pegadinha mais cobrada da matéria: o relevo chama-se facial, mas o núcleo profundo é o do VI. As fibras do VII apenas o contornam."),

f("t28-q13.jpg", "Bulbo — pirâmide, núcleo cuneiforme e hipoglosso", "TRO",
  [("1", "<b>Pirâmide bulbar</b> (anterior, com o trato corticoespinhal)"),
   ("2", "<b>Núcleo cuneiforme</b> — lateral ao grácil"),
   ("3", "<b>Nervo hipoglosso (XII)</b> → diminui os <b>movimentos da língua</b>")],
  ["T28-13", "T30-16"],
  "Atenção: o enunciado pede NÚCLEO cuneiforme, não fascículo. Grácil = medial = perna; cuneiforme = lateral = braço."),

f("t29-q04.jpg", "Bulbo — pedúnculo cerebelar inferior e fascículo grácil", "TRO",
  [("1", "<b>Pedúnculo cerebelar inferior</b> (corpo restiforme)"),
   ("2", "<b>Fascículo grácil</b>"),
   ("3", "<b>Nervo facial (VII)</b>, fibras gustativas → diminui o <b>paladar</b> nos 2/3 anteriores da língua")],
  ["T29-4", "T32-3"],
  "Mesma região da figura anterior, mas as setas marcam pontos diferentes — confira o que cada prova aponta."),

f("t28-q11.jpg", "Ponte — abducente, piramidal e lemnisco medial", "TRO",
  [("1", "<b>Nervo abducente (VI)</b> → não realiza a <b>abdução do olho ipsilateral</b>"),
   ("2", "<b>Trato corticoespinhal</b> na base → <b>hemiplegia contralateral</b>"),
   ("3", "<b>Lemnisco medial</b> + via auditiva → perda do <b>tato fino e vibração contralaterais</b> e queda da audição")],
  ["T28-11", "T29-17", "T30-2", "T32-7"],
  "Lemnisco medial = tato epicrítico e vibração. Dor e temperatura são do espinotalâmico — é a troca que os distratores usam."),

f("t28-q09.jpg", "Áreas da ponte e do mesencéfalo (A, B, C, D)", "TRO",
  [("Área A", "Base da <b>ponte</b> → <b>síndrome de Millard-Gubler</b>: VI e VII ipsilaterais + hemiplegia contralateral"),
   ("Área B", "Base do <b>mesencéfalo</b> → <b>síndrome de Weber</b>: III ipsilateral + hemiplegia contralateral"),
   ("Área C", "Tegmento do mesencéfalo → <b>síndrome de Benedikt</b>: III + tremor/ataxia (núcleo rubro)"),
   ("Área D", "Bulbo lateral → <b>síndrome de Wallenberg</b>")],
  ["T28-9", "T29-14", "T30-18", "T32-24"],
  "O enunciado muda de turma para turma e pede ora a área A (Millard-Gubler), ora a B (Weber). Identifique primeiro o nervo craniano afetado: ele dá o andar e o lado."),

f("t28-q15.jpg", "Corte no nível do colículo inferior", "TRO",
  [("1", "<b>Artéria basilar</b> — formada pela união das duas vertebrais"),
   ("2", "<b>Núcleo do nervo troclear (IV)</b> — é o que define este nível"),
   ("3", "<b>Lemnisco lateral</b> — via <b>auditiva</b>, que termina no colículo inferior")],
  ["T28-15", "T30-24"],
  "Colículo superior = visão = III. Colículo inferior = audição = IV e lemnisco lateral."),

f("t28-q16.jpg", "RM — tumor do ângulo ponto-cerebelar", "TRO",
  [("Massa", "Lesão expansiva no <b>ângulo ponto-cerebelar</b>, por onde passam <b>V, VII e VIII</b>"),
   ("Com anestesia facial e desvio da mandíbula", "Resposta = <b>V + VII + VIII</b> (T28 e T30)"),
   ("Só com zumbido, surdez e desvio da rima labial", "Resposta = <b>VII + VIII</b> (T29 e T32)")],
  ["T28-16", "T29-9", "T30-3", "T32-13"],
  "A imagem é a mesma; o que muda o gabarito são os sinais descritos no enunciado. Conte os nervos pela clínica."),

f("t29-q24.jpg", "Cisterna interpeduncular e pedúnculo cerebelar superior", "TRO",
  [("1", "<b>Cisterna interpeduncular</b> — assoalho na <b>substância perfurada posterior</b>"),
   ("2", "<b>Pedúnculo cerebelar superior</b> — principal via de saída do cerebelo"),
   ("3", "<b>Trato espinotalâmico</b> → perda de <b>dor, temperatura e tato grosseiro contralaterais</b>")],
  ["T29-24", "T32-14"],
  "Fossa interpeduncular é a depressão anatômica; cisterna é o espaço de líquor dentro dela."),

f("t31-q06.jpg", "Mesencéfalo — substância negra, base e colículo superior", "TRO",
  [("1 (amarelo)", "<b>Substância negra</b> → tremor de repouso, bradicinesia, rigidez"),
   ("2 (azul)", "<b>Base do pedúnculo cerebral</b> → <b>hemiplegia contralateral</b>"),
   ("3 (branco)", "<b>Colículo superior</b> → perda da <b>mobilidade vertical</b> do globo ocular")],
  ["T31-6"]),

f("t31-q07.jpg", "Bulbo — núcleo dorsal do vago, cuneiforme e lemnisco medial", "TRO",
  [("1 (amarelo)", "<b>Núcleo motor dorsal do vago</b>"),
   ("2 (azul)", "<b>Fascículo cuneiforme</b>"),
   ("3 (branco)", "<b>Lemnisco medial</b> → perda do <b>tato epicrítico, vibração e propriocepção contralaterais</b>")],
  ["T31-7"]),

f("t31-q09.jpg", "RM — lesão desmielinizante ponto-mesencefálica", "TRO",
  [("Lesão", "Transição ponto-mesencefálica, nível do <b>colículo inferior</b> → <b>núcleo do nervo troclear (IV)</b>")],
  ["T31-9"],
  "O IV inerva o oblíquo superior: sua lesão dá diplopia vertical. É o único nervo que emerge pela face dorsal do tronco."),

f("t31-q10.jpg", "Mesencéfalo — lemnisco medial, troclear e periaquedutal", "TRO",
  [("1 (amarelo)", "<b>Lemnisco medial</b>"),
   ("2 (azul)", "<b>Núcleo do nervo troclear (IV)</b>"),
   ("3 (branco)", "<b>Substância cinzenta periaquedutal</b> → <b>regulação da dor</b> (analgesia endógena, sítio dos opioides)")],
  ["T31-10"]),

f("t31-q11.jpg", "Plexo coroide, lobo anterior e locus ceruleus", "TRO",
  [("1 (amarelo)", "<b>Plexo coroide</b> no <b>corno inferior</b> do ventrículo lateral"),
   ("2 (azul)", "<b>Lobo anterior do cerebelo</b>"),
   ("3 (branco)", "<b>Locus ceruleus</b> → <b>NORADRENALINA</b>")],
  ["T31-11"],
  "Locus ceruleus = noradrenalina · substância negra e área tegmentar ventral = dopamina · núcleos da rafe = serotonina."),

f("t31-q21.jpg", "Assoalho do IV ventrículo — véu medular e área vestibular", "TRO",
  [("1 (amarelo)", "<b>Véu medular superior</b> — teto da metade superior do IV ventrículo"),
   ("2 (azul)", "<b>Trígono do hipoglosso</b> — medial"),
   ("3 (branco)", "<b>Área vestibular</b> — lateral")],
  ["T31-21"],
  "De medial para lateral na porção bulbar: trígono do hipoglosso · trígono do vago · área vestibular."),

f("t31-q23.jpg", "Núcleos do tronco encefálico", "TRO",
  [("1 (amarelo)", "<b>Núcleo cuneiforme</b>"),
   ("2 (azul)", "<b>Núcleo do nervo vago</b>"),
   ("3 (branco)", "<b>Núcleo do nervo abducente (VI)</b> — sob o colículo facial")],
  ["T31-23"]),

# ---------------------------------------------------------------- MENINGES
f("t28-q01.jpg", "Corte sagital — Galeno, Sylvius e Magendie", "MEN",
  [("1", "<b>Veia cerebral magna (de GALENO)</b> — Monro é forame, não veia"),
   ("2", "<b>Aqueduto mesencefálico (de Sylvius)</b>"),
   ("3", "<b>Abertura MEDIANA do IV ventrículo (forame de MAGENDIE)</b>")],
  ["T28-1", "T30-11"],
  "Magendie = Mediana (uma só) · Luschka = Lateral (duas)."),

f("t29-q21.jpg", "Corte sagital — plexo coroide do IV ventrículo", "MEN",
  [("1", "<b>Veia cerebral magna (de Galeno)</b>"),
   ("2", "<b>Aqueduto mesencefálico (de Sylvius)</b>"),
   ("3", "<b>Plexo coroide ligado ao véu medular inferior</b> — não “ao cerebelo”")],
  ["T29-21", "T32-10"],
  "Mesma figura da anterior, mas aqui a seta 3 aponta o plexo coroide, e não o forame de Magendie."),

f("t28-q22.jpg", "Cisternas — ambiens, interpeduncular e quadrigêmea", "MEN",
  [("1", "<b>Cisterna ambiens</b> — passam a <b>artéria cerebral POSTERIOR</b> e a veia basal de Rosenthal"),
   ("2", "<b>Cisterna interpeduncular</b> — <b>III nervo</b>, topo da basilar, origem da cerebral posterior"),
   ("3", "<b>Cisterna superior (quadrigêmea)</b> — <b>veia cerebral magna de Galeno</b> e pineal")],
  ["T28-22", "T30-6"],
  "Na T28 e na T30 a afirmação I escreve “cerebral média” e por isso é FALSA. A artéria certa é a posterior."),

f("t29-q05.jpg", "Cisternas — ambiens, magna e quadrigêmea", "MEN",
  [("1", "<b>Cisterna ambiens</b> — artéria cerebral <b>posterior</b> e veia basal"),
   ("2", "<b>Cisterna magna (posterior)</b> — recebe o forame de <b>Magendie</b>, que é <b>MEDIANO</b>"),
   ("3", "<b>Cisterna superior (quadrigêmea)</b> — veia cerebral magna")],
  ["T29-5", "T32-2"],
  "Aqui a afirmação I está CERTA (diz “posterior”) e a falsa é a II, que troca mediana por lateral."),

f("t31-q05.jpg", "Galeno, granulação aracnoide e ACA A3", "MEN",
  [("1 (amarelo)", "<b>Veia cerebral magna</b> — fica na <b>cisterna superior (quadrigêmea)</b>"),
   ("2 (azul)", "<b>Granulação aracnoide</b> — devolve o líquor ao seio sagital superior"),
   ("3 (branco)", "<b>Artéria cerebral anterior A3 (pré-calosa)</b>")],
  ["T31-5"]),

f("t31-q08.jpg", "Necropsia — hemorragia por trauma temporal", "MEN",
  [("Seta branca", "<b>Hematoma extradural</b> por ruptura da <b>artéria meníngea média</b>, ramo da <b>maxilar</b> (carótida externa)")],
  ["T31-8"],
  "O ptério é o ponto mais fino do crânio e fica sobre o sulco da meníngea média. Extradural = artéria; subdural = veias-ponte."),

f("t31-q16.jpg", "Cisternas em corte axial", "MEN",
  [("1 (amarelo)", "<b>Cisterna ambiens</b>"),
   ("2 (azul)", "<b>Cisterna magna</b> (cerebelo-bulbar)"),
   ("3 (branco)", "<b>Cisterna interpeduncular</b>")],
  ["T31-16"],
  "Sinônimos que a prova usa: superior = quadrigêmea · magna = cerebelo-bulbar = posterior."),

# ---------------------------------------------------------------- VENOSA
f("t28-q08.jpg", "Seios sagitais e seio reto", "VEN",
  [("1", "<b>Seio sagital superior</b> — margem <b>fixa</b> da foice, junto à calvária"),
   ("2", "<b>Seio reto</b> — junção da foice com a tenda do cerebelo"),
   ("3", "<b>Seio sagital inferior</b> — margem <b>livre</b> da foice, acima do corpo caloso")],
  ["T28-8"]),

f("t30-q05.jpg", "Seios sagital superior, reto e occipital", "VEN",
  [("1", "<b>Seio sagital superior</b>"),
   ("2", "<b>Seio reto</b>"),
   ("3", "<b>Seio occipital</b> — sobe pela <b>crista occipital interna</b> até a confluência")],
  ["T30-5"],
  "Figura parecida com a anterior, mas a terceira seta muda: aqui é o occipital, não o sagital inferior."),

f("t28-q07.jpg", "Veias superficiais — Trolard, cerebral média e Labbé", "VEN",
  [("1", "<b>Veia anastomótica superior (de TROLARD)</b> → seio <b>sagital superior</b>"),
   ("2", "<b>Veia cerebral superficial média</b> → seio <b>esfenoparietal ou cavernoso</b>"),
   ("3", "<b>Veia anastomótica inferior (de LABBÉ)</b> → seio <b>transverso</b>")],
  ["T28-7", "T29-8", "T30-23", "T32-6"],
  "Trolard sobe, Labbé desce. A afirmação falsa é sempre a que dá outro destino à veia nº 2."),

f("t28-q02.jpg", "Sigmoide, transverso, carótida e tenda", "VEN",
  [("1", "<b>Seio sigmoide</b> — o trecho em S, descendo ao forame jugular"),
   ("2", "<b>Seio transverso</b> — horizontal, na margem da tenda"),
   ("3", "<b>Artéria carótida interna (C2)</b> — segmento cavernoso"),
   ("4", "<b>Tenda (tentório) do cerebelo</b>")],
  ["T28-2", "T29-20", "T30-17", "T32-5"],
  "O sigmoide desemboca na veia jugular interna. Os distratores trocam o transverso pelo reto — o reto é mediano."),

f("t28-q18.jpg", "Assoalho do crânio — sigmoide, marginal e confluência", "VEN",
  [("1", "<b>Seio sigmoide</b>"),
   ("2", "<b>Seio marginal</b> — contorna a <b>margem do forame magno</b>"),
   ("3", "<b>Confluência dos seios</b> (tórcula de Herófilo)")],
  ["T28-18", "T29-16", "T30-21", "T32-21"],
  "Marginal circunda o forame magno; occipital sobe pela crista occipital interna. Olhe onde a seta encosta."),

f("t29-q13.jpg", "Cavernoso, plexo basilar e sigmoide", "VEN",
  [("1", "<b>Seio cavernoso</b> — de cada lado da sela turca"),
   ("2", "<b>Plexo basilar</b> — sobre o <b>clivo</b>, unindo os dois petrosos inferiores"),
   ("3", "<b>Seio sigmoide</b>")],
  ["T29-13", "T32-20"],
  "No cavernoso passam a carótida interna e o VI por dentro; III, IV, V1 e V2 vão na parede lateral."),

f("t29-q03.jpg", "RM — meningioma parassagital", "VEN",
  [("Tumor", "Junto ao <b>seio sagital inferior</b>, na foice do cérebro"),
   ("Vaso comprimido", "<b>Artéria cerebral anterior A4 (supracalosa)</b> → paresia que começa no membro inferior e é bilateral")],
  ["T29-3", "T32-11"],
  "Meningioma parassagital → comprime os dois lobos paracentrais → paraparesia crural."),

f("t31-q04.jpg", "Para onde desemboca cada estrutura", "VEN",
  [("1 (amarelo)", "Desemboca na <b>veia jugular interna</b>"),
   ("2 (azul)", "Desemboca na <b>veia jugular interna</b>"),
   ("3 (branco)", "Desemboca no <b>seio transverso</b>")],
  ["T31-4"],
  "Atenção: esta questão pede ONDE DESEMBOCA, não o nome da estrutura."),

f("t31-q19.jpg", "Sagital inferior, meníngea média e seio reto", "VEN",
  [("1 (amarelo)", "<b>Seio sagital inferior</b> — margem livre da foice"),
   ("2 (azul)", "<b>Artéria meníngea média</b> — ramo da <b>artéria MAXILAR</b> (carótida externa)"),
   ("3 (branco)", "<b>Seio reto</b>")],
  ["T31-19"]),

f("t31-q22.jpg", "Esfenoparietal, cavernoso e sigmoide", "VEN",
  [("1 (amarelo)", "<b>Seio esfenoparietal</b> — ao longo da pequena asa do esfenoide"),
   ("2 (azul)", "<b>Seio cavernoso</b> — atravessado pela carótida interna (C3 no gabarito desta turma)"),
   ("3 (branco)", "<b>Seio sigmoide</b>")],
  ["T31-22"],
  "A numeração do segmento cavernoso varia entre as provas (C2 na maioria, C3 na T31)."),

# ---------------------------------------------------------------- ARTERIAL
f("t28-q06.jpg", "Territórios irrigados — com AICA", "ART",
  [("1", "<b>Artéria cerebral anterior</b> — face medial, a artéria da <b>perna</b>"),
   ("2", "<b>Artéria corióidea anterior</b> — perna posterior da cápsula interna e trato óptico"),
   ("3", "<b>AICA</b> (cerebelar ínfero-anterior) — face ântero-inferior do cerebelo")],
  ["T28-6", "T30-1"],
  "Na T29 e na T32 a mesma pergunta usa outra imagem e o terceiro vaso é a cerebelar SUPERIOR."),

f("t29-q25.jpg", "Territórios irrigados — com cerebelar superior", "ART",
  [("1", "<b>Artéria cerebral anterior</b>"),
   ("2", "<b>Artéria corióidea anterior</b>"),
   ("3", "<b>Artéria cerebelar superior</b> — face <b>superior</b> do cerebelo")],
  ["T29-25", "T32-16"],
  "Confira qual face do cerebelo está marcada antes de responder de memória."),

f("t28-q14.jpg", "Angiografia — ACP, ACM, ACA e carótida", "ART",
  [("1", "<b>Artéria cerebral posterior</b>"),
   ("2", "<b>Artéria cerebral média (M2 — insular)</b>, o “candelabro”"),
   ("3", "<b>Artéria cerebral anterior (A3 — pré-calosa)</b>, contornando o joelho do corpo caloso"),
   ("4", "<b>Artéria carótida interna (C2 — cavernoso)</b>")],
  ["T28-14", "T29-2", "T30-25", "T32-22"],
  "Três das quatro alternativas erram apenas um número. Confira item por item."),

f("t28-q24.jpg", "Segmentos da cerebral média e anterior", "ART",
  [("1", "<b>ACM M2 — insular</b>"),
   ("2", "<b>AICA</b> (cerebelar ínfero-anterior), ramo da <b>basilar</b>"),
   ("3", "<b>ACM M3 — opercular</b>"),
   ("4", "<b>ACA A5 — pós-calosa</b>, contornando o esplênio")],
  ["T28-24", "T29-18", "T30-10", "T32-23"],
  "A disputa está sempre em 2 (AICA ou PICA) e 4 (A4 ou A5). AICA vem da bAsilar; PICA vem da vertebral."),

f("t28-q23.jpg", "Base do encéfalo — AICA, cerebelar superior e comunicante posterior", "ART",
  [("1 (amarelo)", "<b>AICA</b> — cerebelar ínfero-anterior"),
   ("2 (azul)", "<b>Artéria cerebelar superior</b>"),
   ("3 (branco)", "<b>Artéria comunicante posterior</b>")],
  ["T28-23", "T30-15", "T31-20"],
  "Entre a cerebelar superior e a cerebral posterior passa o III nervo."),

f("t29-q07.jpg", "Base do encéfalo — labiríntica, cerebelar superior e comunicante anterior", "ART",
  [("1 (amarelo)", "<b>Artéria labiríntica</b> → sua obstrução dá <b>vertigem e surdez</b> (irriga cóclea e aparelho vestibular)"),
   ("2 (azul)", "<b>Artéria cerebelar superior</b>"),
   ("3 (branco)", "<b>Artéria comunicante anterior</b>")],
  ["T29-7", "T32-19"],
  "Imagem parecida com a anterior, mas as setas marcam vasos diferentes. A labiríntica costuma ser ramo da AICA."),

f("t28-q05.jpg", "Vasos e o locus ceruleus", "ART",
  [("1", "<b>Artéria cerebral posterior</b>"),
   ("2", "<b>Artéria cerebral média (M3)</b>"),
   ("3", "<b>Locus ceruleus</b> → produz <b>NORADRENALINA</b>")],
  ["T28-5", "T30-13"]),

f("t28-q19.jpg", "Via óptica e suas artérias", "ART",
  [("Acima do nervo óptico / quiasma", "<b>Artéria cerebral anterior A1</b> (pré-comunicante)"),
   ("Abaixo do trato óptico", "<b>Artéria corióidea anterior</b>")],
  ["T28-19", "T29-11", "T30-9", "T32-8"],
  "A corióidea anterior irriga o trato óptico E a perna posterior da cápsula interna — daí a tríade hemiplegia + hemianestesia + hemianopsia."),

f("t31-q13.jpg", "Polígono de Willis — M4, PICA e cerebral posterior", "ART",
  [("1 (amarelo)", "<b>Artéria cerebral média M4 (cortical)</b>"),
   ("2 (azul)", "<b>PICA</b> (cerebelar ínfero-posterior), ramo da <b>vertebral</b>"),
   ("3 (branco)", "<b>Artéria cerebral posterior</b> — irriga o <b>lobo occipital</b> e a parte inferior do lobo temporal")],
  ["T31-13"],
  "A oclusão da cerebral posterior dá hemianopsia homônima contralateral com preservação macular."),

f("t31-q18.jpg", "Necropsia — espaços de Virchow-Robin", "ART",
  [("Seta", "Dilatações perivasculares ao redor das <b>artérias lentículo-estriadas</b>, ramos perfurantes da cerebral média (M1) para os núcleos da base")],
  ["T31-18"],
  "Achado em geral benigno, que aumenta com idade e hipertensão. Precisa ser diferenciado de infartos lacunares."),
]

import importlib.util
_spec = importlib.util.spec_from_file_location("cartoes", Path(__file__).resolve().parent / "cartoes.py")
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
CARDS = _mod.CARDS

# baralho: para cada figura, um cartão de identificação (gerado das legendas)
# mais os cartões escritos à mão em cartoes.py
BARALHO = []
for e in ATLAS:
    base = e["img"].split("/")[-1]
    ident = "<ul class=\"ident\">" + "".join(
        f"<li><b>{it['n']}</b> — {it['t']}</li>" for it in e["itens"]) + "</ul>"
    marcas = ", ".join(it["n"] for it in e["itens"])
    p = (f"Identifique: <b>{marcas}</b>." if len(e["itens"]) <= 5
         else "Identifique cada marca da figura.")
    BARALHO.append({"img": e["img"], "topic": e["topic"], "fig": e["titulo"],
                    "p": p, "r": ident, "tipo": "ident"})
    for p, r in CARDS.get(base, []):
        BARALHO.append({"img": e["img"], "topic": e["topic"], "fig": e["titulo"],
                        "p": p, "r": r, "tipo": "extra"})
for i, c in enumerate(BARALHO):
    c["id"] = f"FC{i+1:03d}"

arq = DEST / "dados.js"
C = json.loads(arq.read_text(encoding="utf-8").strip()[len(PREFIXO):].rstrip(";"))
C["atlas"] = ATLAS
C["baralho"] = BARALHO
arq.write_text(PREFIXO + json.dumps(C, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")

pasta = DEST
faltando = [e["img"] for e in ATLAS if not (pasta / e["img"]).exists()]
ids = {q["id"] for q in C["questoes"]}
soltos = [i for e in ATLAS for i in e["ids"] if i not in ids]
usadas = {e["img"] for e in ATLAS}
orfas = [k for k in CARDS if k not in {e["img"].split("/")[-1] for e in ATLAS}]
print(f"{len(ATLAS)} figuras no atlas, cobrindo {sum(len(e['ids']) for e in ATLAS)} questões")
print(f"{len(BARALHO)} flashcards ({sum(1 for c in BARALHO if c['tipo']=='extra')} escritos + {len(ATLAS)} de identificação)")
if orfas: print("CARTÕES SEM FIGURA:", orfas)
if faltando: print("IMAGEM INEXISTENTE:", faltando)
if soltos: print("ID DE QUESTÃO INEXISTENTE:", soltos)
