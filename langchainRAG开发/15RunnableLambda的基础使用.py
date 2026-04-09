from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

model = ChatTongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
str_parser = StrOutputParser()
first_prompt = PromptTemplate.from_template(
    "我邻居姓: {lastname}, 刚生了{gender}, 请你帮忙起名字,仅告知我名字, 无需额外信息"
)
second_prompt = PromptTemplate.from_template(
    "姓名{name}, 请帮我解析含义"
)

# 函数的入参: AIMessage -> dict ({"name": "XXX"})
my_func = RunnableLambda(lambda ai_msg : {"name": ai_msg.content})
chain = first_prompt | model | my_func | second_prompt | model | str_parser
for chunk in chain.stream({"lastname": " 张", "gender": "男孩"}):
    print(chunk, end=" ", flush=True)
