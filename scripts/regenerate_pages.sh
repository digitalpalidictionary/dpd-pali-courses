#!/usr/bin/env bash
# Regenerate vocab/abbrev pages from dpd-db.
# Writes sbs_class in the dpd-db database and commits docs/generated/ in this repo.
# DPD_DIR overrides the dpd-db folder (default: ../dpd-db, from the project root).

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." >/dev/null 2>&1 && pwd)"
cd "$PROJECT_ROOT"

echo "Regenerating vocab/abbrev pages from dpd-db..."
unset VIRTUAL_ENV
cd "${DPD_DIR:-../dpd-db}"

uv run python scripts/change_in_db/class_relation.py
uv run python scripts/export/vocab_abbrev_pali_course.py --output-dir "$PROJECT_ROOT/docs/generated"
