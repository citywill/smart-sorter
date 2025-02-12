import streamlit as st
import os
import json
from prompt_generator import PromptGenerator

st.set_page_config(
    page_title="线索筛查系统",
    page_icon="🔍",
    layout="wide"
)

# 初始化提示词生成器
@st.cache_resource
def get_prompt_generator():
    return PromptGenerator()

generator = get_prompt_generator()

# 侧边栏导航
page = st.sidebar.radio(
    "选择功能页面",
    ["提示词管理器", "提示词设计器", "线索筛查器", "使用说明"]
)

# 主页面标题
st.title("线索筛查系统")

# 根据选择显示不同页面
if page == "提示词管理器":
    st.header("提示词管理器")
    
elif page == "提示词设计器":
    st.header("提示词设计器")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    with col1:
        # 用户输入表单
        with st.form("user_input_form"):
            st.subheader("用户输入")
            user_input = st.text_area(
                "请输入提示词需求描述",
                height=300,
                help="请详细描述您的提示词需求"
            )
            submit_input = st.form_submit_button("生成提示词")
    
    with col2:
        # 提示词创建表单
        with st.form("prompt_creation_form"):
            st.subheader("提示词创建")
            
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
            
            detection_prompt = st.text_area(
                "检测提示词",
                value=st.session_state.get('detection_prompt', ''),
                height=200,
                help="用于检测文本中相关线索的提示词"
            )
            
            submit_prompt = st.form_submit_button("保存提示词")
    
    # 处理用户输入表单提交
    if submit_input and user_input:
        try:
            # 生成分类提示词
            classification_result = generator.generate_classification_prompt(user_input)
            if isinstance(classification_result, str):
                classification_result = json.loads(classification_result)
            
            # 生成检测提示词
            detection_result = generator.generate_detection_prompt(user_input)
            
            # 更新提示词创建表单的值
            st.session_state['category_name'] = classification_result.get('title', '')
            st.session_state['classification_prompt'] = classification_result.get('prompt', '')
            st.session_state['detection_prompt'] = detection_result
            
            # 显示成功消息
            st.success("提示词生成成功！请在右侧表单中查看和编辑。")
            
            # 重新加载页面以更新表单值
            st.rerun()
            
        except Exception as e:
            st.error(f"生成提示词时发生错误：{str(e)}")
    
    # 处理提示词创建表单提交
    if submit_prompt and category_name:
        try:
            # 创建prompts目录（如果不存在）
            prompts_dir = os.path.join("prompts", category_name)
            os.makedirs(prompts_dir, exist_ok=True)
            
            # 保存分类提示词
            with open(os.path.join(prompts_dir, "classifier.txt"), "w", encoding="utf-8") as f:
                f.write(classification_prompt)
            
            # 保存检测提示词
            with open(os.path.join(prompts_dir, "detector.txt"), "w", encoding="utf-8") as f:
                f.write(detection_prompt)
            
            st.success(f"提示词已保存到 prompts/{category_name} 目录！")
            
        except Exception as e:
            st.error(f"保存提示词时发生错误：{str(e)}")
    
elif page == "线索筛查器":
    st.header("线索筛查器")
    
else:  # 使用说明
    st.header("使用说明")