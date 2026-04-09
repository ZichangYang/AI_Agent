from langchain_community.chat_models import ChatTongyi
from langchain_community.llms.tongyi import Tongyi
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
# 字符串输出解析器
parser = StrOutputParser()
# 可以将AIMessage类型转换为基础字符串
# 可以加入chain作为组件存在
# invoke | stream | 初始输入 | 提示词模板 | 模型 | 数据处理 | 提示词模板 | 模型 | 解析器 | 结果
#  上一个模型的输出结果应该作为提示词模板的输入  构建下一个提示词 用来二次调用模型
model = ChatTongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
prompt = PromptTemplate.from_template(
    "我的邻居姓{lastname}, 刚生了{gender}"
)
chain = prompt | model | parser | model | parser
res:AIMessage = chain.invoke({"lastname": "张", "gender": "女儿"})
print(res)


