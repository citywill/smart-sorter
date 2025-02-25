# Smart Sorter - 智能分类及实体识别系统

## 项目简介

Smart Sorter 是一个基于人工智能的文本分类和实体识别系统，主要用于自动化处理和分析文本内容。系统能够智能识别文本类型，并提取关键实体信息，特别适用于处理投诉、建议等各类文本数据。

## 主要功能

- **文本智能分类**：自动识别文本类型（如消费维权、环境污染等）
- **实体信息提取**：从文本中提取关键实体信息（如地点、时间、金额等）
- **提示词管理**：支持自定义和管理分类及实体提取的提示词
- **Web UI界面**：提供友好的用户操作界面
- **RESTful API**：支持通过API接口进行服务调用

## 技术架构

- **后端框架**：FastAPI
- **前端框架**：Streamlit
- **AI模型**：基于OpenAI API
- **开发语言**：Python 3.x

## 系统要求

- Python 3.x
- OpenAI API密钥

## 依赖安装

```bash
pip install -r requirements.txt
```

主要依赖包括：
- openai >= 1.0.0
- python-dotenv >= 1.0.0
- requests >= 2.31.0
- streamlit >= 1.42.1
- fastapi >= 0.109.0
- uvicorn >= 0.27.0
- pydantic >= 2.6.0

## 环境配置

1. 复制 `example.env` 文件并重命名为 `.env`
2. 在 `.env` 文件中配置必要的环境变量：
   - OPENAI_API_KEY：OpenAI API密钥
   - 其他必要配置项

## 使用说明

### 启动服务

1. 启动API服务：
```bash
uvicorn api:app --reload
```

2. 启动Web界面：
```bash
streamlit run ui.py
```

### API接口

系统提供以下主要API接口：

- `POST /classify`：文本分类接口
- `POST /detect`：实体识别接口
- `GET /prompts`：获取提示词列表
- `POST /prompts`：创建新提示词
- `PUT /prompts/{name}`：更新提示词
- `DELETE /prompts/{name}`：删除提示词

详细API文档请参考 `api.md`。

## 项目结构

```
smart_sorter/
├── api.py              # API接口实现
├── classifier.py       # 文本分类模块
├── detector.py         # 实体识别模块
├── ui.py              # Web界面实现
├── prompt_management.py # 提示词管理
├── entities_extractor.py # 实体提取器
├── process_file.py     # 文件处理
├── llm_chat.py        # LLM对话实现
├── ui_pages/          # UI页面组件
├── prompts/           # 提示词配置
├── assets/            # 静态资源
└── data/              # 数据文件
```

## 注意事项

1. 请确保正确配置OpenAI API密钥
2. API调用时注意遵循速率限制
3. 文本内容长度限制为10000字符
4. 建议在虚拟环境中运行项目