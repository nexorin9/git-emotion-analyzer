# Web API 模板

适用于 REST API 服务。**语言不限**：Python (FastAPI/Flask)、Node.js (Express)、Go (Gin) 等均可。

## 推荐结构

```
api/
├── main.*     # 或 index.js、server.go 等
├── 依赖文件   # package.json、requirements.txt、go.mod 等
└── README.md
```

## 常用模式

- 定义路由 (GET/POST 等)
- 请求/响应校验
- 支持 `--port`、`--host` 等参数
