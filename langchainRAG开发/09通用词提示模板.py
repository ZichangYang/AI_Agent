from click import prompt
from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt_template = PromptTemplate.from_template(
    "我的邻居姓{lastname}, 刚生了{gender}, 你帮我起个名字, 简单回答"
)
model = Tongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
# chain = prompt_template | model
#
# res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
# print(res)

prompt_text = prompt_template.format(lastname="张", gender="女儿")

res = model.invoke(input=prompt_text)
print(res)

