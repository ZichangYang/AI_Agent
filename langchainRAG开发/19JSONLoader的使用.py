from langchain_community.document_loaders import JSONLoader
# # 读取名字
# loader = JSONLoader(
#     file_path="./data/stu.json",
#     jq_schema=".name"
# )

# 读取所有名字
# loader = JSONLoader(
#     file_path="./data/stus.json",
#     jq_schema=".[].name"
# )

#
loader = JSONLoader(
    file_path="./data/stu_json_lines.json",
    jq_schema=".name",
    text_content=False,
    # 告知他是一个jsonlines的文件
    json_lines=True
)
document = loader.load()
print(document)