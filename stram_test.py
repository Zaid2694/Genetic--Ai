from google import genai

# Apni asli API key yahan dalein

#client ->gemini client,

stream = client.interactions.create(
    model="gemini-3.6-flash",  # model ka naam check karein
    input="""
    Explain politice in imran khan.
    Give me 10 paragraphs with examples.
    """,
    stream=True
)
for event in stream:
    if event.event_type=="step.delta":
        if event.delta.type=="text":
            print(event.delta.text,end="",flush=True)