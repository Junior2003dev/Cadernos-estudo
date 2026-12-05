"""Monta a aba Imagens e o baralho de cartões do caderno de Morfão M3.

Agrupa as lâminas que se repetem entre as provas e escreve, para cada uma, o que
olhar: o achado que define o tipo histológico e as atipias que definem o
comportamento. Rodar depois de adicionar_prova.py.
"""
import json, importlib.util
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent.parent / "site" / "cadernos" / "morfo-m3-1va"
PREFIXO = "window.CADERNO = "

def f(img, titulo, topic, itens, ids, nota=""):
    return {"img": "img/" + img, "titulo": titulo, "topic": topic,
            "itens": [{"n": n, "t": t} for n, t in itens], "ids": ids, "nota": nota}

ATLAS = [
# ---------------------------------------------------------------- EPITELIAL DE REVESTIMENTO
f("t27-q11.jpg", "Carcinoma escamoso — pérola córnea", "MIC",
  [("Tipo", "<b>Epitelial de revestimento</b>, escamoso — blocos de células justapostas"),
   ("Achado que define", "<b>Pérola córnea</b>: camadas concêntricas de queratina produzidas pelos queratinócitos neoplásicos"),
   ("Cor na lâmina", "<b>Rosada (eosinofílica)</b>, porque produz queratina"),
   ("Atipias", "Pleomorfismo, cariomegalia, nucléolos evidentes, ↑ relação núcleo:citoplasma")],
  ["T27-11", "T28-10", "T29-25", "T31-4", "T32-17"],
  "A pérola córnea diz três coisas de uma vez: epitelial de revestimento, escamoso e BEM diferenciado."),

f("t29-q23.jpg", "Carcinoma escamoso — queratinização individual", "MIC",
  [("Retângulo", "<b>Queratinização individual (disceratose)</b> — célula isolada queratinizando precocemente"),
   ("Setas amarelas", "<b>Nucléolos evidentes</b>"),
   ("Critério de malignidade", "<b>Invasão da derme</b> — é o que separa do papiloma")],
  ["T29-23"],
  "Quando duas alternativas dão o mesmo diagnóstico, a decisão passa a ser o que a MARCAÇÃO aponta: aqui, disceratose no retângulo."),

f("t28-q25.jpg", "Papiloma — benigno do epitélio de revestimento", "CON",
  [("Tipo", "<b>Epitelial de revestimento BENIGNO</b>, de epitélio estratificado pavimentoso"),
   ("Achado", "<b>Projeções digitiformes</b> revestidas por epitélio bem diferenciado, com hiperqueratose"),
   ("Critério de benignidade", "<b>NÃO invade a derme</b>"),
   ("Agente", "<b>HPV</b> — verrugas cutâneas, papiloma de laringe, condiloma acuminado")],
  ["T28-25", "T32-25"],
  "Papiloma e carcinoma escamoso são os dois lados do mesmo tecido. O que decide é a invasão."),

f("t27-q13.jpg", "Carcinoma basocelular — paliçada periférica", "MIC",
  [("Tipo", "<b>Epitelial de revestimento MALIGNO</b>, de células basaloides"),
   ("Achado que define", "Células organizadas <b>em paliçada</b> na periferia dos ninhos"),
   ("Cor na lâmina", "<b>Roxa (basofílica)</b> — núcleos grandes ocupando quase todo o citoplasma"),
   ("Clínica", "Nódulo <b>perolado</b>, telangiectasias, sangra ao barbear; cresce local e raramente metastatiza")],
  ["T27-13", "T28-17", "T29-9", "T30-8"],
  "Atalho de cor no pequeno aumento: roxo = basocelular; rosado = escamoso ou papiloma."),

f("t27-q17.jpg", "Carcinoma urotelial — invasão da muscular", "MIC",
  [("Tipo", "<b>Epitelial de revestimento</b> — blocos e ninhos de células justapostas"),
   ("Critério de malignidade", "<b>Invasão da camada muscular</b>"),
   ("Atipias", "Hipercromatismo, pleomorfismo, anisocitose, anisocariose, cariomegalia"),
   ("Contexto", "Hematúria indolor; associado a <b>tabagismo</b> e a <b>aminas aromáticas</b>")],
  ["T27-17", "T28-19", "T30-1", "T29-1"],
  "O urotélio é epitélio de REVESTIMENTO: adenocarcinoma de bexiga é raro, e “invasão” não define adenocarcinoma."),

# ---------------------------------------------------------------- EPITELIAL GLANDULAR
f("t30-q19.jpg", "Adenocarcinoma colorretal — padrão tubular", "MIC",
  [("Tipo", "<b>Epitelial GLANDULAR</b> — glândulas neoplásicas que mimetizam as normais"),
   ("Padrão", "<b>Tubular</b>, o mais comum no cólon"),
   ("Critérios de malignidade", "<b>Invasão da camada subjacente</b>, desorganização arquitetural, pleomorfismo acentuado, mitoses atípicas")],
  ["T30-19", "T28-7", "T32-23"],
  "Glandular se reconhece por ductos, túbulos, ácinos e mucina — não por blocos."),

f("t27-q21.jpg", "Pólipo adenomatoso do cólon", "CON",
  [("Macroscopia", "<b>Pólipo</b> — projeção acima da mucosa, para dentro da luz"),
   ("Microscopia", "<b>Glândulas bem diferenciadas</b>, sem invasão do pedículo"),
   ("Nome", "Pólipo com tecido glandular = <b>pólipo adenomatoso (adenoma)</b>"),
   ("Se houvesse invasão", "Passaria a ser <b>adenocarcinoma</b>")],
  ["T27-21", "T28-5"],
  "“Pólipo” é termo macroscópico e não diz nada sobre benignidade — quem decide é a microscopia."),

# ---------------------------------------------------------------- MESENQUIMAL
f("t29-q11.jpg", "Fibrossarcoma — padrão espinha de peixe", "MIC",
  [("Tipo", "<b>MESENQUIMAL</b> — células fusiformes separadas por matriz"),
   ("Arranjo", "<b>Espinha de peixe</b> (<i>herringbone</i>): feixes que se cruzam em ângulo agudo"),
   ("Critérios de classificação", "Celularidade aumentada, padrão arquitetural e grau de atipias")],
  ["T29-11", "T30-5"],
  "Fusiforme é mesenquimal; poliédrica é epitelial. Várias alternativas acertam o tipo e erram o formato."),

f("t27-q14.jpg", "Leiomiossarcoma — feixes entrecruzantes", "MIC",
  [("Tipo", "<b>MESENQUIMAL</b>, de músculo liso"),
   ("Arranjo", "<b>Feixes entrecruzantes</b>, cruzando-se em ângulo reto"),
   ("Células", "<b>Fusiformes</b>, com atipias: binucleação, cariomegalia, nucléolos evidentes")],
  ["T27-14", "T32-1"],
  "Compare os arranjos mesenquimais: espinha de peixe (fibrossarcoma) · entrecruzantes (leiomiossarcoma) · estoriforme (dermatofibrossarcoma)."),

f("t27-q18.jpg", "Osteossarcoma — matriz óssea", "MIC",
  [("Tipo", "<b>MESENQUIMAL produtora de matriz</b>"),
   ("Achado que define", "<b>Matriz óssea (osteoide)</b> produzida pelas próprias células neoplásicas"),
   ("Atipias", "↑ relação núcleo:citoplasma, pleomorfismo, anisocitose, anisocariose, hipercromatismo, cariomegalia, nucléolos evidentes, multinucleação"),
   ("Clínica", "Adolescente, <b>metáfise distal do fêmur</b>, dor que não melhora com repouso")],
  ["T27-18", "T28-20", "T30-6", "T31-12"],
  "O critério é que a CÉLULA TUMORAL produza a matriz. Osteoma é benigno; o maligno é o osteossarcoma."),

f("t27-q19.jpg", "Lipossarcoma — vacúolos lipídicos", "MIC",
  [("Tipo", "<b>MESENQUIMAL</b>, com diferenciação adiposa"),
   ("Achado que define", "<b>Vacúolos lipídicos no citoplasma</b> (lipoblastos)"),
   ("Atipias", "↑ celularidade, pleomorfismo, anisocitose, anisocariose, cariomegalia, hipercromatismo, binucleação"),
   ("Diferencial", "<b>Lipoma</b>: tecido adiposo maduro, lobular, <b>sem atipias</b>")],
  ["T27-19", "T29-24"],
  "Sítio clássico do lipossarcoma: retroperitônio, onde cresce muito antes de dar sintomas."),

f("t29-q08.jpg", "Hemangioma × hemangiossarcoma", "MIC",
  [("Imagem A", "<b>Hemangioma</b> — vasos <b>bem diferenciados</b>, endotélio sem atipias. BENIGNO"),
   ("Imagem B", "<b>Hemangiossarcoma</b> — canais vasculares irregulares, com atipias e necrose. MALIGNO"),
   ("O que separa", "O <b>tipo histológico é o mesmo</b> (vascular); muda o <b>grau de atipia</b>")],
  ["T29-8", "T28-14", "T30-14"],
  "Mesmo raciocínio dos pares lipoma/lipossarcoma e condroma/condrossarcoma: identifique o tecido, depois procure atipias."),

f("t30-q20.jpg", "Condrossarcoma metastático — matriz condroide", "MET",
  [("Matriz", "<b>Condroide (cartilaginosa)</b> — identifica o tecido de origem"),
   ("Células", "<b>Condrócitos atípicos</b> — identificam a malignidade"),
   ("Conclusão", "A metástase <b>conserva o tipo histológico do primário</b>"),
   ("Diferencial", "<b>Condroma</b>: sem atipias, com <b>grupos isógenos preservados</b>")],
  ["T30-20", "T27-10", "T32-4"],
  "É o princípio que permite rastrear o sítio primário de um tumor pela histologia da metástase."),

# ---------------------------------------------------------------- OUTROS TIPOS
f("t27-q03.jpg", "Neoplasia neuroendócrina — sal com pimenta", "MIC",
  [("Achado que define", "Cromatina <b>finamente granular e heterogênea</b>, em “sal com pimenta”"),
   ("Arranjo", "Células em <b>lençóis</b>, núcleos redondos, citoplasma eosinofílico"),
   ("Atipias", "Cariomegalia, moderado pleomorfismo, por vezes múltiplos nucléolos")],
  ["T27-3", "T28-15", "T29-20", "T30-16", "T31-9", "T31-18"],
  "O “sal com pimenta” praticamente não aparece em outro tipo — é o achado mais rentável da matéria."),

f("t27-q24.jpg", "Três tipos histológicos lado a lado", "MIC",
  [("Imagem A", "<b>Disceratose</b> → epitelial de revestimento (carcinoma escamoso)"),
   ("Imagem B", "<b>Células pequenas, redondas e azuis com rosetas</b> → blastematosa (retinoblastoma)"),
   ("Imagem C", "<b>Estruturas ducto-tubulares</b> → epitelial glandular")],
  ["T27-24", "T30-17", "T29-15"],
  "As blastematosas são azuis porque têm alta relação núcleo:citoplasma e intensa basofilia nuclear."),

f("t27-q09a.jpg", "Linfoma — lençóis de células", "MIC",
  [("Tipo", "<b>HEMATOPOÉTICA</b>"),
   ("Arranjo", "Lesão sólida e infiltrativa formando <b>lençóis</b> — células do sangue não aderem umas às outras"),
   ("Achados", "Acentuada anisocitose, <b>artefato de retração</b>, muitas figuras mitóticas"),
   ("No linfonodo", "Folículos linfoides com <b>centros germinativos</b> evidentes")],
  ["T27-9", "T28-8", "T29-17"],
  "“Centro germinativo” é estrutura do linfonodo e não tem relação com neoplasia GERMINATIVA (da gônada)."),

f("t28-q12.jpg", "Carcinoma escamoso × melanoma", "MIC",
  [("Imagem A", "<b>Carcinoma escamoso</b> — pérolas córneas, blocos justapostos. Epitelial de revestimento"),
   ("Imagem B", "<b>Melanoma</b> — melanócitos atípicos repletos de <b>melanina</b> infiltrando a derme. MELANOCÍTICO"),
   ("O que têm em comum", "Ambos de pele e ligados à exposição solar"),
   ("O que os separa", "Só o escamoso <b>produz queratina</b>; o melanoma produz <b>melanina</b> e não é epitelial")],
  ["T28-12"],
  "Exposição CUMULATIVA → carcinomas. Exposição INTENSA E INTERMITENTE → melanoma."),

f("t27-q12.jpg", "Atipias citológicas e mitose tripolar", "MIC",
  [("Centro da imagem", "<b>Figura de mitose ATÍPICA (tripolar)</b> — praticamente sinônimo de malignidade"),
   ("Citológicas", "<b>Anisocitose</b> e <b>↑ relação núcleo:citoplasma</b>"),
   ("Não confundir", "<b>Desmoplasia</b> e <b>necrose</b> são ARQUITETURAIS, não citológicas")],
  ["T27-12", "T28-9"],
  "Três níveis: nuclear (cariomegalia, anisocariose, nucléolo) · citológico (anisocitose, pleomorfismo, N:C) · arquitetural (polaridade, desmoplasia, necrose, invasão)."),

# ---------------------------------------------------------------- METÁSTASE
f("t27-q23.jpg", "Metástase hepática — macroscopia", "MET",
  [("Padrão", "<b>Nódulos múltiplos, bem delimitados, de tamanhos diversos</b>"),
   ("Localização", "Na <b>superfície e na intimidade</b> do órgão"),
   ("Detalhe frequente", "<b>Umbilicação central</b> por necrose do centro do nódulo"),
   ("Por que o fígado", "Recebe a drenagem <b>portal</b> de todo o trato gastrointestinal")],
  ["T27-23"],
  "Nódulos hepáticos múltiplos em adulto: metástase é muito mais provável que tumor primário."),

f("t30-q10.jpg", "Broncopneumonia — o diferencial da metástase", "MET",
  [("Achado", "<b>Infiltrado inflamatório difuso com neutrófilos</b>"),
   ("Não é", "Metástase — não há lipoblastos atípicos nem matriz adiposa"),
   ("Lição", "Nódulos pulmonares em paciente oncológico <b>não são automaticamente metástase</b>")],
  ["T30-10"],
  "Esta lâmina foi incluída na aula de metástases justamente para treinar o diferencial entre infecção e neoplasia."),

# ---------------------------------------------------------------- TERAPIA
f("t30-q21.jpg", "Finalidades da quimioterapia", "IMU",
  [("Curativa", "Erradicação total; esquemas de <b>média a longa duração</b>"),
   ("Neoadjuvante", "<b>ANTES</b> da cirurgia — reduzir o tumor e facilitar a ressecção"),
   ("Adjuvante", "<b>DEPOIS</b> da cirurgia — eliminar doença residual, evitar recidiva"),
   ("Paliativa", "<b>Não visa cura</b> — controle de sintomas e qualidade de vida")],
  ["T30-21", "T30-3"],
  "Mnemônico: NEO = NOVO = vem antes · ADjuvante = ADiciona depois."),
f("t32-q01.jpg", "Leiomioma — benigno de músculo liso", "MIC",
  [("Arranjo", "<b>Feixes entrecruzados</b> de células fusiformes, núcleos alongados"),
   ("Cromatina", "<b>Fina</b>, sem hipercromasia"),
   ("Critério de benignidade", "<b>Baixo índice mitótico</b> e <b>ausência de atipias significativas</b>"),
   ("Contraparte maligna", "<b>Leiomiossarcoma</b>: pleomorfismo acentuado, necrose e mitoses atípicas")],
  ["T32-1", "T27-14"],
  "Mesmo arranjo nos dois: o que decide o sufixo (-oma ou -sarcoma) são as atipias."),

f("t31-q21.jpg", "Carcinoma de mama — padrão tubular", "MIC",
  [("Tipo", "<b>Epitelial GLANDULAR</b> — a mama é uma glândula"),
   ("Padrão", "<b>Tubular</b>: a proliferação forma túbulos"),
   ("Não confundir", "<b>Padrão basaloide</b> é de carcinoma basocelular, lesão de pele"),
   ("Fator de risco no caso", "<b>Terapia de reposição hormonal</b> — estímulo estrogênico prolongado")],
  ["T31-21"],
  "Limites bem definidos à palpação não excluem malignidade — quem decide é a histologia."),

f("t32-q07.jpg", "Adenocarcinoma intestinal — PAS e mucina", "MIC",
  [("Coloração A (PAS)", "Cora mucopolissacarídeos → evidencia a <b>mucina intracitoplasmática</b>"),
   ("Critério de malignidade", "<b>Glândulas irregulares INFILTRANDO o estroma</b>"),
   ("Atipias", "Estratificação nuclear, hipercromasia, ↑ relação núcleo:citoplasma, perda de polaridade"),
   ("Se não houvesse invasão", "Seria <b>adenoma</b> ou hiperplasia, não adenocarcinoma")],
  ["T32-7"],
  "Mucina confirma diferenciação glandular; invasão confirma malignidade. São duas perguntas diferentes."),

f("t32-q03.jpg", "Nódulo pulmonar metastático — alto grau", "MET",
  [("Contexto", "<b>Lesão cutânea prévia</b> + nódulo pulmonar = suspeita de metástase"),
   ("Seta A / B", "<b>Figuras de mitose</b> e <b>necrose</b>"),
   ("Interpretação", "Neoplasia maligna de <b>alto grau</b>, com proliferação acelerada e dano tecidual secundário"),
   ("Por que há necrose", "O tumor cresce mais rápido do que sua vascularização consegue acompanhar")],
  ["T32-3"],
  "Compare com a lâmina de broncopneumonia: lá a histologia DESMENTE a suspeita clínica; aqui ela confirma."),
]

