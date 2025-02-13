# 线索筛查系统 API 文档

## 简介

线索筛查系统API提供了文本分类和实体提取功能，帮助用户快速识别和分析文本中的关键信息。

## API 端点

### 1. 文本分类检测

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

### 2. 线索内容筛查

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

### 3. 系统信息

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

## 使用示例

### Python 示例代码

```python
import requests

# API基础URL
base_url = "http://localhost:8000"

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

- Swagger UI：`http://localhost:8000/docs`
- ReDoc：`http://localhost:8000/redoc`
