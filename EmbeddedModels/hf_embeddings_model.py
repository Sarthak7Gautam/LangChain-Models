## Downloading this repo_id model because it is very low size

from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text = "Dhruv Rathee is the best Youtuber"

vector = embedding.embed_query(text)

print(str(vector))
