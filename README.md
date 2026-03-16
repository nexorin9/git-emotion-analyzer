# Git Emotion Analyzer

通过分析 GitHub 仓库的 commit 历史来推测开发者的情绪状态。

## 项目简介

Git Emotion Analyzer 是一个研究型工具，通过分析代码提交的历史记录（提交信息、提交频率、提交时间等），尝试推测开发者的情绪状态。

## 功能特性

- 📊 从 GitHub API 获取仓库的 commit 历史
- 🧠 使用预训练的情绪分析模型（Hugging Face Transformers）
- 🔍 提取 commit 历史的各种特征（频率、时间、长度、关键词等）
- 📈 聚合情绪分析结果，生成情绪时间线
- 💻 命令行接口支持多种输出格式（JSON、CSV、Table）
- 📁 支持本地 Git 仓库分析
- 📊 可选的可视化功能（情绪时间线图表）

## 安装

```bash
# 克隆项目
git clone <repository-url>
cd round_002_20260307_022605

# 安装依赖
pip install -r requirements.txt
```

## 配置

### GitHub API Token（可选但推荐）

为了提高 API 限制，建议配置 GitHub Personal Access Token：

1. 创建 Personal Access Token：https://github.com/settings/tokens
2. 选择 `repo` 权限
3. 设置环境变量：

```bash
# Windows (PowerShell)
$env:GITHUB_TOKEN = "your_token_here"

# Linux/Mac
export GITHUB_TOKEN="your_token_here"
```

### 安装依赖

```bash
# 安装所有依赖
pip install -r requirements.txt
```

### 使用示例数据

项目包含示例数据，用于测试和演示：

```bash
# 运行示例脚本
python examples/example_usage.py
```

## 使用方法

### 命令行接口

```bash
# 分析 GitHub 仓库
python -m src.cli --owner octocat --repo Hello-World --output results.json

# 指定时间范围
python -m src.cli --owner octocat --repo Hello-World --since 2024-01-01 --until 2024-12-31

# 输出为 CSV 格式
python -m src.cli --owner octocat --repo Hello-World --output results.csv --format csv

# 使用本地 Git 仓库
python -m src.cli --local /path/to/repo --output results.json

# 生成情绪时间线图表
python -m src.cli --owner octocat --repo Hello-World --plot --output results.json
```

### 参数说明

| 参数 | 说明 | 必需 |
|------|------|------|
| `--owner` | GitHub 用户名 | 是（GitHub 模式） |
| `--repo` | 仓库名称 | 是（GitHub 模式） |
| `--local` | 本地 Git 仓库路径 | 是（本地模式） |
| `--since` | 开始日期（YYYY-MM-DD） | 否 |
| `--until` | 结束日期（YYYY-MM-DD） | 否 |
| `--output` | 输出文件路径 | 是 |
| `--format` | 输出格式：json/csv/table | 否（默认 json） |
| `--plot` | 生成情绪时间线图表 | 否 |

## 项目结构

```
round_002_20260307_022605/
├── src/
│   ├── fetcher.py          # GitHub API 客户端
│   ├── extractor.py        # 特征提取器
│   ├── analyzer.py         # 情绪分析器
│   ├── aggregator.py       # 数据聚合器
│   ├── cli.py              # 命令行接口
│   ├── local_git_fetcher.py # 本地 Git 仓库支持
│   └── visualizer.py       # 可视化工具
├── examples/               # 示例数据和使用脚本
├── requirements.txt        # Python 依赖
├── .gitignore             # Git 忽略文件
├── task.json              # 任务定义
├── progress.txt           # 执行进度
└── README.md              # 项目说明
```

## 技术栈

- **GitPython**: 本地 Git 仓库操作
- **Requests**: HTTP 请求
- **Transformers**: Hugging Face 情绪分析模型
- **PyTorch**: 深度学习框架
- **Matplotlib**: 数据可视化

## 依赖项

```
gitpython>=3.1.40
requests>=2.31.0
transformers>=4.35.0
torch>=2.1.0
scikit-learn>=1.3.0
matplotlib>=3.7.0
```

## 示例

详细使用示例请参考 `examples/` 目录。

## 注意事项

- GitHub API 有速率限制（未认证：60 次/小时，认证：5000 次/小时）
- 情绪分析模型可能对某些语言或技术术语不够准确
- 本地 Git 仓库分析需要安装 GitPython

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
