from openai import OpenAI
from pyexpat.errors import messages

# 1. 获取client对象, OpenAI类对象
client = OpenAI(
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 示例数据
example_data = {
    '新闻报道': '今日',
    '财务报告': '年度财务报告',
    '公司公告': '宣布',
    '分析师报告': '行业分析报告'
}
# 分类列表
example_types = ['新闻报道', '财务报道', '公司公告', '分析师报告']

questions = [
    "今日",
    "宣布",
    "负债",
    "最新分析报告",
    "小明"
]
# 2. 调用模型
messages=[
        {"role": "system", "content": "你是一个金融专家, 将文本分类为:['新闻报道', '财务报道', '公司报告', '分析师报告'],不清楚的分类为'不清楚类别'"},
    ]
for key, value in example_data.items():
    messages.append({"role": "user", "content": value})
    messages.append({"role": "assistant", "content": key})
# 3. 处理结果
for q in questions:
    # 向模型发起询问
    response = client.chat.completions.create(
        model="qwen1.5-110b-chat",
        messages=messages+[{"role": "system", "content":f"按照示例, 回答这段文本的分类类别:{q}" }]
    )
    print(response.choices[0].message.content)