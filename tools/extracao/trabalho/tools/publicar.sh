#!/bin/bash
# Fecha uma prova: tira o status "em breve"/"em preparação" da edição em data/edicoes.json. Uso: publicar.sh <id>
# (os PDFs oficiais não vão para o site: a abertura da prova aponta para o site oficial da banca)
set -e
id=$1; P="$(cd "$(dirname "$0")/../../../.." && pwd)"
python3 - "$id" "$P/data/edicoes.json" <<'PY'
import json, sys
p = sys.argv[2]
d = json.load(open(p))
for e in d["edicoes"]:
    if e["id"] == sys.argv[1]:
        e.pop("status", None); e.pop("motivo", None)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
PY
echo "publicada: $id"
