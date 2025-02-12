import streamlit as st
from prompt_generator import PromptGenerator
from ui_pages import prompt_manager, prompt_designer, clue_detector, instructions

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
    ["首页","提示词管理器", "提示词设计器", "线索筛查器", "使用说明"]
)

# 根据选择显示不同页面
if page == "提示词管理器":
    prompt_manager.show()
elif page == "提示词设计器":
    prompt_designer.show()
elif page == "线索筛查器":
    clue_detector.show()
elif page == "使用说明":
    instructions.show()
else:  # 首页
    st.markdown("""
## 系统介绍

智能线索筛查系统是一套基于大模型的线索筛查系统，用于办案人员判断投诉举报内容是否符合线索筛查要求。

## 功能特性

- 线索筛查：根据规则库对线索进行分类和检测，并返回筛查结果。
- 分类器：根据规则库中的分类规则，对输入文本进行分类。
- 检测器：根据规则库中的检测规则，对输入文本进行线索判定是否符合筛查要求。
- 筛查提示词：每个监督点包含分类提示词和检测提示词，分别用于分类和检测。
- 提示词设计器：辅助用户通过对话方式设计筛查提示词（包括分类提示词和检测提示词）。

    """)
    st.image("assets/系统流程.png", caption="系统流程图", width=800)