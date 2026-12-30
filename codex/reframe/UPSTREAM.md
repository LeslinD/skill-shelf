# 来源

- 原项目：[cursor/plugins pstack/reframe](https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/reframe/SKILL.md)
- 基于 commit：`6e5454d3122958dd6a90e7299668a37cf2440ec3`
- 许可证：MIT，见本目录 [LICENSE](LICENSE)
- 原样副本：`third-party/pstack/reframe/`（该副本为当前上游版本，与本版基于的 commit 不同）

## 改动

- 针对 Codex 单独改写，分为“改提示词（Prompt coaching）”和“深入重构（Expert reframe）”两种深度。
- 强调先用白话讲清判断，再引入术语，并补充了面向 Codex 模型的提示词写作要求。
- 移除 `disable-model-invocation`，改用 `agents/openai.yaml` 中的 `policy.allow_implicit_invocation: false` 设为仅手动调用。
