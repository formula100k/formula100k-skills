#!/bin/bash
# Mac, si la compu no tiene Node: lo trae de nodejs.org a ~/.f100k/node (sin contraseña) y sigue con el instalador.
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"; N="$HOME/.f100k/node"
if command -v node >/dev/null && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 18 ]; then exec node "$AQUI/estilos.mjs" instalar; fi
if [ ! -x "$N/bin/node" ]; then
  A=x64; [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = 1 ] && A=arm64
  U=https://nodejs.org/dist/latest-v24.x; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
  curl -fsSL "$U/SHASUMS256.txt" -o "$T/sumas"; F="$(grep -oE "node-v[0-9.]+-darwin-$A\.tar\.gz" "$T/sumas" | head -1)"
  echo "Descargando Node…"; curl -fsSL "$U/$F" -o "$T/$F"; (cd "$T" && grep " $F\$" sumas | shasum -a 256 -c - >/dev/null)
  mkdir -p "$N"; tar -xzf "$T/$F" -C "$N" --strip-components 1
fi
echo "NODE $N/bin/node"; exec "$N/bin/node" "$AQUI/estilos.mjs" instalar
