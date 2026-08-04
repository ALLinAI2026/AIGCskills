# AIGCskills 🧩

> 各种 **AI 内容生成类** WorkBuddy / Codex skill 的合集。每个 skill 是独立子目录，下载后复制到本地 skills 目录即可使用。

![Social Preview](social-preview.png)

## 📚 Skill 目录

<!-- SKILLS_START -->
| Skill | 分类 | 简介 | 路径 |
|---|---|---|---|
| [ascii-pixel-avatar](skills/ascii-pixel-avatar) | 图像生成 | 把任意图片（人像/动物/物品）转成 ASCII 字符像素头像，保留主体特征 | `skills/ascii-pixel-avatar` |
| [short-drama](skills/short-drama) | 内容生成 | 从选题到完稿，创作 50-100 集爆款微短剧剧本（角色/分集/付费卡点/出海/合规） | `skills/short-drama` |
<!-- SKILLS_END -->

> 新增 skill 后，运行 `python tools/gen_index.py` 可自动刷新上表。

## 📦 安装

下载本仓库，把 `skills/<skill-name>/` 整个目录复制到对应位置：

```bash
# WorkBuddy
cp -r skills/ascii-pixel-avatar ~/.workbuddy/skills/

# Codex
cp -r skills/ascii-pixel-avatar ~/.codex/skills/
```

之后在对话中描述需求（如"把这张图做成 ASCII 头像"），skill 会自动触发；也可显式调用：

```
Use $ascii-pixel-avatar to transform this image into the saved ASCII character pixel-avatar style.
```

## 🤝 贡献

欢迎提交新的 skill！流程与规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 📄 License

MIT — 见 [LICENSE](LICENSE)。
