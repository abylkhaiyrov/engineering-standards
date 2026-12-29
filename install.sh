#!/usr/bin/env bash
set -euo pipefail

name="engineering-standards"
src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skills/$name"
tmp=""

usage() {
  echo "Usage: ./install.sh [claude|codex|both] [--force]"
  echo "  --force  replace a different installed copy without asking (a backup is kept)"
}

install_to() {
  local root="$1" dest backup answer=""
  dest="$root/skills/$name"

  if [ -e "$dest" ] || [ -L "$dest" ]; then
    if diff -r -q -x .DS_Store "$src" "$dest" >/dev/null 2>&1; then
      echo "Up to date: $dest"
      return 0
    fi
    if [ "$force" != "yes" ]; then
      if [ ! -t 0 ]; then
        echo "Skipped: $dest differs. Rerun with --force to replace it." >&2
        return 1
      fi
      read -r -p "$dest differs. Replace it? A backup is kept. [y/N] " answer || true
      case "$answer" in
        y | Y) ;;
        *)
          echo "Skipped: $dest"
          return 1
          ;;
      esac
    fi
  fi

  mkdir -p "$root/skills"
  tmp="$(mktemp -d "$root/.$name.XXXXXX")"
  cp -R "$src" "$tmp/$name"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    # Backups stay outside skills/ so agents do not load them as a second skill.
    backup="$(mktemp -d "$root/$name.backup.$(date +%Y%m%d%H%M%S).XXXXXX")"
    mv "$dest" "$backup/"
    echo "Backup: $backup/$name"
  fi
  mv "$tmp/$name" "$dest"
  rmdir "$tmp"
  tmp=""
  echo "Installed: $dest"
}

target="both"
force="no"
for arg in "$@"; do
  case "$arg" in
    claude | codex | both) target="$arg" ;;
    --force) force="yes" ;;
    -h | --help)
      usage
      exit 0
      ;;
    *)
      usage >&2
      exit 2
      ;;
  esac
done

status=0
run() {
  # Bash ignores errexit inside "if" and "||", so the subshell must stand alone.
  set +e
  (
    set -e
    trap '[ -z "$tmp" ] || rm -rf "$tmp"' EXIT
    install_to "$1"
  )
  # shellcheck disable=SC2181
  [ $? -eq 0 ] || status=1
  set -e
}

if [ "$target" != "codex" ]; then run "${CLAUDE_CONFIG_DIR:-$HOME/.claude}"; fi
if [ "$target" != "claude" ]; then run "$HOME/.agents"; fi
exit "$status"
