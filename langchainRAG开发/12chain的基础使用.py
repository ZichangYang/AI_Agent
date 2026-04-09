from langchain_classic.chains.question_answering.refine_prompts import chat_qa_prompt_template
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人, 可以作诗"),
        MessagesPlaceholder("history"),
        ("human", "请再来一首唐诗"),
    ]
)

history_data = [
    ("human", "你来写一个唐诗"),
    ("ai", "床前明月光，疑是地上霜，举头望明月，低头思故乡"),
    ("human", "好诗再来一个"),
    ("ai", "锄禾日当午，汗滴禾下锄，谁知盘中餐，粒粒皆辛苦"),
]

model = ChatTongyi(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
)
# 组成链  每一个组件都是Runnable接口的子类
chain = chat_prompt_template | model
# 通过链调用invoke或stream
# res = chain.invoke({"history": history_data})
# print(res.content)

# 通过stream
res = chain.stream({"history": history_data})
for r in res:
    print(r.content, end=" ", flush=True)





