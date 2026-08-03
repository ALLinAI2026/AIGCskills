# ASCII字符像素头像风格规范

## 视觉本质

这是一种ASCII字符马赛克头像，不是普通像素画，也不是在照片上叠加文字。字符本身构成轮廓、色块、明暗和背景纹理。

## 构图

- 画幅：1:1正方形。
- 主体占画面75%—85%。
- 默认居中头像、半身像或物体标志性局部。
- 四周保留约8%—12%呼吸空间。
- 轮廓简化、略带卡通夸张，但必须保持原图可识别性。
- 人物默认保留原视角、发型、眼镜、帽子、首饰和服装锚点。

## 字符语言

- 外轮廓：密集黑色`#`，形成2—4个字符单元宽的粗边。
- 深色内部：`# @ 0`。
- 中间调：`@ : ; 1`。
- 浅色与高光：`. : 1`或留白。
- 字符排列接近等宽网格，允许局部错位制造手工感。
- 字符需要清楚可辨，但不能组成可读单词或句子。
- 背景使用疏密不均的浅蓝字符块，形成早期终端噪点和织物网格感。

## 核心色板

| 角色 | 色值 | 用法 |
|---|---|---|
| 主背景蓝 | `#0595D7` | 默认大面积背景 |
| 背景浅蓝 | `#59CCF8` | 背景字符纹理 |
| 轮廓黑 | `#040E11` | `#`字符外轮廓、瞳孔和深色结构 |
| 高光白 | `#F9F7F9` | 眼白、亮部和关键留白 |
| 主体草绿 | `#63A935` | 动物、服装或源图绿色映射 |
| 浅绿色 | `#A2DA62` | 绿色高光 |
| 暖黄色 | `#ECD468` | 暖色大色块和柔和黄色 |
| 柠檬黄 | `#FFD84D` | 明亮强调色、配饰和高光色块 |
| 糖果粉 | `#FF66B3` | 主体、服装、头发或高辨识强调色 |
| 浅粉色 | `#FF9BCB` | 粉色高光和柔和过渡 |
| 暖橙色 | `#EDB86E` | 黄色阴影和少量暖色过渡 |

## 色彩映射规则

1. 每张头像使用5—7种主色，避免彩虹式堆色。
2. 背景优先使用主背景蓝和背景浅蓝。
3. 黑与白用于建立清晰结构。
4. 绿色、粉色和黄色至少自然使用其中两类；当源图允许时三类都可使用。
5. 粉色适合服装、头发、配饰、脸颊或主体主色。
6. 黄色适合服装、毛发、产品外壳、饰品、腹部或高光。
7. 若源图有关键品牌色或身份色，保留该颜色，并用本色板寻找相近的高饱和映射。
8. 不使用大面积平滑渐变；通过字符密度和相邻色块表现明暗。

## 风格提示词骨架

```text
Transform the supplied image into a square ASCII-character pixel avatar. Preserve the subject's identity, silhouette, pose, hairstyle, accessories, expression, and signature colors. Construct the image from visible monospaced glyphs such as # @ : ; . 0 1 on a regular character grid. Use a thick near-black # glyph outline, flat stepped color regions, and glyph-density shading rather than smooth gradients. Use a saturated cyan-blue background with irregular pale-cyan character clusters. Include intelligently mapped grass green, candy pink, and lemon yellow accents, with white highlights and near-black structural details. Centered close crop, playful retro terminal art, character-based cross-stitch texture, crisp high resolution, no readable words.
```

Add subject-specific identity anchors before generation.

## Negative prompt

```text
ordinary pixel squares without glyphs, text overlay on photo, readable words, sentences, typography poster, photorealistic shading, smooth airbrush gradient, muddy colors, generic face, changed identity, changed hairstyle, missing glasses, missing accessories, crocodile transformation, unwanted anthropomorphism, extra eyes, extra limbs, malformed face, illegible silhouette, plain background, missing # outline, watermark, logo, UI
```

## 验收

- 缩略图尺寸仍能认出原主体。
- 放大后能看见字符网格。
- 字符构成图像，不是覆盖图像。
- 黑色`#`粗轮廓完整。
- 背景蓝和浅蓝字符纹理存在。
- 粉色和黄色被自然纳入色板。
- 主体的标志性颜色、配饰和轮廓没有丢失。
- 无可读文字、乱码水印或无关标志。
