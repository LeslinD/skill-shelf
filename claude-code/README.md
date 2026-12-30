# Claude Code

适用于 Claude Code。

## 安装

```bash
./scripts/install.sh claude-code
```

- 默认安装位置为 `~/.claude/skills/`。
- 仅在单个项目中使用时，可将对应 skill 目录复制到项目根目录的 `.claude/skills/`。

## 调用与触发控制

- 在输入框中通过 `/<name>` 显式调用，例如 `/reframe`、`/sharpen`、`/in-your-own-words`、`/humanizer-zh`。
- 各 `SKILL.md` 均设置了 `disable-model-invocation: true`，该字段为 Claude Code 支持的官方配置项。

## Skill 说明

各 skill 的详细行为见 [antigravity/README.md](../antigravity/README.md)。

### reframe

- 用途：梳理需求涉及的领域术语与相邻领域做法，指出遗漏的考虑，并以准确术语重写需求描述。
- 示例：

```text
/reframe 检查论文中的实验结论是否超出了实验数据的支持范围
```

### sharpen

- 用途：说明领域专家的做法、所需原始材料、方法与验证标准，再重写提示词。
- 示例：

```text
/sharpen 编写脚本统计日志中的错误
```

### in-your-own-words

- 用途：动手前复述对用户目标与问题的理解，经确认后再继续。
- 示例：

```text
/in-your-own-words 将 src/parser.rs 中的解析器改为流式处理
```

### humanizer-zh

- 用途：删改中文文本中的空话、套话与模板化表达，保留原有事实与确定程度。
- 示例：

```text
/humanizer-zh 改写以下段落。目标读者为不熟悉该课题的同行；将生造词和未解释的术语替换为通用表述，拆分长句，不新增事实。

<原文>
```

## 与其他版本的差异

- `humanizer-zh` 保留上游原有的 `allowed-tools`（`Read`、`Write`、`Edit`、`AskUserQuestion`），仅增加 `disable-model-invocation: true`。
- pstack 原生支持 Claude Code，不需要中文输出要求时可直接使用 [third-party/](../third-party/) 中的原样副本。
