import streamlit as st
from prompt_generator import PromptGenerator
from ui_pages import prompt_manager, prompt_designer, clue_detector, api

st.set_page_config(
    page_title="智能分类及实体抽取系统",
    page_icon="🔍",
    layout="wide"
)

st.markdown('<style>.stAppToolbar { display: None; }</style>', unsafe_allow_html=True)

# 初始化提示词生成器
@st.cache_resource
def get_prompt_generator():
    return PromptGenerator()

if 'prompt_generator' not in st.session_state:
    st.session_state['prompt_generator'] = get_prompt_generator()

# 主页面标题
st.sidebar.write("<h1>智能分类及实体抽取系统</h1>", unsafe_allow_html=True)

# 侧边栏导航
page = st.sidebar.radio(
    " ",
    ["系统介绍", "分类和实体抽取验证","提示词管理器", "提示词设计器", "API接口文档"]
)

# 根据选择显示不同页面
if page == "提示词管理器":
    prompt_manager.show()
elif page == "提示词设计器":
    prompt_designer.show()
elif page == "分类和实体抽取验证":
    clue_detector.show()
elif page == "API接口文档":
    api.show()
else:  # 首页
    st.markdown("""
#### 系统介绍

智能分类及实体抽取系统是一套基于大模型的文本分类和关键实体抽取系统，提供提示词生成、管理功能，并提供文本分类和实体抽取API接口。

#### 功能特性

- 🔍 **文本分类**：基于DeepSeek等先进模型的泛华能力，基于有限的提示词实现对文本进行较为精准的分类。
- 🧩 **实体抽取**：从各类文本中高效提取关键要素，包括人物、时间、地点、事件、金额等实体信息。
- 📝 **提示词生成和管理**：用户可根据自身的业务需求和文本处理任务，通过对话方式生成准确、专业的提示词。
- 🚀 **API 接口**：提供文本分类、实体抽取、提示词生成和管理等接口，方便与其他系统进行无缝集成。

#### 解决方案

- **辅助办案**：检察院在进行大数据法律监督过程中，通过智能分类及实体抽取系统，可快速对海量线索按照监督点分类初筛，并针对不同监督方向，有针对性的抽取要素，为检察官的案件审查和办理提供有力支持。
- **知识库建设**：在知识库建设过程中，需要对大量的文档资料进行整理和分类。系统可以对各类知识文档进行自动分类，方便知识的组织和管理。通过实体提取功能，提取文档中的关键知识点、概念、定义等信息，构建知识图谱，为知识的检索和应用提供基础。
- **政务热线**：政务热线每天会接到大量的市民提交的信息，系统能够对这些文本记录进行快速分类，如投诉建议、咨询求助、举报揭发等，同时提供转交方向建议。通过实体抽取，提取市民反映的问题类型、投诉对象、时间、地点等关键信息，帮助政务人员快速了解情况，及时进行处理和反馈。

""")
    st.markdown("""#### 系统流程图""")
    st.image("assets/系统流程.png", caption="系统流程图", width=800)