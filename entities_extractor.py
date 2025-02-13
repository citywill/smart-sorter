import json
from llm_chat import LLMChat

def extract_entities(content: str, extraction_rules: str) -> str:
    """
    对输入内容进行实体抽取
    
    Args:
        content: 要抽取实体的文本内容
        extraction_rules: 实体抽取规则
        
    Returns:
        JSON字符串，包含抽取到的实体信息
    """
    try:
        # 创建LLMChat实例
        chat = LLMChat()
        
        # 构造系统提示词
        system_prompt = f"""你是一个专业的实体抽取器。
你的任务是根据给定的抽取规则，从输入的文本内容中抽取实体信息。
你的回答必须是JSON格式。
实体名称用英文表述。

抽取规则：
{extraction_rules}

请根据上述抽取规则，分析文本中的实体信息，并按照以下格式返回结果：
{{
    "entity_name": 实体值,
    "entity_name": 实体值,
    ……
}}
"""

        # 调用大模型进行实体抽取
        extraction_result = chat.chat(
            system_prompt=system_prompt,
            user_prompt=content,
            json_output=True
        )
        
        # 解析结果确保是有效的JSON
        result_data = json.loads(extraction_result)
        
        # 返回格式化的JSON字符串
        return json.dumps(result_data, ensure_ascii=False, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": f"实体抽取过程中发生错误：{str(e)}",
            "entities": []
        }, ensure_ascii=False)

def main():
    """演示实体抽取器的使用方法"""
    # 示例1：抽取销假销劣投诉中的实体
    print("=== 实体抽取示例1：销假销劣投诉 ===")
    content1 = """
投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，
价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。
经查，该商家已有多起类似假冒商品的投诉记录。"""

    rules1 = """
1. 地点：包括区域、具体地址等
2. 商品：商品名称、品牌、价格等
3. 商家：商家名称、经营场所等
4. 问题：质量问题、服务问题等
5. 历史记录：商家的历史投诉、处罚记录等
"""

    print("=== 输入内容： ===")
    print(content1)
    print("\n=== 抽取规则： ===")
    print(rules1)
    print("\n=== 抽取结果： ===")
    result1 = extract_entities(content1, rules1)
    print(result1)
    
    # 示例2：抽取非销假销劣投诉中的实体
    print("\n=== 实体抽取示例2：物业投诉 ===")
    content2 = """
反映北京市朝阳区某小区物业服务质量差，
电梯经常故障，保洁不及时，业主多次反映无人处理。
要求相关部门督促物业公司整改。"""

    rules2 = """
1. 地点：小区名称、所在区域等
2. 物业：物业公司名称等
3. 问题：服务问题、设施问题等
4. 诉求：投诉人的具体要求等
"""

    print("=== 输入内容： ===")
    print(content2)
    print("\n=== 抽取规则： ===")
    print(rules2)
    print("\n=== 抽取结果： ===")
    result2 = extract_entities(content2, rules2)
    print(result2)

if __name__ == "__main__":
    main()