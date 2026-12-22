#!/usr/bin/env bash
# Exercise every script rigor's skills call, in a throwaway directory. No model calls, no network.
# Run: scripts/smoke.sh
set -uo pipefail

root="$(cd "$(dirname "$0")/.." && pwd -P)"
s="$root/skills"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
failed=0

check() {
  local label="$1"; shift
  local out
  if out="$("$@" 2>&1)"; then
    echo "ok   $label"
  else
    echo "FAIL $label"
    echo "$out" | tail -5 | sed 's/^/     /'
    failed=$((failed + 1))
  fi
}

expect_exit() {
  local want="$1"; shift
  "$@" >/dev/null 2>&1
  [[ $? -eq $want ]]
}

check "check.py" python3 "$root/scripts/check.py"
check "installer regressions" python3 "$root/scripts/test_install.py"
check "external agent regressions" python3 "$root/scripts/test_second_opinion.py"
check "mode hook state machine" python3 "$root/scripts/test_mode_hook.py"
check "auto-update end to end" "$root/scripts/test_auto_update.sh"

check "install.sh into a throwaway home" env HOME="$tmp/home" CODEX_HOME="$tmp/home/.codex" "$root/install.sh"
check "  skills linked for both hosts" test -f "$tmp/home/.claude/skills/rigor/SKILL.md" -a -f "$tmp/home/.agents/skills/unslop/SKILL.md"
check "  hooks registered for both hosts" grep -q mode-hook.py "$tmp/home/.claude/settings.json" "$tmp/home/.codex/hooks.json"
check "  uninstall removes everything" bash -c "HOME='$tmp/home' CODEX_HOME='$tmp/home/.codex' '$root/install.sh' --uninstall >/dev/null && [ -z \"\$(find '$tmp/home/.claude/skills' '$tmp/home/.agents/skills' -mindepth 1)\" ] && ! grep -q mode-hook.py '$tmp/home/.codex/hooks.json' '$tmp/home/.claude/settings.json'"

m="$tmp/moved-home"; mkdir -p "$tmp/clone2"; c2="$(cd "$tmp/clone2" && pwd -P)"
(cd "$root" && git ls-files -co --exclude-standard -z | xargs -0 tar cf - | tar xf - -C "$c2")
env HOME="$m" CODEX_HOME="$m/.codex" "$root/install.sh" >/dev/null 2>&1
check "install from a second clone takes the links over" bash -c "HOME='$m' CODEX_HOME='$m/.codex' '$c2/install.sh' 2>&1 | grep -q 'Installed from $c2: 8 ' && [ \"\$(readlink '$m/.claude/skills/rigor')\" = '$c2/skills/rigor' ] && grep -q '$c2/skills/rigor/scripts/mode-hook.py' '$m/.claude/settings.json'"

h="$tmp/seeded"
mkdir -p "$h/.claude" "$h/.codex/agents"
cat > "$h/.claude/settings.json" <<'EOF'
{
  "statusLine": {"type": "command", "command": "echo café ✓"},
  "hooks": {"UserPromptSubmit": [{"hooks": [
    {"type": "command", "command": "python3 ~/tools/mode-hook.py"},
    {"type": "command", "command": "echo keepme"}]}]}
}
EOF
echo '{}' > "$h/.codex/hooks.json"
echo '# my own agent' > "$h/.codex/agents/rigor-agent.toml"
cp "$h/.claude/settings.json" "$tmp/settings.orig"
same_json() { python3 -c 'import json,sys; sys.exit(json.load(open(sys.argv[1])) != json.load(open(sys.argv[2])))' "$1" "$2"; }
check "install next to existing config" env HOME="$h" CODEX_HOME="$h/.codex" "$root/install.sh"
check "  keeps the user's hooks and non-ASCII text" python3 -c '
import json, sys
d = json.load(open(sys.argv[1]))
cmds = [x["command"] for g in d["hooks"]["UserPromptSubmit"] for x in g["hooks"]]
assert "python3 ~/tools/mode-hook.py" in cmds and "echo keepme" in cmds, cmds
assert d["statusLine"]["command"] == "echo café ✓"
assert sum("skills/rigor/scripts/mode-hook.py" in c for c in cmds) == 1, cmds' "$h/.claude/settings.json"
check "  leaves the user's own Codex agent alone" grep -qx '# my own agent' "$h/.codex/agents/rigor-agent.toml"
check "  a rerun adds no duplicate hook" bash -c "HOME='$h' CODEX_HOME='$h/.codex' '$root/install.sh' >/dev/null 2>&1 && [ \$(grep -c 'skills/rigor/scripts/mode-hook.py' '$h/.claude/settings.json') -eq 2 ]"
check "  uninstall restores the user's config" bash -c "HOME='$h' CODEX_HOME='$h/.codex' '$root/install.sh' --uninstall >/dev/null"
check "    settings.json back to the original" same_json "$h/.claude/settings.json" "$tmp/settings.orig"
check "    the user's {} hooks.json is kept" grep -qx '{}' "$h/.codex/hooks.json"
check "    the user's Codex agent is kept" grep -qx '# my own agent' "$h/.codex/agents/rigor-agent.toml"
check "  a malformed config stops install before any change" bash -c "m='$tmp/bad'; mkdir -p \$m/.claude; echo '{ // nope' > \$m/.claude/settings.json; ! HOME=\$m CODEX_HOME=\$m/.codex '$root/install.sh' >/dev/null 2>&1 && [ ! -e \$m/.claude/skills ]"

check "second-opinion.sh --help" "$s/rigor/scripts/second-opinion.sh" --help
check "second-opinion.sh exits 3 without the other CLI" expect_exit 3 env PATH=/usr/bin:/bin bash -c "echo hi | '$s/rigor/scripts/second-opinion.sh' --cli codex"

echo
[[ $failed -eq 0 ]] && echo "all smoke checks passed" || echo "$failed smoke check(s) failed"
exit $((failed > 0))
