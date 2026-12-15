# Ajudantes para as provas aplicadas pela banca IDECAN (Vestibulinho ETEC 2º sem. 2025 e Vestibular FATEC 1º sem. 2025).
# O rascunho dessas provas sai com SEM_FIGURAS=1 NUM_PONTO=1 (ver ../../rascunho.py): o texto vem inteiro, mas com
# cabeçalho de página no meio, linhas que viraram parágrafos e o "(A)" ainda em negrito nas alternativas.
import re

CABECALHOS = [
    r"<strong>ESCOLA TÉCNICA ESTADUAL – ETEC</strong>\s*<strong>VESTIBULINHO – 2º SEMESTRE/2025</strong>",
    r"<strong>FATEC – FACULDADE DE TECNOLOGIA</strong>",
]
MATERIAS = ["Linguagens – Português", "Matemática", "MATEMÁTICA", "LÍNGUA PORTUGUESA", "HISTÓRIA", "GEOGRAFIA", "FÍSICA",
            "QUÍMICA", "BIOLOGIA", "INGLÊS", "MULTIDISCIPLINAR", "RACIOCÍNIO LÓGICO", "Ciências Humanas – Geografia",
            "Ciências Humanas – História", "Ciências da Natureza"]
FIM = (".", "!", "?", ":", ";", "”", '"', "…", ")", "»")


def texto(h):
    return re.sub(r"<[^>]+>", "", h).strip()


def ligaduras(h):
    h = re.sub(r"\bfi m\b", "fim", h)
    # "refl exão", "fi xação", "Tefl on": a ligadura fi/fl do PDF vira "fi "/"fl " com espaço falso
    return re.sub(r"(?<=[A-Za-zÀ-ú])(f[il]) (?=[a-zà-ú])|(?<![A-Za-zÀ-ú])(F?f[il]) (?=[a-zà-ú]{2})",
                  lambda m: (m.group(1) or m.group(2)), h)


def limpo(R, n, apoio=True):
    """Enunciado do rascunho sem cabeçalhos, com parágrafos refeitos, créditos em <p class="fonte"> e o texto de apoio
    (o que vem antes do último crédito) em <p class="apoio">."""
    h = R[n]["enunciado"]
    for c in CABECALHOS: h = re.sub(r"\s*" + c + r"\s*", " ", h)
    h = h.replace("<strong></strong>", "").replace("<strong> </strong>", " ").replace("­", "­")
    pars = re.findall(r"<p(?: class=\"[^\"]*\")?>(.*?)</p>", h, flags=re.S)
    pars = [p.strip() for p in pars]
    pars = [p for p in pars if texto(p) and texto(p) not in ("•",) and texto(p) not in MATERIAS]
    # junta linhas que viraram parágrafos
    junto = []
    for p in pars:
        if junto:
            ant = junto[-1]; ta = texto(ant)
            titulo = re.fullmatch(r"\s*<strong>.*</strong>\s*", ant, flags=re.S) is not None
            if ta.endswith("­"):
                junto[-1] = re.sub("­\\s*$", "", ant) + p; continue
            if texto(p).startswith("Acesso em") or (not titulo and not ta.endswith(FIM) and not ta.startswith(("Disponível", "Fonte", "Source"))):
                junto[-1] = ant + " " + p; continue
        junto.append(p)
    pars = []
    for p in junto:   # "(Fonte: ...)" no fim do texto vira crédito
        m = re.match(r"(.*?)\s*(\((?:Fonte|Adaptado|Texto adaptado)[^()]*(?:\([^()]*\)[^()]*)*\)\.?)\s*$", p, flags=re.S)
        if m and m.group(1): pars += [m.group(1), m.group(2)]
        else: pars.append(p)
    eh_fonte = [bool(re.match(r"(Disponível em|Fonte|Source|\(Fonte|\(Adaptado|\(Texto adaptado|Revista )", texto(p))) for p in pars]
    ult = max([i for i, f in enumerate(eh_fonte) if f], default=-1)
    saida = []
    for i, p in enumerate(pars):
        p = re.sub(r"(\w)- (\w)", r"\1-\2", ligaduras(re.sub(r"\s{2,}", " ", p))).strip()
        if eh_fonte[i]: saida.append(f'<p class="fonte">{p}</p>')
        elif re.fullmatch(r"<strong>\s*((?:Leia|Observe|Analise)[^<]*?)\s*</strong>", p): saida.append(f"<p><strong>{texto(p)}</strong></p>")
        elif texto(p).startswith(("Leia", "Observe", "Analise")) and len(texto(p)) < 120: saida.append(f"<p>{p}</p>")
        elif apoio and i < ult: saida.append(f'<p class="apoio">{p}</p>')
        else: saida.append(f"<p>{p}</p>")
    return "".join(saida)


def alts(R, n):
    out = {}
    for k, v in R[n]["alternativas"].items():
        v = re.sub(r"^\s*<strong>\s*\(\s*[A-E]\s*\)\s*</strong>\s*", "", v)
        v = re.sub(r"^\s*<strong>\s*\(\s*[A-E]\s*\)\s*", "<strong>", v)
        for c in CABECALHOS: v = re.sub(r"\s*" + c + r"\s*", "", v)
        out[k] = re.sub(r"(\w)- (\w)", r"\1-\2", ligaduras(re.sub(r"\s{2,}", " ", v))).strip()   # "latino- americanos"
    return out


def p(*ps, classe=None):
    abre = f'<p class="{classe}">' if classe else "<p>"
    return "".join(abre + x + "</p>" for x in ps)
