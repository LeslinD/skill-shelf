# ZCode 技能说明

本目录适用于智谱 ZCode。这部分配置根据 ZCode 文档整理，没有在本机实测过。

## 安装和启用

运行安装脚本：

```bash
./scripts/install.sh zcode
```

默认安装到 `~/.zcode/skills/`（全局生效）；如果只想在单个项目里用，把 skill 文件夹复制到项目根目录的 `.zcode/skills/`。

文件放好后，打开 ZCode 客户端，进入“设置 → 技能”，点击刷新并把对应的 skill 设为启用。调用时在输入框里输入 `$名字`，例如 `$reframe`。

## 适配说明

- `reframe`、`sharpen`、`in-your-own-words` 的 `description` 里把触发写法改成了 `$名字`。
- `humanizer-zh` 删掉了 Claude Code 专用的 `allowed-tools` 字段，正文未改。
- 4 个 skill 都保留了 `disable-model-invocation: true`，但 ZCode 是否识别这个字段还不确定。如果实际使用时发现不需要手动触发也会自动运行，可以在 ZCode 的技能列表里按需开关，或告诉我再调整。

## 每个 skill 怎么用

四个 skill 的场景和写法与 [../antigravity/README.md](../antigravity/README.md) 一致，前缀用 `$`：

```text
$reframe 我想让 agent 帮我检查论文里的实验结论是不是说过头了
```

```text
$sharpen 帮我写一个脚本统计日志里的错误
```

```text
$in-your-own-words 把 src/parser.rs 里的解析器改成流式处理
```

```text
$humanizer-zh 改写下面这段，读者是不熟悉这个课题的同行。把生造词换成常用说法，长句拆短，不要新增事实。

<粘贴你的原文>
```
