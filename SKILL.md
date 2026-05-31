---
name: test-case-generator
description: >
  Generate comprehensive, detailed test cases from requirements documents (black-box testing) or
  codebase traversal (reverse-engineering functionality from source code). Use this skill whenever
  the user asks to write test cases, create test plans, generate testing documentation, design
  test coverage for features/modules, or mentions "测用例"/"测试计划"/"测试覆盖"/"黑盒测试".
  Also use when the user says they have a PRD/需求文档/需求规格说明书 and need tests, or have
  legacy code without documentation and want to derive test cases from it.
---

# Test Case Generator — Entry

> 这是一个 Skill-First 工程化架构的入口元规则层。**不处理任何业务逻辑**，只负责入口判定和路由。

## 1% 规则（核心原则）

> **只要你觉得某个子 skill 有 1% 的概率适用，你就必须先调用它。**

这条规则是为了对抗 Agent 最常见的失败模式：
- "这只是个简单问题，不需要走流程"
- "我先看看代码再说"
- "我记得 skill 的内容，不用重读"

在 test-case-generator 中，以上都属于绕流程走。**不允许靠感觉跳过子 skill。**

## 使用优先级

1. **用户明确指令** 最高 — 如果用户说"不用执行 playwright"，不做
2. **test-case-generator skills** 次之 — 流程由 skill 体系保证，不可随意跳过
3. **默认系统提示** 最低

> 用户决定 **WHAT**（哪些模块、什么粒度），Skill 体系决定 **HOW**（什么方法、什么顺序）。

## Process 优先声明

- **先走 process skill**（analyze-codebase / design-test-cases），再走具体操作
- 不允许跳过 process skill 直接执行 implementation / output 操作
- 即使只是"加几条用例"，也必须先经过入口判定，确认当前上下文后再路由

## 入口判定（关卡 1 — 必须先做）

在执行**任何操作之前**（包括查代码、问问题、浏览文件），先判定当前场景：

1. **用户是否有需求文档/需求规格说明书/PRD？** → 路由到 `skills/process/design-test-cases.md`
2. **用户是否有代码库但无文档？** → 路由到 `skills/process/analyze-codebase.md`
3. **用户两者都有？** → 混合模式：先 analyze-codebase 更新理解，再 design-test-cases
4. **不确定？** → 执行 `/brainstorm-test` 命令澄清

## 加载项目记忆

在路由到子 skill 之前，**必须先加载项目记忆**：

- 路径：`software-testing/memory/测试用例_项目记忆.md`
- 如果不存在，后续生成后需创建
- 读取后检查字符数，超过 2000 字提示用户压缩

## 禁止行为（违规后果）

以下行为均属违规。违反任何一条即视为流程失效，需立即纠正：

| 违规行为 | 后果 |
|----------|------|
| ❌ 不等入口判定就开始查看代码或写用例 | 停止当前动作，回到入口判定，重新走流程 |
| ❌ 觉得"这次太简单了不用"跳过子 skill | 记录到项目记忆（违规历史），强制加载子 skill |
| ❌ 绕过 `skills/quality/verify-coverage.md` 质量门 | 阻止输出，退回 design-test-cases 修正 |
| ❌ 不更新项目记忆就结束会话 | 标记会话为"未完成"，下次加载时提示 |
| ❌ 宣称完成但未提供验证证据 | 视为未完成，需补充验证结果后才能继续 |
| ❌ 将主会话历史直接传递给子 agent | 视为上下文污染，需重构精确上下文后再传递 |

## 路由规则

```
用户触发
  → 入口判定（关卡 1）
  → 加载项目记忆
  → 路由到对应 process skill
  → design-test-cases（无论哪种场景，最终都要经过此 skill）
  → verify-coverage（质量门，不可跳过）
       │
       ├─ ✅ 通过 → verification-before-completion（验证证据检查）
       │              │
       │              ├─ ✅ 通过 → 输出格式（markdown / excel / csv）
       │              │              → 更新项目记忆
       │              └─ ❌ 失败 → 记录失败原因 → 退回 design-test-cases 补充验证
       │
       └─ ❌ 不通过（1 项以上未标注理由）
              → 记录失败原因到项目记忆
              → 退回 design-test-cases 修正
              → 修正后重新走质量门
```

### 质量门失败处理协议

1. 将失败项、原因、修正建议记录到项目记忆
2. 退回 `design-test-cases` 进行修正
3. 修正后必须重新走 `verify-coverage` 质量门
4. 同一模块连续 3 次未通过质量门 → 标记为"高风险模块"并提示用户介入

## 兼容性

- 所有编辑器通用（Qoder, Cursor, Claude Code 等）
- 所有文件路径使用相对路径，基于项目根目录
- 测试产物统一输出到 `software-testing/output/YYYYMMDD_HHMMSS/`
- 项目记忆统一存放在 `software-testing/memory/`
