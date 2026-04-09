from sys import prefix

from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

example_template = PromptTemplate.from_template("单词{word}, 反义词:{antonym}")

example_data = [
    {"word": "大", "antoym":"小"},
    {"word": "上", "antoym":"下"}
]

few_shot_template = FewShotPromptTemplate(
    example_template=example_template,
    examples=example_data,
    prefix="告知我单词的反义词, 我提供如下实例:",
    suffix="基于前面的示例告诉我, {input_word}的反义词是?",
    input_variables=['input_word']
)

prompt_text = few_shot_template.invoke(input={"input_word":"左"}).to_string()
print(prompt_text)
model = Tongyi(model="qwen3-max",
               api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a",
               )
print(model.invoke(input=prompt_text))