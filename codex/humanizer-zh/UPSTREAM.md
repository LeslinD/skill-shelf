# 来源

- 原项目：[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md)
- 基于 commit：`f4518a8eab97b8bfebc66a89d34320a89bef6930`
- 许可证：MIT，见本目录 [LICENSE](LICENSE)
- 原样副本：`third-party/humanizer-zh/`

## 改动

- 换行从 CRLF 转为 LF。
- 删掉 Claude Code 专用的 `allowed-tools` 字段。
- 不加 `disable-model-invocation`，改用 `agents/openai.yaml` 中的 `policy.allow_implicit_invocation: false` 设为仅手动调用。
- 正文保持上游原文未改。
