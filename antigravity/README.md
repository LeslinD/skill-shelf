# Antigravity

适用于 Antigravity App、Antigravity CLI（`agy`）及 IDE 插件。

## 安装

```bash
./scripts/install.sh antigravity
```

- 默认安装位置为 `~/.gemini/config/skills/`，Antigravity App、CLI 与 IDE 插件共用该目录。
- 仅在单个项目中使用时，可将对应 skill 目录复制到项目根目录的 `.agents/skills/`。
- 在已打开的 CLI 会话中安装后，执行 `/skills reload` 或新建会话以加载变更。

## 调用与触发控制

- 在输入框中通过 `/<name>` 显式调用，例如 `/reframe`、`/sharpen`、`/in-your-own-words`、`/humanizer-zh`。
- 本目录各 `SKILL.md` 均在头部设置了 `disable-model-invocation: true`，模型不会自动加载。
- 该字段为 Antigravity 内置 skill 所用，官方文档未列出。

## Skill 说明

### reframe

- 适用场景：需求尚不清晰，或不确定问题在相关领域中的规范表述。
- 行为：列出描述可能对应的两到三个问题并选定最可能者；给出 8 到 12 个关键术语（附经核实的出处链接）、两到三个相邻领域的对照、被忽略的考虑；最后以准确术语重写需求描述。只做分析，不修改文件。
- 示例：

```text
/reframe 检查论文中的实验结论是否超出了实验数据的支持范围
```

### sharpen

- 适用场景：需求方向明确但深度不足。
- 行为：先说明领域专家会补充的工作、应采用的原始材料、具体方法与工具、可客观判定结果的标准，再重写提示词；可通过实验确定的选择要求实验验证，偏好类选择留给用户。不直接执行任务。
- 示例：

```text
/sharpen 编写脚本统计日志中的错误
```

### in-your-own-words

- 适用场景：任务复杂，需要先确认理解。
- 行为：复述用户目标与要解决的问题，然后等待确认或纠正。
- 示例：

```text
/in-your-own-words @src/parser.rs 将解析器改为流式处理
```

### humanizer-zh

- 适用场景：修改中文文本中的空话、套话与模板化表达。
- 行为：不增删事实，不改变确定程度。未附改写要求时，对技术与学术文本修改很少；建议注明目标读者与需修改的问题。默认只给修改建议，明确要求写回时才修改文件；代码块、命令、路径、链接与 YAML 头部保持不变。
- 示例：

```text
/humanizer-zh 改写以下段落。目标读者为不熟悉该课题的同行；将生造词和未解释的术语替换为通用表述，拆分长句，不新增事实。

<原文>
```

## 与内置命令组合

可在消息开头连续使用多个斜杠命令，按顺序生效。例如：

```text
/plan /grill-me <任务>
```

该组合先逐项确认需求，再生成实现计划，经确认后执行。

## 与其他版本的差异

- `reframe`、`sharpen`、`in-your-own-words` 的正文与 `claude-code/`、`zcode/` 相同，仅触发写法与配置不同。
- [codex/reframe](../codex/README.md) 为独立改编版本。
- `humanizer-zh` 删除了 Claude Code 专用的 `allowed-tools` 字段。
