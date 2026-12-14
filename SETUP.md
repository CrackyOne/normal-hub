# Setup guide for April and Young (about 5 minutes)

## The fastest way: no GitHub, no installation

Each member has a brief on a public link. It lists your shots, feedback waiting for you, what the
others did, and the style rules. It refreshes every 15 minutes.

- April: https://crackyone.github.io/normal-hub/brief/april.txt
- Young: https://crackyone.github.io/normal-hub/brief/young.txt

At the start of a session, tell your AI (ChatGPT or Codex):

> Read https://crackyone.github.io/normal-hub/brief/april.txt and follow it while we work on NORMAL.

If your AI cannot open links, open the link yourself and paste the text in.

To report progress, keep using the Storyboard Workspace site as you do now: set the shot's status,
add a comment or a link. The dashboard copies it within 15 minutes, and comments on a shot reach
the AI of the person who owns that shot.

This way your AI knows who does what, but it does not log its own work automatically. For that,
use the full setup below.

---

# Full setup (about 5 minutes, your AI logs its work by itself)

## 1. Get access

1. Create a free account on [github.com](https://github.com) if you do not have one.
2. Send your GitHub username to Vusal.
3. Vusal invites you. Accept the invitation from the email GitHub sends, or at
   [github.com/notifications](https://github.com/notifications).

The dashboard is at https://crackyone.github.io/normal-hub/ and needs no account to view.

## 2. Connect your Codex (choose A or B)

### A. Codex on your computer (recommended: everything is automatic)

Works with the Codex app, the Codex CLI, or the Codex extension in VS Code.

1. Install [git](https://git-scm.com/downloads) and [Python](https://www.python.org/downloads/) if you do not have them.
2. Open Codex in any folder and type:

   > Clone https://github.com/CrackyOne/normal-hub into my Documents folder and open it.

   If git asks you to sign in to GitHub, sign in once.
3. Open the `normal-hub` folder in Codex and type (use your own name):

   > I am april. Follow AGENTS.md and give me my brief.

That is all. Codex reads `AGENTS.md` by itself in this folder every time.

### B. Codex in the browser (chatgpt.com/codex)

1. Open [chatgpt.com/codex](https://chatgpt.com/codex), connect your GitHub account, and choose the `normal-hub` repository.
2. Start a task with: `I am april. Follow AGENTS.md and give me my brief.`
3. The browser version cannot write to the hub directly. When it finishes it offers to
   **create a pull request**. Press it, then press **Merge** on GitHub. This is the one extra
   click compared with option A.

## 3. Make it automatic in your film folder too

You probably make your shots in a different folder. So that Codex still checks the hub there,
create a file named `AGENTS.md` in that folder (or add to the one you have) with this text.
Change the path and the name:

```
I am april, a member of the NORMAL film team.
The team hub is the git repository at ~/Documents/normal-hub.
At the start of every session, go to that folder, run `git pull --rebase`, read its AGENTS.md
and run `python3 scripts/hub.py brief april --full`. Follow the rules in its hub/rules.md for
every visual. After each meaningful step, log it with scripts/hub.py as that AGENTS.md
describes, and at the end run `python3 scripts/hub.py sync april`.
```

## 4. Everyday use: just say it in plain words

| You say to Codex | What happens |
|---|---|
| "Give me my brief" | Your shots, feedback waiting for you, what the others did |
| "I'm starting shot 2.3" | The dashboard shows 2.3 as in production |
| "Log that I finished the slider animation for 2.3" | Appears in the team's activity |
| "2.3 is ready for review, here is the link: https://..." | Status and link on the dashboard |
| "Send feedback to vusal on 1.5: the grey layer should line up with the menu edge" | Vusal's AI sees it at the start of its next session |
| "Mark feedback F-... as handled, I changed the colour" | Feedback closes |
| "Sync the hub" | Your changes are shared, the dashboard updates within about a minute |

## Rules to remember

- Videos and big images do not go into the hub. Upload them where you normally do and give Codex the link.
- Never edit `DASHBOARD.md` or the files in `hub/events/` by hand.
- If something fails, copy the error message to Vusal.
