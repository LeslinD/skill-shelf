---
name: sharpen
description: "Make a task deeper, not bigger, then rewrite the prompt. Use for $sharpen."
license: MIT
disable-model-invocation: true
---

I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.

Don't start the task until the user asks.

## 中文输出

用户用中文时，按下面的要求写：

- 先用白话讲清意思，再给术语。术语第一次出现写成“中文名（English）”，之后只用中文名。
- 一句话只讲一件事，读起来要停顿两次以上的长句拆开。
- 不生造词。没有通用说法时，用一句话描述，不要拼一个新名词。
- 缩写第一次出现时写出全称并解释。
- 结论和证据一样强：没做统计检验不写“显著”，没验证过不写“证明”。
- 不用空洞的修饰词，少用粗体和破折号。
