#!/usr/bin/env bash
# Commita e envia os arquivos dos relatórios da Verdes Plantas (diário, pendências, semanal, gerência,
# comunicações e o kit). Uso: bash ferramentas/tpr-tr/publicar.sh "<mensagem do commit>" <arquivo ou glob> [...]
# Envia para a branch atual e para main. Só aceita caminhos dentro de relatorios/, comunicacoes/ e ferramentas/tpr-tr/.
set -euo pipefail
cd "$(dirname "$0")/../.."
MSG="${1:?mensagem do commit}"; shift
[ "$#" -gt 0 ] || { echo "informe os arquivos"; exit 2; }
for p in "$@"; do
  case "$p" in
    *..*) echo "caminho inválido: $p"; exit 2 ;;
    relatorios/*|comunicacoes/*|ferramentas/tpr-tr/*) ;;
    *) echo "caminho fora do escopo: $p"; exit 2 ;;
  esac
done
git add -- "$@"
if git diff --cached --quiet; then echo "nada para commitar"; exit 0; fi
git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01BqCRXRNQsQ2FY99t96cJa1"
B=$(git branch --show-current)
git pull -q --rebase origin "$B"
for i in 1 2 3 4; do git push -q origin "$B" && break || sleep $((2**i)); done
if [ "$B" != main ]; then for i in 1 2 3 4; do git push -q origin HEAD:main && break || sleep $((2**i)); done; fi
git log --oneline -1
