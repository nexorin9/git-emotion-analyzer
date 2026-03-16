# 数据分析模板

适用于数据处理、分析、可视化项目。**语言不限**：Python、Node.js、R、Go 等均可。

## 推荐结构

```
analysis/
├── main.*     # 或 index.js、script.R、analysis.go 等
├── 依赖文件   # package.json、requirements.txt、go.mod 等
├── data/      # 数据目录
└── README.md
```

## 常用模式

- 读取 CSV/JSON/Excel 等格式
- 数据清洗、聚合、统计
- 可视化（图表、报表）
- 支持 `--input`、`--output` 参数
