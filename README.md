<h1 align="center">Scenic Slides</h1>

<p align="center">
  <b>An agent skill for Codex, Claude Code, Cursor, Copilot and other agents that turns an outline, rough notes or a one-line request into an editable PowerPoint deck, with a generated scene on every slide and transparent 2D icons.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-24292f?style=flat-square" alt="MIT license" />
  <img src="https://img.shields.io/badge/Agent_Skill-SKILL.md-0891b2?style=flat-square" alt="Agent Skill" />
  <img src="https://img.shields.io/badge/works_with-Codex_·_Claude_Code_·_Cursor_·_Copilot-111111?style=flat-square" alt="Works with Codex, Claude Code, Cursor and Copilot" />
  <img src="https://img.shields.io/badge/output-editable_.pptx-D24726?style=flat-square" alt="Editable PPTX output" />
</p>

<p align="center">
  <img src="docs/hero.webp" alt="Six slides from the example decks: a Kyoto trip cover, a tides diagram, a code merge slide, a street-trees proposal cover, an MFA prompt slide and a packing list" />
</p>

Good-looking PowerPoint decks that stay editable. Instead of generating each slide as one flat image you can't change, Scenic Slides generates only the scene backgrounds and transparent icons. It then builds the titles, text, arrows, diagrams, timelines and code on top as native PowerPoint objects, so you can still edit every word.

## Demo

https://github.com/user-attachments/assets/1960fd34-2e82-4759-b344-487e38e72da7

See the generated slides, transparent icons and editable text in PowerPoint.

## What it does

- **Gives every slide a scene:** a full-bleed illustration that fits that slide's message, with the open space planned for the text. Later scenes use the first one as a reference, so the deck stays in one style.
- **Makes real transparent icons:** one flat 2D icon per idea, with a true alpha background (no white boxes), checked on light, dark and the slide's own scene.
- **Keeps everything else editable:** text, arrows, diagrams, timelines, tables and code stay native, never baked into an image.
- **Plans the story first:** one message per slide, with its evidence and the visual that fits. The visual changes with the job: rows, a flow, a diagram, a timeline or a code block.
- **Handles readability:** text sits in calm space first. Where it can't, a list gets one consistent panel treatment, never panels behind only some items.
- **Checks before handing over:** renders every slide, looks at it, and runs a layout check and an icon alpha check.
- **Doesn't invent numbers:** no made-up market sizes, prices or results. Plans and targets are labelled as plans and targets.

## Examples

Five decks, each made from a different kind of input. Each example folder has the original brief next to the result.

**[Offline sync tech talk](examples/01-offline-sync-talk/)**: from a full slide-by-slide outline, including a code slide.
![Driftnote offline sync talk](examples/01-offline-sync-talk/overview.webp)

**[Tides science lesson for ages 10–12](examples/02-tides-lesson/)**: from a full outline, with two diagrams drawn as native shapes.
![Tides science lesson](examples/02-tides-lesson/overview.webp)

**[Kyoto family trip](examples/03-kyoto-family-trip/)**: from one paragraph; the skill chose the structure.
![Kyoto family trip](examples/03-kyoto-family-trip/overview.webp)

**[Phishing awareness onboarding](examples/04-phishing-onboarding/)**: from messy notes pasted as-is.
![Phishing onboarding](examples/04-phishing-onboarding/overview.webp)

**[Street trees research proposal](examples/05-street-trees-proposal/)**: from a single prose abstract.
![Street trees proposal](examples/05-street-trees-proposal/overview.webp)

How they were made, how they were checked and their known flaws: [examples/README.md](examples/README.md).

## Install

