from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:1b",
    base_url="http://192.168.10.121:11434",
    temperature=0
)

response = llm.invoke('Chào bro, bạn là ai?')
print(response.content)