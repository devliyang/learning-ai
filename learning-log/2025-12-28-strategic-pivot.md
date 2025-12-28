# 2025-12-28 方向校准：从调包侠到 AI 应用架构师

## 🎯 核心问题 (The Problem)
初期的学习路线过于偏向“工具使用”（API 调用）或“底层微调”，偏离了我的真实目标。
**关键问题**：如何重新定义学习方向，使其聚焦于 **AI Native 应用架构 (Application Architecture)**，掌握利用 AI 解决实际问题的 Pattern 和 Intuition？

## 🧠 模式与策略 (Patterns & Strategies)
确立了 **"AI Application Engineering"** 的核心学习框架：

1.  **Architecture over API**: 不纠结于 API 语法，关注系统设计（RAG Pipeline, Agentic Workflows）。
2.  **Intuition over Math**: 不深究数学推导，建立对模型能力边界的直觉（Mental Models）。
3.  **Engineering over Scripts**: 强调工程化（Evals, Tracing, UX），而非简单的脚本编写。
4.  **Protocol Driven**: 建立了严格的 `WORKFLOW.md` 和 `SESSION_STATE.md` 机制，解决上下文丢失和学习碎片化问题。

## 💡 直觉构建 (Intuition Builder)
> 关于“学习方向”本身的直觉转变

*   _Before_: 以为学 AI 就是学 Python 库、调 API、或者训练模型。
*   _After_: 理解到 AI 应用开发更像是一个 **"系统集成与概率管理"** 的工程。核心在于：
    *   如何用 **Pattern** (如 RAG, ReAct) 规避模型的短板。
    *   如何用 **Eval** 量化模型的不确定性。

## 🧠 元认知：学习方法论 (Meta-Learning Methodology)
> 关于"如何学习 AI"的思考过程记录（显性化思维链路）

### 1. 自动化记录 (Proactive Documentation)
用户提出了一个关键的学习范式需求：**“过程即知识”**。
*   **Problem**: 学习过程中的思考链路（Thinking Process）往往是隐形的、易失的。通常我们只记录结果（结论），而丢失了“为什么这么想”的推导过程。
*   **Solution**: 升级 Workflow 为 **"Proactive Documentation"**。AI 需在对话过程中捕捉这些隐性链路，自动归档。
*   **Why**: 这种“思维显性化”对于复盘和传授经验至关重要。

### 2. 信息架构 (Information Architecture)
面对复杂的目录结构，建立了清晰的**“关注点分离” (Separation of Concerns)** 准则：
*   **Daily View (战术层)**:
    *   `roadmap/README.md`: 导航图（Where am I?）
    *   `experiments/`: 演兵场（Hands-on / 最小验证）
*   **Review View (战略层)**:
    *   `ai-intuition/`: 心智模型沉淀（The "Why"）
    *   `knowledge-base/patterns/`: 战术手册（The "How"）
*   **System View (后勤层)**:
    *   `WORKFLOW.md`, `SESSION_STATE.md`: 维持系统运转的底层协议。

## 💡 直觉修正 (Intuition Correction)
> 记录于 2025-12-28，关于项目目标的二次对齐。

**Critical Adjustment**:
用户明确指出，之前的方向（AI Application Engineering）仍带有过重的“工程师思维”（Engineering Mindset），偏离了**“认知构建”（Cognitive Construction）**的核心目标。

*   **Misconception**: 以为用户想学 API 调用、工程化部署、CI/CD。
*   **True Goal**:
    1.  **Theory**: 学习 AI 基础理论（如 Transformer 本质）。
    2.  **Intuition**: 建立自己独有的 AI 认知体系（知行合一）。
    3.  **Exploration**: 在此基础上探索 AI 落地的方向（Patterns）。

**Action Taken**:
执行了 Deep Clean，移除了 `.gitignore`, `.env`、以及旧的代码实战目录等工程杂项，新建 `experiments/` 用于验证性探索（以当前仓库结构为准）。

## 🔬 实验与验证 (Experiments & Evals)
**实验对象**: 本项目的 Git 仓库结构。

**重构动作**:
1.  **Roadmap 重写**: 从 API/LangChain 教程风格，转变为 P0(Intuition) -> P1(RAG) -> P2(Agents) -> P3(Evals) 的架构师进阶路线。
2.  **知识库细分**: 增加 `patterns`, `engineering`, `evals` 目录。
3.  **安全增强**: 配置 `.gitignore` 防止 Key 泄露。
4.  **上下文机制**: 引入 `SESSION_STATE.md` 作为 AI 的“外部存储”，解决多轮对话健忘问题。

**验证结果**: 
- `git status` 显示结构已对齐。
- `WORKFLOW.md` 已包含“权威信源验证”和“苏格拉底式提问”规则。

## 🧱 待办与复习 (Next Steps)
- [ ] **正式开启 P0**: 探讨 LLM 的核心直觉（搜索引擎 vs 实习生）。
- [ ] **完善直觉库**: 将关于 LLM 本质的讨论沉淀到 `ai-intuition/`。
