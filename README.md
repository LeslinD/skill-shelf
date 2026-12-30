# skill-shelf

面向 Antigravity、Codex、Claude Code 和 ZCode 的 Agent Skills 集合。同一 skill 按各工具的格式与调用方式分别适配，分目录独立维护。

## 目录

- [收录内容](#收录内容)
- [兼容性](#兼容性)
- [安装](#安装)
- [仓库结构](#仓库结构)
- [维护](#维护)
- [第三方来源](#第三方来源)
- [许可证](#许可证)

## 收录内容

| Skill | 用途 | 来源 |
| --- | --- | --- |
| `reframe` | 梳理需求涉及的领域术语与相邻领域做法，指出遗漏的考虑，并以准确术语重写需求描述 | 改编自 pstack |
| `sharpen` | 在不扩大范围的前提下加深任务：说明领域专家的做法、所需原始材料、方法与验证标准，再重写提示词 | 改编自 pstack |
| `in-your-own-words` | 执行前复述对用户目标与问题的理解，经用户确认后再继续 | 改编自 pstack |
| `humanizer-zh` | 删改中文文本中的空话、套话与模板化表达，保留原有事实与确定程度 | 改编自 Humanizer-zh |

所有 skill 均配置为仅在用户显式调用时运行。

## 兼容性

| 工具 | 目录 | 安装位置 | 调用方式 | 手动触发配置 | 验证状态 |
| --- | --- | --- | --- | --- | --- |
| Antigravity | [antigravity/](antigravity/) | `~/.gemini/config/skills/` | `/<name>` | `SKILL.md`：`disable-model-invocation: true` | 已在 Antigravity CLI 1.6.1 中测试 `reframe`、`in-your-own-words`、`humanizer-zh` |
| Codex | [codex/](codex/) | `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`） | `$<name>` | `agents/openai.yaml`：`policy.allow_implicit_invocation: false` | `reframe` 为已在用版本；其余未测试 |
| Claude Code | [claude-code/](claude-code/) | `~/.claude/skills/` | `/<name>` | `SKILL.md`：`disable-model-invocation: true` | 未测试 |
| ZCode | [zcode/](zcode/) | `~/.zcode/skills/` | `$<name>` | `SKILL.md`：`disable-model-invocation: true`（是否生效未确认） | 未测试 |

各工具的具体用法见对应目录的 README。

## 安装

依赖：Bash；校验脚本另需 Python 3 与 PyYAML。

```bash
git clone https://github.com/LeslinD/skill-shelf.git
cd skill-shelf
./scripts/install.sh [--link] [--force] <antigravity|codex|claude-code|zcode> [skill ...]
```

| 选项 | 说明 |
| --- | --- |
| `--link` | 以符号链接方式安装，仓库更新后无需重新安装 |
| `--force` | 目标位置已存在同名目录时，先将其移至 `${XDG_STATE_HOME:-~/.local/state}/skill-shelf/backups/<tool>/` 再安装 |

示例：

```bash
./scripts/install.sh antigravity          # 安装 antigravity/ 下的全部 skill
./scripts/install.sh codex reframe        # 仅安装 Codex 版 reframe
./scripts/install.sh --link claude-code   # 以符号链接方式安装
```

- 未指定 skill 时安装该目录下全部 skill。
- 目标已存在且未指定 `--force` 时，脚本不做任何修改并退出。
- Windows 下可在 Git Bash 或 WSL 中运行，或手动复制目录。
- 更新方式：符号链接安装的执行 `git pull` 即可；复制安装的在 `git pull` 后加 `--force` 重新安装。

## 仓库结构

```text
skill-shelf/
├── .editorconfig        # 编辑器格式约定
├── .gitattributes       # 换行策略（third-party/** 保持原样）
├── CHANGELOG.md         # 版本变更记录
├── CONTRIBUTING.md      # 贡献与维护规范
├── LICENSE              # 原创部分 MIT 许可证
├── README.md            # 仓库总览
├── antigravity/         # Antigravity 适配版本与说明
├── codex/               # Codex 适配版本与说明
├── claude-code/         # Claude Code 适配版本与说明
├── zcode/               # ZCode 适配版本与说明
├── third-party/         # 上游原样副本与来源登记
└── scripts/
    ├── install.sh       # 安装脚本
    └── validate.py      # 静态校验脚本
```

每个 skill 目录包含 `SKILL.md`；改编自第三方的另含 `LICENSE` 与 `UPSTREAM.md`；Codex 版另含 `agents/openai.yaml`。

## 维护

新增或修改 skill 的规范见 [CONTRIBUTING.md](CONTRIBUTING.md)，变更记录见 [CHANGELOG.md](CHANGELOG.md)，提交前运行 `python3 scripts/validate.py`。

## 第三方来源

| 项目 | 用途 | 基于的 commit | 许可证 | 原样副本 |
| --- | --- | --- | --- | --- |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack)（cursor/plugins） | `reframe`、`sharpen`、`in-your-own-words` | `af458a9`（`codex/reframe` 基于 `6e5454d`） | MIT，Copyright (c) 2026 Lauren Tan | [third-party/pstack/](third-party/pstack/) |
| [Humanizer-zh](https://github.com/op7418/Humanizer-zh) | `humanizer-zh` | `f4518a8` | MIT，Copyright (c) 2026 歸藏 | [third-party/humanizer-zh/](third-party/humanizer-zh/) |

## 许可证

本仓库原创内容（脚本、文档及对上游内容的修改部分）以 MIT 许可证发布，见 [LICENSE](LICENSE)。改编自第三方的 skill 保留其原许可证，见各 skill 目录下的 `LICENSE`。
