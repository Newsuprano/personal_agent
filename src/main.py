from google import genai
from google.genai import types

from skills.get_weather import get_weather
from skills.calculator import calculator
from speech_to_text import start_audio_listener
from text_to_speech import text_to_speech, text_to_speak

client = genai.Client()
model = "gemini-3.1-flash-lite"

user_request = start_audio_listener()

response = client.models.generate_content(
    model = model,
    contents = user_request,
    config = types.GenerateContentConfig(
        tools=[get_weather, calculator] 
    )
)

print(response.text)
text_to_speak(response.text)