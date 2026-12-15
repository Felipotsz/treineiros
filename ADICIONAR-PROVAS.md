# Como adicionar uma prova nova ao Treineiros

Este guia serve para uma pessoa ou para uma inteligência artificial. Ele cobre as provas da **ETEC** (Vestibulinho), da **FATEC** (Vestibular Fatec) e do **Enem**. Siga os passos na ordem: cada passo deixa um arquivo que dá para conferir antes de seguir.

> Resumo em uma linha: PDF da prova → rascunho automático → gabarito oficial → recorte das figuras → `ajustes.py` (a conferência humana, com explicações) → `montar.py` → `validar.py --indexar` → teste no navegador.

---

## 0. O que você precisa

- Python 3.10 ou mais novo, com `pip install pymupdf pillow`.
- Node.js com Playwright e o Chromium (só para o teste de navegador: `npm i playwright && npx playwright install chromium`).
- O **PDF da prova** e o **PDF do gabarito oficial**, baixados do site oficial:
  - ETEC: https://www.vestibulinhoetec.com.br/ (o gabarito sai alguns dias depois da prova);
  - FATEC: https://www.vestibularfatec.com.br/;
  - Enem: https://www.gov.br/inep/ (provas e gabaritos; no Enem, use o caderno **azul**, ou outra cor se for a única que você tiver, e avise na abertura da prova).

Os PDFs **não vão para o site nem para o repositório**. Eles ficam em `tools/extracao/trabalho/fontes/`, que está no `.gitignore`. Depois de publicar, podem ser apagados.

### Onde fica cada coisa

| Pasta ou arquivo | O que é |
|---|---|
| `data/provas/<id>.json` | A prova pronta, que o site lê. **Nunca edite à mão**: ela é gerada pelo `montar.py`. |
| `data/provas.json` | A lista de provas (gerada pelo `validar.py --indexar`). |
| `data/edicoes.json` | Todas as edições, inclusive as sem prova no site ("em breve", "sem prova"). |
| `data/assuntos.json` | A lista oficial de assuntos por matéria. Reaproveite os nomes que já existem. |
| `assets/img/<id>/` | As figuras da prova, em `.webp` (copiadas pelo `montar.py`). |
| `tools/extracao/rascunho.py`, `montar.py`, `recortar.py`, `grade.py` | As ferramentas da extração (ETEC e FATEC). |
| `tools/extracao/trabalho/` | A **área de trabalho**: um diretório por prova com `ajustes.py` e `recortes.json`, o `gabaritos.json` de todas as provas e as ferramentas auxiliares em `trabalho/tools/` (`aj.py`, `enem_aj.py`, `enem_rascunho.py`, `gab_enem.py`, `conferir.py`, `ver.py`, `iniciar.sh`, `publicar.sh`, `salvar.sh`). |
| `tools/extracao/trabalho/PROGRESSO.md` | O diário da extração: o que já foi feito em cada prova e as lições aprendidas. Leia antes de começar e acrescente uma linha ao terminar. |

### Como se chama cada prova (o `id`)

- ETEC: `etec-AAAA-Nsem`, ex.: `etec-2027-1sem` (o ano é o do **semestre de ingresso**, não o da data da prova; a prova do 1º semestre de 2027 foi em dezembro de 2026).
- FATEC: `fatec-AAAA-Nsem`.
- Enem: uma prova por área, `enem-AAAA-humanas`, `enem-AAAA-natureza`, `enem-AAAA-matematica`, `enem-AAAA-linguagens-ingles` e `enem-AAAA-linguagens-espanhol` (de 2010 em diante). Antes de 2009 era uma prova só: `enem-AAAA`.

---

## 1. ETEC e FATEC

### 1.1 Rascunho automático

Ponha os PDFs em `tools/extracao/trabalho/fontes/<id>-prova.pdf` e `<id>-gabarito.pdf`. Depois:

```bash
tools/extracao/trabalho/tools/iniciar.sh <id> <pág-inicial> <pág-final>
# ex.: tools/extracao/trabalho/tools/iniciar.sh etec-2027-1sem 2 23
```

