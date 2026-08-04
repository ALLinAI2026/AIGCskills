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

## 🎬 short-drama 命令速查

![short-drama 示例](skills/short-drama/assets/sample-episode.png)

| 命令 | 功能 |
|---|---|
| `/start` | 选题材 → 定受众/基调/集数/语言 → 锁定方向 |
| `/plan` | 三幕结构 + 节奏曲线 + 付费卡点规划 + 爽点矩阵 → 保存 `creative-plan.md` |
| `/characters` | 角色档案 + 关系图(Mermaid) + 反派4层体系 → 保存 `characters.md` |
| `/outline` | 全集分集目录(🔥关键集 / 💰付费卡点标记) → 保存 `episode-directory.md` |
| `/episode {N}` | 写第 N 集(支持批量/next)，含场景/台词/钩子 → 保存 `episodes/epNNN.md` |
| `/review {N}` | 质量自检(节奏/爽点/台词/格式/连贯性，满分50) → 输出报告 |
| `/export` | 导出完整剧本文件(元信息+梗概+角色+全分集) → 保存 `export/` |
| `/overseas` | 切换出海模式(Hollywood 格式 / English / 文化适配) |
| `/compliance` | 合规审核(红线/高风险/短剧雷区/正向价值观) → 保存 `compliance-report.md` |

## 📦 安装

下载本仓库，把 `skills/<skill-name>/` 整个目录复制到对应位置：

```bash
# WorkBuddy
cp -r skills/ascii-pixel-avatar ~/.workbuddy/skills/
cp -r skills/short-drama ~/.workbuddy/skills/

# Codex
cp -r skills/ascii-pixel-avatar ~/.codex/skills/
cp -r skills/short-drama ~/.codex/skills/
```

之后在对话中描述需求（如"把这张图做成 ASCII 头像"、"帮我写一部短剧"），对应 skill 会自动触发；也可显式调用：

```
Use $ascii-pixel-avatar to transform this image into the saved ASCII character pixel-avatar style.
Use $short-drama to start a new micro-drama scriptwriting project.
```

## 🤝 贡献

欢迎提交新的 skill！流程与规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 📄 License

MIT — 见 [LICENSE](LICENSE)。
