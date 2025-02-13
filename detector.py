import os
import json
from classifier import classify_content
from entities_extractor import extract_entities

def load_entity_extraction_rules(category_name: str) -> str:
    """
    加载指定分类的实体抽取规则
    
    Args:
        category_name: 分类名称
        
    Returns:
        实体抽取规则，如果文件不存在则返回None
    """
    rules_path = os.path.join("prompts", category_name, "entity_extraction.txt")
    if not os.path.exists(rules_path):
        return None
        
    with open(rules_path, "r", encoding="utf-8") as f:
        return f.read().strip()

def detect_content(content: str) -> str:
    """
    对输入内容进行筛查
    
    Args:
        content: 要筛查的文本内容
        
    Returns:
        JSON字符串，包含分类和实体抽取结果
    """
    try:
        # 1. 进行分类
        classification_result = classify_content(content)
        classification_data = json.loads(classification_result)
        
        # 检查是否有错误
        if "error" in classification_data:
            return json.dumps({
                "error": f"分类过程发生错误：{classification_data['error']}",
                "data": []
            }, ensure_ascii=False, indent=2)
        
        # 2. 获取匹配的分类
        matched_categories = classification_data.get("matched_categories", [])
        if not matched_categories:
            return json.dumps({
                "message": "内容不属于任何已知分类",
                "data": []
            }, ensure_ascii=False, indent=2)
        
        # 3. 对每个匹配的分类进行实体抽取
        detection_results = []
        for category in matched_categories:
            category_name = category["category"]
            
            # 加载实体抽取规则
            extraction_rules = load_entity_extraction_rules(category_name)
            if not extraction_rules:
                detection_results.append({
                    "classify": category_name,
                    "reason": category["reason"],
                    "error": "未找到实体抽取规则文件"
                })
                continue
            
            try:
                # 进行实体抽取
                extraction_result = extract_entities(content, extraction_rules)
                extraction_data = json.loads(extraction_result)
                
                # 添加分类信息
                detection_results.append({
                    "classify": category_name,
                    "reason": category["reason"],
                    "entities": extraction_data
                })
                
            except Exception as e:
                detection_results.append({
                    "classify": category_name,
                    "reason": category["reason"],
                    "error": f"实体抽取过程发生错误：{str(e)}"
                })
        
        # 4. 返回最终结果
        return json.dumps({
            "data": detection_results
        }, ensure_ascii=False, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": f"筛查过程中发生错误：{str(e)}",
            "data": []
        }, ensure_ascii=False, indent=2)

def main():
    """演示筛查器的使用方法"""
    # 示例1：筛查销假销劣投诉
    print("=== 筛查示例1：销假销劣投诉 ===")
    content1 = """
投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，
价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。
经查，该商家已有多起类似假冒商品的投诉记录。"""

    print("=== 输入内容： ===")
    print(content1)
    
    print("\n=== 筛查结果： ===")
    result1 = detect_content(content1)
    print(result1)
    
    # 示例2：筛查非销假销劣投诉
    print("\n=== 筛查示例2：非销假销劣投诉 ===")
    content2 = """
反映北京市朝阳区某小区物业服务质量差，
电梯经常故障，保洁不及时，业主多次反映无人处理。
要求相关部门督促物业公司整改。"""

    print("=== 输入内容： ===")
    print(content2)
    
    print("\n=== 筛查结果： ===")
    result2 = detect_content(content2)
    print(result2)

if __name__ == "__main__":
    main()
