# Codex 技能说明

本目录适用于 OpenAI Codex。

## 安装和调用

运行安装脚本：

```bash
./scripts/install.sh codex
```

默认安装到 `~/.codex/skills/`；如果设置了环境变量 `CODEX_HOME`，会安装到 `$CODEX_HOME/skills/`。装好后重启 Codex 生效。

调用方式是在消息里输入 `$名字`，例如 `$reframe`、`$sharpen`、`$in-your-own-words`、`$humanizer-zh`。

## 手动触发说明

Codex 不靠 `SKILL.md` 里的 `disable-model-invocation` 控制自动触发，而是通过每个 skill 目录下的 `agents/openai.yaml` 设置：

```yaml
policy:
  allow_implicit_invocation: false
```

本目录里的 4 个 skill 都已按这个方式设为仅手动调用，且 `SKILL.md` 中移除了 `disable-model-invocation`。

## 每个 skill 怎么用

### reframe（Codex 单独改写版）

本目录的 `reframe` 和 Antigravity、Claude Code、ZCode 的版本不同。它基于 `pstack` 的 commit `6e5454d` 单独改写，专门配合 Codex 使用，分为两种深度：

- 改提示词（Prompt coaching）：针对不满意的回答或还不成熟的请求，先指出最可能让 agent 误解的一处，每轮只问一个关键问题，最后给一版可以直接复制的提示词。
- 深入重构（Expert reframe）：当你明确需要查术语、借相邻领域概念或重构完整描述时，给出 8 到 12 个关键术语和相邻领域对照，再按你的口吻重写。

这份版本还包含了针对 Codex 模型的提示词写作要求，强调先把目标和读者说清楚，再给会影响结果的约束。

示例：

```text
$reframe 帮我看上一条请求，指出最可能导致误解的一处，再给我一版可以直接用的提示词
```

### sharpen

用法和 [../antigravity/README.md](../antigravity/README.md) 里的一致，前缀改成 `$`：

```text
$sharpen 帮我写一个脚本统计日志里的错误
```

### in-your-own-words

用法和 Antigravity 版一致，前缀改成 `$`：

```text
$in-your-own-words 把 src/parser.rs 里的解析器改成流式处理
```

### humanizer-zh

本目录的版本删掉了 Claude Code 专用的 `allowed-tools`，正文未改。用法和 Antigravity 版一致，调用时写清读者和改写要求效果更好：

```text
$humanizer-zh 改写下面这段，读者是不熟悉这个课题的同行。把生造词和没解释的术语换成常用说法，长句拆短，不要新增事实。

<粘贴你的原文>
```
