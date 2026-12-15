#!/bin/bash
# Começa uma prova da ETEC ou da FATEC: rascunho, texto.txt e a listagem do rascunho.
# Uso (de qualquer pasta): tools/extracao/trabalho/tools/iniciar.sh <id> <pág-inicial> <pág-final>
# Antes, ponha o PDF da prova em tools/extracao/trabalho/fontes/<id>-prova.pdf (essa pasta não vai para o repositório).
set -e
cd "$(dirname "$0")/.."; id=$1
rm -rf $id/rascunho; mkdir -p $id
python3 ../rascunho.py fontes/$id-prova.pdf $id/rascunho --paginas $2-$3 | tail -1
python3 - "$id" <<'PY'
import pymupdf, sys
id_=sys.argv[1]; d=pymupdf.open(f'fontes/{id_}-prova.pdf')
open(f'{id_}/texto.txt','w').write("\n".join(f"===== {i}\n"+p.get_text() for i,p in enumerate(d,1)))
PY
python3 tools/ver.py $id 1 99 > $id/ver.txt; wc -l $id/ver.txt
