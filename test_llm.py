from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.3
)

response = llm.invoke(
    "Create a short AI learning roadmap for a beginner."
)

print(response.content)