from langchain_groq import ChatGroq
from dotenv import load_dotenv
import warnings

warnings.filterwarnings("ignore")

load_dotenv()

model = ChatGroq(
    temperature=1, model_name="llama-3.3-70b-versatile", max_completion_tokens=50
)

result = model.invoke("Tell me about Dhruv Rathee?")

print(result.content)


