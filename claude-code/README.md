# Claude Code 技能说明

本目录适用于 Claude Code。

## 安装和调用

运行安装脚本：

```bash
./scripts/install.sh claude-code
```

默认安装到 `~/.claude/skills/`（全局生效）；如果只想在单个项目里用，把 skill 文件夹复制到项目根目录的 `.claude/skills/`。

调用方式是在输入框里输入 `/名字`，例如 `/reframe`、`/sharpen`、`/in-your-own-words`、`/humanizer-zh`。

## 和其他版本的区别

- `disable-model-invocation: true` 是 Claude Code 的官方字段，4 个 skill 都已加上，默认仅手动调用。
- `humanizer-zh` 保留了上游原有的 `allowed-tools`（`Read`、`Write`、`Edit`、`AskUserQuestion`，都是 Claude Code 的原生工具名），只在 `description` 下面补了一行 `disable-model-invocation: true`。
- `pstack` 原生支持 Claude Code。如果你更想用原版英文、不要中文输出规范，也可以直接拿 [../third-party/pstack/](../third-party/pstack/) 和 [../third-party/humanizer-zh/](../third-party/humanizer-zh/) 里的原样副本使用。

## 每个 skill 怎么用

四个 skill 的场景和写法与 [../antigravity/README.md](../antigravity/README.md) 一致：

```text
/reframe 我想让 agent 帮我检查论文里的实验结论是不是说过头了
```

```text
/sharpen 帮我写一个脚本统计日志里的错误
```

```text
/in-your-own-words 把 src/parser.rs 里的解析器改成流式处理
```

```text
/humanizer-zh 改写下面这段，读者是不熟悉这个课题的同行。把生造词换成常用说法，长句拆短，不要新增事实。

<粘贴你的原文>
```

润色本地文件时，默认只给建议；明确说明“直接写回文件”才会改文件，代码块、命令、路径、链接和 YAML 头不会动。
