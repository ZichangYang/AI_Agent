from langchain_community.vectorstores import Chroma
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.document_loaders import CSVLoader




# 给他模型对象
vector_store = Chroma(
   collection_name="test",
    embedding_function=DashScopeEmbeddings(
        model="text-embedding-v2",
        dashscope_api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"
    ),
    persist_directory="./chroma__db"
)

loader = CSVLoader(
    file_path="./data/info.csv",
    encoding="utf-8",
    source_column="source",  # 指定本条数据的来源是哪里
)

documents = loader.load()
# id1 id2 id3 id4 ...
# 向量存储的 新增、删除、检索
vector_store.add_documents(
    documents=documents,  # 被添加的文档，类型：list[Document]
    ids=["id" + str(i) for i in range(1, len(documents) + 1)]  # 给添加的文档提供id（字符串）  list[str]
)

# 删除  传入[id, id...]
vector_store.delete(["id1", "id2"])

# 检索 返回类型list[Document]
result = vector_store.similarity_search(
    "瑞达法",
    3  # 检索的结果要几个
)

print(result)