As páginas inicial e final são as que têm questões (a capa e a folha de respostas ficam de fora). O script gera, em `trabalho/<id>/`:
- `rascunho/rascunho.json` (texto de cada questão, com negrito, itálico, sobrescrito e subscrito);
- `rascunho/pag/` (as páginas em imagem) e `rascunho/fig/` (um recorte automático das figuras, só como ponto de partida);
- `texto.txt` (o texto bruto de cada página, usado pela função `trecho()`);
- `ver.txt` (o rascunho legível, questão por questão).

**Não confie no rascunho.** Ele erra em fórmulas montadas, rótulos dentro de figuras, poemas, tabelas, textos em duas colunas e caixas de texto que estão como imagem. Às vezes ele embaralha a ordem de questões numa página: confira cada questão com a imagem da página.

Se a prova tiver um rótulo solto (como "Questão 00", um erro de diagramação), apague a entrada do `rascunho.json`.

**Provas em outro formato** (por exemplo, as aplicadas pela banca IDECAN em 2025: questões numeradas "1.", "2." em vez de "Questão 01", linhas divisórias e coluna de rascunho):

```bash
SEM_FIGURAS=1 NUM_PONTO=1 tools/extracao/trabalho/tools/iniciar.sh <id> <pág-inicial> <pág-final>
```

`NUM_PONTO=1` reconhece o número com ponto (só o próximo número esperado, para não confundir com itens de lista); `SEM_FIGURAS=1` desliga a detecção automática de figuras, que nessas provas engole a página inteira (as figuras são recortadas à mão). Para limpar o rascunho no `ajustes.py`, use `limpo(R, n)` e `alts(R, n)` de `trabalho/tools/idecan.py` (modelos: `etec-2025-2sem` e `fatec-2025-1sem`).

### 1.2 Gabarito oficial

O gabarito vem **só** do PDF oficial. Acrescente a prova ao `tools/extracao/trabalho/gabaritos.json`, no formato:

```json
"etec-2027-1sem": {
  "1": {"g": "E", "comp": "C2", "disc": null},
  "2": {"g": "D", "comp": "C2", "disc": null}
}
```

- `g` é a letra, ou `"ANULADA"`.
- `comp` é o critério de desempate da ETEC (C1 a C5), ou `null`. `disc` é a disciplina, quando o gabarito traz.
- Linhas com "ANULADA" ou "Retificada" pedem atenção: confira o gabarito retificado, se houver.
- Atenção: `trabalho/tools/gabaritos.py` refaz o arquivo inteiro a partir dos textos e apaga as correções feitas à mão. Prefira acrescentar só a prova nova, à mão ou com um script pequeno.

### 1.3 Recorte das figuras

1. Descubra as coordenadas (em pontos do PDF) de cada figura. Duas formas:
   - `python3 tools/extracao/grade.py PROVA.pdf trabalho/<id>/grade 4 7 11` gera as páginas com uma grade;
   - ou liste as imagens e os desenhos da página com o PyMuPDF (`page.get_images`, `page.get_image_rects`, `page.get_drawings`).
2. Escreva `trabalho/<id>/recortes.json`: `{"q06": [página, x0, y0, x1, y1], "apresentacao": [2, 33, 27, 553, 150]}`.
3. Rode `python3 tools/extracao/recortar.py <PDF> trabalho/<id>/recortes.json trabalho/<id>/img`.
4. **Olhe cada recorte** (uma montagem com todos ajuda) e procure rótulos, números de eixo ou bordas cortados. Ajuste e recorte de novo.

Regras das figuras:
- Tabelas simples viram `<table>` em HTML (use `tabela()` de `aj.py`), não imagem.
- **Letras de música e poemas protegidos por direito autoral nunca são transcritos**: ficam como imagem recortada do caderno, com uma descrição que conta do que se trata sem reproduzir os versos. Poemas em domínio público (autor morto há mais de 70 anos) podem ser transcritos.
- Alternativas que são figuras (gráficos, estruturas): uma imagem por alternativa (`q25a` … `q25e`) e, nas alternativas, os marcadores `[[fig:N]]`.
- Ilustração de abertura da prova: recorte chamado `apresentacao` e listado em `EXTRAS` (veja abaixo).

### 1.4 O arquivo `ajustes.py` (a parte que exige cuidado)

Crie `trabalho/<id>/ajustes.py`. O melhor modelo é o da prova mais recente da mesma banca (por exemplo, `trabalho/etec-2027-1sem/ajustes.py`). Estrutura:

