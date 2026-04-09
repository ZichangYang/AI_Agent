from openai import OpenAI
from pyexpat.errors import messages

# 1. 获取client对象, OpenAI类对象
client = OpenAI(
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 2. 调用模型
response= client.chat.completions.create(
    model="qwen1.5-110b-chat",
    messages=[
        {"role": "system", "content": "你是一个python专家, 并且不说废话简单回答"},
        {"role": "assistant", "content": "好的,我是编程专家并且话不多,你要问什么?"},
        {"role": "user", "content": "输出1-10的数字,使用python代码"}
    ],
    stream=True
)
# 3. 处理结果
for chunk in response:
    print(
        chunk.choices[0].delta.content,
        end=" ",   # 每一段之间用空格分割
        flush=True    # 立刻刷新缓冲区
    )