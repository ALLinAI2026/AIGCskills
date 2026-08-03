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
description: 一句话说明这个 skill 做什么、何时触发（中英文皆可，要写清触发场景，≥20 字）
category: 图像生成        # 必填：用于总目录分类，如 图像生成 / 文档 / 工具
summary: 一句话简介，显示在目录表的「简介」列（中文更友好）
---

# 你的 Skill 标题

... 具体工作流 ...
```

要点：

- `name` 与目录名保持一致（全小写中划线 kebab-case）。
- `description` 要写清**触发场景**，方便 WorkBuddy / Codex 自动匹配（≥20 字）。
- `category` **必填**，用于在根 README 的目录表中归类。
- `summary` **必填**，是显示在目录表「简介」列的短句（中文更友好）。

## CI 自动检查

本仓库通过 `.github/workflows/ci.yml` 自动校验，无需手动触发：

- **提交 Pull Request 时**：会运行 `tools/validate_skills.py` 校验每个 skill 的格式（必填字段、目录名规范、name 一致性等），并运行 `tools/gen_index.py --check` 确认 README 目录表是最新的。任一不通过，PR 检查会失败——请本地跑 `python tools/gen_index.py` 刷新后再提交。
- **推送到 main 时**：自动运行 `tools/gen_index.py`，若目录表有变化会自行提交（`[skip ci]` 避免循环触发）。

## 提交步骤

1. Fork 或克隆本仓库。
2. 在 `skills/` 下新建你的 skill 目录，填写 `SKILL.md`（含 `name` / `description` / `category` / `summary`）及配套文件。
3. 根目录运行 `python tools/gen_index.py`，自动刷新 README 的目录表。
4. 提交 Pull Request（CI 会自动校验）；合并进 main 后索引会自动同步。

## 约定

- 每个 skill **自包含**，不依赖其他 skill。
- 示例图、资源尽量放在**该 skill 目录内**，不要污染仓库根。
- 仓库整体采用 MIT 许可，新增 skill 请保持兼容。
