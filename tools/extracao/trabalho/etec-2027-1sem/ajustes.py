# Ajustes da conferência: Vestibulinho ETEC 1º semestre de 2027 (exame de 06/12/2026)
# Tema da prova: a casa e a moradia (texto de apresentação na página 2, com ilustração).
# Letras de canção e poemas protegidos ficam como imagem, com descrição sem transcrever:
#   Q18 (Alagados), Q23 a Q25 (poema das casas de Hogwarts), Q29 a Q31 (letra de canção), Q32 e Q33 (poema "lar"), Q36 (Warsan Shire).
# A prova traz um rótulo "Questão 00" solto na página 7 (erro de diagramação): foi ignorado.
# Gabarito: oficial (Vestibulinho 1SEM27). Sem anuladas. Explicações escritas por IA, ainda não revisadas por pessoas.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from aj import A, carregar, enun, completar

ID = "etec-2027-1sem"
META = {
    "id": ID,
    "banca": "ETEC",
    "ano": 2027,
    "semestre": 1,
    "titulo": "Vestibulinho ETEC, 1º semestre de 2027",
    "fonte": "Centro Paula Souza",
    "dataExame": "2026-12-06",
    "duracaoMinutos": 240,
    "tema": "Casa e moradia",
    "apresentacao": "<p>Casa, lar, domicílio, moradia, residência, habitação… São diversos os termos utilizados para nomear o espaço onde buscamos abrigo e cuja construção representa um marco importante na história das sociedades. Nesta prova, propomos reflexões sobre esse tema central, multidisciplinar e tão presente em nosso cotidiano. <strong>Boa prova!</strong></p>",
}
EXTRAS = {"apresentacao": "Ilustração em preto e branco, em estilo de gravura, com uma linha do tempo das moradias: uma caverna com fogueira, uma oca de palha, uma casa medieval em enxaimel com torre, uma casa de alvenaria com cerca e, à direita, prédios modernos de vários andares."}

R = carregar(ID)


def p(*paragrafos, classe=None):
    abre = f'<p class="{classe}">' if classe else "<p>"
    return "".join(abre + x + "</p>" for x in paragrafos)


def apoio(*paragrafos):
    return '<p class="apoio">' + A.join(paragrafos) + "</p>"


def fonte(t):
    return f'<p class="fonte">{t}</p>'


def url(u, data, extra="Adaptado."):
    return fonte(f"&lt;{u}&gt; Acesso em: {data}." + (" " + extra if extra else ""))


def chamada(t):
    return f'<p class="chamada">{t}</p>'


def figs_alt(primeira=1):
    return {l: f"[[fig:{primeira + i}]]" for i, l in enumerate("ABCDE")}


def frac(a, b):
    return f"\\(\\dfrac{{{a}}}{{{b}}}\\)"


# ---------- textos compartilhados ----------
CAL = (chamada("Leia o texto para responder às questões 08 e 09.")
       + apoio("Muitas moradias são pintadas com cal, uma técnica de revestimento tradicional que consiste em cobrir a superfície com uma mistura de cal e água.",
               "Quando a cal é adicionada à água, temos uma reação química, representada pela equação:",
               "CaO + H<sub>2</sub>O → Ca(OH)<sub>2</sub>",
               "Portanto, o revestimento é feito com uma camada de Ca(OH)<sub>2</sub>, que, com o passar dos anos, absorve CO<sub>2</sub> e se transforma em CaCO<sub>3</sub>, que se solta da parede, levando ao descascamento."))

QUIMICA = (chamada("Leia o resumo baseado no texto <em>Morando com Química</em>, de Luiz Carlos de Medeiros, para responder às questões de 10 a 12.")
           + apoio("Embora você não perceba, a Química é uma companheira constante em sua casa.",
                   "Ela está presente no ambiente doméstico em:",
                   "• <strong>Tintas</strong>: formuladas com compostos como dióxido de titânio e poliacetato de vinila.",
                   "• <strong>Tubulações e revestimento de cabos</strong>: o policloreto de vinila (PVC), um polímero que conduz água e eletricidade, além de ser vantajoso por não ser atacado pela umidade.",
                   "• <strong>Tomadas, interruptores e espelhos</strong>: utilizam resinas fenólicas (como a baquelite), hexametilenotetramina e resinas termoplásticas (polímeros como polietileno, polipropileno e poliestireno).",
                   "• <strong>Torneiras e maçanetas metálicas</strong>: em sua fabricação, passam por processo de proteção contra a corrosão, feito com compostos como cianetos de sódio e de cobre, barrilha ou soda cáustica; além disso, passam também por processo de brilho e acabamento no qual são utilizadas substâncias como sulfato e cloreto de níquel, ácido bórico, ácido crômico, ácido sulfúrico e cianetos de cobre, de zinco e de sódio.")
           + url("https://tinyurl.ee/KikfS", "25.08.2026"))

HOGWARTS = chamada("Leia o texto para responder às questões de 23 a 25.") + "[[fig:1]]"
HOGWARTS_IMG = {"arquivo": "q23", "alt": "Poema sobre as casas de Hogwarts, com 16 versos numerados de 5 em 5 (01, 05, 10 e 15). O chapéu seletor pergunta em que casa os alunos deverão ficar e descreve as quatro: a Grifinória, dos corações indômitos, com ousadia, sangue-frio e nobreza; a Lufa-Lufa, de moradores justos, leais, pacientes e sinceros, sem medo da dor (versos 07 e 08); a velha e sábia Corvinal, dos que têm a mente sempre alerta, de grande espírito e saber; e a Sonserina, dos homens de astúcia que usam quaisquer meios para atingir seus fins. Fonte: ROWLING, J. K. Harry Potter e a Pedra Filosofal. Rio de Janeiro: Rocco, 2000."}

MALOCA = chamada("Leia o texto para responder às questões de 29 a 31.") + "[[fig:1]]"
MALOCA_IMG = {"arquivo": "q29", "alt": "Letra de canção com 16 versos numerados de 5 em 5, em linguagem coloquial (“adifício”, “homis”, “peguemo”, “fumos”, “táuba”). O eu lírico conta a um moço que, onde hoje está um edifício alto, havia um velho palacete assobradado, onde ele, Mato Grosso e o Joca construíram sua maloca. Um dia, homens com ferramentas derrubaram tudo a mando do dono, e eles foram para a rua assistir à demolição, sentindo a dor de cada tábua que caía. A palavra “Que” aparece em negrito no começo dos versos 03, 07, 12 e 15 e, no verso 16, em “Cada táuba que caía”. Fonte: &lt;https://tinyurl.com/3285xjjv&gt;, acesso em 20.08.2026, adaptado."}

