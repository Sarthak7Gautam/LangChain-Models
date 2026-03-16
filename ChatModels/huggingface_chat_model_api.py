from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

load_dotenv()

llm = HuggingFaceEndpoint(
    task="text-generation",
    repo_id="openai/gpt-oss-20b",
)

model = ChatHuggingFace(llm=llm, temperature=0)

result = model.invoke([HumanMessage(content="Is John Cena the greatest WWE Wrestler?")])

print(result.content)
