# Codex and Antigravity

[Codex](https://learn.chatgpt.com/docs/build-skills) and [Antigravity](https://antigravity.google/docs/skills/) both discover project skills in `.agents/skills/`. Install once if you use both tools in the same project.

## Install both skills

From a checkout of this repository, replace the example path with the root of your existing target project. Use Python 3.9+ or the manual steps below.

```bash
python3 install/install.py "/path/to/your/project"
```

On Windows, use `py -3 install/install.py "C:\path\to\your\project"`. The installer stops if either skill already exists. For upgrades, compare and back up local edits before moving the previous directories out of the skills folder and rerunning the command.

For manual installation, copy each row's files and directories into the indicated destination under your project. Keep the two sets of references separate.

| Source in this checkout | Copy | Destination in your project |
| --- | --- | --- |
| Repository root | `SKILL.md`, `references/`, `scripts/` | `.agents/skills/readme-write/` |
| `side-skills/readme-update-skill/` | `SKILL.md`, `references/`, `scripts/` | `.agents/skills/readme-update/` |

## Verify discovery

Open the target project in a fresh session. In Codex, type `$readme` in the skill picker. In Antigravity CLI, type `/readme` to see completions. In Antigravity IDE, inspect Customizations. Look for both names. If either is missing, check that each `SKILL.md` sits directly inside its named directory and reopen the workspace.

## Try it

- Ask “Write a README for this project.” Expect a question about language, audience and design before generation.
- In a Git project with a README, ask “Update the README from local Git changes.” Expect a version question. Reply “keep unchanged” to preserve the version while reviewing changes across language editions.

To uninstall, remove only the two installed directories after saving any local edits.
