---
name: ascii-pixel-avatar
description: Convert an attached portrait, animal, object, mascot, or product image into the bundled bright ASCII-character pixel-avatar style while preserving the input subject's identity, silhouette, accessories, and distinguishing colors. Use when the user asks for an ASCII avatar, character-glyph portrait, terminal-style pixel avatar, or asks to transform any image into the saved blue, green, pink, and yellow reference style.
category: 图像生成
summary: 把任意图片（人像/动物/物品）转成 ASCII 字符像素头像，保留主体特征
---

# ASCII Pixel Avatar

Create a square avatar that uses visible ASCII glyphs as the image-building units. Preserve the supplied subject; transfer the style, not the reference crocodile's identity.

## Required intake

1. Inspect the user's input image at original detail.
2. Inspect `assets/reference-style.jpg`.
3. Read `references/style-spec.md`.
4. Identify the primary subject and its identity anchors:
   - person: face shape, hairstyle, eyewear, expression, clothing, accessories;
   - animal or mascot: silhouette, species features, markings, expression;
   - object or product: outline, proportions, distinctive components, signature colors.
5. If several subjects are present and the requested subject is unclear, use the most visually prominent subject unless doing so would materially change intent.

## Generation workflow

Use the available image-generation or image-editing tool. Include both the user's image and `assets/reference-style.jpg` as references whenever the tool supports multiple references.

Generate directly without asking the user to restate stylistic details.

Apply these rules:

- Output a 1:1 square avatar, preferably 1024×1024 or larger.
- Center the subject in a head-and-shoulders, bust, or iconic-object crop.
- Let the subject occupy roughly 75–85% of the canvas.
- Preserve identity and distinguishing features before exaggerating style.
- Build the thick outer contour from dense black `#` glyphs.
- Build interior color and shading from a regular grid of `@ : ; . 0 1 #` glyphs.
- Use glyph-density changes instead of smooth photorealistic shading.
- Keep edges deliberately stepped and blocky, like retro terminal art or character-based cross-stitch.
- Use a saturated cyan-blue background with irregular pale-cyan character clusters.
- Use green, pink, and yellow as first-class subject or accent colors. Map them intelligently to the source rather than forcing every color into every image.
- Retain a source image's essential signature color when it is important to recognition.
- Use white and near-black for high-contrast facial or structural details.
- Enlarge existing eyes mildly when it supports the playful avatar look, but keep their shape and direction recognizable.
- Do not add eyes, a mouth, crocodile features, or other anthropomorphic traits to an eyeless object unless the user requests anthropomorphism.
- Do not create readable words or sentences; glyphs are texture only.

## Prompt construction

Describe:

1. the source subject and its identity anchors;
2. square close-crop composition;
3. ASCII-glyph construction and thick `#` contour;
4. palette mapping, including pink and yellow;
5. flat color bands and glyph-density shading;
6. cyan patterned background;
7. prohibited changes.

When image editing is available, request a transformation of the input image rather than a loosely inspired redraw.

## Identity-preservation guardrails

- Do not turn every subject into the reference crocodile.
- Do not replace the person's face, hairstyle, glasses, hat, jewelry, or signature clothing.
- Do not alter species, breed, product type, or object category.
- Do not introduce unrelated props.
- Do not beautify into a generic face.
- Do not hide the entire face under characters; glyphs must form the face.
- Keep the original pose or viewing angle unless it makes a square avatar unreadable.

## Quality check

Reject and regenerate when any of these occur:

- the source subject is no longer recognizable at thumbnail size;
- the result looks like ordinary square pixels without visible ASCII glyphs;
- characters are merely overlaid on a photograph instead of constructing the image;
- black `#` contour is missing or inconsistent;
- background is plain and lacks pale character clusters;
- pink and yellow are absent when they can be used naturally;
- the image contains readable text, watermark, logo, or UI;
- face, hands, eyes, limbs, product geometry, or silhouette are malformed;
- colors become muddy, photorealistic, or heavily gradient-based.

Return the generated image and briefly state which identity features and palette choices were preserved.
