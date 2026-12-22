# rigor

A small set of skills for careful engineering work with coding agents in Claude Code and Codex: reproduce before fixing, keep changes small, verify on the real thing, and back every "done" with evidence.

It used to be much larger. Current models plan, explore, delegate, and drive a browser well without being told how, so the instructions for that are gone. What's left is what a capable model still skips under pressure, the preferences it can't guess, and a script for getting a second opinion from another model family.

## Install

Requirements: `git`, `python3`, and `bash` (macOS or Linux). Install both `claude` and `codex` to get second opinions; opening PRs needs `gh`.

```bash
git clone https://github.com/mertozgun/rigor.git ~/.local/share/rigor
~/.local/share/rigor/install.sh
```

`install.sh` symlinks the skills into `~/.claude/skills/` and `~/.agents/skills/`, and registers a hook in `~/.claude/settings.json` and `~/.codex/hooks.json` next to any you already have. It never overwrites a skill it didn't create. In Codex, run `/hooks` once and trust rigor's two hooks. Then start a new session.

rigor updates itself from `main` at most once a day, in the background at session start, and leaves the clone alone when you're working in it. Turn that off with `touch ~/.rigor/no-auto-update`. Update by hand with `git -C ~/.local/share/rigor pull && ~/.local/share/rigor/install.sh`, and remove everything with `install.sh --uninstall`.

## Usage

Start a task with `/rigor` (Codex: `$rigor`):

```
/rigor the list scrolls by a few pixels every 750ms even when idle. Reproduce it first, then fix and verify.
```

It stays on for the rest of the session: a hook adds a short reminder to each turn and asks for a re-read after compaction. Start a message with "rigor off" to turn it off.

For long work, combine it with `/goal`:

```
/goal Use /rigor to migrate billing to the Period type. Done when python3 -m pytest exits 0 and no existing test is modified.
```

## Skills

| Skill | Use it when |
|---|---|
| `rigor` | You're starting any nontrivial task. |
| `arena` | You want several independent attempts at the same thing, then the best parts combined. |
| `interrogate` | You want another model family to try to break a change. |
| `unslop` | You're writing or cleaning up prose. |

None of them load on their own: they run only when you type them or `rigor` points to them.

## Second opinions

`skills/rigor/scripts/second-opinion.sh` sends a prompt to the other CLI (Claude Code calls `codex exec`, Codex calls `claude -p`) and prints its answer. It's read-only by default. Add `--write --cd <worktree>` to let it write code there, sandboxed and with no network, and `--trace <file>` to record the run. Pick the model with `RIGOR_CODEX_MODEL` or `RIGOR_CLAUDE_MODEL`. See `--help`.

## Development

Run `scripts/smoke.sh` before pushing; it runs every test and check with no model calls. `scripts/check.py` fails when `rigor`'s `SKILL.md` grows past 5,000 characters. To add a rule, first look for one to remove.

## License

MIT. Started as a port of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, which is where most of the ideas come from. Also includes work from cursor-team-kit (Cursor).
