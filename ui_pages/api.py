import streamlit as st
import os

def show():
    st.header("API接口文档")
    
    readme_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "api.md")
    
    try:
        with open(readme_path, "r", encoding="utf-8") as f:
            readme_content = f.read()
            st.markdown(readme_content)

    except Exception as e:
        st.error(f"读取API接口文档时发生错误：{str(e)}")
