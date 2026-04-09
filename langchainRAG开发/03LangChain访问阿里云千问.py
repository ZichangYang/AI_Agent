from langchain_community.llms.tongyi import Tongyi
from openai import OpenAI


# 用qwen-max 是大语言模型
model = Tongyi(
    model="qwen-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
res = model.invoke(input="你是谁")
print(res)

