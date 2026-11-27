from ollama import chat

response=chat(
    model="gemma3:1b",
    messages=[
        {
            "role":"user",
            "content":"Explain machine learing in one sentences."
        }
    ]
)
print(response.message.content)