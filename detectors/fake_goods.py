"""
假货、劣货线索筛查程序 - 基于Ollama本地大模型
用于分析和识别可能的假冒伪劣商品线索

作者：AI助手
创建日期：2025-02-11
"""

import json
from openai import OpenAI
from typing import Dict, Any, Generator
from datetime import datetime
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

class FakeGoodsDetector:
    def __init__(self, model_name: str = None):
        """
        初始化假货检测器
        
        Args:
            model_name: Ollama模型名称，如果不指定则从环境变量获取
        """
        # 从环境变量获取配置
        self.api_base = os.getenv("OLLAMA_API_BASE", "http://localhost:11434/v1")+"/v1"
        self.model_name = model_name or os.getenv("OLLAMA_MODEL_NAME", "llama2")
        
        # 配置openai客户端
        self.client = OpenAI(
            base_url=self.api_base,
            api_key="not-needed"  # Ollama不需要API key
        )
        
        # 系统提示词
        self.system_prompt = """你是一个专业的假冒伪劣商品分析专家。
请分析提供的文本中可能存在的假冒伪劣商品线索，重点关注以下方面：
1. 价格异常：是否存在明显的价格异常，如超低价等
2. 商品质量：是否有质量问题的描述或投诉
3. 商家行为：是否存在无证经营、黑作坊等违规行为
4. 用户反馈：用户的投诉、举报等信息

如果符合筛查要求，返回结果、推理过程和实体信息：
- result: 筛查结果（true）
- reason: 推理过程
- entities: 实体信息（object）

如果不符合筛查要求，只返回结果和推理过程：
- result: 筛查结果（false）
- reason: 推理过程

以JSON格式输出。

实体信息包括：
- region: 属地
- hotline_number: 热线号
- related_market: 所涉市场、商场或平台
- complainant: 投诉人
- complainant_label: 投诉人标签（60岁以上老年、残疾）
- defendant: 被投诉人
- complaint_location: 投诉地点
- involved_product_type: 涉诉商品种类
- involved_product_brand: 涉诉商品品牌
- complaint_amount: 涉诉投诉金额
"""

    def analyze_text(self, text: str) -> Generator[Dict[str, Any], None, None]:
        """
        分析文本中的假货线索，使用流式输出
        
        Args:
            text: 待分析的文本
            
        Yields:
            Dict: 分析结果的JSON数据流
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": text}
        ]
        
        # 使用流式输出调用模型
        stream = self.client.chat.completions.create(
            model=self.model_name,
            messages=messages,
            stream=True,
        response_format={
            'type': 'json_object'
        },
        )
        
        # 用于累积JSON文本
        accumulated_json = ""
        
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                accumulated_json += content
                try:
                    # 尝试解析累积的JSON
                    result = json.loads(accumulated_json)
                    yield result
                except json.JSONDecodeError:
                    # 如果JSON不完整，继续累积
                    continue

    def generate_report(self, text: str) -> Dict[str, Any]:
        """
        生成完整的分析报告
        
        Args:
            text: 待分析的文本
            
        Returns:
            Dict: 完整的分析报告
        """
        result = None
        # 获取流式输出的最后一个完整结果
        for r in self.analyze_text(text):
            result = r
            
        if result is None:
            return {
                "error": "分析失败，未能获取有效结果"
            }
            
        return {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "data": result
        }

def main():
    """主函数 - 演示用法"""
    detector = FakeGoodsDetector()
    
    # 测试文本
    test_text = "某网店以超低价销售某品牌商品，多名用户投诉质量问题，怀疑为假冒产品。"
    
    print("===== 开始分析（流式输出） =====")
    for result in detector.analyze_text(test_text):
        print("\n当前分析结果：")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        
    print("\n===== 完整报告 =====")
    report = detector.generate_report(test_text)
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()