**Requirements**
- An agent that can read files and run commands, such as Codex, Claude Code, Cursor, GitHub Copilot or Gemini CLI.
- Python 3 with `python-pptx` and `Pillow`, for building decks and running the checks: `pip install python-pptx pillow`.
- One way to generate images. The default is Codex; see [Image providers](#image-providers).
- Microsoft PowerPoint is recommended for rendering previews. The examples were made on Windows 11 with PowerPoint 16, driven through COM (`pip install pywin32`).

**Any agent, with the `skills` CLI**

```bash
npx skills add chenne0819/scenic-slides-skill -g
```

It asks which agents to install for. To choose them yourself, add for example `--agent codex claude-code cursor github-copilot`. Leave out `-g` to install for the current project only.

**As a Codex plugin**

```bash
codex plugin marketplace add chenne0819/scenic-slides-skill
codex plugin add scenic-slides@scenic-slides
```

**As a Claude Code plugin**

```text
/plugin marketplace add chenne0819/scenic-slides-skill
/plugin install scenic-slides@scenic-slides
```

**Manually**

```bash
git clone https://github.com/chenne0819/scenic-slides-skill.git
mkdir -p ~/.agents/skills
cp -r scenic-slides-skill/skills/scenic-slides ~/.agents/skills/
```

| Agent | All projects | One project |
|-------|--------------|-------------|
| Codex, Cursor, Gemini CLI, GitHub Copilot | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Copilot in VS Code, if it doesn't find the skill above | `~/.copilot/skills/` | `.github/skills/` |

Start a new session afterwards so the skill is loaded. To check, look for `scenic-slides` after typing `/` (`$` in Codex; `/skills list` in Gemini CLI).

## Update

Use the method that matches how you installed it, then start a new session.

| Installed with | Update |
|----------------|--------|
| `skills` CLI | Run the same `npx skills add` command again |
| Codex plugin | `codex plugin marketplace upgrade scenic-slides`, then `codex plugin add scenic-slides@scenic-slides` |
| Claude Code plugin | `claude plugin marketplace update scenic-slides`, then `claude plugin update scenic-slides@scenic-slides` |
| Manually | `git pull` in the cloned folder, then copy the skill folder again |

## Image providers

The skill picks the first of these that is available:

| | Used when | Cost |
|---|-----------|------|
| **Codex** (default) | You are in Codex, or you use another agent and the [Codex CLI](https://github.com/openai/codex) is installed and logged in (`codex login`) | Your ChatGPT plan. If Codex uses an API key instead, it asks first |
| The agent's own image tool | Codex isn't available and your agent can generate images | Your agent's plan |
| OpenAI or Gemini API | You choose it, or nothing above is available and you agree to the cost | Paid per image, with your key |

To use an API, set `OPENAI_API_KEY` or `GEMINI_API_KEY` in your environment and tell the agent which one you want. To make it the default, also set `SCENIC_SLIDES_IMAGE_PROVIDER` to `openai` or `gemini`. Prompts and reference images are sent to whichever provider makes the images. To see what is ready, run this in the skill's folder:

```bash
python scripts/generate_image.py --list
```

## Uninstall

Use the method that matches how you installed it.

**Codex plugin**

```bash
codex plugin remove scenic-slides@scenic-slides
codex plugin marketplace remove scenic-slides
```

**Claude Code plugin**

```text
/plugin uninstall scenic-slides@scenic-slides
/plugin marketplace remove scenic-slides
```

**`skills` CLI**

```bash
npx skills remove scenic-slides -g -y
```

Leave out `-g` if you installed it for one project only, and run it in that project. Leave out `--agent` here. With `--agent codex`, the CLI reports success but leaves the skill folder in place.

**Manual install**

```bash
rm -rf ~/.agents/skills/scenic-slides
```

On Windows PowerShell, use `Remove-Item -Recurse -Force ~/.agents/skills/scenic-slides` instead. Use the folder you copied it to, if it was another one.

Start a new session afterwards.

## Usage

Ask for a deck, or call the skill by name (`$scenic-slides` in Codex, `/scenic-slides:scenic-slides` for the Claude Code plugin, `/scenic-slides` in most other agents):

```text
$scenic-slides Make a 5-slide science lesson for 10–12 year olds on why the sea
goes in and out. Simple language, large text, and a quiz at the end.
```

```text
$scenic-slides Turn these notes into a 15-minute onboarding deck for new hires.
Keep it friendly. <paste your notes>
```

You can give it a full outline, a paragraph, raw notes or an abstract. The more you say about audience, length and language, the less it has to guess. It also polishes existing decks: name the slides to keep and it leaves them alone.

The [briefs in the examples](examples/) show the inputs used for the gallery above.

## How it works

1. **Confirm the scope:** read the request and any existing deck; settle the audience, language, length and which slides are already approved.
2. **Plan the story:** one main message per slide, the evidence for it, and the visual that fits.
3. **Generate the scenes:** one full-slide background per slide. Later scenes use the first approved one as a style reference, and people keep fixed descriptions.
4. **Generate the icons:** one transparent pictogram per parallel point, matched to the first approved icon.
5. **Build native slides:** text, arrows, diagrams, timelines, code and light tables in PowerPoint, with speaker notes on every slide.
6. **Check and fix:** render each slide, inspect it, run `check_layout.py` and `check_icon_alpha.py`, and fix every finding or explain it in the delivery notes.

## What's in the skill

```
skills/scenic-slides/
├── SKILL.md                     rules for story, scenes, icons, editability and readability
├── agents/openai.yaml           Codex display name and default prompt
├── references/
│   ├── visual-recipes.md        composition table, prompt templates, typography, panels, rows and tables
│   ├── image-generation.md      which image tool to use, and what to do when one lacks a feature
│   └── quality-checks.md        pre-delivery checklist and test cases for the skill itself
└── scripts/
    ├── generate_image.py        one scene or icon through Codex (default), OpenAI or Gemini
    ├── remove_key_background.py real alpha for tools without a transparent-background option
    ├── check_layout.py          read-only PPTX check: overflow, overlap, edges, contrast, panels, table style
    └── check_icon_alpha.py      read-only alpha-channel check for raster icons
```

The two check scripts never modify files. You can run them on any deck or icon:

```bash
python skills/scenic-slides/scripts/check_layout.py path/to/deck.pptx
python skills/scenic-slides/scripts/check_icon_alpha.py path/to/icon.png
```

## Limitations

- The example decks were made with Codex. Other agents follow the same rules, but how closely depends on the model, and complete decks from them haven't been compared yet.
- The OpenAI and Gemini options were tested against simulated responses, not the live APIs.
- Previews and fonts were checked in PowerPoint 16 on Windows. Keynote, Google Slides and LibreOffice were not tested. English decks default to Aptos, which viewers without Microsoft 365 will see as a substitute font.
- A 5-slide deck took Codex 16–20 minutes and 11–16 image generations in the example runs.

## License

[MIT](LICENSE)
