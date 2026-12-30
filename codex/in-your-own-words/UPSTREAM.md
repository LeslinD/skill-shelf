# 来源

- 原项目：[cursor/plugins pstack/in-your-own-words](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/in-your-own-words/SKILL.md)
- 基于 commit：`af458a9b16b38f5777f6961c27cd628910380dfa`
- 许可证：MIT，见本目录 [LICENSE](LICENSE)
- 原样副本：`third-party/pstack/in-your-own-words/`

## 改动

- 换行从 CRLF 转为 LF，并在 frontmatter 补充 `license: MIT`。
- 加上动手前等待确认的约束（`Then stop and wait for the user to confirm or correct you before acting.`）。
- 补充“中文输出”一节。
- 将 description 中的触发写法从 `/in-your-own-words` 改为 `$in-your-own-words`。
- 移除 `disable-model-invocation`，改用 `agents/openai.yaml` 中的 `policy.allow_implicit_invocation: false` 设为仅手动调用。
