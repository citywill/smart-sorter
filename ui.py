import streamlit as st
from prompt_generator import PromptGenerator
from ui_pages import prompt_manager, prompt_designer, clue_detector, api

st.set_page_config(
    page_title="智能线索筛查系统",
    page_icon="🔍",
    layout="wide"
)

# 初始化提示词生成器
@st.cache_resource
def get_prompt_generator():
    return PromptGenerator()

if 'prompt_generator' not in st.session_state:
    st.session_state['prompt_generator'] = get_prompt_generator()

# 主页面标题
# st.title("🔍智能线索筛查系统")

st.sidebar.image("assets/jclogo.png")

st.sidebar.markdown("# 智能线索筛查系统")

# 侧边栏导航
page = st.sidebar.radio(
    "功能导航",
    ["首页", "线索筛查器","提示词管理器", "提示词设计器", "API接口文档"]
)

# 根据选择显示不同页面
if page == "提示词管理器":
    prompt_manager.show()
elif page == "提示词设计器":
    prompt_designer.show()
elif page == "线索筛查器":
    clue_detector.show()
elif page == "API接口文档":
    api.show()
else:  # 首页
    st.markdown("""
## 系统介绍

智能线索筛查系统是一套基于大模型的线索检测和关键实体识别系统，用于辅助办案人员判断文本内容是否符合线索筛查要求。

## 功能特性

- 🔍 线索筛查：根据规则库对线索进行分类、检测，判定文本是否符合筛查特征。
- 🧩 要素提取：并根据不同分类的筛查要求，提取线索的实体信息。
- 📝 提示词设计器：辅助用户通过对话方式设计筛查提示词。
- 🚀 API接口：提供线索筛查和分类检测的API接口，方便外部系统调用。

## 解决方案

- 🌍 公益诉讼监督：基于投诉举报等数据源的公益诉讼类线索监督。
- 📄 知识产权监督：基于投诉举报等数据源的知识产权类线索监督。
- 🚓 刑事监督：基于裁判文书、公安文书等案件数据发现立案、程序等问题线索。
- 👮‍♂️ 行政监督：基于行政裁判文书、执行文书等数据发现行政处罚、执行判决等问题线索。

## 系统流程图
""")
    st.image("assets/系统流程.png", caption="系统流程图", width=800)