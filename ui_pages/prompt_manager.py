import streamlit as st
import os
import glob
from prompt_management import delete_prompt

def load_prompt_content(prompt_dir):
    """加载提示词内容"""
    classifier_path = os.path.join(prompt_dir, "classifier.txt")
    detector_path = os.path.join(prompt_dir, "entity_extraction.txt")
    
    classifier_content = ""
    detector_content = ""
    
    if os.path.exists(classifier_path):
        with open(classifier_path, "r", encoding="utf-8") as f:
            classifier_content = f.read()
            
    if os.path.exists(detector_path):
        with open(detector_path, "r", encoding="utf-8") as f:
            detector_content = f.read()
            
    return classifier_content, detector_content

def save_prompt_content(prompt_dir, classifier_content, detector_content):
    """保存提示词内容"""
    os.makedirs(prompt_dir, exist_ok=True)
    
    classifier_path = os.path.join(prompt_dir, "classifier.txt")
    detector_path = os.path.join(prompt_dir, "entity_extraction.txt")
    
    with open(classifier_path, "w", encoding="utf-8") as f:
        f.write(classifier_content)
        
    with open(detector_path, "w", encoding="utf-8") as f:
        f.write(detector_content)

def show():
    st.header("提示词管理器")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    # 获取所有提示词目录
    prompts_dir = "prompts"
    if not os.path.exists(prompts_dir):
        os.makedirs(prompts_dir)
        
    prompt_dirs = glob.glob(os.path.join(prompts_dir, "*"))
    prompt_names = [os.path.basename(d) for d in prompt_dirs if os.path.isdir(d)]
    
    with col1:
        st.subheader("提示词列表")
        if not prompt_names:
            st.info("当前没有保存的提示词。请使用提示词设计器创建新的提示词。")
        else:
            selected_prompt = st.radio(
                "选择要编辑的提示词",
                prompt_names,
                key="prompt_selector"
            )
            
            if selected_prompt:
                st.session_state['current_prompt'] = selected_prompt
    
    with col2:
        st.subheader("提示词编辑")
        if 'current_prompt' in st.session_state:
            prompt_dir = os.path.join(prompts_dir, st.session_state['current_prompt'])
            classifier_content, detector_content = load_prompt_content(prompt_dir)
            
            with st.form("prompt_edit_form"):
                st.text_input("提示词名称", value=st.session_state['current_prompt'], disabled=True)
                
                new_classifier = st.text_area(
                    "分类提示词",
                    value=classifier_content,
                    height=200,
                    help="用于判断文本是否属于该分类的提示词"
                )
                
                new_detector = st.text_area(
                    "实体抽取提示词",
                    value=detector_content,
                    height=200,
                    help="用于检测文本中相关线索的提示词"
                )
                
                submit_button = st.form_submit_button("保存修改")
                delete_button = st.form_submit_button("删除", icon="🗑️")
                
                if submit_button:
                    try:
                        save_prompt_content(prompt_dir, new_classifier, new_detector)
                        st.success("提示词修改已保存！")
                    except Exception as e:
                        st.error(f"保存提示词时发生错误：{str(e)}")
                        
                if delete_button:
                    try:
                        confirm_delete(st.session_state['current_prompt'])
                    except Exception as e:
                        st.error(f"删除提示词时发生错误：{str(e)}")
        else:
            st.info("请从左侧列表选择要编辑的提示词。")

@st.dialog("确定删除？")
def confirm_delete(item):
    st.write("提示词一旦删除将不可恢复！")
    if st.button("确定删除"):
        delete_prompt(item)
        st.session_state.pop('current_prompt', None)  # 删除当前选中的提示词
        st.rerun()  # 刷新页面
    if st.button("取消"):
        st.rerun()  # 刷新页面