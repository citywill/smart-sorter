# 线索筛查系统 API 文档

## 简介

线索筛查系统API提供了文本分类和实体提取功能，帮助用户快速识别和分析文本中的关键信息。

## API 接口


### 1. 系统信息

获取API系统的基本信息。

- **URL**: `/`
- **方法**: GET
- **响应** (200):
  ```json
  {
    "name": "线索筛查API",
    "version": "1.0.0",
    "endpoints": [
      {
        "path": "/classify",
        "method": "POST",
        "description": "对输入文本进行分类检测"
      },
      {
        "path": "/detector",
        "method": "POST",
        "description": "对输入文本进行线索筛查"
      }
    ]
  }
  ```

### 2. 文本分类检测

对输入的文本内容进行分类检测，返回匹配的分类及其理由。

- **URL**: `/classify`
- **方法**: POST
- **请求体**:
  ```json
  {
    "content": "待分类的文本内容"
  }
  ```
  - `content`: 字符串，长度1-10000字符

- **成功响应** (200):
  ```json
  {
    "data": [
      {
        "classify": "消费维权",
        "reason": "文本描述了一起消费纠纷，涉及假冒商品和退款拒绝"
      }
    ]
  }
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "分类过程中发生错误：错误详情"
  }
  ```

### 3. 线索内容筛查

对输入的文本进行线索筛查，提取关键实体信息。

- **URL**: `/detector`
- **方法**: POST
- **请求体**:
  ```json
  {
    "content": "待筛查的文本内容"
  }
  ```
  - `content`: 字符串，长度1-10000字符

- **成功响应** (200):
  ```json
  {
    "data": [
      {
        "classify": "消费维权",
        "reason": "文本描述了一起消费纠纷",
        "entities": {
          "location": "北京市海淀区中关村大街123号",
          "product": "手机",
          "price": "5999元",
          "issue": "假冒品牌产品"
        }
      }
    ]
  }
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "筛查过程中发生错误：错误详情"
  }
  ```

### 4. 提示词管理

#### 4.1 获取提示词列表

获取系统中所有已配置的提示词列表。

- **URL**: `/prompts`
- **方法**: GET
- **成功响应** (200):
  ```json
  [
    {
      "name": "consumer_rights",
      "classification_prompt": "识别文本中的消费维权相关内容",
      "entity_extraction_prompt": "提取文本中的地点、商品、价格等信息"
    }
  ]
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "获取提示词列表失败：错误详情"
  }
  ```

#### 4.2 创建提示词

创建一个新的提示词配置。

- **URL**: `/prompts`
- **方法**: POST
- **请求体**:
  ```json
  {
    "name": "consumer_rights",
    "classification_prompt": "识别文本中的消费维权相关内容",
    "entity_extraction_prompt": "提取文本中的地点、商品、价格等信息"
  }
  ```
  - `name`: 字符串，提示词的唯一标识名称，1-50字符
  - `classification_prompt`: 字符串，用于文本分类的提示词
  - `entity_extraction_prompt`: 字符串，用于实体信息提取的提示词

- **成功响应** (200):
  ```json
  {
    "name": "consumer_rights",
    "classification_prompt": "识别文本中的消费维权相关内容",
    "entity_extraction_prompt": "提取文本中的地点、商品、价格等信息"
  }
  ```

- **错误响应** (400):
  ```json
  {
    "detail": "提示词 'consumer_rights' 已存在"
  }
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "创建提示词失败：错误详情"
  }
  ```

#### 4.3 更新提示词

更新指定名称的提示词配置。

- **URL**: `/prompts/{name}`
- **方法**: PUT
- **路径参数**:
  - `name`: 提示词名称

- **请求体**:
  ```json
  {
    "name": "consumer_rights",
    "classification_prompt": "识别文本中的消费维权相关内容",
    "entity_extraction_prompt": "提取文本中的地点、商品、价格等信息"
  }
  ```
  - `name`: 字符串，必须与路径参数name相同
  - `classification_prompt`: 字符串，用于文本分类的提示词
  - `entity_extraction_prompt`: 字符串，用于实体信息提取的提示词

- **成功响应** (200):
  ```json
  {
    "name": "consumer_rights",
    "classification_prompt": "识别文本中的消费维权相关内容",
    "entity_extraction_prompt": "提取文本中的地点、商品、价格等信息"
  }
  ```

- **错误响应** (400):
  ```json
  {
    "detail": "路径参数name与请求体中的name不匹配"
  }
  ```

- **错误响应** (404):
  ```json
  {
    "detail": "提示词 'consumer_rights' 不存在"
  }
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "更新提示词失败：错误详情"
  }
  ```

#### 4.4 删除提示词

删除指定名称的提示词配置。

- **URL**: `/prompts/{name}`
- **方法**: DELETE
- **路径参数**:
  - `name`: 提示词名称

- **成功响应** (200):
  ```json
  {
    "message": "提示词 'consumer_rights' 已成功删除"
  }
  ```

- **错误响应** (404):
  ```json
  {
    "detail": "提示词 'consumer_rights' 不存在"
  }
  ```

- **错误响应** (500):
  ```json
  {
    "detail": "删除提示词失败：错误详情"
  }
  ```

## 使用示例

### Python 示例代码

```python
import requests

# API基础URL
base_url = "http://localhost:8080"

# 示例文本
text = """
投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，
价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。
经查，该商家已有多起类似假冒商品的投诉记录。
"""

# 1. 文本分类
response = requests.post(
    f"{base_url}/classify",
    json={"content": text}
)
print("分类结果:", response.json())

# 2. 线索筛查
response = requests.post(
    f"{base_url}/detector",
    json={"content": text}
)
print("筛查结果:", response.json())
```

### cURL 示例

```bash
# 文本分类
curl -X POST "http://localhost:8000/classify" \
     -H "Content-Type: application/json" \
     -d '{"content": "投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机..."}'

# 线索筛查
curl -X POST "http://localhost:8000/detector" \
     -H "Content-Type: application/json" \
     -d '{"content": "投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机..."}'
```

## 注意事项

1. 所有POST请求必须设置 `Content-Type: application/json` 头
2. 文本内容长度必须在1-10000字符之间
3. 返回结果始终为JSON格式
4. 在处理大量请求时，建议适当控制请求频率

## 在线文档

启动API服务器后，可以访问以下地址查看交互式API文档：

- Swagger UI：`http://localhost:8080/docs`
- ReDoc：`http://localhost:8080/redoc`
