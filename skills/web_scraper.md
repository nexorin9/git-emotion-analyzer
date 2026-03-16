# Web 爬虫模板

适用于简单网页抓取、数据提取。**语言不限**：Python、Node.js、Go 等均可。

## 推荐结构

```
scraper/
├── main.*     # 或 scraper.js、crawler.go 等
├── 依赖文件   # package.json、requirements.txt、go.mod 等
└── README.md
```

## 常用模式

- HTTP 请求获取 HTML
- 解析 DOM / 正则提取
- 遵守 robots.txt，控制请求频率
- 支持 `--url`、`--output` 等参数
