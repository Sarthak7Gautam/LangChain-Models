from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="nothing change it later",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm, temperature=0, max_new_tokens=50)

result = model.invoke("Is John Cena the greatest WWE Wrestler")

print(result.content)
