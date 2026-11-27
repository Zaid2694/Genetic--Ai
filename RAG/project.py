from google import genai
import numpy as np

client=genai.Client()

documents = [
    "Refund requests are allowed within 7 days",
    "Python classes happen monday to friday",
    "Student get 3 interview opporunties",
    "Course access is avaiable for 6 months"
]
questions = "What is the average placement pakages  ?"

# 1. create document embeeding
document_vectors = []
for document in documents:
    result = client.models.embed_content(
        model="gemini-embedding-2", 
        contents=document 
    )
    vector = result.embeddings[0].values
    document_vectors.append(vector)
question_result = client.models.embed_content(
    model="gemini-embedding-2",  
    contents=questions
)
question_vector = question_result.embeddings[0].values


# 3 Compare similarity

def cosine_similaarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

scores = []

for document, vector in zip(documents, document_vectors):
    score = cosine_similaarity(question_vector, vector)
    scores.append(score)         
    
# 4. Retrieve best chunk

best_index=np.argmax(scores)
best_document=documents[best_index]

best_index = np.argmax(scores)
print( best_document)

# 5. send retrived chunk into LLM

prompt=f"""
 Answer the question using only context below.

 Context:
 {best_document}

Question:
{questions}
"""

# 6. Generate final answer

response=client.models.generate_content(
     model="gemini-3.6-flash",
     contents=prompt
    
)

print("\nFinal Answer: ")
print(response.text)