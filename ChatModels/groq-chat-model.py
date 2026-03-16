from langchain_groq import ChatGroq
from dotenv import load_dotenv
import warnings

warnings.filterwarnings("ignore")

load_dotenv()

llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")

result = llm.invoke("How much Money Elon Musk have in Cash?")

print(result.content)
