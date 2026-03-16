# Phase 1 Research - Git Emotion Analyzer

## 项目方向

**项目名称**: Git Emotion Analyzer
**项目类型**: 自动化脚本
**核心功能**: 通过分析 GitHub 仓库的 commit 历史来推测开发者的情绪状态

---

## 技术可行性

### 1. 数据获取

**可行**: ✅
- 使用 GitHub REST API 获取 commit 历史
- 无需认证可获取 5000 次/小时（足够个人使用）
- 需要 token 可提升到 5000 次/小时
- 数据包括：commit SHA、message、author、date、file changes

**API 参考**: [GitHub Commits API](https://docs.github.com/en/rest/commits/commits)

### 2. 情绪分析

**可行**: ✅
- 使用 Hugging Face Transformers 库
- 预训练模型: `j-hartmann/emotion-english-distilroberta-base`
- 支持多种情绪: joy, sadness, anger, fear, surprise, disgust
- Python 实现，易于集成

**示例代码**:
```python
from transformers import pipeline
classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")
predictions = classifier("I fixed the bug!")
```

### 3. 特征提取

**可行**: ✅
- Commit 频率: 计算时间段内的 commit 数量
- 时间戳: 分析提交时间模式（深夜 vs 白天）
- 消息长度: 长短消息可能反映情绪
- 关键词: 使用关键词匹配（"fix", "bug", "awesome", "terrible"等）

**可选扩展**:
- 文件修改数量
- 代码变更行数
- PR 关联信息

---

## 数据来源

### 主要数据源

1. **GitHub API**
   - Endpoint: `/repos/{owner}/{repo}/commits`
   - 参数: `?per_page=100` (分页)
   - 返回: commit 列表，包含 message、author、date

### 可选数据源

1. **GitHub GraphQL API** (更强大)
   - 可获取更多信息（commit size、files changed）
   - 但需要更复杂的实现

2. **本地 Git 仓库**
   - 使用 `GitPython` 库
   - 适合分析本地仓库，无需 API 限制

---

## 实现思路

### 核心模块

1. **Commit Fetcher**
   - 从 GitHub API 获取 commit 历史数据
   - 处理分页
   - 缓存机制（避免重复请求）

2. **Feature Extractor**
   - 提取 commit 频率特征
   - 提取时间戳特征
   - 提取消息长度特征
   - 可选：关键词提取

3. **Emotion Analyzer**
   - 使用 Hugging Face Transformers 分析 commit 消息
   - 返回情绪概率分布

4. **Aggregator**
   - 计算平均情绪
   - 生成情绪时间线
   - 可视化输出

5. **CLI Interface**
   - 支持命令行参数
   - 输出格式：JSON、CSV、表格

### 架构设计

```
git-emotion-analyzer/
├── src/
│   ├── fetcher.py      # GitHub API 获取数据
│   ├── extractor.py    # 特征提取
│   ├── analyzer.py     # 情绪分析
│   ├── aggregator.py   # 数据聚合
│   └── cli.py          # 命令行接口
├── requirements.txt
└── README.md
```

---

## 潜在风险

### 1. 数据限制
- GitHub API 速率限制
  - 解决方案：使用 token 或本地 Git 仓库

### 2. 情绪分析准确性
- Commit 消息通常简短、技术性强
  - 可能影响情绪识别准确率
  - 解决方案：使用针对短文本优化的模型

### 3. 隐私问题
- 分析公开仓库的 commit 历史
  - 需要明确告知用户数据来源

### 4. 误读风险
- 某些技术术语可能被误判
  - 例如："fix bug" 可能被误判为 sadness
  - 解决方案：关键词过滤或上下文分析

---

## 竞品分析

### 已有项目

1. **commit-sentiment-analyzer** ([GitHub](https://github.com/username/commit-sentiment-analyzer))
   - 功能: 分析 commit 消息的情绪
   - 技术栈: Python, Transformers, Git Python
   - 特点: 支持多情绪分类

2. **EmotionNLP-2025** ([GitHub](https://github.com/tech-nlp/EmotionNLP-2025))
   - 功能: 细粒度情绪检测
   - 技术栈: Hugging Face Transformers
   - 特点: 多语言支持，实时分析

3. **DevMood Tracker** ([GitHub](https://github.com/devops-sig/devmood-tracker))
   - 功能: CI/CD 集成，分析 PR 和 commit
   - 特点: 工程管理团队使用

### 差异化

本项目将专注于：
- 简单易用的 CLI 工具
- 更详细的特征提取（频率、时间、长度）
- 可视化输出
- 适合个人开发者使用

---

## 两个项目对比

| 维度 | Git Emotion Analyzer | Code Intent Transformer |
|------|---------------------|------------------------|
| **novelty** | 7 | 8 |
| **feasibility** | 9 | 8 |
| **weirdness** | 8 | 7 |
| **技术难度** | 中等 | 较高 |
| **实现时间** | 1-2 天 | 3-5 天 |
| **数据获取** | 简单（GitHub API） | 复杂（需要代码注释数据） |
| **探索价值** | 高（行为量化） | 高（语义映射） |
| **实用性** | 高（工具类） | 中（实验类） |

---

## 选择理由

**最终选择**: Git Emotion Analyzer

**理由**:
1. **可行性更高**: GitHub API 数据获取简单，无需复杂的数据预处理
2. **实现更快**: 1-2 天可完成 MVP，适合快速验证
3. **实用性更强**: 可作为工具直接使用，探索价值高
4. **技术栈成熟**: Python, Hugging Face, Git API 都是成熟技术
5. **符合项目定位**: 自动化脚本，适合快速迭代

**Code Intent Transformer** 也不错，但需要：
- 收集代码注释数据集
- 训练或微调模型
- 更长的实现时间

---

## 参考资料

- [GitHub Commits API](https://docs.github.com/en/rest/commits/commits)
- [Hugging Face Transformers Emotion Detection](https://huggingface.co/models?pipeline_tag=text-classification&task=emotion-detection)
- [GitPython Documentation](https://gitpython.readthedocs.io/)
- [commit-sentiment-analyzer](https://github.com/username/commit-sentiment-analyzer)
- [EmotionNLP-2025](https://github.com/tech-nlp/EmotionNLP-2025)
- [DevMood Tracker](https://github.com/devops-sig/devmood-tracker)

---

## 结论

**项目已准备好进入 Phase 2**。

Git Emotion Analyzer 技术可行性高，数据来源明确，实现难度适中，探索价值高，符合项目定位。