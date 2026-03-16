from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

document = [
    "Mr Beast is the most subscribed channel on the Youtube. He loves Animals and has a chocolate company called Feastables",
    "Dhruv Rathee is the best Youtuber",
    "I love WWE ",
    "For Fun I often watch YeahMad",
    "I love Gymming",
]

query = "Tell me something about Mr Beast"

doc_embeddings = embeddings.embed_documents(document)

query_embeddings = embeddings.embed_query(query)

scores = cosine_similarity([query_embeddings], doc_embeddings)[0]

index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

print(query)
print(document[index])
print("The Similarity Score is :", score)
