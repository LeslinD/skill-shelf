# 贡献指南

## 目录约定

- 工具目录 `antigravity/`、`codex/`、`claude-code/`、`zcode/` 存放适配后的 skill，每个 skill 独立成子目录，目录名必须与 `SKILL.md` 中的 `name` 字段一致。
- `third-party/` 存放未经修改的上游副本。

## 新增或修改 skill

- `SKILL.md` 必须包含 YAML 头部，且至少定义 `name` 与 `description` 字段；`description` 不得为空，长度不超过 1024 个字符。
- 按工具规范配置手动触发：
  - Antigravity、Claude Code、ZCode：在 `SKILL.md` 头部设置 `disable-model-invocation: true`。
  - Codex：在同目录下的 `agents/openai.yaml` 中设置 `policy.allow_implicit_invocation: false`，且 `SKILL.md` 头部不得包含 `disable-model-invocation`。
- 改编自第三方的 skill 必须在同目录下保留上游 `LICENSE`，并编写 `UPSTREAM.md`。`UPSTREAM.md` 应包含两节：
  - **来源**：原项目链接、基于的 commit、许可证以及对应原样副本路径。
  - **改动**：逐条列出相对上游所做的修改。
- 原创 skill 无需 `UPSTREAM.md`，直接适用仓库根目录的 [LICENSE](LICENSE)。

## 引入第三方原样副本

- 将上游文件完整放入 `third-party/<项目名>/`，不修改任何字节。
- 在 [third-party/README.md](third-party/README.md) 中登记项目来源、commit 与许可证信息。
- `.gitattributes` 已对 `third-party/**` 关闭换行转换，以保持副本与上游逐字节一致。

## 同步上游更新

1. 更新 `third-party/<项目名>/` 中的原样副本及 [third-party/README.md](third-party/README.md) 的 commit 记录。
2. 使用 `diff -r` 对比原样副本与各工具目录下的改编版本。
3. 合并上游变更中需要的部分到对应工具目录。
4. 更新对应 skill 目录下的 `UPSTREAM.md`，记录新的基于 commit 与改动内容。

## 收录限制

- 不收录与具体项目绑定或包含未公开信息的 skill。
- 不收录许可证不允许公开再分发的 skill。

## 文档规范

- 中文文档使用规范书面语，避免口语化与个人化表述。
- 专业术语首次出现时附英文原文，后续使用中文简称或统一译名。
- 不写入未经验证的用法或命令组合。
- 兼容性表中的验证状态须如实标注。

## 提交前检查

提交前在仓库根目录运行校验脚本（依赖 Python 3 与 PyYAML）：

```bash
python3 scripts/validate.py
```

所有检查项通过后再提交。

## 版本与变更记录

每次发布新版本时更新 [CHANGELOG.md](CHANGELOG.md)，并创建对应的 `vX.Y.Z` 附注标签。
