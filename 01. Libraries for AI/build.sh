#!/usr/bin/env bash
# Bien dich slide Beamer bang XeLaTeX (macOS / Linux).
# Cach dung:  ./build.sh          -> bien dich main.tex
#             ./build.sh ten.tex  -> bien dich file khac
set -euo pipefail

cd "$(dirname "$0")"
TEX_FILE="${1:-main.tex}"
BASE="${TEX_FILE%.tex}"

# Tim xelatex: uu tien PATH, sau do cac vi tri cai dat pho bien tren macOS.
if ! command -v xelatex >/dev/null 2>&1; then
  for d in /Library/TeX/texbin "$HOME/Library/TinyTeX/bin/universal-darwin"; do
    if [ -x "$d/xelatex" ]; then
      export PATH="$d:$PATH"
      break
    fi
  done
fi

if ! command -v xelatex >/dev/null 2>&1; then
  echo "Khong tim thay xelatex. Cai TeX Live/MacTeX roi chay lai." >&2
  exit 1
fi

echo "=== Dung: $(command -v xelatex)"

# Chay 2 lan de muc luc va thanh dieu huong cua Beamer dung.
for pass in 1 2; do
  echo "=== Lan bien dich thu $pass ==="
  if ! xelatex -interaction=nonstopmode -halt-on-error "$TEX_FILE" >/dev/null; then
    echo "=== Bien dich that bai. Loi trong $BASE.log: ===" >&2
    grep -E "^(!|l\.[0-9]+)" "$BASE.log" | head -20 >&2 || true
    exit 1
  fi
done

echo "=== Thanh cong: $BASE.pdf ==="

# Mo file PDF (dat BUILD_NO_OPEN=1 neu chi muon bien dich, khong mo).
if [ "${BUILD_NO_OPEN:-0}" != "1" ] && [ "$(uname)" = "Darwin" ]; then
  open "$BASE.pdf"
fi
