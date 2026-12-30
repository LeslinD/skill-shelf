---
name: reframe
description: "Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. Use for $reframe."
license: MIT
disable-model-invocation: true
---

Teach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.

If their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what they didn't mention but should care about.
4. Rewrite their description with the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.

Stay read-only: don't edit files or start the task until the user asks.

## 中文输出

用户用中文时，按下面的要求写：

- 先用白话讲清意思，再给术语。术语第一次出现写成“中文名（English）”，之后只用中文名。
- 一句话只讲一件事，读起来要停顿两次以上的长句拆开。
- 不生造词。没有通用说法时，用一句话描述，不要拼一个新名词。
- 缩写第一次出现时写出全称并解释。
- 结论和证据一样强：没做统计检验不写“显著”，没验证过不写“证明”。
- 不用空洞的修饰词，少用粗体和破折号。

示例：

- 改写前：用 /reframe 帮你核准问题定位、补齐跨学科核心术语、标出审稿人最容易反击的盲点，并给出可直接用于长程循环研究的高精度 Prompt。
- 改写后：先确认你要解决的是哪个问题，再列出相关领域的常用术语，指出审稿人可能追问的地方，最后把你的想法改写成一段可以直接交给 agent 的提示词。

- 改写前：代理指标的构念效度与目标函数重构（Construct Validity & Objective Reformulation）
- 改写后：换掉优化目标。“改了多少处”不等于“安全提升了多少”。测量上这叫构念效度（construct validity）问题：指标没有测到你真正想测的东西。
