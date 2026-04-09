from itertools import chain

from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate

# 创建所需的解析器
str_parser = StrOutputParser()
# 模型输出的AIMessage转换成字典提交给下一个提示词模板 是一个中间的枢纽
json_parser = JsonOutputParser()

# 模型创建
model = ChatTongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)

# 第一个提示词模板
first_promt = PromptTemplate.from_template(
    "我邻居姓:{lastname}, 刚生了{gender}, 请帮忙起名字, 并封装为JSON格式给我. key是name, value就是你起的名字"
)

# 第二个提示词模板
second_promt = PromptTemplate.from_template(
    "姓名:{name}, 请帮我解析含义"
)

chain = first_promt | model | json_parser | second_promt | model | str_parser
res = chain.invoke({"lastname": "杨", "gender": "女儿"})
print(res)
print(type(res))