```python
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from aj import A, carregar, enun, tabela, colunas, completar, trecho

ID = "etec-2027-1sem"
META = {
    "id": ID, "banca": "ETEC", "ano": 2027, "semestre": 1,
    "titulo": "Vestibulinho ETEC, 1º semestre de 2027",
    "fonte": "Centro Paula Souza",
    "dataExame": "2026-12-06",          # data em que a prova foi aplicada (AAAA-MM-DD)
    "duracaoMinutos": 240,              # duração oficial da parte objetiva (ETEC: 240; FATEC: 300, ver as anteriores)
    "tema": "Casa e moradia",           # opcional
    "apresentacao": "<p>…</p>",         # opcional: texto de abertura da prova
}
EXTRAS = {"apresentacao": "descrição da ilustração de abertura"}   # opcional
R = carregar(ID)                         # o rascunho

Q = {
  1: {"materia": "História", "assunto": "Brasil Colônia", "tags": ["escravidão"],
      "enunciado": enun(R, 1, quebras=["Sobre essa diferença"]),     # opcional
      "imagens": [{"arquivo": "q01", "alt": "descrição para leitor de tela"}],
      "alternativas": {"A": "…"},                                      # opcional: corrige alternativas
      "explicacao": "<p>… Alternativa <strong>E</strong>.</p><p>Por que as outras estão erradas…</p>"},
  # …
}
completar(Q, R)                          # questões sem enunciado próprio usam o do rascunho
```

Ajudantes de `aj.py`:
- `enun(R, n, quebras=[...], trocas=[(velho, novo)], figs={"p07-1": 1})`: parte do enunciado do rascunho, abre parágrafos antes das frases de `quebras`, faz trocas exatas (dá erro se o trecho não existir) e troca os marcadores do rascunho (`[[FIG:p07-1]]`) pelos da questão (`[[fig:1]]`).
- `trecho(ID, pág, início, fim, [inícios de parágrafo])`: copia um texto longo do `texto.txt` sem redigitar.
- `tabela(cabeçalho, linhas)` e `colunas(rótulos, linhas)`.
- `"apoio_de": (32, P32)`: usa o texto de apoio da questão 32 sem a pergunta dela. O segundo item é a **pergunta** da questão 32, não o texto de apoio.

Classes de parágrafo usadas no enunciado: `<p class="apoio">` (texto de apoio, em caixa), `<p class="fonte">` (crédito, em letra pequena), `<p class="chamada">` ("Leia o texto para responder às questões…"). Listas com `<ul><li>`. Fórmulas em LaTeX: `\\(\\dfrac{4}{5}\\)` no texto, `\\[ … \\]` em destaque (o KaTeX desenha).

Regras de conteúdo:
1. **Transcrição fiel**: sem resumir, corrigir ou reordenar, inclusive erros do original.
2. **Matéria e assunto**: matérias usadas na ETEC e na FATEC: Português, Matemática, História, Geografia, Física, Química, Biologia, Inglês (FATEC) e Projeto de vida (questões de cidadania e projeto de vida). O assunto vem de `data/assuntos.json`; só crie um assunto novo se nenhum servir.
3. **Descrição das figuras** (`alt`): diga o que a figura mostra e os dados de que a questão precisa (valores de gráfico, rótulos, medidas). Quem usa leitor de tela precisa conseguir resolver a questão.
4. **Explicação**: em português claro, para um estudante de 14 a 18 anos. Diga por que a certa está certa (com a conta, quando houver) e por que **cada** errada está errada. Termine o primeiro parágrafo com `Alternativa <strong>X</strong>.` exatamente assim: o `conferir.py` usa essa frase para checar se a explicação bate com o gabarito.
5. **Anulada**: `"anulacao": {"fonte": "oficial" ou "analise", "motivo": "…"}`. Se a banca não publicou o motivo, procure na web (cursinhos costumam explicar); se nada aparecer, escreva a análise e use `"fonte": "analise"`.
6. **Retificada**: `"retificada": True` quando o gabarito oficial foi corrigido depois.
7. `explicacaoRevisada` sai sempre `false`. Só uma pessoa, conferindo em `revisar.html`, marca como revisada.

