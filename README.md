# NORMAL team hub / 团队中心

One place where Vusal, April and Young, and each of their AIs, see who is doing what on the film **NORMAL**.

**➡ [Open the live dashboard / 打开看板](https://crackyone.github.io/normal-hub/)** (plain version: [DASHBOARD.md](DASHBOARD.md))

**➡ New here? [Setup guide in English](SETUP.md) · [中文设置指南](SETUP.zh.md)**

## How it works

- `hub/shots.json` holds all 46 shots with their timing, method and technique.
- `hub/rules.md` holds the locked palette and style rules that every AI must follow.
- `hub/events/<member>.jsonl` is each member's activity: logs, status changes, feedback. Each member only writes to their own file, so nobody can overwrite anybody else.
- `AGENTS.md` tells every AI what to do: read the brief first, log what it does, sync at the end. Codex reads this file by itself.
- `DASHBOARD.md` is rebuilt automatically after every push.

## The commands (your AI runs these for you)

| What you want | Command |
|---|---|
| See your shots, feedback for you, what others did | `python3 scripts/hub.py brief <you> --full` |
| Record what you did | `python3 scripts/hub.py log <you> <shot> "what was done"` |
| Change a shot's status | `python3 scripts/hub.py status <you> <shot> todo\|doing\|review\|done --link https://...` |
| Send feedback | `python3 scripts/hub.py feedback <you> <to> <shot> "message"` |
| Mark feedback handled | `python3 scripts/hub.py resolve <you> <feedback-id> "what changed"` |
| Record who owns a method | `python3 scripts/hub.py assign <you> interaction\|lab\|animation\|EDIT <member>` |
| Share your changes with the team | `python3 scripts/hub.py sync <you>` |

`<you>` is `vusal`, `april` or `young`. Needs Python 3.8 or newer and git. Nothing to install.
