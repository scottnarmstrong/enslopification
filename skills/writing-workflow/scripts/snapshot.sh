#!/usr/bin/env bash
# snapshot.sh: copy a source directory, the assembled TeX and the PDF into <dest>/<date>-<name>/ with a SHA-256
# manifest, before an integration (L51). Refuses to overwrite an existing snapshot.
#
# Usage: snapshot.sh [-h] [-d DEST] [-D DATE] NAME SRC_DIR ASSEMBLED.tex MAIN.pdf
#   DEST   default $ENSLOP_SNAPSHOT_DIR; DATE default today (UTC, YYYY-MM-DD)
# Result: DEST/DATE-NAME/src/ (copy of SRC_DIR), DEST/DATE-NAME/<TeX name>, DEST/DATE-NAME/<PDF name>,
#         DEST/DATE-NAME/MANIFEST.sha256 (verify with: cd DEST/DATE-NAME && sha256sum -c MANIFEST.sha256).
# Assumes: GNU coreutils (cp, sha256sum). Does not check that the PDF was built from the TeX; compile first.
# Exit status: 0 snapshot written; 1 the snapshot exists or a copy failed; 2 usage error.
# Example: ENSLOP_SNAPSHOT_DIR=../snapshots snapshot.sh before-s07 drafts build/assembled.tex build/main.pdf
set -euo pipefail

usage() { sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; }
dest="${ENSLOP_SNAPSHOT_DIR:-}"
date_s="$(date -u +%F)"
while getopts "hd:D:" opt; do
  case "$opt" in
    h) usage; exit 0 ;;
    d) dest="$OPTARG" ;;
    D) date_s="$OPTARG" ;;
    *) usage >&2; exit 2 ;;
  esac
done
shift $((OPTIND - 1))
[[ $# -eq 4 ]] || { usage >&2; exit 2; }
name="$1"; src="$2"; tex="$3"; pdf="$4"
[[ -n "$dest" ]] || { echo "snapshot: no destination: give -d DEST or set ENSLOP_SNAPSHOT_DIR" >&2; exit 2; }
[[ "$name" =~ ^[A-Za-z0-9._-]+$ ]] || { echo "snapshot: NAME may use letters, digits, . _ - only" >&2; exit 2; }
[[ -d "$src" ]] || { echo "snapshot: not a directory: $src" >&2; exit 2; }
[[ -f "$tex" ]] || { echo "snapshot: no such file: $tex" >&2; exit 2; }
[[ -f "$pdf" ]] || { echo "snapshot: no such file: $pdf" >&2; exit 2; }

dir="$dest/$date_s-$name"
if [[ -e "$dir" ]]; then
  echo "snapshot: refusing to overwrite $dir (choose another NAME or DATE)" >&2
  exit 1
fi
mkdir -p "$dest"
mkdir "$dir"
mkdir "$dir/src"
cp -a "$src"/. "$dir/src/"
cp -a "$tex" "$dir/"
cp -a "$pdf" "$dir/"
( cd "$dir" && find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 sha256sum > MANIFEST.sha256 )
echo "snapshot: $dir ($(wc -l < "$dir/MANIFEST.sha256") files hashed)"
