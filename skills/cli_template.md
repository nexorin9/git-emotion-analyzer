# CLI 模板

适用于 Node.js / Python 命令行工具的基础结构。

## 推荐结构

```
project/
├── package.json  # 或 requirements.txt
├── bin/cli.js    # 或 src/main.py
├── lib/          # 核心逻辑
└── README.md
```

## 常用模式

- 使用 `argparse` (Python) 或 `commander` (Node.js) 解析参数
- 将业务逻辑放在 lib/，cli 只做入口
- 支持 `--help`、`--version`
