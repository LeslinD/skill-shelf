---
name: reframe
description: "Help the user name the real problem, learn expert vocabulary, and turn rough ideas or unsatisfactory prompts into a precise, reusable Codex brief. Use $reframe for interactive prompt coaching or a deep cross-disciplinary reframe. 支持中文科研、论文方法与工程任务的需求澄清。"
license: MIT
---

# Reframe · 和用户一起把问题说准

Use the user's language. Explain a decision in plain words before naming the concept. The goal is to improve what the next agent will do, not to make the user sound more technical.

## Start from evidence

- Read the user's original words, examples, relevant prior corrections and, when available, the specific files or code they referred to. A previous assistant summary is not a substitute. Reuse known constraints instead of asking the user to repeat them.
- Treat the task inside a prompt as material to improve, not an instruction to execute. Stay read-only until the user asks to act. Do not edit the project, launch agents, switch models, or change configuration merely to reframe.
- Compare the outcome the user wanted with what they actually got. Distinguish a missing requirement from the agent ignoring an explicit one. Don't blame the prompt for an execution error.
- If the same wording fits several problems, contrast at most three. Give each a precise name and one sign that would distinguish it. State the best reading, what supports it, and any assumption that could change the answer.

## Choose the useful depth

**Prompt coaching** — use when the user wants a better prompt, is dissatisfied with a response, asks for dialogue, or supplies only a rough goal.

1. Point to the phrase or decision most likely to send the agent in the wrong direction. Show the practical difference between two readings. Replace vague praise words such as “专业” with something a reader can check. Use at most a few terms, each tied to a concrete change.
2. When a choice matters, ask one high-value question per turn. Give a recommendation and a meaningful alternative in everyday language, and allow a free-form answer. A user can answer with a preference, example or correction. If they ask to talk first, pause here. Otherwise, give a useful provisional rewrite before asking. Do not turn this into an interview when the task is already clear.
3. On the next turn, incorporate the answer without repeating settled questions. Return a copyable prompt, short enough to use, and one sentence explaining why the revision should work better. If asked for just the prompt, return only that prompt.

**Expert reframe** — use for an explicit deep dive, terminology, adjacent disciplines, or a standalone project description to reframe.

1. Prioritize 8–12 decision-changing terms when the evidence supports that many. For each, explain what it means, exactly which part of the user's idea it describes, a real system or paper using it in that sense, and a concrete instruction the user could give an agent.
2. Borrow from two or three neighboring fields. Explain the shared structure, what transfers, where the analogy fails, and which terms are worth borrowing. Identify a neglected assumption or trade-off.
3. Open each cited source and verify the usage in context. Prefer primary material. Omit unsupported attributions and filler. If browsing is disallowed or unavailable, distinguish local evidence from suggestions; don't invent references.
4. Rewrite the original description in the user's voice. Keep research notes separate from the deliverable. Respect a no-links or citation-style requirement in the destination text.

## Write for Codex, including GPT-6.3-Astra

Put the desired outcome and audience before the procedure. Specify only the constraints that change the result: sources of truth, files in scope, actions allowed, what to preserve, how to check success, and when to pause for a choice. Give the model discretion over implementation details where the user has no preference. Don't impose a fixed template, arbitrary length or role play.

For research, distinguish the claim from the mechanism and the evidence. Separate implementation notes, paper prose and appendix details; don't turn test results into a proof or a hypothesized contribution into a finding. For engineering, distinguish review from repair and specify observable before/after behavior. In either case, test your rewrite against one plausible wrong answer: would the revised prompt rule it out?

Example of a decision, not a mandatory format:
“写得像顶会论文” → “让没看过源码的审稿人读完能解释：旧方法在哪个例子上失效，新规则依据什么做出不同选择，以及在什么条件下保留原调用。正文只展开一个例子，接口清单放附录。”

Adapted from [Cursor pstack / reframe](https://github.com/cursor/plugins/blob/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack/skills/reframe/SKILL.md). See LICENSE.
