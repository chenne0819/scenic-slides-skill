# Choosing an Image Tool

Read this before generating the first scene or icon. It decides which tool makes the images; what to ask for is in [visual-recipes.md](visual-recipes.md) and is the same for every tool.

## Order

Use the first one that applies, and keep it for the whole deck so the style stays consistent.

1. **The tool or provider the user names.** What they ask for in this conversation comes first; otherwise `SCENIC_SLIDES_IMAGE_PROVIDER` (`codex`, `openai` or `gemini`), when it is set.
2. **Running inside Codex:** the built-in image generation tool. Don't start a second Codex with the script.
3. **Any other agent, with the Codex CLI installed and logged in:** `scripts/generate_image.py`, whose default provider is Codex. It uses the user's ChatGPT plan. When Codex is set up with an API key instead, the script stops, because that is billed: get a yes first, then add `--allow-api-billing`.
4. **The agent's own image tool**, for example the ones in Cursor or GitHub Copilot.
5. **A paid API** (`--provider openai` or `--provider gemini`) when its key is already in the environment. Say which provider and about how many images, and get a yes before the first call.
6. **None of these:** stop before building, say what is missing, and offer the choices: log in to Codex, set an API key, or have the user make the images from the prompts you hand over. Don't replace the artwork with SVG, code drawings, stock photos or emoji.

If the chosen tool fails, report the error. If it turns out that it can't generate images at all, for example because the account's plan doesn't include them, go on to the next one in the list; a paid API still needs a yes. Never ask the user to paste an API key into the chat, and never write one into a file or a command; the user sets it in their own environment.

Whichever tool is used, the prompt and the reference images go to its provider. Before sending an image the user supplied, or confidential content, to a provider they didn't choose, ask. The script turns storage off where the API has that setting (Gemini, and OpenAI requests with reference images); the provider's own data rules still apply.

## The script

Work from the user's project folder, so prompts and images land there and not in the skill's folder. `<skill>` below stands for the full path of the folder that holds this skill's SKILL.md.

Check what is ready. This prints no keys and generates nothing:

```sh
python "<skill>/scripts/generate_image.py" --list
```

Write each full prompt to its own UTF-8 text file in the project, then:

```sh
# A scene, then a later scene that follows the first one's style
python "<skill>/scripts/generate_image.py" --prompt-file prompts/bg01.txt --out assets/bg01.png
python "<skill>/scripts/generate_image.py" --prompt-file prompts/bg02.txt --out assets/bg02.png --ref assets/bg01.png

# An icon
python "<skill>/scripts/generate_image.py" --prompt-file prompts/icon-map.txt --out assets/icon-map.png --aspect 1:1 --transparent --ref assets/icon-first.png

# Another provider, after the user agrees to the cost
python "<skill>/scripts/generate_image.py" --provider gemini --prompt-file prompts/bg01.txt --out assets/bg01.png
```

- Without `--provider`, the script uses `SCENIC_SLIDES_IMAGE_PROVIDER`, or Codex when that isn't set. Whenever you chose another one, because the user asked for it or the first one failed, name it: for example `--provider codex`.
- Use `python3` where that is the command name.
- `--aspect` takes `16:9` (default), `4:3` or `1:1`. `--model` changes the model for `openai` and `gemini`; not every model supports `--transparent`, so keep the default for icons or use the key-colour steps below.
- One Codex image takes about one to two minutes, so allow a command timeout of at least 10 minutes or run it in the background. Two or three can run at the same time; the script spaces out their starts.
- The Codex run is read-only, has its command tool switched off and works in a temporary folder, so it can't change the project.
- An agent that runs commands in a sandbox may need the user's permission for network access and for the Codex folder in the home directory.
- `OK_VISUAL_REVIEW_REQUIRED` means a readable image was saved. Look at it before using it. `NO_TRANSPARENCY`, `EMPTY_IMAGE` and `FAIL` come with a reason.

Record the provider, model, prompt and reference images in the asset provenance.

## When a tool lacks something

- **No transparent-background option:** generate the icon on a flat key colour, as an intermediate file only. In the icon prompt template, replace the line "Use a genuinely transparent background with an alpha channel." with the first sentence below, and everything from "Preserve intentional white fills" to the end with the second. Use `#FF00FF` and "no pink or purple" when the symbol is green or teal.

  ```text
  Use one perfectly flat, solid #00FF00 background with no gradient or shadow.
  Preserve intentional white fills inside the symbol, and use no green in it.
  ```

  Then make the real alpha, which writes a new file. Only this file goes on a slide:

  ```sh
  python "<skill>/scripts/remove_key_background.py" icon-map-raw.png assets/icon-map.png
  ```

  It refuses white, grey and black backgrounds and ones that are uneven along the image's edge, and changes only the background and the pixels blended with it. Patches of another shade further in are kept, so look for leftovers. Check the result with `check_icon_alpha.py` and by eye, as for any icon.
- **No reference images:** write out the first approved image's style (line quality, palette with hex values, light and proportions) and reuse that paragraph word for word in every later prompt.
- **No aspect-ratio setting:** state the shape in the prompt: "wide 16:9 landscape" (or 4:3, to match the deck) for a scene, "square 1:1" for an icon. If the result has another shape, crop it without cutting into an icon's clear margin; never stretch it.
- **It adds a watermark:** say so and let the user decide. Don't remove it.
