import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv(override=True)

class LLMChat:
    def __init__(self):
        self.client = OpenAI(
            base_url=os.getenv("OLLAMA_API_BASE")+"/v1",
            api_key=os.getenv("OLLAMA_API_KEY"),  # ollama不需要api key，但openai客户端需要一个非空值
        )

    def chat(self, system_prompt: str, user_prompt: str, json_output: bool = False) -> str:
        """
        与大语言模型进行对话
        
        Args:
            system_prompt: 系统提示词
            user_prompt: 用户提示词
            json_output: 是否返回json格式
        
        Returns:
            模型的回答
        """
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        response = self.client.chat.completions.create(
            model=os.getenv("OLLAMA_MODEL_NAME"),
            messages=messages,
            temperature=1, # 越大越保守，越小越创造
            top_p=0.5, # 越大越保守，越小越创造
            response_format={"type": "json_object"} if json_output else None
        )
        
        return response.choices[0].message.content

def main():
    # 使用示例
    chat = LLMChat()
    
    # 示例1：普通对话
    system_prompt = "你是一个helpful的AI助手"
    user_prompt = "你好，请介绍一下你自己"
    response = chat.chat(system_prompt, user_prompt)
    print("普通对话回答:", response)
    
    # 示例2：JSON输出
    system_prompt = "你是一个数据分析师"
    user_prompt = "给我一些关于2024年科技趋势的数据，包括趋势名称和预测增长率"
    json_response = chat.chat(system_prompt, user_prompt, json_output=True)
    print("JSON格式回答:", json_response)

if __name__ == "__main__":
    main()
