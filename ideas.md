# Phase 1 Exploration - 创意爆发

## Step 1：奇怪问题列表

1. **问题**：是否可以通过 Git commit 频率、时间戳和消息长度推测开发者的情绪状态？
   - **why_interesting**：情绪是主观的，但可以通过行为模式量化
   - **exploration_method**：分析 GitHub 公开仓库的 commit 历史

2. **问题**：如果把代码注释当作语言语料训练模型，是否能重构出代码的"意图"？
   - **why_interesting**：注释可能揭示开发者未表达的思考
   - **exploration_method**：自然语言处理 + 代码分析

3. **问题**：是否可以通过数据库表名和字段名的命名模式自动推测业务领域？
   - **why_interesting**：命名习惯往往反映业务逻辑
   - **exploration_method**：模式识别 + 数据库 schema 分析

4. **问题**：如果把系统日志当作语言训练的模型，是否能预测未来的错误？
   - **why_interesting**：日志是系统状态的连续流，可能有预测价值
   - **exploration_method**：时序分析 + 自然语言处理

5. **问题**：是否可以通过 Python import 关系重建项目的架构依赖图？
   - **why_interesting**：import 隐式依赖比文档更真实
   - **exploration_method**：静态分析 + 图构建

6. **问题**：如果让 AI 自动分析自己的代码复杂度，是否会发现"自指"的悖论？
   - **why_interesting**：代码分析工具自身的分析逻辑
   - **exploration_method**：元编程 + 复杂度算法

7. **问题**：是否可以通过代码的"熵"（混乱度）预测项目的维护成本？
   - **why_interesting**：熵是系统状态的无序度，与维护成本相关
   - **exploration_method**：代码复杂度分析 + 维护成本数据

8. **问题**：如果让程序自动分析自己的代码路径，是否能发现未使用的函数？
   - **why_interesting**：自分析可能发现文档未记录的隐藏问题
   - **exploration_method**：路径追踪 + 静态分析

9. **问题**：是否可以通过 CI/CD 流水线的失败率预测项目的健康状态？
   - **why_interesting**：CI/CD 是开发流程的"心跳"
   - **exploration_method**：数据分析 + 流水线日志分析

10. **问题**：如果把代码提交当作"对话"，是否能分析开发团队的合作模式？
    - **why_interesting**：代码提交是团队协作的显式记录
    - **exploration_method**：自然语言分析 + 社会网络分析

## Step 2：项目创意列表

### 项目 1：Git Emotion Analyzer
- **title**: Git Emotion Analyzer
- **description**: 通过分析 GitHub 仓库的 commit 历史（频率、时间戳、消息长度、关键词）来推测开发者的情绪状态
- **project_type**: 自动化脚本
- **novelty**: 7（结合 Git 分析 + 情绪识别）
- **feasibility**: 9（数据获取容易，算法简单）
- **weirdness**: 8（将技术行为量化为情绪）

### 项目 2：Code Intent Transformer
- **title**: Code Intent Transformer
- **description**: 将代码注释转化为"意图"向量，探索注释与代码实现的语义关系
- **project_type**: AI 实验
- **novelty**: 8（注释→意图的语义映射）
- **feasibility**: 8（需要训练模型）
- **weirdness**: 7（注释的深层语义）

### 项目 3：Database Business Predictor
- **title**: Database Business Predictor
- **description**: 通过分析数据库 schema 的命名模式，自动推测业务领域和功能模块
- **project_type**: 数据分析
- **novelty**: 6（schema→业务推理）
- **feasibility**: 9（模式匹配）
- **weirdness**: 6（命名习惯的推断）

### 项目 4：Log Language Model
- **title**: Log Language Model
- **description**: 使用系统日志作为语料训练自然语言模型，探索日志的预测能力
- **project_type**: AI 实验
- **novelty**: 7（日志→预测）
- **feasibility**: 8（数据容易获取）
- **weirdness**: 7（日志的"语言性"）

### 项目 5：Import Dependency Visualizer
- **title**: Import Dependency Visualizer
- **description**: 通过分析 Python import 关系自动重建项目的架构依赖图
- **project_type**: 可视化工具
- **novelty**: 6（import→架构）
- **feasibility**: 9（静态分析）
- **weirdness**: 5（相对常见）

