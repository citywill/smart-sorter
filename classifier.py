import os
import glob
import json
from llm_chat import LLMChat

def load_classifiers():
    """
    加载所有分类器提示词
    返回一个字典，键为分类名称，值为分类提示词
    """
    classifiers = {}
    prompts_dir = "prompts"
    
    if not os.path.exists(prompts_dir):
        return classifiers
        
    # 遍历prompts目录下的所有子目录
    for category_dir in glob.glob(os.path.join(prompts_dir, "*")):
        if not os.path.isdir(category_dir):
            continue
            
        category_name = os.path.basename(category_dir)
        classifier_path = os.path.join(category_dir, "classifier.txt")
        
        # 读取分类提示词
        if os.path.exists(classifier_path):
            with open(classifier_path, "r", encoding="utf-8") as f:
                classifier_content = f.read().strip()
                classifiers[category_name] = classifier_content
                
    return classifiers

def classify_content(content):
    """
    对输入内容进行分类
    :param content: 要分类的文本内容
    :return: 分类结果的JSON字符串
    """
    # 加载所有分类器
    classifiers = load_classifiers()
    
    if not classifiers:
        return json.dumps({
            "error": "没有找到任何分类器",
            "matched_categories": []
        }, ensure_ascii=False)
    
    # 构造系统提示词
    system_prompt = """你是一个专业的文本分类器。你的任务是根据给定的分类规则，对输入的文本内容进行分类。
你需要仔细分析每个分类的规则，并判断输入文本是否符合这些规则。
你的回答必须是JSON格式，包含所有匹配的分类及其匹配理由。如果完全不匹配任何分类，返回空列表。"""

    # 构造用户提示词
    user_prompt = f"""分类规则如下：
{json.dumps(classifiers, ensure_ascii=False, indent=2)}

待分类文本：
{content}

请分析上述文本是否属于某个或多个分类，并按照以下格式返回结果：
{{
    "matched_categories": [
        {{
            "category": "分类名称",
            "confidence": 0.9,  // 匹配置信度，0-1之间
            "reason": "匹配理由"
        }}
    ]
}}

注意：
1. 必须返回有效的JSON格式
2. 按照匹配程度从高到低排序
3. 每个匹配都要给出具体的理由
4. 如果不匹配任何分类，返回空列表
"""
    
    try:
        # 创建LLMChat实例
        chat = LLMChat()
        
        # 调用大模型进行分类
        response = chat.chat(system_prompt, user_prompt, json_output=True)
        
        # 返回分类结果
        return response
            
    except Exception as e:
        # 处理可能的错误
        return json.dumps({
            "error": f"分类过程中发生错误：{str(e)}",
            "matched_categories": []
        }, ensure_ascii=False)

def main():
    """演示分类器的使用方法"""
    # 示例1：加载分类器
    print("=== 加载的分类器 ===")
    classifiers = load_classifiers()
    for category, prompt in classifiers.items():
        print(f"\n分类名称: {category}")
        print(f"分类规则: {prompt[:100]}...")  # 只显示前100个字符
    
    # 示例2：分类一段文本
    print("\n=== 分类示例1：销假销劣投诉 ===")
    content1 = """
投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，
价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。
经查，该商家已有多起类似假冒商品的投诉记录。"""
    result1 = classify_content(content1)
    print(f"分类结果:\n{result1}")
    
    # 示例3：分类另一段文本
    print("\n=== 分类示例2：非销假销劣投诉 ===")
    content2 = """
反映北京市朝阳区某小区物业服务质量差，
电梯经常故障，保洁不及时，业主多次反映无人处理。
要求相关部门督促物业公司整改。"""
    result2 = classify_content(content2)
    print(f"分类结果:\n{result2}")

if __name__ == "__main__":
    main()