LAR = chamada("Leia o texto para responder às questões 32 e 33.") + "[[fig:1]]" + fonte("@akapoeta. &lt;https://tinyurl.com/4m27x2f9&gt; Acesso em: 20.08.2026.")
LAR_IMG = {"arquivo": "q32", "alt": "Poema intitulado “lar (s.m.)”, como um verbete de dicionário, em letras minúsculas. O eu lírico define lar como uma playlist feita para ele, aquilo que tem vontade de ser para a pessoa amada, a casa da gente, a barra da saia da mãe, o edredom do próprio quarto, o colo do amor e o abraço da melhor amiga, o lugar onde a ansiedade empurra sem derrubar, morar onde faz bem, o nome dado ao seu coração e o número da casa da pessoa amada. O último verso é: “é a calmaria que invade meu peito quando escuto sua voz.”"}

MORADIA = (chamada("Leia o texto para responder às questões 34 e 35.")
           + apoio("Uma moradia digna vai além de quatro paredes, um teto e um piso. Ela inclui o acesso à infraestrutura básica, como saneamento, eletricidade, água potável e segurança. Quando uma família vive em condições seguras e adequadas, sua qualidade de vida melhora <strong>substancialmente</strong>, proporcionando um ambiente <strong>propício</strong> ao desenvolvimento pessoal e coletivo.",
                   "Em condições habitacionais inadequadas, crianças e adolescentes enfrentam barreiras adicionais para o sucesso educacional. A falta de um ambiente estável pode resultar em <strong>absenteísmo</strong> escolar e baixo desempenho acadêmico. Com uma moradia digna, crianças e adolescentes têm um lugar seguro para estudar e descansar, o que contribui para um melhor desempenho escolar e, consequentemente, para mais oportunidades no futuro.",
                   "Quando uma comunidade conta com habitações seguras, torna-se mais resiliente e próspera. As pessoas tendem a desenvolver um maior senso de pertencimento e confiança em relação aos seus vizinhos, o que fortalece os laços coletivos.")
           + url("https://tinyurl.com/2has7nrs", "25.08.2026"))

ADOBE = (chamada("Leia o texto para responder às questões 38 e 39.")
         + apoio("Em regiões de clima quente e seco, as casas de adobe são um grande exemplo de arquitetura adaptada ao meio ambiente. Elas são construídas com tijolos artesanais feitos de uma mistura de argila, areia, água e materiais orgânicos, como palha. Essa combinação cria um material de construção natural, abundante e renovável, o que garante a essas moradias uma pegada ecológica muito reduzida.",
                 "Além de ser uma alternativa sustentável, o adobe apresenta boas propriedades acústicas e térmicas. As paredes espessas têm uma alta capacidade térmica e funcionam como um ótimo isolante, ajudando a manter a temperatura interna da casa estável durante todas as estações do ano. Isso significa que as casas de adobe podem permanecer mais frescas durante os períodos quentes e manter a temperatura por mais tempo nos períodos frios, reduzindo a necessidade de sistemas artificiais de aquecimento e resfriamento e, consequentemente, o consumo de energia. Além disso, as paredes espessas e densas ajudam a bloquear ruídos externos e criam um ambiente interno mais tranquilo e silencioso."))

PAU_A_PIQUE = (chamada("Leia o texto para responder às questões de números 45 e 46.")
               + apoio("A técnica de construção de casas de pau a pique consiste em fixar madeiras verticais no solo e entrelaçá-las com vigas horizontais, geralmente de bambu, amarradas firmemente entre si por cipós. Essa estrutura dá origem a um painel cujos vãos são preenchidos por barro misturado com água. Após a secagem da água, o barro endurece e dá origem a paredes firmes.",
                       "No entanto, quando essa técnica de construção é mal executada e/ou mal acabada, suas paredes sofrem com a retração do barro e se degradam em pouco tempo, apresentando rachaduras e fendas que podem se tornar abrigos para insetos.",
                       "Atualmente, o método tradicional de construção de casas descrito no texto tem sido resgatado e atualizado pela arquitetura bioclimática. Esta consiste em planejar habitações confortáveis adaptadas ao clima local a fim de proporcionar conforto térmico e acústico com o mínimo consumo de energia artificial."))

