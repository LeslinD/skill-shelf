# 第三方原样副本

本目录收录未经修改的上游 skill，用于对照本仓库的改编内容与跟进上游更新。`.gitattributes` 对本目录关闭了换行转换，文件与上游逐字节一致。

## 副本列表

| 目录 | 来源 | Commit | 许可证 |
| --- | --- | --- | --- |
| `pstack/` | [cursor/plugins (pstack)](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills) | `af458a9b16b38f5777f6961c27cd628910380dfa` | MIT，Copyright (c) 2026 Lauren Tan（见 [pstack/LICENSE](pstack/LICENSE)） |
| `humanizer-zh/` | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh/tree/f4518a8eab97b8bfebc66a89d34320a89bef6930) | `f4518a8eab97b8bfebc66a89d34320a89bef6930` | MIT，Copyright (c) 2026 歸藏（见 [humanizer-zh/LICENSE](humanizer-zh/LICENSE)） |

## 对比改动

可使用 `diff` 查看各工具目录与原样副本的差异，例如：

```bash
diff -r third-party/pstack/reframe antigravity/reframe
```

## 直接使用

pstack 原生支持 Claude Code，Humanizer-zh 的头部包含 Claude Code 的 `allowed-tools` 字段，两者均可直接放入 `~/.claude/skills/` 使用。
