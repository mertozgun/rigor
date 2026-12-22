#!/usr/bin/env bash
# Link rigor's skills into Claude Code and Codex from this clone.
#
#   ./install.sh              install, or rerun after moving or updating the clone
#   ./install.sh --uninstall  remove the links
set -euo pipefail

root="$(cd "$(dirname "$0")" && pwd -P)"
dirs=("$HOME/.claude/skills" "$HOME/.agents/skills")

# A link is ours if it points into this clone or another rigor clone, as <clone>/skills/<name>.
is_clone() { [[ -f "$1/install.sh" && -f "$1/skills/rigor/SKILL.md" ]]; }
ours() { [[ -L "$1" ]] || return 1; local t; t="$(readlink "$1")"; [[ "$t" == "$root/"* ]] || is_clone "${t%/*/*}"; }

case "${1:-}" in
  --uninstall)
    for dir in "${dirs[@]}"; do
      for entry in "$dir"/*; do if ours "$entry"; then rm "$entry"; echo "removed $entry"; fi; done
    done
    exit ;;
  "") ;;
  *) echo "usage: install.sh [--uninstall]" >&2; exit 2 ;;
esac

skipped=0
for dir in "${dirs[@]}"; do
  mkdir -p "$dir"
  for entry in "$dir"/*; do
    if ours "$entry" && [[ ! -f "$root/skills/${entry##*/}/SKILL.md" ]]; then rm "$entry"; fi
  done
  for skill in "$root"/skills/*/SKILL.md; do
    skill="${skill%/SKILL.md}"; dest="$dir/${skill##*/}"
    if [[ -e "$dest" ]] && ! ours "$dest"; then
      echo "skipped $dest: you already have your own" >&2
      skipped=1
    else
      ln -sfn "$skill" "$dest"
    fi
  done
done
[[ $skipped -eq 0 ]] || echo "Rename or remove yours and rerun to use rigor's." >&2
echo "Installed from $root. Start a new session and type /rigor (Claude Code) or \$rigor (Codex)."
