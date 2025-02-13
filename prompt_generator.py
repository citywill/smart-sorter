from llm_chat import LLMChat

class PromptGenerator:
    def __init__(self):
        """初始化提示词生成器"""
        self.llm = LLMChat()
        
        # 分类任务的系统提示词
        self.classification_system_prompt = """
用户将提供给你一个分类描述，请依据该要求生成分类命名和分类特征描述的提示词，
以便让大模型能够判断输入文本是否符合该分类特征。

以json格式输出。

描述:
- title：分类名称，中文，不超过10个字
- prompt：分类描述提示词，能通过该描述使大语言模型对输入文本进行分类"""

        # 实体抽取任务的系统提示词
        self.entity_extraction_system_prompt = """
请根据用户提供的信息，提供重要的实体列表。
每行一条实体信息，格式为：`- 英文实体名: 类型; 中文实体描述（可选项）`

例如：
- region: str; 属地
- market: str; 所涉市场、商场或平台
- complainant: str; 投诉人
- complainant_label: list; 投诉人标签（60岁以上老年、残疾）
- defendant: str; 被投诉人
- complaint_location: str; 投诉地点
- product_type: list; 涉诉商品种类
- product_brand: list; 涉诉商品品牌
- complaint_amount: int; 涉诉投诉金额, 单位为元
"""

    def generate_classification_prompt(self, user_input: str) -> str:
        """
        生成分类提示词
        
        Args:
            user_input: 用户输入的提示词需求
            
        Returns:
            生成的分类提示词
        """
        return self.llm.chat(
            system_prompt=self.classification_system_prompt,
            user_prompt=user_input,
            json_output=True
        )
    
    def generate_entity_extraction_prompt(self, user_input: str) -> str:
        """
        生成实体信息抽取提示词
        
        Args:
            user_input: 用户输入的提示词需求
            
        Returns:
            生成的实体信息抽取提示词
        """
        return self.llm.chat(
            system_prompt=self.entity_extraction_system_prompt,
            user_prompt=user_input,
            json_output=False
        )

def main():
    # 使用示例
    generator = PromptGenerator()

    user_input = """
分类依据：
根据《北京市人民检察院打击整治销假销劣大数据法律监督模型办案指引（试行）》，可能涉及销假销劣领域的七类投诉数据，按照属地管辖向各院统一下发，投诉数据主要包括：商品服务质量；假冒伪劣；网络交易、电视购物、网上商城等销售存在质量问题的产品；假冒商品；展会举办方不履行知识产权保护职责等情形，在这些投诉中可能涉及退费纠纷、虚假宣传等问题。

提取相关要素：
（1）属地：应当逐项填录，不能合并填录，以便明确各院有效投诉数量，如海淀区。
（2）热线号：应当完整摘录，明确投诉时间。
（3）所涉市场、商场或平台：应当填录与被投诉点位有关的市场、商场或平台。市场、商场需要填写全称并标注地址，方便日后进行可视化展示；平台尽量以简短字段表述。如不涉及上述内容，此项目可空。
（4）被投诉人：若被投诉人是自然人，需填写姓名；若被投诉人是公司，需填写公司名称及法定代表人姓名。  
（5）被投诉地点：需填写详细地址，以地图可查询到的地址为准。  
（6）涉诉商品种类：目前进入统计项目的类别包括两类：第一类是生活中常见分类，如服装饰品、生活用品、食品、电子产品、工业用品、其他等；第二类是刑事案件中涉及的高发物品，如白酒、桶装水、汽配、口罩、化妆品、烟、茶、保健品、药品、建材、冬奥特许产品、儿童食品、儿童玩具、收藏品、医疗器械、书籍、软件、种子、农药、兽药、化肥等。  
（7）涉诉商品品牌：应填写全称，以商标局公示的商标信息为准，若不涉及品牌，此项目可空。  
（8）涉诉投诉金额：以万元为单位，有总金额的填写总金额，以 5 万元为限，具体填录为大于 5 万元、小于 5 万元。没有总金额的，填写单价金额。没有总金额和单价金额的，此项目可为空。
（9）处理结果：从源数据 handle_resu 中确定投诉具体处理结果，具体包括以下八种情形：行政处罚；移送刑事立案；因取证不能而未处理；因管辖不能而未处理；因和解而未处理；因投诉人寻求司法诉讼而未处理；仍在处理中；其他。  
（10）满意度：具体包括三种情形，满意；不满意；未记录。  
（11）前科或涉诉情况：被投诉主体可查询到的民事侵权情况；行政处罚情况；刑事判决情况。  
（12）投诉人信息：重点关注身份，如 60 周岁以上的老年人、未成年人、残疾人等可能涉及支持起诉对象。  
（13）其他：如果本区投诉数据反应出其他重大问题，可以自行填录，如果有必要，可以附相关问题专报。
"""
    print("用户输入：")
    print(user_input)

    # 示例1：生成分类提示词
    print("正在生成分类提示词……")
    classification_prompt = generator.generate_classification_prompt(user_input)
    print(classification_prompt)
    
    # 示例2：生成实体提取提示词
    print("正在生成实体提取提示词……")
    entity_extraction_prompt = generator.generate_entity_extraction_prompt(user_input)
    print(entity_extraction_prompt)

if __name__ == "__main__":
    main()
