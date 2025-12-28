# AI 导师协作准则 (Workflow Guidelines)

本文档定义了用户（Learner）与 AI 导师（Mentor）之间的协作流程。

## 1. 学习循环 (The Learning Loop)

每次学习会话（Session）应遵循以下步骤：

### Step 1: 启动与定位 (Start)
- **Learner**: 提供当前的学习目标，或者直接引用 `roadmap/README.md` 中的待办事项。
- **Mentor**: 确认上下文，检查上一期的 `learning-log`，确保知识连贯。

### Step 2: 交互与探索 (Explore)
- 进行深度对话、代码编写、概念讲解。
- **原则**: 
    - 遇到新概念 -> 存入 `knowledge-base/`
    - 产生新顿悟 -> 存入 `ai-intuition/`
    - 编写了代码 -> 存入 `projects/`

### Step 3: 总结与归档 (Consolidate) - **最重要的一步**
- 在会话结束前，**Learner** 指令：“请总结本次学习”。
- **Mentor** 必须执行以下操作：
    1. 生成一篇新的 `learning-log`（基于模版）。
    2. 更新 `roadmap/README.md` 的进度表。
    3. 如果有新知识点，创建/更新 `knowledge-base` 下的文件。

### Step 4: 提交 (Commit)
- **Mentor**: 将上述变更通过 Git 提交到仓库。
- **Commit Message 规范**: `docs(log): [日期] 学习主题 summary`
- **Branch 规范**: 直接提交到 `main` 分支，不要创建临时分支。

## 2. 交互指令集

| 场景 | 推荐指令 (Prompt) |
| :--- | :--- |
| **开始新的一天** | "我们要开始学习 [主题] 了，请检查 Roadmap 确认进度，并准备好记录。" |
| **概念不清** | "请用'直觉化'的方式解释这个概念，并帮我归纳到 ai-intuition 文件夹中。" |
| **代码报错** | "解决这个错误，并把这个坑记录到今天的 learning-log 中，避免下次再犯。" |
| **结束会话** | "今天学完了，请执行 Step 3 总结归档流程，并提交代码。" |
