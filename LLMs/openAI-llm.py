## this code will not work because I have not purchased the OpenAI credit

from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model="gpt-3.5-turbo-instruct")

result = llm.invoke("What is the Capital of USA?")

print(result)
