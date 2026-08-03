# ASCII Pixel Avatar

![Social Preview](social-preview.png)

> A WorkBuddy / Codex skill that converts any portrait, animal, object, mascot, or product image into a bright ASCII-character pixel avatar while preserving the subject's identity, silhouette, accessories, and signature colors.

![Demo](outputs/ascii-pixel-avatar-01.png)

## Examples

| Reference style | Portrait | Vibrant variant |
|---|---|---|
| ![ref](assets/reference-style.jpg) | ![demo](outputs/ascii-pixel-avatar-01.png) | ![vibrant](outputs/ascii-pixel-avatar-vibrant-01.png) |

More variants in [`outputs/`](outputs/).

## What it does

Given an input image, the skill produces a 1:1 square avatar that is **literally built from visible ASCII glyphs** (`# @ : ; . 0 1`). The character grid is the image — not a photo with a text overlay.

The output keeps the subject recognizable (face shape, hairstyle, eyewear, expression, clothing, accessories, breed, signature colors) and transfers the *style* of the reference, not the reference's identity.

**Default palette** (see [`references/style-spec.md`](references/style-spec.md)):

- Saturated cyan-blue background with irregular pale-cyan character clusters
- Thick near-black `#` outline
- Grass green, candy pink, and lemon yellow as first-class subject/accent colors
- White highlights and warm orange for soft transitions

## Repository layout

```
ascii-pixel-avatar/
├── SKILL.md                       # Main skill entry point (loads first)
├── agents/
│   └── openai.yaml                # Interface metadata (display_name, default_prompt)
├── assets/
│   └── reference-style.jpg        # Visual reference for the target style
├── references/
│   └── style-spec.md              # Detailed Chinese style specification
├── outputs/                       # Sample avatars produced with this skill
├── LICENSE
└── README.md
```

## Installation

This is a WorkBuddy / Codex skill. You can install it in two ways:

### Option A — Local install

Copy the whole folder to your skills directory:

```bash
# WorkBuddy
cp -r ascii-pixel-avatar ~/.workbuddy/skills/

# Codex
cp -r ascii-pixel-avatar ~/.codex/skills/
```

### Option B — Git install

Install directly from GitHub once published:

```bash
# WorkBuddy
workbuddy skill install github:YOUR_USERNAME/ascii-pixel-avatar

# Codex
codex skill install github:YOUR_USERNAME/ascii-pixel-avatar
```

## Usage

After installation, the skill is triggered automatically when you ask for an "ASCII avatar", "character-glyph portrait", "terminal-style pixel avatar", or anything similar with an attached image.

You can also invoke it explicitly:

```
Use $ascii-pixel-avatar to transform this image into the saved ASCII character pixel-avatar style while preserving the subject.
```

**Trigger keywords:** ascii avatar, character-glyph portrait, terminal-style pixel avatar, ASCII pixel avatar, 像素字符头像, ASCII 头像.

## How it works

1. **Inspect the subject** — read the input image at full detail; identify the identity anchors (face, hair, accessories, signature colors, etc.).
2. **Read the style spec** — [`references/style-spec.md`](references/style-spec.md) defines the character set, palette, prompt skeleton, and negative prompt.
3. **Generate** — call the image-editing tool with both the user's image and `assets/reference-style.jpg` as references; instruct a 1:1 1024×1024 or larger output.
4. **Quality check** — reject and regenerate if the glyphs stop forming the image, the `#` outline breaks, the background loses its character clusters, or pink/yellow are absent where they should appear.

See [`SKILL.md`](SKILL.md) for the full workflow.

## Customizing the palette

All colors live in `references/style-spec.md`. To shift the look (e.g. purple-and-pink "vibrant" variant vs. the default blue-and-green), edit the palette table and the prompt skeleton in that file. The `outputs/` folder shows a few examples.

## License

MIT — see [`LICENSE`](LICENSE).
