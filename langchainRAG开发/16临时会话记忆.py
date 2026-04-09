from email.message import Message

from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory

model = ChatTongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
#prompt = PromptTemplate.from_template(
#     "你需要根据会话历史回应用户问题. 对话历史: {chat_history}, 用户提问: {input}, 请回答"
# )
prompt = ChatPromptTemplate.from_template(
    [
        ("system", "你需要根据会话历史回应用户问题. 对话历史:"),
        MessagesPlaceholder("chat_history"),
        ("human", "请回答如下问题:{input}")
        ]
)
str_parser = StrOutputParser()
base_chain = prompt | model | str_parser

store = {}   # key就是session, value就是InMemooryChatMessageHistory类对象
# 实现通过会话id获取InMemooryChatMessageHistory类对象
def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

#  创建一个新的链, 对原有链功能进行增强, 自动附加历史信息
conversation_chain = RunnableWithMessageHistory(
    base_chain,  # 被增强的原有的chain
    get_history, # 通过会话id获取InMemoryChatMessageHistory类对象
    input_messages_key="input", # 表示用户输入在模板中的占位符
    history_messages_key="chat_history"   # 表示用户输入在模板中的占位符
)
if __name__ == '__main__':
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }

    res  = conversation_chain.invoke({"input": "小明有2条狗"}, session_config)
    print("第一次执行", res)
    res  = conversation_chain.invoke({"input": "小红有4条猫"}, session_config)
    print("第二次执行", res)

    res  = conversation_chain.invoke({"input": "一共有几个宠物呢"}, session_config)
    print("第三次执行", res)
