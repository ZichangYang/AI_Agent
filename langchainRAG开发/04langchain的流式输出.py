from langchain_community.llms.tongyi import Tongyi
'''
invoke调用模型一次性返回完整结果
stream调用模型逐段流式输出
'''

model = Tongyi(
    model="qwen-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a",

)
res = model.stream(input = "你是谁")
for chunk in res:
    print(chunk, end=" ", flush=True)

