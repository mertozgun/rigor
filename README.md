# rigor

A small set of skills for careful engineering work with coding agents in Claude Code and Codex: reproduce before fixing, keep changes small, verify on the real thing, and back every "done" with evidence.

It used to be much larger. Current models plan, explore, delegate, and drive a browser well without being told how, so the instructions for that are gone. What's left is what a capable model still skips under pressure and the preferences it can't guess.

## Install

Requirements: `git`, `python3`, and `bash` (macOS or Linux). `interrogate` and `arena` use another provider's model when the host can run one, as [T3 Code](https://t3.codes) can, and a subagent otherwise.

```bash
git clone https://github.com/mertozgun/rigor.git ~/.local/share/rigor
~/.local/share/rigor/install.sh
```

`install.sh` symlinks the skills into `~/.claude/skills/` and `~/.agents/skills/`, and never overwrites one of yours. To update, run `git -C ~/.local/share/rigor pull && ~/.local/share/rigor/install.sh`. To remove them, run `install.sh --uninstall`.

## Usage

Start a task with `/rigor` (Codex: `$rigor`):

```
/rigor the list scrolls by a few pixels every 750ms even when idle. Reproduce it first, then fix and verify.
```

It covers that task and its follow-ups. In a long session, call it again if the agent drifts.

For long work, combine it with `/goal`:

```
/goal Use /rigor to migrate billing to the Period type. Done when python3 -m pytest exits 0 and no existing test is modified.
```

## Skills

| Skill | Use it when |
|---|---|
| `rigor` | You're starting any nontrivial task. |
| `arena` | You want several independent attempts at the same thing, then the best parts combined. |
| `interrogate` | You want another model family to review a change. |
| `refine-writing` | You're writing or cleaning up prose. |

None of them load on their own: they run only when you type them or `rigor` points to them.

## Development

Before pushing, run `python3 scripts/check.py && python3 scripts/test_install.py`. `check.py` fails when `rigor`'s `SKILL.md` grows past 3,500 characters. To add a rule, first look for one to remove.

## License

MIT. Started as a port of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, which is where most of the ideas come from. Also includes work from cursor-team-kit (Cursor).
