#!/bin/bash
# Gera um zip do site para entregar ou guardar (sem .git, sem PDFs e sem os arquivos de trabalho que saem do PDF).
# Uso: salvar.sh <nome>   → cria ../<nome>-site.zip ao lado da pasta do projeto
set -e
P="$(cd "$(dirname "$0")/../../../.." && pwd)"; cd "$P/.."
rm -f "$1-site.zip"
zip -qr "$1-site.zip" "$(basename "$P")" -x '*/.git/*' '*/__pycache__/*' '*/node_modules/*' '*/trabalho/fontes/*' '*/trabalho/*/rascunho/*' '*/trabalho/*/img/*' '*/trabalho/*/texto.txt' '*/trabalho/*/prova.pdf'
ls -la "$PWD/$1-site.zip"
