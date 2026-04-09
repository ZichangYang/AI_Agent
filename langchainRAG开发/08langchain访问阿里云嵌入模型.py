from langchain_community.embeddings import DashScopeEmbeddings
model = DashScopeEmbeddings(
    model="qwen3-max",
    api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a",
)
# 不用invoke stream
print(model.embed_query("我讨厌你"))
