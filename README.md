# AI读书 - 智能书籍重点总结应用

一个基于AI的书籍重点内容总结工具，输入书籍名称即可获取AI生成的主要重点内容。

## 功能特点

- 📚 输入书籍名称，快速获取重点内容
- 🤖 基于APIMart AI服务的智能总结
- 🎨 现代化的用户界面
- 📋 一键复制功能
- 📱 响应式设计，支持移动端

## 安装步骤

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

创建 `.env` 文件，并填入你的APIMart API Token：

```bash
touch .env
```

编辑 `.env` 文件：

```
# APIMart API配置
APIMART_API_TOKEN=your_apimart_token_here
APIMART_API_BASE=https://api.apimart.ai/v1
APIMART_MODEL=gpt-4o
```

**获取APIMart Token：**
1. 访问 [APIMart官网](https://apimart.ai) 注册账号
2. 在Dashboard中获取你的API Token
3. 将Token填入 `.env` 文件中的 `APIMART_API_TOKEN`

**支持的模型：**
根据[APIMart文档](https://docs.apimart.ai/cn/api-reference/texts/general/chat-completions)，你可以使用以下模型：
- OpenAI系列：`gpt-4o`, `gpt-5`, `gpt-5-pro` 等
- Claude系列：`claude-sonnet-4-5-20250929`, `claude-opus-4-1-20250805` 等
- Gemini系列：`gemini-2.5-flash`, `gemini-2.5-pro` 等
- DeepSeek系列：`deepseek-v3.1-250821` 等
- Doubao系列：`doubao-seed-1-6-flash-250828` 等

### 3. 运行应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动。

## 使用方法

1. 在浏览器中打开 `http://localhost:5000`
2. 在输入框中输入书籍名称（例如：《人类简史》）
3. 点击"获取重点内容"按钮
4. 等待AI生成总结内容
5. 可以点击"复制"按钮将内容复制到剪贴板

## 项目结构

```
aireadbook/
├── app.py                 # Flask后端应用
├── requirements.txt       # Python依赖
├── .env.example          # 环境变量示例
├── .gitignore           # Git忽略文件
├── templates/           # HTML模板
│   └── index.html       # 主页面
└── static/             # 静态文件
    ├── css/
    │   └── style.css    # 样式文件
    └── js/
        └── main.js      # JavaScript逻辑
```

## API接口

### POST /api/summarize

获取书籍重点内容

**请求体：**
```json
{
  "book_name": "人类简史"
}
```

**成功响应：**
```json
{
  "success": true,
  "book_name": "人类简史",
  "summary": "书籍重点内容..."
}
```

**错误响应：**
```json
{
  "success": false,
  "error": "错误信息"
}
```

## 技术栈

- **后端**: Flask (Python)
- **前端**: HTML, CSS, JavaScript
- **AI服务**: [APIMart API](https://docs.apimart.ai/cn/api-reference/texts/general/chat-completions) - 统一的对话API接口，支持多种AI模型

## 注意事项

- 需要有效的APIMart API Token
- API调用会产生费用，请注意使用量
- 建议在生产环境中使用环境变量管理敏感信息
- APIMart支持多种AI模型，可以根据需求选择合适的模型

## 许可证

MIT License

