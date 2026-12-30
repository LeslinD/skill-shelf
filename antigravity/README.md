# Antigravity 技能说明

本目录适用于 Antigravity App、Antigravity CLI（`agy`）和 IDE 插件。

## 安装和加载

运行安装脚本：

```bash
./scripts/install.sh antigravity
```

也可以手动把需要的 skill 文件夹复制到 `~/.gemini/config/skills/`。App、CLI 和 IDE 插件都会读这个全局目录。如果只想在单个项目里用，放到项目根目录的 `.agents/skills/` 即可。

安装完成后：

- Antigravity App：新开对话就能看到。
- Antigravity CLI：在会话里输入 `/skills reload`，或者新开一个会话。

## 手动触发说明

这 4 个 skill 的文件头里都加了 `disable-model-invocation: true`。Antigravity 内置 skill 也用这个字段来避免自动触发，但官方文档里没有明确写明这一点。如果平时对话里发现某个 skill 没调用却自己运行了，先检查这个字段和 `description`。

## 每个 skill 怎么用

### reframe

什么时候用：想法还很模糊，或者不知道一个问题在专业领域叫什么，直接问 AI 容易跑偏。

它会做什么：先列出你的描述可能对应的两三个不同问题，选出最可能的一个，给出该领域的常用术语和相邻领域的做法，指出你没考虑到的地方，最后用更准确的说法重写你的描述。它只做分析，不会改文件或直接动手。

示例：

```text
/reframe 我想让 agent 帮我检查论文里的实验结论是不是说过头了
```

### sharpen

什么时候用：需求大方向已经明确，但只停留在表面，想让 AI 往深里做而不是把范围越做越大。

它会做什么：在重写提示词前，先说明这个领域的老手会多做哪些事、会从什么原始材料入手、用什么具体方法和工具、靠什么客观标准验收，再把你的原话改写成一段可直接执行的提示词。它只输出分析和改写结果，不会直接开始执行。

示例：

```text
/sharpen 帮我写一个脚本统计日志里的错误
```

### in-your-own-words

什么时候用：任务比较复杂，怕 AI 理解歪了直接改代码。

它会做什么：先用它自己的话复述它理解的目标和要解决的问题，停下来等你确认或纠正，不会擅自动手。

示例：

```text
/in-your-own-words @src/parser.rs 把这个解析器改成流式处理
```

### humanizer-zh

什么时候用：改掉中文文章、文档或 AI 回复里的空话、套话和模板化表达。

它会做什么：在不增删事实、不改变确定程度的前提下，调整别扭的句式和常见 AI 腔。注意直接输入 `/humanizer-zh <原文>` 时，它对技术和学术文本非常保守，几乎不改；写清读者是谁、想改掉什么问题，效果才明显。

示例（粘贴文本）：

```text
/humanizer-zh 改写下面这段，读者是不熟悉这个课题的同行。把生造词和没解释的术语换成常用说法，长句拆短，删掉空洞修饰，不要新增事实。

<粘贴你的原文>
```

如果要润色本地文件，默认它只给修改建议；明确写“直接写回文件”才会改文件，且代码块、命令、路径、链接和 YAML 头不会动：

```text
/humanizer-zh @notes.md 只改正文，直接写回文件。
```

## 和自带命令连用

Antigravity 支持在消息开头把多个 `/` 命令连着写：

- `/plan /grill-me <任务>`：先一问一答敲定细节，再出实现计划，等你确认后才改代码。
- `/reframe /humanizer-zh <想法>`：理论上可以让 `/reframe` 的输出同时按平实中文改写，不过这种连用我还没实测过，效果需要自己试。

## 和其他工具版本的区别

- `reframe`、`sharpen`、`in-your-own-words` 的正文与 Claude Code、ZCode 版相同，只差触发符号和各工具的配置字段。
- Codex 版的 `reframe` 是另一套单独改写的版本，说明见 [../codex/README.md](../codex/README.md)。
- 这里的 `humanizer-zh` 删掉了 Claude Code 专用的 `allowed-tools` 字段。
