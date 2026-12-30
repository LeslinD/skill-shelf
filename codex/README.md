# Codex

适用于 OpenAI Codex。

## 安装

```bash
./scripts/install.sh codex
```

- 默认安装位置为 `$CODEX_HOME/skills/`；未设置 `CODEX_HOME` 时为 `~/.codex/skills/`。
- 安装完成后重启 Codex 以加载新 skill。

## 调用与触发控制

- 在消息中通过 `$<name>` 显式调用，例如 `$reframe`、`$sharpen`、`$in-your-own-words`、`$humanizer-zh`。
- 手动触发由各目录下的 `agents/openai.yaml` 控制：

```yaml
policy:
  allow_implicit_invocation: false
```

- 本目录的 `SKILL.md` 中不使用 `disable-model-invocation`。

## Skill 说明

### reframe

本目录的 `reframe` 为独立改编版本，基于 pstack `6e5454d`，与其他目录不同。包含两种模式：

- 提示词改写（prompt coaching）：指出最可能导致误解之处，每轮只问一个关键问题，给出可直接使用的提示词。
- 深度重构（expert reframe）：给出 8 到 12 个术语与相邻领域对照，并按用户的表述方式重写需求描述。

该版本另含面向 Codex 模型的提示词写作要求。

- 示例：

```text
$reframe 指出上一条请求中最可能导致误解之处，并给出改写后的提示词
```

### sharpen

- 适用场景与行为同 [antigravity/README.md](../antigravity/README.md)，调用前缀改为 `$`。
- 示例：

```text
$sharpen 编写脚本统计日志中的错误
```

### in-your-own-words

- 适用场景与行为同 [antigravity/README.md](../antigravity/README.md)，调用前缀改为 `$`。
- 示例：

```text
$in-your-own-words 将 src/parser.rs 中的解析器改为流式处理
```

### humanizer-zh

- 适用场景与行为同 [antigravity/README.md](../antigravity/README.md)，调用前缀改为 `$`；已删除 Claude Code 专用的 `allowed-tools` 字段。
- 示例：

```text
$humanizer-zh 改写以下段落。目标读者为不熟悉该课题的同行；将生造词和未解释的术语替换为通用表述，拆分长句，不新增事实。

<原文>
```

## 与其他版本的差异

- 触发控制方式不同，使用 `agents/openai.yaml` 而非 `SKILL.md` 中的 `disable-model-invocation`。
- `reframe` 为独立改编版本。
- `sharpen`、`in-your-own-words` 的正文与 Antigravity 版相同，仅 `description` 中的调用写法改为 `$<name>`。
- `humanizer-zh` 删除了 `allowed-tools` 字段。
