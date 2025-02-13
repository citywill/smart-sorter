import streamlit as st
import json
from detector import detect_content

def show():
    """显示线索筛查页面"""
    st.header("线索筛查")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("线索输入")
        
        # 创建表单
        with st.form("clue_input_form"):
            # 线索内容输入框
            clue_content = st.text_area(
                "请输入线索内容",
                height=300,
                help="请输入要筛查的线索内容"
            )
            
            # 示例内容
            st.markdown("""
            **示例内容：**
            ```
            投诉人反映，在北京市海淀区中关村大街123号的某电子产品商场购买了一部手机，
            价格5999元。使用一周后发现是假冒品牌产品，要求商家退款但遭到拒绝。
            经查，该商家已有多起类似假冒商品的投诉记录。
            ```
            """)
            
            # 提交按钮
            submit_button = st.form_submit_button("开始筛查")
    
    with col2:
        st.subheader("筛查结果")
        
        # 处理表单提交
        if submit_button:
            if not clue_content:
                st.error("请输入线索内容")
                return
                
            try:
                # 调用筛查函数
                result = detect_content(clue_content)
                result_data = json.loads(result)
                
                # 检查是否有错误
                if "error" in result_data:
                    st.error(result_data["error"])
                    return
                    
                # 检查是否有消息
                if "message" in result_data:
                    st.warning(result_data["message"])
                    return
                
                # 显示筛查结果
                detection_results = result_data.get("data", [])
                if not detection_results:
                    st.warning("未找到任何匹配的分类")
                    return
                
                # 使用手风琴展示每个分类的结果
                for idx, result in enumerate(detection_results):
                    with st.expander(f"▶ {result['classify']}", expanded=True):
                        # 显示分类推理过程
                        st.markdown("**分类推理过程：**")
                        st.info(result["reason"])
                        
                        # 显示实体抽取结果
                        st.markdown("**实体抽取结果：**")
                        
                        # 检查是否有错误
                        if "error" in result:
                            st.error(result["error"])
                            continue
                            
                        # 格式化实体抽取结果
                        entities_json = json.dumps(
                            result["entities"],
                            ensure_ascii=False,
                            indent=2
                        )
                        st.markdown(f"```json\n{entities_json}\n```")
                
            except Exception as e:
                st.error(f"筛查过程中发生错误：{str(e)}")
        else:
            # 显示提示信息
            st.info('请在左侧输入线索内容并点击"开始筛查"按钮')