Arquivos grandes: escreva o `ajustes.py` em partes, conferindo cada bloco de questões.

### 1.5 Montar, conferir, validar

> **Cuidado com provas antigas**: depois que uma prova passou pela revisão humana (`revisar.html` + `tools/aplicar_revisao.py`), as correções ficam só em `data/provas/<id>.json`. Rodar o `montar.py` de novo numa prova antiga **apaga as revisões** e volta `explicacaoRevisada` para false. O `montar.py` é para provas novas.


Na raiz do projeto:

```bash
T=tools/extracao/trabalho
python3 tools/extracao/montar.py $T/<id>/ajustes.py $T/<id>/rascunho/rascunho.json $T/gabaritos.json $T/<id>/img
python3 $T/tools/conferir.py <id>          # gabarito × explicação, figuras, marcadores, alt curto, artefatos
python3 tools/validar.py                   # confere o JSON e lista assuntos novos
python3 tools/validar.py --aceitar-assuntos --indexar
```

- O `montar.py` avisa sobre marcador de figura esquecido, questão sem explicação ou sem matéria e anulada sem justificativa. Corrija até não sobrar nenhum "PROBLEMA".
- O `conferir.py` precisa terminar sem nenhuma linha com ⚠.
- O `--indexar` reescreve `data/provas.json`, os índices de busca (`data/indice-questoes.json`, `data/busca/`), as páginas estáticas de cada questão (`q/<id>/<n>.html`), o `sitemap.xml` e a lista de arquivos do `sw.js`.

### 1.6 Edição, textos do site e teste

1. Em `data/edicoes.json`, inclua a edição (ou tire o `status` "em-breve" dela com `trabalho/tools/publicar.sh <id>`).
2. Atualize os números que aparecem nos textos: na página inicial (`index.html`: "N questões oficiais", "N provas, de 1998 a AAAA"), na ficha da página Sobre (`sobre.html`) e, se mudar o intervalo de anos, em `provas.html`. Procure com `grep -rn "6.320\|131 provas" --include=*.html .` (use os números atuais).
3. Em `js/config.js`, `proximasProvas`: troque a prova que já aconteceu pela próxima (com `data: ""` enquanto o edital não sair).
4. Teste no navegador (na raiz do projeto):
   ```bash
   python3 -m http.server 8123 &
   SO=<id> node tools/testar_navegador.js http://localhost:8123/
   ```
   `SO=<id>` limita a etapa que passa por todas as questões só à prova nova (a suíte inteira leva muitos minutos). O teste precisa terminar com **"Tudo certo."**. Ele confere rolagem lateral no celular, figuras que não carregam e fórmulas não desenhadas.
5. Abra algumas questões no celular (ou no modo de celular do navegador) e olhe as figuras.
6. Acrescente uma linha em `tools/extracao/trabalho/PROGRESSO.md` contando o que a prova teve de especial.

---

## 2. Enem

O Enem tem um fluxo parecido, com ferramentas próprias, porque o caderno tem duas colunas e cinco provas por ano.

