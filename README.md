# Game Development for Codex

Get practical help with game design, code, art, animation, audio and shipping. Describe what you see in your game. Codex can look up likely causes, compare fixes and suggest a test in your own project.

**[Download the skill ZIP](https://github.com/gamesforLili/game-development-skill/releases/latest/download/game-development.zip)** · **[Download the offline handbook](https://github.com/gamesforLili/game-development-skill/releases/latest/download/game-production-fieldbook.html)** · [All releases](https://github.com/gamesforLili/game-development-skill/releases)

## Install in Codex

**No terminal or Git required.** If you already use Codex, you can skip the downloads.

1. Open a chat in [Codex](https://developers.openai.com/codex/).
2. Copy the whole line below into the chat and send it. Approve the installation if Codex asks.

```text
$skill-installer install https://github.com/gamesforLili/game-development-skill/tree/main/skills/game-development
```

3. Start a new chat and paste this quick test. If the skill is missing, restart Codex and try again.

```text
Use $game-development to show me the first-playable workflow. Explain it for a beginner.
```

You should see a plan for testing a small playable game, including how to tell whether a new player understands it. After installation, Codex can select the skill automatically for game work. Type `$game-development` to request it directly.

## Try it on your game

| What you notice | What to ask Codex |
| --- | --- |
| Your character slides | “My character’s feet slide after I retarget an animation. Help me find the cause before adding IK.” |
| Jumps feel unfair | “Let the player jump just after stepping off a ledge. Keep the existing controls and test retries.” |
| Reflections vanish | “My neon sign disappears from puddles when I turn the camera. What can I do without ray tracing?” |
| Performance drops | “My game starts smoothly but stutters after ten minutes on a phone. Help me measure what changed.” |
| A release is coming | “Make a checklist for shipping a patch without losing old saves.” |

## Prefer a manual install?

1. [Download game-development.zip](https://github.com/gamesforLili/game-development-skill/releases/latest/download/game-development.zip) and unzip it. On Windows, right-click the ZIP and choose **Extract All**. On macOS, double-click it.
2. Find the **game-development** folder that directly contains **SKILL.md**, **agents**, **references** and **scripts**.
3. Put that whole folder in **one** of these locations. Create the missing folders if needed.

| Where you want the skill | Where to put the folder |
| --- | --- |
| All projects on macOS or Linux | `~/.agents/skills/` |
| All projects on Windows | `%USERPROFILE%\.agents\skills\` |
| Just one game | Inside the game project, in `.agents/skills/` |

On a Mac, press **Command + Shift + G** in Finder to enter a path. On Windows, paste the path into the File Explorer address bar. The final path should end in `skills/game-development/SKILL.md`. Avoid an extra nested `game-development` folder.

4. Restart Codex and try the quick test above.

**Already installed?** Keep a copy of any local edits. Move the old skill folder outside the skills directory before installing the new one. To uninstall, move the folder out of that directory and restart Codex. [Official Codex skills guide](https://developers.openai.com/codex/skills/)

## What is inside?

- **620 techniques and processes** with implementation notes, tradeoffs, failure cases and checks.
- **[65 workflows](skills/game-development/references/workflows.md)** with 326 steps covering solo prototypes, team production, release, support and preservation.
- **[12 decision guides and 16 chapters](skills/game-development/references/reference-map.md)** covering topics from player input and character rigs to global illumination and online services.
- **[Web and 2D recipes](skills/game-development/references/gameplay-choices.md)** plus a [frame-time analyzer](skills/game-development/references/frame-analysis.md) that compares CSV captures.
- **727 linked source records**, including papers, standards, technical manuals, interviews and conference talks.

No Codex? Download the [offline handbook](https://github.com/gamesforLili/game-development-skill/releases/latest/download/game-production-fieldbook.html) and open the HTML file in a browser. Search for a topic, save useful entries and export a checklist. The handbook covers the research library. The skill adds the production workflows and tools.

## How it works

The [skill instructions](skills/game-development/SKILL.md) tell Codex to check your engine, targets and existing project, retrieve the relevant guidance and verify the result. The two optional Python 3 helpers run locally with the standard library. They need no extra packages or API keys. Codex itself requires its normal access. Installation adds the skill folder and leaves your global instructions alone.

For a quick integrity check, run this inside the installed skill folder if you use Python.

```sh
python3 scripts/game.py audit
```

Anyone can download, install and use this skill. The reference material is a snapshot through December 26, 2026. Some links lead to public abstracts or gated talks. Recommendations and tests are independent synthesis. Check current engine documentation, target hardware and applicable platform requirements before release. Linked third-party materials remain with their respective owners.
