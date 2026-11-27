from google import genai
import numpy as np

client=genai.Client()

documents = [
    "Refund requests are allowed within 7 days",
    "Python classes happen monday to friday",
    "Student get 3 interview opporunties",
    "Course access is avaiable for 6 months"
]
questions = "How many intreview oopurtuies can I get?"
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

scores = []

for document, vector in zip(documents, document_vector):
    score = cosine_similaarity(question_vector, vector)
    scores.append(score)         
    

best_index = np.argmax(scores)
best_doc = documents[best_index]   # ✅ documents (list) se liya
print( best_doc)

# scores=[]

# for document in documents:
#     score=cosine_similaarity(
#         question_vector,
#         vector
#     )
#     scores.append(score)
# best_index=np.argmax(scores)
# best_doc=document[best_index]
# print(best_doc)