_spec = importlib.util.spec_from_file_location("cartoes", Path(__file__).resolve().parent / "cartoes.py")
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
CARDS = _mod.CARDS

BARALHO = []
for e in ATLAS:
    base = e["img"].split("/")[-1]
    ident = "<ul class=\"ident\">" + "".join(
        f"<li><b>{it['n']}</b> — {it['t']}</li>" for it in e["itens"]) + "</ul>"
    BARALHO.append({"img": e["img"], "topic": e["topic"], "fig": e["titulo"],
                    "p": "O que você vê nesta lâmina? Dê o tipo histológico e o achado que o define.",
                    "r": ident, "tipo": "ident"})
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

faltando = [e["img"] for e in ATLAS if not (DEST / e["img"]).exists()]
ids = {q["id"] for q in C["questoes"]}
soltos = [i for e in ATLAS for i in e["ids"] if i not in ids]
orfas = [k for k in CARDS if k not in {e["img"].split("/")[-1] for e in ATLAS}]
print(f"{len(ATLAS)} lâminas no atlas, cobrindo {sum(len(e['ids']) for e in ATLAS)} questões")
print(f"{len(BARALHO)} flashcards ({sum(1 for c in BARALHO if c['tipo']=='extra')} escritos + {len(ATLAS)} de identificação)")
if faltando: print("IMAGEM INEXISTENTE:", faltando)
if soltos: print("ID DE QUESTÃO INEXISTENTE:", soltos)
if orfas: print("CARTÕES SEM LÂMINA:", orfas)
