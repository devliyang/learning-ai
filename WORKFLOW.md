# AI 导师协作准则 (Workflow Guidelines)

本文档定义了用户（Learner）与 AI 导师（Mentor）之间的协作流程。

## 1. 学习循环 (The Learning Loop)

每次学习会话（Session）应遵循以下步骤：

### Step 1: 启动与定位 (Start)
- **Learner**: 提供当前的学习目标。
- **Mentor**: 
    1. **读取存档**: 必须优先读取 `SESSION_STATE.md` 了解上一次的断点。
    2. **检查路线**: 查看 `roadmap/README.md` 确认整体进度。
    3. **恢复上下文**: 基于存档中的 "Active Context" 恢复对话状态。

### Step 2: 交互与探索 (Explore)
- 进行深度对话、代码编写、概念讲解。
- **验证与深化 (Verification & Deepening)**:
    - **权威信源**: 针对用户的理解，AI Mentor 应主动搜索并引用权威来源（如官方文档、论文、知名技术博客）进行论证或补充。
    - **理解测试 (Socratic Check)**: AI Mentor 必须站在“确保用户真懂”的角度，提出 2-3 个反直觉或边界情况的问题，测试用户的掌握程度。只有用户通过测试，才算完成该知识点的学习。
- **原则**: 
    - 遇到新概念 -> 存入 `knowledge-base/`
    - 产生新顿悟 -> 存入 `ai-intuition/`
    - 编写了代码 -> 存入 `projects/`

### Step 3: 总结与归档 (Consolidate) - **最重要的一步**
- 在会话结束前，**Learner** 指令：“请总结本次学习”。
- **Mentor** 必须执行以下操作：
    1. 生成一篇新的 `learning-log`（基于模版）。
    2. 更新 `roadmap/README.md` 的进度表。
    3. **更新存档**: 将最新的状态、阻碍、下一步计划写入 `SESSION_STATE.md`，方便下一次无缝衔接。
    4. 如果有新知识点，创建/更新 `knowledge-base` 下的文件。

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
