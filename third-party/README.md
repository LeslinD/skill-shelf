# 上游原样副本

这里放的是别人写的 skill 原样副本，按上游仓库的原始内容保存，一个字都没改。

保留这些副本有两个用处：

- 随时对照自己改过哪些地方；
- 上游更新时方便比对和同步。

## 副本列表

| 目录 | 来源 | Commit | 许可证 |
| --- | --- | --- | --- |
| `pstack/` | [cursor/plugins (pstack)](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills) | `af458a9b16b38f5777f6961c27cd628910380dfa` | MIT（见 [pstack/LICENSE](pstack/LICENSE)） |
| `humanizer-zh/` | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh/tree/f4518a8eab97b8bfebc66a89d34320a89bef6930) | `f4518a8eab97b8bfebc66a89d34320a89bef6930` | MIT（见 [humanizer-zh/LICENSE](humanizer-zh/LICENSE)） |

## 对比本地改动

可以用 `diff` 查看任意工具目录和原样副本的差异，例如：

```bash
diff -r third-party/pstack/reframe antigravity/reframe
```

## 直接使用

这两套上游副本都原本面向 Claude Code（`pstack` 原生支持 Claude Code，`Humanizer-zh` 也带 Claude Code 的 `allowed-tools` 字段）。如果你不需要针对中文输出或手动触发做调整，可以直接拿这里的原样副本放进 `~/.claude/skills/` 使用。