### 项目 6：Code Entropy Calculator
- **title**: Code Entropy Calculator
- **description**: 计算代码的"熵"（混乱度），预测项目的维护成本
- **project_type**: 工具
- **novelty**: 6（熵→维护成本）
- **feasibility**: 8（复杂度分析）
- **weirdness**: 5（熵的概念）

### 项目 7：Self-Analysis Bot
- **title**: Self-Analysis Bot
- **description**: 让 AI 自动分析自己的代码，发现未使用的函数和隐藏问题
- **project_type**: 自动化脚本
- **novelty**: 7（自指分析）
- **feasibility**: 8（静态分析）
- **weirdness**: 8（元编程）

### 项目 8：CI/CD Health Monitor
- **title**: CI/CD Health Monitor
- **description**: 通过分析 CI/CD 流水线的失败率、时间和模式，预测项目健康状态
- **project_type**: 监控工具
- **novelty**: 6（CI/CD→健康）
- **feasibility**: 9（数据容易获取）
- **weirdness**: 5（相对常见）

### 项目 9：Commit Conversation Analyzer
- **title**: Commit Conversation Analyzer
- **description**: 将代码提交当作对话，分析开发团队的合作模式和协作效率
- **project_type**: 自动化脚本
- **novelty**: 8（提交→协作模式）
- **feasibility**: 7（需要社会网络分析）
- **weirdness**: 7（团队协作的量化）

### 项目 10：Code Path Explorer
- **title**: Code Path Explorer
- **description**: 让程序自动分析自己的代码路径，发现未使用的函数和死代码
- **project_type**: 自动化脚本
- **novelty**: 6（路径追踪）
- **feasibility**: 9（静态分析）
- **weirdness**: 5（相对常见）

## Step 3：反向创意（Anti-Idea）

### 项目 1：Git Emotion Analyzer → 反向

**普通项目**：Git Emotion Analyzer - 分析 commit 频率和消息来推测情绪

**反向思考**：如果情绪不是"推测"的，而是"生成"的？

**反向项目**：AI Commit Emotion Generator
- **description**: 根据开发者当前的情绪状态，自动生成符合该情绪的 commit 消息
- **novelty**: 7（情绪→消息生成）
- **feasibility**: 8（文本生成）
- **weirdness**: 7（情绪的生成）

### 项目 3：Database Business Predictor → 反向

**普通项目**：Database Business Predictor - 通过 schema 推测业务

**反向思考**：如果业务不是"推测"的，而是"反向生成"的？

**反向项目**：Business Schema Generator
- **description**: 根据业务需求，自动生成符合业务逻辑的数据库 schema
- **novelty**: 8（需求→schema）
- **feasibility**: 7（需要领域知识）
- **weirdness**: 6（schema 反向生成）

## 创意评分

| 项目 | novelty | feasibility | weirdness | score |
|------|---------|-------------|-----------|-------|
| Git Emotion Analyzer | 7 | 9 | 8 | **24** |
| Code Intent Transformer | 8 | 8 | 7 | **23** |
| Log Language Model | 7 | 8 | 7 | **22** |
| Commit Conversation Analyzer | 8 | 7 | 7 | **22** |
| AI Commit Emotion Generator | 7 | 8 | 7 | **22** |
| Business Schema Generator | 8 | 7 | 6 | **21** |
| Self-Analysis Bot | 7 | 8 | 8 | **23** |
| Database Business Predictor | 6 | 9 | 6 | **21** |
| Code Entropy Calculator | 6 | 8 | 5 | **19** |
| CI/CD Health Monitor | 6 | 9 | 5 | **20** |
| Import Dependency Visualizer | 6 | 9 | 5 | **20** |
| Code Path Explorer | 6 | 9 | 5 | **20** |

## 选择理由

**前 2 个项目**（score 最高的）：

1. **Git Emotion Analyzer**（24分）- 自动化脚本
   - novelty + feasibility + weirdness 组合最佳
   - 可以使用 GitHub API 获取数据
   - 实现难度适中

2. **Code Intent Transformer**（23分）- AI 实验
   - 注释→意图的语义映射很有趣
   - 可以探索注释与代码的深层关系
   - 适合 AI 实验

**最终选择**：Git Emotion Analyzer（因为 novelty + feasibility 更高，且属于自动化脚本，更适合快速验证）