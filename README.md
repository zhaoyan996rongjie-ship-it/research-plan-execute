# Research Plan Execute — Codex Skill

把“ChatGPT 负责研究和规划、Codex 负责执行和开发”的工作流固化为可重复使用的 Codex Skill。

## 安装

### 项目级安装（推荐用于单个项目）

将整个 `research-plan-execute` 文件夹复制到：

```text
<项目根目录>/.agents/skills/research-plan-execute/
```

### 用户级安装（适用于所有项目）

将整个文件夹复制到：

```text
~/.agents/skills/research-plan-execute/
```

Codex 通常会自动检测新 Skill；未出现时重启 Codex。

## 调用示例

```text
$research-plan-execute
请阅读当前目录中的研究报告，整理网站功能架构和开发计划，选择需要的 Skills，然后分阶段完成项目。每个阶段运行测试并更新进度文档。
```

只有一个模糊想法时也可以使用：

```text
$research-plan-execute
我想制作一个面向大学生的英语能力训练网站。先生成研究问题和需求简报，再完成研究、技术选型、执行计划和项目开发。
```

## 默认产物

```text
docs/project-workflow/
├── 01-project-brief.md
├── 02-research-report.md
├── 03-execution-plan.md
├── 04-progress.md
└── 05-decisions.md
```

## 初始化模板

```bash
python .agents/skills/research-plan-execute/scripts/init_project_workflow.py \
  --project-name "英语能力训练网站" \
  --output-dir .
```
