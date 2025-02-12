import streamlit as st
import os

def show():
    st.header("使用说明")
    
    readme_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "instructions.md")
    
    try:
        with open(readme_path, "r", encoding="utf-8") as f:
            readme_content = f.read()
            st.markdown(readme_content)

    except Exception as e:
        st.error(f"读取使用说明文件时发生错误：{str(e)}")