1. PDFs em `tools/extracao/trabalho/fontes/` com estes nomes: `enem-AAAA-dia1-azul-prova.pdf`, `enem-AAAA-dia1-azul-gabarito.pdf`, `enem-AAAA-dia2-azul-prova.pdf`, `enem-AAAA-dia2-azul-gabarito.pdf` (troque `azul` pela cor que tiver).
2. Gabaritos: dentro de `tools/extracao/trabalho/`, rode `python3 tools/gab_enem.py AAAA` (para um 2º dia de outra cor: `COR2=amarelo python3 tools/gab_enem.py AAAA`). Ele grava as cinco provas em `gabaritos.json`, com Inglês e Espanhol separados (questões 1 a 5 de cada).
3. Rascunho de cada dia: `ESPACOS=1 python3 tools/enem_rascunho.py enem-AAAA-dia1-azul <pág-ini> <pág-fim>` gera `trabalho/enem-AAAA-dia1-azul/enem.json` (parágrafos, alternativas e posição das figuras). O `ESPACOS=1` tira os espaços falsos de kerning de alguns PDFs recentes.
4. Uma pasta e um `ajustes.py` por área. Use como modelo as provas de 2026: `trabalho/enem-2026-natureza/ajustes.py` (com a função `X(n, matéria, assunto, explicação, imagens, tags, enun, trocas, alts)`), `enem-2026-humanas`, `enem-2026-matematica`. As questões vão de 1 a 45 em cada área, e o número do caderno fica em `numeroOriginal` (ex.: a questão 136 do caderno é a 1 de Matemática).
5. Linguagens: o conteúdo comum fica em `trabalho/enem_AAAA_linguagens_comum.py`, e as pastas `enem-AAAA-linguagens-ingles` e `enem-AAAA-linguagens-espanhol` só chamam `C.montar("ingles")` ou `C.montar("espanhol")`. No site, as duas versões aparecem como uma só entrada, "Linguagens", e a pessoa escolhe a língua (ou as duas) na abertura do simulado (`js/linguas.js`). Isso só funciona se **as questões 1 a 5 forem as de língua estrangeira** e as 40 comuns forem idênticas nas duas versões.
6. `META` do Enem: `"area"` (ex.: `"Ciências da Natureza"`, `"Linguagens (Inglês)"`), `"caderno"` (a cor), `"dia"` (1 ou 2), `"duracaoMinutos"` (o tempo do dia dividido proporcionalmente; nas provas recentes, 150 por área no 1º dia e 150 no 2º). Nas questões, `"area"` é a área do Inep e `"materia"` é a disciplina (ex.: área Ciências da Natureza, matéria Química).
7. Redação do Enem: o tema do ano vai em `data/redacao.json` (não faz parte das provas objetivas).
8. Montar, conferir, validar e testar como na ETEC (passo 1.5 e 1.6), com `SO=enem-AAAA-natureza` etc.

---

## 3. Checklist final (copie e marque)

- [ ] PDFs em `trabalho/fontes/` (não vão para o repositório).
- [ ] Gabarito oficial no `gabaritos.json`, anuladas e retificadas conferidas.
- [ ] Todas as figuras recortadas e conferidas, com `alt` descritivo.
- [ ] Nenhuma letra de música ou poema protegido transcrito.
- [ ] Cada questão com matéria, assunto (de `data/assuntos.json`) e explicação que termina o 1º parágrafo com "Alternativa **X**".
- [ ] `montar.py` sem PROBLEMA; `conferir.py` sem ⚠; `validar.py --aceitar-assuntos --indexar` com 0 erro.
- [ ] Edição em `data/edicoes.json`; números da página inicial, da Sobre e de `provas.html` atualizados; `proximasProvas` em `js/config.js`.
- [ ] `SO=<id> node tools/testar_navegador.js` termina com "Tudo certo.".
- [ ] Linha nova em `trabalho/PROGRESSO.md`.

---

## 4. Instrução pronta para uma IA

Cole isto numa conversa com uma IA que tenha acesso a um terminal e ao repositório, junto com os dois PDFs:

```
Você vai adicionar uma prova nova ao Treineiros, um site estático de simulados (HTML, CSS e JavaScript puro).
Antes de tudo, leia ADICIONAR-PROVAS.md, CONTEXTO.md e tools/extracao/trabalho/PROGRESSO.md, e abra o
ajustes.py da prova mais recente da mesma banca como modelo. Siga o guia passo a passo, sem pular a conferência
das figuras. Regras que não podem ser quebradas:
- o gabarito vem só do PDF oficial;
- transcrição fiel, sem resumir nem corrigir o texto da prova;
- letras de música e poemas protegidos ficam como imagem, com descrição sem transcrever os versos;
- toda figura tem descrição para leitor de tela com os dados necessários para resolver a questão;
- toda explicação diz por que a certa está certa e por que cada errada está errada, e o 1º parágrafo termina com
  "Alternativa <strong>X</strong>.";
- explicacaoRevisada fica false: quem revisa é uma pessoa;
- nada de editar data/provas/<id>.json à mão: tudo passa pelo ajustes.py e pelo montar.py.
No fim, rode conferir.py, validar.py --aceitar-assuntos --indexar e o teste de navegador com SO=<id>, atualize os
números dos textos do site e o PROGRESSO.md, e me diga o que ficou para uma pessoa conferir.
Prova: <banca, ano, semestre ou dia>. Arquivos: <nomes dos PDFs>.
```
