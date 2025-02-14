from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import json
from classifier import classify_content
from detector import detect_content
from prompt_management import read_prompts, create_prompt, update_prompt, delete_prompt

# 创建FastAPI应用
app = FastAPI(
    title="线索筛查API",
    description="""
    # 线索筛查系统API文档
    
    本API提供线索分类和筛查功能，帮助用户快速识别和分析文本中的关键信息。
    
    ## 主要功能
    
    * 文本分类：根据预定义的规则对文本进行分类
    * 线索筛查：提取文本中的关键实体信息
    
    ## 使用方法
    
    1. 准备要分析的文本内容
    2. 调用相应的API端点
    3. 解析返回的JSON结果
    
    ## 注意事项
    
    * 所有API都使用POST方法
    * 请求体必须是JSON格式
    * 返回结果也是JSON格式
    """,
    version="1.0.0",
    contact={
        "name": "技术支持",
        "email": "support@example.com"
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    }
)

class TextInput(BaseModel):
    """文本输入模型"""
    content: str = Field(
        ...,
        title="文本内容",
        description="需要进行分类或筛查的文本内容",
        min_length=1,
        max_length=10000,
        example="投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。经查，该商家已有多起类似假冒商品的投诉记录。"
    )

class ClassifyResponse(BaseModel):
    """分类结果响应模型"""
    data: List[Dict[str, str]] = Field(
        ...,
        title="分类结果列表",
        description="包含所有匹配的分类及其匹配理由",
        example=[
            {
                "classify": "消费维权",
                "reason": "文本描述了一起消费纠纷，涉及假冒商品和退款拒绝"
            }
        ]
    )

class DetectorResponse(BaseModel):
    """筛查结果响应模型"""
    data: List[Dict[str, Any]] = Field(
        ...,
        title="筛查结果列表",
        description="包含分类结果和提取的实体信息",
        example=[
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
    )

class ErrorResponse(BaseModel):
    """错误响应模型"""
    detail: str = Field(
        ...,
        title="错误详情",
        description="描述发生的错误信息"
    )

class PromptInput(BaseModel):
    """提示词输入模型"""
    name: str = Field(
        ...,
        title="提示词名称",
        description="提示词的唯一标识名称",
        min_length=1,
        max_length=50,
        example="consumer_rights"
    )
    classification_prompt: str = Field(
        ...,
        title="分类提示词",
        description="用于文本分类的提示词",
        min_length=1,
        example="识别文本中的消费维权相关内容"
    )
    entity_extraction_prompt: str = Field(
        ...,
        title="实体提取提示词",
        description="用于实体信息提取的提示词",
        min_length=1,
        example="提取文本中的地点、商品、价格等信息"
    )

class PromptResponse(BaseModel):
    """提示词响应模型"""
    name: str = Field(..., title="提示词名称")
    classification_prompt: str = Field(..., title="分类提示词")
    entity_extraction_prompt: str = Field(..., title="实体提取提示词")

@app.post(
    "/classify",
    response_model=ClassifyResponse,
    responses={500: {"model": ErrorResponse}},
    tags=["分类检测"],
    summary="文本分类检测",
    description="""
    对输入的文本内容进行分类检测，返回匹配的分类及其理由。
    
    ## 处理流程
    1. 接收文本内容
    2. 根据预定义的分类规则进行分析
    3. 返回所有匹配的分类结果
    
    ## 返回说明
    - 如果匹配到分类，返回分类列表
    - 如果没有匹配的分类，返回空列表
    - 如果处理过程出错，返回500错误
    """
)
async def classify_api(input_data: TextInput):
    try:
        result = classify_content(input_data.content)
        return json.loads(result)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"分类过程中发生错误：{str(e)}"
        )

@app.post(
    "/detector",
    response_model=DetectorResponse,
    responses={500: {"model": ErrorResponse}},
    tags=["线索筛查"],
    summary="线索内容筛查",
    description="""
    对输入的文本进行线索筛查，提取关键实体信息。
    
    ## 处理流程
    1. 接收文本内容
    2. 进行分类检测
    3. 根据分类结果提取相关实体
    4. 返回完整的分析结果
    
    ## 返回说明
    - 返回包含分类和实体信息的结果列表
    - 如果处理过程出错，返回500错误
    """
)
async def detector_api(input_data: TextInput):
    try:
        result = detect_content(input_data.content)
        return json.loads(result)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"筛查过程中发生错误：{str(e)}"
        )

@app.get(
    "/",
    tags=["系统信息"],
    summary="获取系统信息",
    description="返回API系统的基本信息，包括可用的端点列表"
)
async def root():
    """获取系统信息"""
    return {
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

@app.get(
    "/prompts",
    response_model=List[PromptResponse],
    responses={500: {"model": ErrorResponse}},
    tags=["提示词管理"],
    summary="获取所有提示词",
    description="获取系统中所有已配置的提示词列表"
)
async def list_prompts():
    """获取所有提示词列表"""
    try:
        prompts = read_prompts()
        return prompts
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取提示词列表失败：{str(e)}")

@app.post(
    "/prompts",
    response_model=PromptResponse,
    responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
    tags=["提示词管理"],
    summary="创建新提示词",
    description="创建一个新的提示词配置"
)
async def create_prompt_api(prompt: PromptInput):
    """创建新的提示词"""
    try:
        create_prompt(prompt.name, prompt.classification_prompt, prompt.entity_extraction_prompt)
        return {
            "name": prompt.name,
            "classification_prompt": prompt.classification_prompt,
            "entity_extraction_prompt": prompt.entity_extraction_prompt
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建提示词失败：{str(e)}")

@app.put(
    "/prompts/{name}",
    response_model=PromptResponse,
    responses={400: {"model": ErrorResponse}, 404: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
    tags=["提示词管理"],
    summary="更新提示词",
    description="更新指定名称的提示词配置"
)
async def update_prompt_api(name: str, prompt: PromptInput):
    """更新已存在的提示词"""
    if name != prompt.name:
        raise HTTPException(status_code=400, detail="路径参数name与请求体中的name不匹配")
    try:
        update_prompt(name, prompt.classification_prompt, prompt.entity_extraction_prompt)
        return {
            "name": name,
            "classification_prompt": prompt.classification_prompt,
            "entity_extraction_prompt": prompt.entity_extraction_prompt
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"更新提示词失败：{str(e)}")

@app.delete(
    "/prompts/{name}",
    responses={404: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
    tags=["提示词管理"],
    summary="删除提示词",
    description="删除指定名称的提示词配置"
)
async def delete_prompt_api(name: str):
    """删除提示词"""
    try:
        delete_prompt(name)
        return {"message": f"提示词 '{name}' 已成功删除"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除提示词失败：{str(e)}")
