# 贡献指南

欢迎向 **AIGCskills** 提交新的 AI 内容生成类 skill！

## 目录结构约定

每个 skill 放在 `skills/<skill-name>/` 下，目录名使用**全小写中划线**：

```
skills/<skill-name>/
├── SKILL.md          # 【必须】skill 入口，含 YAML frontmatter
├── agents/           # 【可选】agent 接口元数据（如 openai.yaml）
├── assets/           # 【可选】参考图、模板等资源
├── references/       # 【可选】详细规范 / 提示词文档
├── outputs/          # 【可选】示例输出图
└── README.md         # 【可选】该 skill 自己的说明
```

## SKILL.md 规范

```markdown
---
name: your-skill-name
description: 一句话说明这个 skill 做什么、何时触发（中英文皆可，要写清触发场景）
category: 图像生成        # 可选：用于总目录分类，如 图像生成 / 文档 / 工具
---

# 你的 Skill 标题

... 具体工作流 ...
```

要点：

- `name` 与目录名保持一致（全小写中划线）。
- `description` 要写清**触发场景**，方便 WorkBuddy / Codex 自动匹配。
- `category` 可选，用于在根 README 的目录表中归类。

## 提交步骤

1. Fork 或克隆本仓库。
2. 在 `skills/` 下新建你的 skill 目录，填写 `SKILL.md` 及配套文件。
3. 根目录运行 `python tools/gen_index.py`，自动刷新 README 的目录表。
4. 提交 Pull Request（或直接在分支上 push）。

## 约定

- 每个 skill **自包含**，不依赖其他 skill。
- 示例图、资源尽量放在**该 skill 目录内**，不要污染仓库根。
- 仓库整体采用 MIT 许可，新增 skill 请保持兼容。
