from google import genai
from google.genai import errors

# Apni asli API key yahan dalein
#client ->gemini client,

try:
    response=client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Expalin python."
    )
    print(response.text)
except errors.APIError as e:
    print ("Gemini API error",e.code)
    print(e.message)