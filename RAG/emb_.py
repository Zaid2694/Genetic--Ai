from google import genai
import numpy as np

documents = [
    "Refund requests are allowed within 7 days",
    "Python classes happen monday to friday",
    "Student get 3 interview opporunties"
]
client = genai.Client()

questions = "Can I get my money back after a 5 days."
document_vector = []

for document in documents:
    result = client.models.embed_content(
        model="gemini-embedding-2", 
        contents=document 
    )
    vector = result.embeddings[0].values
    document_vector.append(vector)

question_result = client.models.embed_content(
    model="gemini-embedding-2",  
    contents=questions
)
question_vector = question_result.embeddings[0].values

def cosine_similaarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

for document, vector in zip(documents, document_vector):
    score = cosine_similaarity(question_vector, vector)
    print(round(score, 3), document)
