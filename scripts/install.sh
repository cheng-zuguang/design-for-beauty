#!/usr/bin/env bash

set -euo pipefail

SKILL_NAME="design-for-beauty"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"

TARGET="all"
MODE="symlink"
FORCE=0

usage() {
  cat <<'EOF'
Install the design-for-beauty skill for Codex, Claude, or both.

Usage:
  ./scripts/install.sh [--target all|codex|claude] [--mode symlink|copy] [--force]

Examples:
  ./scripts/install.sh --target all
  ./scripts/install.sh --target codex
  ./scripts/install.sh --target claude --mode copy --force
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --mode)
      MODE="${2:-}"
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

case "$TARGET" in
  all|codex|claude)
    ;;
  *)
    echo "Invalid --target: $TARGET" >&2
    exit 1
    ;;
esac

case "$MODE" in
  symlink|copy)
    ;;
  *)
    echo "Invalid --mode: $MODE" >&2
    exit 1
    ;;
esac

prepare_destination() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  if [[ -e "$dest" || -L "$dest" ]]; then
    if [[ "$FORCE" -eq 1 ]]; then
      rm -rf "$dest"
    else
      echo "Destination already exists: $dest" >&2
      echo "Re-run with --force to replace it." >&2
      exit 1
    fi
  fi
}

copy_repo() {
  local src="$1"
  local dest="$2"
  mkdir -p "$dest"
  if command -v rsync >/dev/null 2>&1; then
    rsync -a --delete --exclude '.git' "$src/" "$dest/"
  else
    tar --exclude='.git' -cf - -C "$src" . | tar -xf - -C "$dest"
  fi
}

install_one() {
  local platform="$1"
  local dest="$2"

  prepare_destination "$dest"

  if [[ "$MODE" == "symlink" ]]; then
    ln -s "$REPO_ROOT" "$dest"
  else
    copy_repo "$REPO_ROOT" "$dest"
  fi

  echo "$platform installed at: $dest"
}

install_codex() {
  local codex_home="${CODEX_HOME:-$HOME/.codex}"
  install_one "Codex" "${codex_home}/skills/${SKILL_NAME}"
}

install_claude() {
  local claude_home="${CLAUDE_HOME:-$HOME/.claude}"
  install_one "Claude" "${claude_home}/skills/${SKILL_NAME}"
}

if [[ ! -f "${REPO_ROOT}/SKILL.md" ]]; then
  echo "Missing SKILL.md in repository root: ${REPO_ROOT}" >&2
  exit 1
fi

if [[ "$TARGET" == "all" || "$TARGET" == "codex" ]]; then
  install_codex
fi

if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
  install_claude
fi