Q = {
1: {"materia": "História", "assunto": "Brasil Colônia", "tags": ["escravidão", "casa-grande e senzala"],
    "enunciado": enun(R, 1, quebras=["Sobre essa diferença"]),
    "explicacao": "<p>A casa-grande ficava em ponto alto e tinha janelas voltadas para o terreiro e a senzala: a arquitetura da fazenda servia para <strong>vigiar e controlar os escravizados</strong>. Alternativa <strong>E</strong>.</p><p>A organização do espaço reforçava a hierarquia, não promovia cooperação harmoniosa (A). As senzalas eram precárias justamente porque o bem-estar dos cativos não era prioridade (B). Os escravizados não tinham autonomia administrativa (C). E a disposição das casas não era aleatória, mas pensada para o controle (D).</p>"},
2: {"materia": "História", "assunto": "Era Vargas", "tags": ["suicídio de Vargas", "Carlos Lacerda"],
    "enunciado": enun(R, 2, quebras=["Esse episódio final"]),
    "explicacao": "<p>Em agosto de 1954, o atentado da Rua Tonelero contra o jornalista Carlos Lacerda, opositor de Vargas, foi ligado à guarda pessoal do presidente. A investigação e a pressão da oposição e dos militares levaram à crise que terminou com o suicídio. Alternativa <strong>D</strong>.</p><p>Vargas não rompeu com os Estados Unidos; a Petrobras (1953) não “inviabilizou” o governo por si só (A). O Brasil esteve entre os vencedores da Segunda Guerra (B). O Estado Novo acabou em 1945 e não tornou o cargo vitalício; em 1954 Vargas fora eleito (C). E a CLT, de 1943, não gerou pedido de <em>impeachment</em> que levasse ao fim do governo (E).</p>"},
3: {"materia": "Projeto de vida", "assunto": "Ética e cidadania", "tags": ["moradia", "arquitetura social"],
    "explicacao": "<p>Ester cresceu na comunidade, viveu a vulnerabilidade habitacional e, “impulsionada por essa realidade”, cofundou o Instituto Fazendinhando. Ela transformou a própria história em motivo para mudar a realidade local. Alternativa <strong>A</strong>.</p><p>O instituto reforma moradias precárias, ou seja, cuida das condições internas, não só das fachadas (B). O reuso e os mutirões são escolhas de planejamento, não improviso (C). Ela se dedicou à comunidade, não deixou o engajamento de lado (D). E o texto diz que a iniciativa já soma centenas de intervenções, sem desvio de foco (E).</p>"},
4: {"materia": "História", "assunto": "Pré-História", "tags": ["Paleolítico", "arte rupestre"],
    "explicacao": "<p>No Paleolítico, os grupos humanos eram <strong>nômades</strong>, viviam da caça e da coleta, e as pinturas rupestres expressavam seu universo simbólico e cotidiano. Alternativa <strong>D</strong>.</p><p>A pecuária e a agricultura surgiram no Neolítico, e não havia cidades no Paleolítico (A e C). As cenas de caça mostram atividades coletivas e possíveis rituais, não isolamento (B). E escrita, metalurgia e grandes templos são muito posteriores (E).</p>"},
5: {"materia": "História", "assunto": "Revolução Industrial", "tags": ["liberalismo", "condições de vida operária"],
    "enunciado": enun(R, 5, quebras=["Com base nesse retrato"]),
    "explicacao": "<p>Na Inglaterra industrial, o liberalismo econômico defendia a livre iniciativa e a mínima intervenção do Estado. Os patrões priorizavam o lucro: as moradias ficavam perto das fábricas e não havia investimento em habitação digna. Alternativa <strong>C</strong>.</p><p>Não havia política estatal de incentivo a famílias numerosas (A). As moradias precárias não eram estímulo à poupança (B). O sufrágio universal masculino só veio muito depois, e não “rapidamente” no início do século XIX (D). E o Estado quase não intervinha nos salários e na moradia (E).</p>"},
6: {"materia": "História", "assunto": "Renascimento", "tags": ["burguesia", "mecenato", "humanismo"],
    "explicacao": "<p>As residências da burguesia renascentista se inspiravam na arquitetura clássica e eram decoradas com obras de arte: o <strong>mecenato</strong> e o humanismo serviam para afirmar prestígio social. Alternativa <strong>E</strong>.</p><p>Elas adotavam, e não recusavam, a influência greco-romana (A). Deixavam para trás a estrutura defensiva dos castelos (B). Eram símbolos de poder e de cultura, não simples depósitos (C). E a burguesia ostentava sua riqueza (D).</p>"},
7: {"materia": "História", "assunto": "Idade Média", "tags": ["feudalismo", "sociedade estamental"],
    "explicacao": "<p>A sociedade feudal era <strong>estamental</strong>: a nobreza tinha privilégios, e os servos viviam e trabalhavam em condições piores, o que se via na própria organização dos castelos. Alternativa <strong>C</strong>.</p><p>Os muros não protegiam contra doenças e fome (A). Não havia igualdade entre os moradores (B). A mobilidade social era quase inexistente: riqueza não tornava ninguém nobre (D). E as leis e direitos variavam conforme o grupo social (E).</p>"},
8: {"materia": "Química", "assunto": "Funções inorgânicas", "tags": ["cal", "hidróxido de cálcio"],
    "enunciado": CAL + p("A reação que ocorre na preparação da cal para a pintura de paredes, descrita no texto, leva à formação de"),
    "explicacao": "<p>CaO (óxido de cálcio, a cal virgem) reage com a água e forma Ca(OH)<sub>2</sub>, o <strong>hidróxido de cálcio</strong>. Por ter o grupo OH<sup>−</sup> ligado a um metal, ele é uma <strong>base</strong>. Alternativa <strong>A</strong>.</p><p>O hidróxido de cálcio não é ácido nem óxido (B e C). O óxido de cálcio é o reagente, não o produto (D). E “carbonato de carbono” não existe; o carbonato do texto é de cálcio e se forma depois, com o CO<sub>2</sub> (E).</p>"},
9: {"materia": "Química", "assunto": "Funções inorgânicas", "tags": ["carbonato de cálcio"],
    "enunciado": CAL + p("O composto, mencionado no texto, formado pela absorção do gás carbônico e responsável pelo descascamento de paredes é"),
    "explicacao": "<p>O Ca(OH)<sub>2</sub> absorve o CO<sub>2</sub> do ar e forma CaCO<sub>3</sub>, o <strong>carbonato de cálcio</strong>, que é um <strong>sal</strong>. É ele que se solta da parede. Alternativa <strong>B</strong>.</p><p>“Carbonato de carbono” não existe (A). Carbeto de cálcio é outro composto e não é ácido (C). O óxido de carbono não é o composto formado (D). E o hidróxido de cálcio é o que absorve o gás, não o que se forma (E).</p>"},
10: {"materia": "Química", "assunto": "Química e tecnologia", "tags": ["polímeros", "interpretação de texto"],
     "enunciado": QUIMICA + p("De acordo com o texto, é correto afirmar que"),
     "explicacao": "<p>O texto diz que tomadas, interruptores e espelhos “utilizam resinas fenólicas (como a baquelite) [...] e resinas termoplásticas”. Alternativa <strong>D</strong>.</p><p>O texto mostra a Química como companheira da vida doméstica, não como algo a evitar (A) ou destrutivo (B). O PVC é vantajoso justamente por não ser atacado pela umidade (C). E os cianetos são usados na <em>proteção</em> contra a corrosão, não para corroer (E).</p>"},
11: {"materia": "Química", "assunto": "Funções inorgânicas", "tags": ["fórmulas químicas"],
     "enunciado": QUIMICA + p("O texto menciona compostos que foram usados como agente de proteção metálica contra a corrosão.", "Assinale a alternativa que apresenta a fórmula correta de um desses compostos."),
     "explicacao": "<p>Os agentes de proteção contra a corrosão citados são cianetos de sódio e de cobre, barrilha e soda cáustica. A soda cáustica é o hidróxido de sódio, de fórmula <strong>NaOH</strong>, e a fórmula está correta. Alternativa <strong>E</strong>.</p><p>O cianeto de sódio é NaCN; “So” não é símbolo de elemento (A). O cloreto de potássio é KCl e nem aparece no texto (B). O ácido sulfúrico está no texto, mas no processo de brilho e acabamento, não na proteção contra a corrosão (C). E a barrilha é Na<sub>2</sub>CO<sub>3</sub> (D).</p>"},
12: {"materia": "Química", "assunto": "Tabela periódica", "tags": ["famílias da tabela"],
     "enunciado": QUIMICA + p("Sobre os elementos presentes nos compostos mencionados no texto, é correto que"),
     "explicacao": "<p>O sódio (Na) está no grupo 1, o dos <strong>metais alcalinos</strong>. Alternativa <strong>C</strong>.</p><p>O titânio é um metal de transição (grupo 4), não calcogênio (A). O cloro é halogênio do grupo 17 (B). O cobre é metal de transição (grupo 11), não gás nobre (D). E o enxofre é calcogênio do grupo 16 (E).</p>"},
13: {"materia": "Química", "assunto": "Polímeros", "tags": ["monômeros", "polipropileno"],
     "enunciado": enun(R, 13, quebras=["Os polímeros são obtidos"], figs={"p07-1": 1, "p07-2": 2}),
     "imagens": [{"arquivo": "q13-1", "alt": "Dois quadros com reações. No primeiro, n moléculas do monômero CH2=CHCℓ (dois H num carbono; H e Cℓ no outro), com pressão, calor e catalisador, formam o policloreto de vinila (PVC), em que a unidade que se repete é –CH2–CHCℓ–. No segundo, n moléculas de um monômero, nas mesmas condições, formam o polipropileno, em que a unidade que se repete é –CH2–CH(CH3)–."},
                 {"arquivo": "q13-2", "alt": "Tabela com cinco monômeros. I: H2C=CH2 (eteno). II: H2C=CH ligado a um anel benzênico (estireno). III: H2C=CH–CN. IV: H2C=CH–CH3 (propeno). V: H2C=CH–Cℓ."}],
     "explicacao": "<p>Na polimerização por adição, a ligação dupla do monômero se abre e as unidades se ligam em cadeia, mantendo os mesmos grupos. A unidade do polipropileno é –CH<sub>2</sub>–CH(CH<sub>3</sub>)–, então o monômero é H<sub>2</sub>C=CH–CH<sub>3</sub>, o <strong>propeno</strong>: estrutura <strong>IV</strong>. Alternativa <strong>D</strong>.</p><p>I é o eteno, que forma o polietileno (A). II é o estireno, do poliestireno (B). III forma a poliacrilonitrila (C). E V é o cloreto de vinila, do PVC (E).</p>"},
14: {"materia": "Projeto de vida", "assunto": "Ética e cidadania", "tags": ["moradia", "saúde"],
     "explicacao": "<p>O texto diz que o Projeto Vida oferece moradia adequada para que pacientes e familiares tenham melhor resposta ao tratamento e condições “mais justas e igualitárias”. A moradia adequada contribui para <strong>cidadania, dignidade e qualidade de vida</strong>. Alternativa <strong>B</strong>.</p><p>O acolhimento vai além da internação (A) e acontece antes, durante e depois do tratamento (C). As ações têm impacto na resposta ao tratamento, não só no aspecto financeiro (D). E o texto valoriza um projeto social coletivo (E).</p>"},
15: {"materia": "Geografia", "assunto": "Espaço urbano", "tags": ["direito de laje", "verticalização"],
     "enunciado": enun(R, 15, quebras=["Considerando a dinâmica"]),
     "explicacao": "<p>A venda de laje é uma forma de <strong>verticalização popular</strong>: aproveita o espaço já construído nas periferias e, com a Lei nº 13.465/2017, permite a regularização fundiária de quem mora na laje. Alternativa <strong>C</strong>.</p><p>O Estado não impede ninguém de morar no nível do solo (A). O dono da casa pode vender a laje, e isso lhe dá renda (B). Não há sistema estatal substituindo o mercado (D). E construir para cima aumenta, não reduz, a densidade demográfica (E).</p>"},
16: {"materia": "Geografia", "assunto": "Hidrografia", "tags": ["palafitas", "cheias"],
     "enunciado": enun(R, 16, quebras=["A principal função"]),
     "explicacao": "<p>As estacas mantêm a casa <strong>acima do nível das cheias periódicas</strong> dos rios, várzeas e mangues, evitando inundações. Alternativa <strong>B</strong>.</p><p>A função não é barrar animais voadores (A). As palafitas costumam ter saneamento precário (C). Não se trata de terremotos (D). E a circulação de ar sob o piso não serve para aquecê-lo (E).</p>"},
17: {"materia": "Projeto de vida", "assunto": "Projeto de vida e carreira", "tags": ["estudos", "moradia"],
     "explicacao": "<p>Mesmo com dificuldades em casa, <strong>a dedicação aos estudos</strong> é o caminho que a questão aponta para construir um projeto de vida e abrir oportunidades. Alternativa <strong>C</strong>.</p><p>As outras alternativas descrevem desistir dos planos (A), aceitar as limitações como intransponíveis (B), abandonar a escola (D) ou abrir mão de metas de longo prazo (E), o que vai contra um projeto de vida.</p>"},
18: {"materia": "Geografia", "assunto": "Exclusão social", "tags": ["segregação urbana", "canção"],
     "enunciado": enun(R, 18, figs={"p09-1": 1}).replace("[[fig:1]]", "[[fig:1]]"),
     "imagens": [{"arquivo": "q18", "alt": "Trecho da letra da canção “Alagados”, em oito versos. A letra fala de palafitas, trapiches e farrapos, “filhos da mesma agonia”, e de uma cidade que tem braços abertos no cartão-postal, mas punhos fechados na vida real, negando oportunidades. Fonte: &lt;https://tinyurl.com/mkexfh4y&gt;, acesso em 16.08.2026, adaptado."}],
     "explicacao": "<p>A letra fala de palafitas, trapiches e farrapos e de uma cidade que, na vida real, “nega oportunidades”. São moradias que mostram no espaço a <strong>exclusão social e a segregação urbana</strong>. Alternativa <strong>D</strong>.</p><p>Não são bairros nobres com infraestrutura (A), nem moradias de famílias ricas (B). Palafitas não eliminam a poluição dos rios (C). E não são edificações planejadas em áreas valorizadas (E).</p>"},
19: {"materia": "Geografia", "assunto": "Meio ambiente e sociedade", "tags": ["pegada ecológica", "sustentabilidade"],
     "explicacao": "<p>Reduzir a pegada ecológica é diminuir o consumo de recursos. Captar água da chuva e aproveitar a <strong>iluminação e a ventilação naturais</strong> economizam água e energia. Alternativa <strong>E</strong>.</p><p>Trocar jardins por concreto (A) e impermeabilizar o solo (B) pioram o ambiente urbano. Telhados escuros absorvem calor e aumentam o uso de ar-condicionado (C). E lâmpadas incandescentes e aparelhos de alta potência aumentam o consumo (D).</p>"},
20: {"materia": "Geografia", "assunto": "Tectônica de placas", "tags": ["terremotos", "desigualdade"],
     "enunciado": enun(R, 20, trocas=[("Japão</strong> Tremor", "Japão</strong><br>Tremor"), ("2100</strong> O Haiti", "2100</strong><br>O Haiti")], quebras=[]),
     "explicacao": "<p>Os terremotos tiveram magnitudes parecidas, mas o do Haiti matou muito mais. A diferença está nas construções: no Haiti, país pobre, as casas não têm técnicas antissísmicas. O Japão tem leis rígidas de engenharia. Alternativa <strong>E</strong>.</p><p>O padrão de segurança das casas não é o mesmo, e densidade alta não reduz vítimas (A). As casas japonesas não são “indestrutíveis e descartáveis” (B). O texto não fala de prioridade a prédios públicos no Japão (C). E o Haiti é um país tropical, sem invernos rigorosos (D).</p>"},
21: {"materia": "Geografia", "assunto": "Climatologia", "tags": ["Deserto do Atacama", "clima árido"],
     "enunciado": (apoio("Nas cidades situadas no entorno do Deserto do Atacama, como Arica, Iquique e Calama, a arquitetura residencial apresenta uma característica visual marcante: a predominância de casas com tetos planos e a aparente ausência de telhados inclinados.",
                         "Observe a imagem da cidade de Arica, conhecida como uma das cidades mais secas do mundo.")
                   + "[[fig:1]]" + url("https://tinyurl.com/yfy9rdaw", "18.08.2026", "Original colorido.")
                   + p("Essa configuração arquitetônica é corretamente explicada em função da")),
     "imagens": [{"arquivo": "q21", "alt": "Fotografia aérea da cidade de Arica, no Chile: casas e prédios baixos, quase todos com teto plano, palmeiras, a praia à direita e, ao fundo, um grande morro sob um céu enevoado."}],
     "explicacao": "<p>Quase não chove no Atacama, então não é preciso telhado inclinado para escoar a água da chuva. As lajes planas ou coberturas leves bastam e <strong>reduzem o custo</strong> da construção. Alternativa <strong>C</strong>.</p><p>Não há imposição estética das prefeituras (A). A região é sísmica, mas nenhuma lei proíbe coberturas (B). Não houve adoção idêntica do estilo europeu por todas as classes (D). E não existe proibição religiosa pré-incaica mantida nas cidades (E).</p>"},
22: {"materia": "Matemática", "assunto": "Trigonometria", "tags": ["tangente", "trapézio"],
     "enunciado": (apoio("A casa pode representar um lugar sagrado entre os povos originários, um fruto dos conhecimentos tradicionais passados de geração a geração. Um exemplo são as habitações da Comunidade Araçá, cuja estrutura é apresentada na imagem com as medidas dadas em metros.")
                   + url("https://tinyurl.com/sh2t98ve", "08.08.2026") + "[[fig:1]]"
                   + p("Considere que cada caibro inclinado forma um ângulo de 35° com a travessa e que a parte frontal do contorno do telhado pode ser associada a um trapézio isósceles.",
                       "Se a tg 35° = 0,7, então a medida da base menor desse trapézio é")),
     "imagens": [{"arquivo": "q22", "alt": "Desenho da estrutura de uma habitação da Comunidade Araçá, vista de frente, com as peças numeradas: 1 cumeeira, 2 pontalete, 3 guieiras (tacaniças), 4 caibros, 5 ripas, 6 travessa, 7 linha (tirante), 8 estacas e 9 fundação (enterrada). Três estacas sustentam a travessa horizontal; a distância entre a estaca da esquerda e a do meio é 3,5 m, e entre a do meio e a da direita também é 3,5 m. O telhado, em forma de trapézio, tem 1,4 m de altura acima da travessa; as estacas têm 2,1 m acima do chão e 0,8 m enterrados. Abaixo, a nota: imagem gerada com auxílio de IA."}],
     "explicacao": "<p>A base maior do trapézio é a travessa: 3,5 + 3,5 = 7 m. A altura do telhado é 1,4 m. Em cada lado, o caibro forma com a travessa um triângulo retângulo de cateto oposto 1,4 m: tg 35° = 1,4 ÷ <em>x</em>, então <em>x</em> = 1,4 ÷ 0,7 = 2 m. A base menor é 7 − 2 − 2 = <strong>3,0 m</strong>. Alternativa <strong>D</strong>.</p><p>2,0 m (B) é só a projeção de um caibro; 3,5 m (E) é metade da travessa.</p>"},
23: {"materia": "Matemática", "assunto": "Frações", "tags": ["comparação de frações"],
     "enunciado": HOGWARTS + p("Suponha que, ao final de uma atividade escolar baseada no poema sobre as casas de Hogwarts, um grupo de estudantes decida eleger a virtude mais admirável. O resultado dessa eleição foi:")
                  + "<ul><li>um quinto escolheu sabedoria;</li><li>dois quintos escolheram coragem;</li><li>um quarto escolheu lealdade;</li><li>os demais escolheram astúcia.</li></ul>"
                  + p("Nesse contexto, ordene as casas de Hogwarts pela sua principal característica, da menos escolhida para a mais escolhida. Assinale a alternativa que apresenta essa sequência."),
     "imagens": [HOGWARTS_IMG],
     "explicacao": "<p>Em porcentagem: sabedoria (Corvinal) 1/5 = 20%; coragem (Grifinória) 2/5 = 40%; lealdade (Lufa-Lufa) 1/4 = 25%; astúcia (Sonserina) é o resto, 100% − 85% = 15%. Da menos para a mais escolhida: <strong>Sonserina, Corvinal, Lufa-Lufa e Grifinória</strong>. Alternativa <strong>B</strong>.</p><p>A coloca a Corvinal antes da Sonserina, esquecendo que a astúcia ficou só com o que sobrou. C está na ordem inversa. D e E trocam Corvinal e Lufa-Lufa, mas 1/5 é menor que 1/4.</p>"},
24: {"materia": "Projeto de vida", "assunto": "Projeto de vida e carreira", "tags": ["valores", "interpretação de texto"],
     "enunciado": HOGWARTS + p("No texto, as casas de Hogwarts estão relacionadas diretamente à maneira como uma pessoa enfrenta desafios ou busca alcançar seus objetivos. Considerando somente as características explicitamente apresentadas e sua relação com a construção de um projeto de vida, assinale a alternativa correta."),
     "imagens": [HOGWARTS_IMG],
     "explicacao": "<p>O poema diz que na Lufa-Lufa os moradores são “justos e leais / Pacientes, sinceros”. Essas qualidades se relacionam à forma como <strong>construímos vínculos e convivemos</strong> com os outros. Alternativa <strong>D</strong>.</p><p>Ousadia e sangue-frio são da Grifinória, não da Corvinal (A). Astúcia e “quaisquer meios” são da Sonserina, não da Grifinória (B). Só a Sonserina fala em usar quaisquer meios (C). E saber e mente alerta são da Corvinal (E).</p>"},
25: {"materia": "Matemática", "assunto": "Estatística", "tags": ["gráfico de barras", "frequência", "vogais"],
     "enunciado": HOGWARTS + p("Considerando apenas as linhas 07 e 08 do poema e não distinguindo entre letras maiúsculas, minúsculas e suas formas acentuadas (por exemplo, ã deve ser contabilizado como A), assinale a alternativa cujo gráfico de barras representa corretamente a frequência de cada vogal."),
     "imagens": [HOGWARTS_IMG] + [{"arquivo": f"q25{l}", "alt": f"Gráfico de barras {L}: A {a}, E {e}, I {i}, O {o}, U {u}."} for l, L, (a, e, i, o, u) in zip("abcde", "ABCDE", [(5, 8, 3, 10, 2), (8, 10, 3, 5, 2), (5, 10, 3, 8, 2), (5, 10, 2, 8, 3), (10, 5, 3, 8, 2)])],
     "alternativas": figs_alt(2),
     "explicacao": "<p>Linha 07, “Onde seus moradores são justos e leais”: A 3, E 5, I 1, O 5, U 2. Linha 08, “Pacientes, sinceros, sem medo da dor”: A 2, E 5, I 2, O 3, U 0. Somando: <strong>A 5, E 10, I 3, O 8 e U 2</strong>. Esse é o gráfico C. Alternativa <strong>C</strong>.</p><p>A e B trocam as barras de E e O ou de A e E. D inverte I e U. E dá 10 ao A.</p>"},
26: {"materia": "Matemática", "assunto": "Porcentagem",
     "explicacao": "<p>A entrada é 40% de R$ 250.000,00 = R$ 100.000,00. Como a família já tem R$ 85.000,00, faltam 100.000 − 85.000 = <strong>R$ 15.000,00</strong>. Alternativa <strong>A</strong>.</p><p>R$ 165.000,00 (E) é o que falta para o valor total do imóvel, não para a entrada. R$ 65.000,00 (C) desconta os 85 mil de 150 mil, o restante do imóvel.</p>"},
27: {"materia": "Matemática", "assunto": "Probabilidade",
     "enunciado": (apoio("A Pesquisa Censitária da População em Situação de Rua da Cidade de São Paulo (PCPSR–SP), a partir de 2019, passou a reservar 30% de suas vagas de pesquisadores para pessoas em situação de rua.")
                   + url("https://tinyurl.com/2kcchfnp", "08.08.2026")
                   + p("Suponha que, em 2019, o número de pesquisadores que participaram da PCPSR–SP era 400 no total. Para o treinamento das equipes de pesquisa, foi organizado um grupo A composto por")
                   + "<ul><li>todos os pesquisadores que ocupavam as vagas reservadas; e</li><li>30 pesquisadores que não ocupavam essas vagas.</li></ul>"
                   + p("Se, entre os pesquisadores do grupo A, sortearmos um líder, qual é a probabilidade de ele ser proveniente de uma das vagas reservadas?")),
     "alternativas": {"A": frac(1, 30), "B": frac(3, 40), "C": frac(3, 10), "D": frac(3, 5), "E": frac(4, 5)},
     "explicacao": "<p>As vagas reservadas são 30% de 400 = 120. O grupo A tem 120 + 30 = 150 pessoas. A probabilidade é 120 ÷ 150 = <strong>4/5</strong>. Alternativa <strong>E</strong>.</p><p>3/10 (C) é a fração de vagas reservadas entre os 400, mas o sorteio é só no grupo A. 3/40 (B) e 1/30 (A) não correspondem a nenhuma razão do problema.</p>"},
28: {"materia": "Matemática", "assunto": "Notação científica",
     "explicacao": "<p>79 milhões = 79 000 000 = <strong>7,9 × 10<sup>7</sup></strong>. Alternativa <strong>D</strong>.</p><p>Um milhão é 10<sup>6</sup>, então 79 milhões = 79 × 10<sup>6</sup> = 7,9 × 10<sup>7</sup>. Contar errado as casas leva a 10<sup>6</sup> (C) ou 10<sup>8</sup> (E).</p>"},
29: {"materia": "Português", "assunto": "Interpretação de texto", "tags": ["canção"],
     "enunciado": MALOCA + p("No contexto da canção, o termo “maloca” representa"), "imagens": [MALOCA_IMG],
     "explicacao": "<p>Sem ter onde morar, o eu lírico e os amigos ocupam um casarão velho e ali constroem juntos a sua “maloca”, um abrigo improvisado. É <strong>uma solução coletiva para a falta de moradia</strong>. Alternativa <strong>B</strong>.</p><p>A maloca não preservava o palacete (A) e existia antes da demolição, não como consequência dela (C). Não era segura, pois foi derrubada (D). E não tem relação com as empresas do novo edifício (E).</p>"},
30: {"materia": "Português", "assunto": "Variação linguística", "tags": ["canção", "linguagem coloquial"],
     "enunciado": MALOCA + p("Após a leitura atenta, conclui-se corretamente que a letra da canção"), "imagens": [MALOCA_IMG],
     "explicacao": "<p>“Táuba”, “homis” e “peguemo” reproduzem o <strong>falar coloquial</strong>, popular. Alternativa <strong>C</strong>.</p><p>A história se passa na cidade, com edifício e rua (A). O eu lírico fala com um “moço”, que não morava com ele (B). “Eu, Mato Grosso e o Joca” são personagens, não uma voz coletiva com anseios (D). E “um dia” não reforça caráter ficcional: é uma forma comum de narrar (E).</p>"},
31: {"materia": "Português", "assunto": "Semântica", "tags": ["valores do “que”", "canção"],
     "enunciado": MALOCA + p("O termo destacado no texto"), "imagens": [MALOCA_IMG],
     "explicacao": "<p>Em “<strong>Que</strong> tristeza que eu sentia” (verso 15), o “que” é intensificador, com o sentido de “quanta”: “quanta tristeza eu sentia”. Alternativa <strong>D</strong>.</p><p>No verso 03, o “que” introduz o que o eu lírico quer contar, e não retoma “licença” (A). No verso 07, o “que” faz parte da expressão “foi aqui que” e não indica lugar por si; “aonde” se usa com verbos de movimento (B). No verso 12, o “que” liga a ação de derrubar ao que veio antes, não retoma “ferramentas” (C). E no verso 16 é pronome relativo (“a tábua que caía”), sem valor de tempo (E).</p>"},
32: {"materia": "Português", "assunto": "Texto literário", "tags": ["poema"],
     "enunciado": LAR + p("De acordo com o poema, o conceito de lar se relaciona"), "imagens": [LAR_IMG],
     "explicacao": "<p>O poema define lar por meio de afetos: a playlist feita pela pessoa amada, o colo, o abraço, “morar onde me faz bem”, a calmaria ao ouvir a voz de alguém. Lar é o <strong>acolhimento gerado por memórias e vivências afetivas</strong>. Alternativa <strong>E</strong>.</p><p>Não é um conjunto de objetos (A). A ansiedade aparece como algo que o lar ajuda a enfrentar (“empurra sem derrubar”), não como algo que o lar provoca (B). Não se trata de corresponder a expectativas (C). E os vínculos vão além da família e da infância (D).</p>"},
33: {"materia": "Português", "assunto": "Figuras de linguagem", "tags": ["personificação", "poema"],
     "enunciado": LAR + p("Em “é a calmaria que invade meu peito”, ocorre"), "imagens": [LAR_IMG],
     "explicacao": "<p>“Calmaria” é um sentimento, mas aparece praticando uma ação humana, a de <strong>invadir</strong>. É uma <strong>personificação</strong> (prosopopeia). Alternativa <strong>D</strong>.</p><p>“Invadir”, aqui, não indica agitação: a calmaria traz paz (A). “Peito” como lugar dos sentimentos não é catacrese (B). E não representa o relacionamento (C). A repetição de “m” em duas palavras não forma aliteração com efeito marcante (E).</p>"},
34: {"materia": "Português", "assunto": "Interpretação de texto",
     "enunciado": MORADIA + p("Segundo o texto, é correto afirmar que"),
     "explicacao": "<p>O texto diz que a moradia digna inclui saneamento, água potável e segurança, ligados à saúde, e que condições inadequadas levam a “absenteísmo escolar e baixo desempenho acadêmico”. A falta de moradia digna afeta <strong>saúde pública e educação</strong>. Alternativa <strong>B</strong>.</p><p>O texto fala em melhora substancial, não em mudanças mínimas (A). O descanso é ligado à moradia digna, não ao esforço pessoal (C). É a habitação segura que fortalece a confiança entre vizinhos, e não o contrário (D). E o texto não diz que mudar de casa traz resiliência (E).</p>"},
35: {"materia": "Português", "assunto": "Sinonímia", "tags": ["vocabulário"],
     "enunciado": MORADIA + p("Os termos em destaque podem ser substituídos, correta e respectivamente, por"),
     "explicacao": "<p>“Substancialmente” é “de modo considerável”: <strong>consideravelmente</strong>. “Propício” é <strong>favorável</strong>. “Absenteísmo” escolar é a <strong>falta</strong> às aulas. Alternativa <strong>B</strong>.</p><p>“Frequência” e “hábito” têm sentido oposto a absenteísmo (A e E). “Protetor” e “esperançoso” não equivalem a propício (C e D), e “evasão” é abandonar a escola, não faltar (D).</p>"},
36: {"materia": "Geografia", "assunto": "Migrações", "tags": ["refugiados", "identidade cultural"],
     "enunciado": (p("Leia o texto e analise a imagem.") + "[[fig:1]]" + "[[fig:2]]"
                   + url("https://tinyurl.com/yx7jsdtr", "19.08.2026", "Original colorido.")
                   + p("Tanto os versos do poema quanto a ilustração abordam o tema da migração. Contudo, nesta apresenta-se um viés diferente dos versos, pois, apesar do deslocamento, mantém-se um vínculo com o lar.",
                       "Uma forma de se manter esse vínculo, mesmo diante da migração forçada, é")),
     "imagens": [{"arquivo": "q36-1", "alt": "Trecho do poema “Casa”, de Warsan Shire, em nove versos. Diz que ninguém abandona a sua casa a não ser que ela seja a boca de um tubarão, que só se corre para a fronteira quando a cidade inteira corre também e que só se deixa a casa quando ela não deixa ficar. Fonte: &lt;https://tinyurl.com/4eyrpjdd&gt;, acesso em 25.08.2026, adaptado."},
                 {"arquivo": "q36-2", "alt": "Ilustração em tons de cinza: um homem de boné caminha curvado carregando nas costas uma casa inteira, de cuja base saem raízes. Ao fundo, outras pessoas caminham em fila com bagagens, num terreno árido e cheio de buracos."}],
     "explicacao": "<p>Na ilustração, o migrante leva a casa nas costas, com as raízes: mesmo longe, ele carrega a sua origem. Manter o vínculo é <strong>adaptar as práticas culturais ao novo lugar, preservando costumes e tradições</strong>. Alternativa <strong>C</strong>.</p><p>As outras alternativas falam em perder as raízes (A), evitar os costumes (B), abandonar a cultura (D) ou deixar de passá-la adiante (E), o contrário do que a imagem mostra.</p>"},
37: {"materia": "Física", "assunto": "Óptica geométrica", "tags": ["defeitos da visão", "lentes"],
     "explicacao": "<p>Quem enxerga bem de perto, mas mal de longe, tem <strong>miopia</strong>: a imagem se forma antes da retina. A correção é feita com <strong>lente divergente</strong>. Alternativa <strong>A</strong>.</p><p>O astigmatismo deixa a visão distorcida a qualquer distância (B). A hipermetropia é a dificuldade de ver de perto e se corrige com lente convergente (C). Daltonismo é na percepção das cores e não se corrige com óculos comuns (D). E a presbiopia, a “vista cansada”, atrapalha a visão de perto (E).</p>"},
38: {"materia": "Física", "assunto": "Transmissão de calor", "tags": ["isolamento térmico"],
     "enunciado": ADOBE + p("As propriedades térmicas das casas de adobe podem ser comparadas"),
     "explicacao": "<p>As paredes de adobe são <strong>isolantes</strong> e mantêm a temperatura interna estável. O iglu faz o mesmo: os blocos de neve compactada, com ar preso, dificultam as trocas de calor com o exterior. Alternativa <strong>C</strong>.</p><p>Paredes finas e vazadas (A), chapas metálicas (B), lona fina (D) e vidro que acumula calor (E) trocam calor com facilidade ou superaquecem o ambiente, o oposto do adobe.</p>"},
39: {"materia": "Física", "assunto": "Acústica", "tags": ["isolamento acústico"],
     "enunciado": ADOBE + p("De acordo com as características descritas no texto, as construções feitas de adobe possuem um interior mais silencioso porque"),
     "explicacao": "<p>O texto diz que “as paredes espessas e densas ajudam a bloquear ruídos externos”. O som é uma vibração mecânica, e <strong>paredes espessas e densas dificultam a sua passagem</strong>. Alternativa <strong>E</strong>.</p><p>A palha não converte som em luz (A), e as paredes não guardam o som para liberá-lo depois (B). O adobe não leva cimento (C). E não há reação química que destrua ondas sonoras (D).</p>"},
40: {"materia": "Física", "assunto": "Cinemática", "tags": ["velocidade constante"],
     "enunciado": enun(R, 40, quebras=["Um elevador parte", "Supondo que o elevador"], trocas=[("22<sup>o</sup> andar", "22º andar")]),
     "explicacao": "<p>Do térreo ao 22º andar são 22 × 3 = 66 m. A velocidade é 12 m ÷ 6 s = 2 m/s. O tempo é 66 ÷ 2 = <strong>33 segundos</strong>. Alternativa <strong>B</strong>.</p><p>11 s (A) é o tempo para subir só 22 m, como se cada andar tivesse 1 m. 66 s seria o resultado com velocidade de 1 m/s, que não aparece nas alternativas.</p>"},
41: {"materia": "Física", "assunto": "Eletrodinâmica", "tags": ["disjuntor", "corrente elétrica"],
     "explicacao": "<p>Com o chuveiro, a <em>air fryer</em> e o secador ligados ao mesmo tempo, a potência total aumenta e, com ela, a <strong>corrente elétrica</strong> (P = U · i). Quando a corrente passa do limite seguro, o disjuntor desarma para evitar o superaquecimento dos fios. Alternativa <strong>E</strong>.</p><p>O disjuntor desarma para evitar o curto-circuito e o aquecimento, não queima a fiação de propósito (A). Ele não controla gastos (B). A água não empurra a chave do disjuntor (C). E o desarme é por excesso de corrente, não por falta de energia (D).</p>"},
42: {"materia": "Física", "assunto": "Consumo de energia", "tags": ["kWh", "potência elétrica"],
     "enunciado": (p("O consumo de energia elétrica de qualquer equipamento depende da sua potência e do tempo em que ele permanece ligado.",
                     "Para calcular o consumo de energia em quilowatts-hora (kWh), utiliza-se a relação:")
                   + '<p class="apoio"><strong>Consumo de energia = Potência × Tempo</strong><br>em que a potência é medida em quilowatt (kW) e o tempo é medido em horas.</p>'
                   + p("Suponha que um chuveiro elétrico comum possui duas opções de regulagem de potência:")
                   + "<ul><li>Posição Inverno: 6 000 W (6 kW)</li><li>Posição Verão: 4 000 W (4 kW)</li></ul>"
                   + p("Considere que esse chuveiro seja utilizado em uma residência por 30 minutos ao dia ao longo de um mês (30 dias), e que a distribuidora de energia cobra R$ 1,00 por cada kWh consumido.",
                       "Ao longo de um mês, o chuveiro é utilizado na posição Inverno. No mês seguinte, o chuveiro é utilizado na posição Verão.",
                       "A mudança na posição, em que o chuveiro é utilizado, gera uma economia mensal na conta de luz de")),
     "explicacao": "<p>Em um mês, o chuveiro fica ligado 30 × 0,5 h = 15 h. No Inverno, consome 6 × 15 = 90 kWh; no Verão, 4 × 15 = 60 kWh. A economia é 30 kWh × R$ 1,00 = <strong>R$ 30,00</strong>. Alternativa <strong>A</strong>.</p><p>R$ 60,00 (B) e R$ 90,00 (C) são o gasto no Verão e no Inverno, não a diferença. Usar 30 minutos como se fossem 30 horas leva a valores muito maiores.</p>"},
43: {"materia": "Projeto de vida", "assunto": "Ética e cidadania", "tags": ["segurança digital", "tirinha"],
     "imagens": [{"arquivo": "q43", "alt": "Tirinha em três quadros. Um menino atende um telefone antigo, ao lado de um sapo. Do aparelho, alguém pergunta: “Nosso endereço completo?”. O menino responde: “Sei sim! Anote aí!”. No último quadro, ele diz: “É o terceiro planeta depois do Sol!”."}],
     "enunciado": enun(R, 43, figs={"p21-1": 1}),
     "explicacao": "<p>Proteger-se nas comunicações é <strong>preservar dados sensíveis</strong>, como rotina, endereço e localização em tempo real, sem expô-los a desconhecidos ou em redes abertas. Alternativa <strong>C</strong>.</p><p>Dados falsos em serviços oficiais prejudicam atendimentos (A). Isolar-se não é autocuidado equilibrado (B). Responder a qualquer pedido com dados exatos (D) e publicar o endereço e a localização (E) aumentam os riscos.</p>"},
44: {"materia": "História", "assunto": "Pré-História", "tags": ["Neolítico", "sedentarismo"],
     "enunciado": enun(R, 44, quebras=["Esse processo de modificações"]),
     "explicacao": "<p>Com a agricultura, os grupos passaram a cultivar e selecionar plantas e a guardar o excedente: a sedentarização trouxe <strong>adaptação agrícola das plantas e melhores condições de armazenamento</strong>. Alternativa <strong>B</strong>.</p><p>O período teve grandes avanços técnicos, como a pedra polida e a cerâmica (A). Os humanos passaram a intervir na natureza, não a depender do acaso (C). A vida em aldeias, perto de animais, aumentou as doenças (D). E as comunidades saíram das cavernas para aldeias (E).</p>"},
45: {"materia": "Geografia", "assunto": "Meio ambiente e sociedade", "tags": ["arquitetura bioclimática", "pau a pique"],
     "enunciado": PAU_A_PIQUE + p("Uma vantagem ecológica do resgate do método tradicional de construção citado no texto é o(a)"),
     "explicacao": "<p>O pau a pique usa barro, madeira, bambu e cipó, <strong>materiais naturais e renováveis</strong>, o que reduz o impacto ambiental em comparação com outras construções. Alternativa <strong>C</strong>.</p><p>A técnica não impede a erosão de matas ciliares (A). O barro precisa de manutenção, como o próprio texto mostra ao falar em rachaduras (B). Pegada de carbono alta é desvantagem (D). E o pau a pique não usa ferro fundido nem pedras brutas (E).</p>"},
46: {"materia": "Biologia", "assunto": "Doença de Chagas", "tags": ["barbeiro", "parasitoses"],
     "enunciado": PAU_A_PIQUE + p("Assinale a alternativa que associa corretamente uma patologia humana ao tipo de inseto hematófago que se abriga nas frestas das paredes dessas casas."),
     "explicacao": "<p>O <strong>barbeiro</strong> (<em>Triatoma</em>), inseto que se alimenta de sangue, esconde-se nas frestas das paredes de casas de pau a pique mal acabadas e transmite o protozoário da <strong>doença de Chagas</strong>. Alternativa <strong>D</strong>.</p><p>Dengue, malária e leishmaniose são de fato transmitidas por esses insetos, mas eles não se abrigam nas frestas das paredes de barro (A, B e E). E a mosca tsé-tsé transmite a doença do sono, na África, não a febre amarela (C).</p>"},
47: {"materia": "Geografia", "assunto": "Hidrografia", "tags": ["palafitas"],
     "enunciado": enun(R, 47, quebras=["Um dos principais motivos"]),
     "explicacao": "<p>Em áreas alagadas, de margens de rios e mangues, o solo é instável e não suporta fundações tradicionais. As estacas <strong>viabilizam a construção</strong> nesses terrenos. Alternativa <strong>C</strong>.</p><p>As palafitas não alteram o curso dos rios (A) nem eliminam o uso de energia (B). A exposição das estacas à água é uma desvantagem, não um motivo para construir (D). E despejar dejetos na água é um problema ambiental, não uma vantagem (E).</p>"},
48: {"materia": "Biologia", "assunto": "Fisiologia vegetal", "tags": ["transpiração", "qualidade do ar"],
     "enunciado": enun(R, 48, quebras=["A tendência, mencionada"]),
     "explicacao": "<p>As plantas perdem água pela <strong>transpiração</strong> e liberam umidade no ambiente, o que ajuda a aliviar problemas respiratórios em tempos secos. Alternativa <strong>D</strong>.</p><p>As plantas não eliminam totalmente poeira e ácaros (A). A fotossíntese não aquece o ambiente (B). As plantas não isolam “perfeitamente” o som (C). E elas liberam oxigênio, não substituem o oxigênio por nitrogênio (E).</p>"},
49: {"materia": "Biologia", "assunto": "Microbiologia", "tags": ["bactérias", "bioconcreto"],
     "explicacao": "<p>O texto diz que, quando a água entra pelas rachaduras, ela “ativa as bactérias”. Os esporos estão dormentes, e a <strong>umidade é o gatilho</strong> que retoma o metabolismo. Alternativa <strong>C</strong>.</p><p>As bactérias consomem o lactato de cálcio, não o oxigênio (A). Os esporos são de bactéria, não de fungo (B). A vantagem é aumentar a vida útil da estrutura, não reduzir o tempo de construção (D). E o bioconcreto não tem polímeros plásticos (E).</p>"},
50: {"materia": "Biologia", "assunto": "Saúde e saneamento", "tags": ["mofo", "habitabilidade"],
     "explicacao": "<p>Umidade e infiltrações favorecem o <strong>mofo</strong>, que causa alergias e problemas respiratórios. Reduzi-las melhora a habitabilidade da moradia. Alternativa <strong>D</strong>.</p><p>Automação por voz não elimina a fiação (A). Bactérias resistentes são um problema, não uma melhoria (B). Material importado não é condição de habitabilidade (C). E ambientes fechados e mal ventilados favorecem a transmissão de doenças respiratórias (E).</p>"},
}
completar(Q, R)
