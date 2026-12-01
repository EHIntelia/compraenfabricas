#!/usr/bin/env bash
# Resumen compacto de lo nuevo en el repo desde una fecha, para actualizar el panel.
# Uso: revisar-repo.sh "2026-12-01 18:00"   (UTC; sale del registro 'repo_sync' del panel)
# Imprime solo lo necesario para no gastar contexto: commits nuevos (sin merges),
# reportes de atención tocados (solo su tabla de totales) y ramas fuera de main.
set -u
SINCE="${1:?Falta la fecha desde la que revisar (UTC), p. ej. \"2026-12-01 18:00\"}"
cd "$(git rev-parse --show-toplevel)"
git fetch -q --prune origin 2>/dev/null || echo "(aviso: git fetch falló; uso lo que ya hay localmente)"

echo "## Ahora (UTC): $(date -u '+%Y-%m-%d %H:%M')"
echo
echo "## Commits nuevos desde $SINCE UTC (sin merges)"
git log --all --no-merges --since="$SINCE" --date=format:'%m-%d %H:%M' \
  --pretty='%ad · %s' -- . ':!*.png' ':!*.jpg' ':!*.webp' ':!*.mp4' ':!*.pdf' \
  | sort -u -k3 | sort | head -60 || true

echo
echo "## Reportes de atención nuevos o cambiados"
REFS=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -E '^origin/(main|claude/|ccr-)')
FILES=$(for r in $REFS; do git log "$r" --since="$SINCE" --name-only --pretty=format: -- 'atencion/*.md' 2>/dev/null; done | grep -E '^atencion/' | sort -u || true)
if [ -z "$FILES" ]; then echo "(ninguno)"; fi
for f in $FILES; do
  REF=$(for r in $REFS; do git cat-file -e "$r:$f" 2>/dev/null && echo "$r"; done | head -1)
  echo "### $f  ($REF)"
  # Título, primer párrafo y la primera tabla (los totales por canal)
  git show "$REF:$f" | awk 'NR<=4 && !/^\|/ {print; next} /^\|/ {print; t=1; next} t {exit}'
  echo
done

echo "## Ramas con trabajo fuera de main"
OUT=0
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -E '^origin/(claude/|ccr-)'); do
  n=$(git rev-list --count "origin/main..$b")
  if [ "$n" -gt 0 ]; then
    echo "- ${b#origin/}: $n commit(s) · $(git log -1 --format=%s "$b")"
    OUT=1
  fi
done
[ "$OUT" = 0 ] && echo "(ninguna: todo está en main)"
exit 0
