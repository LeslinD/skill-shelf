# skill-shelf

我的个人 AI agent skill 库，按工具分目录存放，换电脑时 clone 下来运行一条命令就能装好。目前收录 4 个 skill，四个工具各放一份；因为各工具的格式和调用方式不同，每份都单独调整过。

## 目录结构

```text
skill-shelf/
├── antigravity/     # Antigravity App、CLI、IDE 用的版本（见 README.md）
├── codex/           # Codex 用的版本（见 README.md）
├── claude-code/     # Claude Code 用的版本（见 README.md）
├── zcode/           # ZCode 用的版本（见 README.md）
├── third-party/     # 别人写的 skill 的原样副本，一个字没改
└── scripts/
    └── install.sh   # 安装脚本
```

每个工具目录下都有一份 README，写明了安装位置、调用方法和每个 skill 的用法：

- [antigravity/README.md](antigravity/README.md)
- [codex/README.md](codex/README.md)
- [claude-code/README.md](claude-code/README.md)
- [zcode/README.md](zcode/README.md)
- [third-party/README.md](third-party/README.md)

## 收录的 skill

| skill | 作用 | 来源 |
| --- | --- | --- |
| `reframe` | 教你这个领域的常用术语，指出没考虑到的地方，再用准确的说法重写你的需求 | 改自 [pstack](https://github.com/cursor/plugins/tree/main/pstack) |
| `sharpen` | 让任务做得更深而不是更大，说明专家会怎么做、从哪些原始材料入手、怎么验证，再重写提示词 | 改自 [pstack](https://github.com/cursor/plugins/tree/main/pstack) |
| `in-your-own-words` | 动手前先用自己的话复述你的目标，等你确认再开始 | 改自 [pstack](https://github.com/cursor/plugins/tree/main/pstack) |
| `humanizer-zh` | 改掉中文里的空话、套话和模板化表达 | 改自 [Humanizer-zh](https://github.com/op7418/Humanizer-zh) |

四个 skill 都设成了手动触发。Codex 下的 `reframe` 是另一个更长的改写版，说明见 [codex/README.md](codex/README.md)。

## 安装

```bash
# 克隆仓库
git clone https://github.com/LeslinD/skill-shelf.git
cd skill-shelf

# 安装 Antigravity 下的全部 skill
./scripts/install.sh antigravity

# 只安装 Codex 下的 reframe
./scripts/install.sh codex reframe

# 用软链接安装 Claude Code 下的全部 skill
./scripts/install.sh --link claude-code
```

如果目标目录里已经存在同名 skill，脚本会报错停下，不会覆盖任何文件。加上 `--force` 会先把旧目录备份到 `~/.local/state/skill-shelf/backups/`，再安装新版本。

| 工具 | 安装位置 | 怎么调用 |
| --- | --- | --- |
| Antigravity | `~/.gemini/config/skills/` | `/reframe` |
| Codex | `~/.codex/skills/`（设了 `CODEX_HOME` 时用 `$CODEX_HOME/skills/`） | `$reframe` |
| Claude Code | `~/.claude/skills/` | `/reframe` |
| ZCode | `~/.zcode/skills/` | `$reframe`（需在“设置 → 技能”里启用） |

Windows 上可以用 Git Bash 或 WSL 运行脚本，也可以直接把对应文件夹复制到上面的安装位置。

## 更新

- 用 `--link` 装的：在仓库目录运行 `git pull` 后就生效。
- 用复制方式装的：先 `git pull`，再加 `--force` 重跑一次安装脚本。

## 维护约定

- 自己写的或改过别人的 skill，放进对应工具目录，保留原作者的 `LICENSE`，用 `UPSTREAM.md` 写清来源、commit 和改动。
- 原样使用的别人的 skill，放进 `third-party/`，记下来源和 commit。
- 同一个 skill 在不同工具里各自维护，不强行合并成一份。
- 不放和具体研究项目绑定的 skill，也不放许可证不允许再分发的 skill。

## 参考

- [anthropics/skills](https://github.com/anthropics/skills)
- [mattpocock/skills](https://github.com/mattpocock/skills)
- [Agent Skills 规范](https://agentskills.io)

## 许可证

仓库里我自己写的内容（脚本、README 和改动部分）采用 MIT 许可证，见根目录 [LICENSE](LICENSE)。改自别人的 skill 沿用原作者的许可证，见各 skill 目录里的 `LICENSE`。
