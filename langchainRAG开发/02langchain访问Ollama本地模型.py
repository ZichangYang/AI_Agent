from langchain_ollama import OllamaLLM

from langchainRAG开发.LangChain访问阿里云千问 import model

model = OllamaLLM(model="qwen3:4b")
res = model.invoke(input="你是谁呀  你能做什么")
print(res)