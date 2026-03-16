# AI 实验模板

适用于 LLM、AI 小实验、模型调用等。**语言不限**：Python、Node.js、Shell 等均可。

## 推荐结构

```
experiment/
├── main.*     # 或 index.js、run.sh 等
├── 依赖文件   # package.json、requirements.txt 等
├── .env.example   # API key 占位
└── README.md
```

## 常用模式

- 环境变量读取 API key
- 简单 prompt 模板
- 流式/非流式输出
- 支持 `--model`、`--prompt` 参数
