import pyttsx3
from gtts import gTTS
#from playsound import playsound
import os
from playsound import playsound

def text_to_speech(sentence:str) :
# Initialize the speech engine
    engine = pyttsx3.init()

# Optional: Adjust the speed and volume
    engine.setProperty('rate', 150)    # Speed of speech (words per minute)
    engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)

# Queue the text you want spoken
    engine.say(sentence)

# Process and run the audio queue
    engine.runAndWait()

def text_to_speak(sentence: str):
    text_to_say = sentence
    language = 'en'

    tts = gTTS(text=text_to_say, lang=language, slow=False)
    audio_file = "temp_voice.mp3"
    tts.save(audio_file)

    try:
        playsound(audio_file)
    finally:
        if os.path.exists(audio_file):
            os.remove(audio_file)