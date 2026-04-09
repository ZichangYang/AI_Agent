"""
知识库
"""
from datetime import datetime
import hashlib
import os.path
import config_data as config
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

def check_md5(md5_str: str):
    """检查传入的md5字符串是否已经被处理过了
        return False 表示md5未被处理过  True表示已经处理过已有记录
    """
    if not os.path.exists(config.md5_path):
        # if进入表示文件不存在  没有处理过这个md5了
        open(config.md5_path, "w", encoding="utf-8").close()
        return False
    else:
        for line in open(config.md5_path, "r", encoding="utf-8").readlines():
            line = line.strip()  # 处理字符串前后的字符串和回车 去掉
            if line == md5_str:
                return True
        return False


def save_md5(md5_str: str):
    """将传入的md5字符串, 记录到文件内保存"""
    with open(config.md5_path, "w", encoding="utf-8") as f:
        f.write(md5_str + "\n")


def get_string_md5(input_str : str, encoding = "utf-8"):
    """将传入的字符串转换为md5字符串"""
    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    # 创建md5对象
    md5_obj = hashlib.md5()  # 得到md5对象
    md5_obj.update(str_bytes) # 更新内容(传入即将要转换的字节数组)
    md5_hex = md5_obj.hexdigest()  # 得到md5的十六进制字符串
    return md5_hex


class KnowledgeBaseService(object):
    def __init__(self):
        # 如果文件夹不存在则创建, 如果存在则跳过
        os.makedirs(config.persist_directory, exist_ok=True)
        # 向量存储的实例Chroma向量库对象
        self.chroma = Chroma(
            collection_name=config.collection_name,   # 数据库的表名
            embedding_function=DashScopeEmbeddings(
                model="text-embedding-v2",
                dashscope_api_key="sk-fdcb6ea2ac044d8a85ce3e0d73f1a52a"),
            persist_directory=config.persist_directory  #  数据库本地存储文件夹
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,   # 分割后的文本段最大长度
            chunk_overlap=config.chunk_overlap, # 连续文本段之间的字符重叠数量
            separators=config.separators, # 自然段落划分的符号
            length_function=len,  # 使用python自带的len函数左长度统计的依据
        )   # 文本分割器的对象

    def upload_by_str(self, data: str, filename):
        """将传入的字符串进行向量化, 存入向量数据库中"""
        # 先得到传入字符串的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已经存到知识库中"

        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "小曹"
        }

        self.chroma.add_texts(
            # iterable -> list
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks]
        )

        save_md5(md5_hex)
        return "[成功]内容已经成功载入向量库"


if __name__ == '__main__':
    service = KnowledgeBaseService()
    t = service.upload_by_str("杨梓畅", "testfile")
    print(t)