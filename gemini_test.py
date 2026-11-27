from google import genai

# Apni asli API key yahan dalein
#client ->gemini client,

interaction = client.interactions.create(
    model="gemini-3.6-flash",  # model ka naam check karein
    input="Expalin  machine learning in details.",
    generation_config={
        "temperature":1.0,
        "max_output_tokens":1000
    }
)
print(interaction.output_text)