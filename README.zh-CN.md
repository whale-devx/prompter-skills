# Prompter

[English](README.md) · [ไทย](README.th.md) · **简体中文**

Prompter 把初步想法整理成一条可以直接交给同事或智能体的提示词。如果缺少的信息会改变任务方向，它会先问一个具体问题。

![从需求到提示词](docs/assets/prompt-flow.zh-CN.svg)

> **开发中 · 尚未正式发布。** 详见[兼容性记录](docs/COMPATIBILITY.md)和 [Codex 评估](evals/2026-11-30-codex.md)，了解已测试的环境及结果的适用范围。不同智能体上的运行表现和自动触发机制仍需更广泛的测试。

## 看个例子

**你的需求**

> 帮我写一条提示词，用来总结这份报告。

**Prompter** 谁会使用这份摘要？

**你的回答** 客服团队要用它安排下周的工作。

**可直接使用的提示词**

> 阅读所附报告，总结其中会影响客服团队下周工作的发现。

## 预览用法（正式发布前仍需验证）

在项目目录中运行以下命令，使用已测试的 CLI 版本为 Codex 和 Claude Code 安装该技能：

```bash
npx skills@1.9.0 add whale-devx/prompter-skills --skill prompter -a codex -a claude-code --copy -y
```

如果使用 GitHub Copilot CLI，请参阅[项目级安装和卸载试验](docs/COMPATIBILITY.md#github-copilot-cli-project-discovery)。

要卸载技能，请在同一个项目目录中运行：

```bash
npx skills@1.9.0 remove prompter -y
```

在敏感环境中安装前，请先审阅[技能说明](skills/prompter/SKILL.md)。如需手动安装，请按照宿主应用的本地安装指南操作。

在 OpenCode 项目中安装技能后，可在请求开头写上 `Load the installed prompter skill.`。这句话在[本地 Qwen3 测试](docs/COMPATIBILITY.md#unseen-handoffs-and-direct-tasks)中成功加载了 Prompter。

也可以用中文开头：**请先加载已安装的 prompter 技能，再处理以下请求。** 转交前请核对生成的指令；测试中助手额外添加了三个示例占位项。[测试记录](docs/COMPATIBILITY.md#thai-and-simplified-chinese-handoffs)

## Prompter 如何工作

1. **理解请求。** 明确背景、需要解决的问题和预期结果。
2. **查找缺口。** 检查缺失的需求、相互冲突的条件、假设和风险。
3. **澄清关键问题。** 只问可能改变结果的问题，并在相关时解释各个选项的取舍。
4. **定义任务。** 整理任务范围、需求、约束和验收标准。
5. **起草一条提示词。** 根据任务需要确定细节程度。
6. **检查提示词。** 核对它是否符合用户意图、能否用现有工具和权限执行，以及每项重要指令是否有据可查。
7. **交付审核。** 执行有实质影响的操作前，需要得到明确批准。

## 设计目标

- 提供一个可安装的技能 `prompter`。
- 无需额外技能、运行时依赖包、API 密钥或特定供应商的工具。
- 根据请求调整澄清问题，信息足够时即停止提问。
- 支持表述不完整或混用多种语言的请求，包括泰语和英语。
- 适用于软件、研究、写作、商业和规划任务。
- 采用可移植的 Agent Skills 格式，并记录已测试宿主的兼容性。

## 开发

```bash
python3 scripts/validate.py
```

验证脚本检查技能的元数据和评估用例结构。

- [研究综述](docs/RESEARCH.md)
- [产品需求](docs/REQUIREMENTS.md)
- [路线图和发布条件](ROADMAP.md)
- [评估方案](evals/README.md)
- [项目级安装兼容性](docs/COMPATIBILITY.md)
- [软件包安全与署名审查](docs/PACKAGE-REVIEW.md)
- [变更日志](CHANGELOG.md)
- [更多示例](examples/README.md)
- [面向开发智能体的项目说明](AGENTS.md)

## 许可证

[MIT](LICENSE)。软件包包含原创技能说明，文中引用的第三方项目用于研究参考。
