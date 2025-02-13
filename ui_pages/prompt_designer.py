import streamlit as st
import os
import json
import glob
from prompt_generator import PromptGenerator

def check_category_exists(category_name):
    """检查分类名称是否已存在"""
    prompts_dir = "prompts"
    if not os.path.exists(prompts_dir):
        return False
    
    existing_categories = [
        os.path.basename(d) for d in glob.glob(os.path.join(prompts_dir, "*"))
        if os.path.isdir(d)
    ]
    return category_name in existing_categories

def show():
    st.header("提示词设计器")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    with col1:
        # 用户输入表单
        with st.form("user_input_form"):
            st.subheader("1. 请输入您的提示词需求")
            user_input = st.text_area(
                "请输入提示词需求描述",
                height=300,
                help="请详细描述您的提示词需求"
            )
            submit_input = st.form_submit_button("生成提示词")
            example = st.text_area(
                "需求描述示例",
                height=200,
                disabled=True,
                value="""分类依据：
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
（13）其他：如果本区投诉数据反应出其他重大问题，可以自行填录，如果有必要，可以附相关问题专报。"""
            )
        
    
    with col2:
        # 提示词创建表单
        with st.form("prompt_creation_form"):
            st.subheader("2. 修改并保存提示词")
            
            category_name = st.text_input(
                "分类名称",
                value=st.session_state.get('category_name', ''),
                help="不超过10个字的分类名称"
            )
            
            classification_prompt = st.text_area(
                "分类提示词",
                value=st.session_state.get('classification_prompt', ''),
                height=200,
                help="用于判断文本是否属于该分类的提示词"
            )
            
            entity_extraction_prompt = st.text_area(
                "实体提取提示词",
                value=st.session_state.get('entity_extraction_prompt', ''),
                height=200,
                help="用于检测文本中相关线索的提示词"
            )
            
            submit_prompt = st.form_submit_button("保存提示词")
    
    # 处理用户输入表单提交
    if submit_input and user_input:
        try:
            generator = st.session_state.get('prompt_generator')
            # 生成分类提示词
            classification_result = generator.generate_classification_prompt(user_input)
            if isinstance(classification_result, str):
                classification_result = json.loads(classification_result)
            
            # 生成检测提示词
            entity_extraction_result = generator.generate_entity_extraction_prompt(user_input)
            
            # 更新提示词创建表单的值
            st.session_state['category_name'] = classification_result.get('title', '')
            st.session_state['classification_prompt'] = classification_result.get('prompt', '')
            st.session_state['entity_extraction_prompt'] = entity_extraction_result
            
            # 显示成功消息
            st.success("提示词生成成功！请在右侧表单中查看和编辑。")
            
            # 重新加载页面以更新表单值
            st.rerun()
            
        except Exception as e:
            st.error(f"生成提示词时发生错误：{str(e)}")
    
    # 处理提示词创建表单提交
    if submit_prompt:
        if not category_name:
            st.error("请输入分类名称")
            return
            
        # 检查分类名称是否已存在
        if check_category_exists(category_name):
            st.error(f"分类名称 '{category_name}' 已存在，请使用其他名称")
            return
            
        try:
            # 创建prompts目录（如果不存在）
            prompts_dir = os.path.join("prompts", category_name)
            os.makedirs(prompts_dir, exist_ok=True)
            
            # 保存分类提示词
            with open(os.path.join(prompts_dir, "classifier.txt"), "w", encoding="utf-8") as f:
                f.write(classification_prompt)
            
            # 保存检测提示词
            with open(os.path.join(prompts_dir, "entity_extraction.txt"), "w", encoding="utf-8") as f:
                f.write(entity_extraction_prompt)
            
            st.success(f"提示词已保存到 prompts/{category_name} 目录！")
            
            # 清空会话状态中的值
            st.session_state['category_name'] = ''
            st.session_state['classification_prompt'] = ''
            st.session_state['entity_extraction_prompt'] = ''
            
            # 重新加载页面以清空表单
            st.rerun()
            
        except Exception as e:
            st.error(f"保存提示词时发生错误：{str(e)}")
