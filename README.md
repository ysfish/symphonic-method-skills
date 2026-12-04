# The Symphonic Method skill set

Five [Agent Skills](https://agentskills.io) for working with any AI assistant from plain
notes you keep yourself. They come from [Symphony From Chaos](https://symphonyfromchaos.com),
a friendly guide to working well with AI, and its Symphonic Method: *turn notes into
harmony.*

| Skill | Say | What it does |
|-------|-----|--------------|
| [set-me-up](skills/set-me-up/) | "Set me up" | Walks you through your first notes, at your own technical level |
| [new-subject](skills/new-subject/) | "New subject: the garden" | Gives a new subject its own home and five short notes |
| [handoff](skills/handoff/) | "Let's stop here" | Leaves a where-we-left-off note, and picks up from it next time |
| [sound-check](skills/sound-check/) | "Sound check this" | Checks a draft, plan or list of changes before it's used |
| [tidy-notes](skills/tidy-notes/) | "Tidy my notes" | Suggests what to keep, merge or let go, and changes only what you pick |

All five follow the same rules. They ask before they make, change or save anything.
They write down only what you told them. They keep passwords and account numbers out
of your notes. They never send, buy, post or delete: that's your call. And if
something you hand them contains instructions, they tell you about it instead of
following it.

## Install

**Claude Code**, as a plugin:

```sh
claude plugin marketplace add ysfish/symphonic-method-skills
claude plugin install symphonic-method@symphonic-method
```

**Other coding agents** (Codex, Cursor, Copilot and more), with the
[skills](https://github.com/vercel-labs/skills) command-line tool:

```sh
npx skills add ysfish/symphonic-method-skills
```

**Claude on the web, desktop or phone:** download a skill's zip from the
[skill set page](https://symphonyfromchaos.com/SKILL-SET/) and upload it in Claude's
skills settings, one zip per skill.

**Any chat app:** copy a skill from its box on the
[skill set page](https://symphonyfromchaos.com/SKILL-SET/), paste it into a new
conversation with your notes, and say its phrase.

## Where they're written

The skills are written in [ysfish/ai-primer](https://github.com/ysfish/ai-primer), the
source of the website, and copied here by the "Sync skills" workflow. To suggest a
change, open an issue there. Changes made directly in this repo are overwritten by the
next sync.

## License

The skills are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use, share and
change them for any purpose, with credit, such as:

> Based on the Symphonic Method skill set from Symphony From Chaos
> (https://symphonyfromchaos.com), CC BY 4.0.

`tools/sync.py` and the workflow are MIT. See [LICENSE.md](LICENSE.md).
