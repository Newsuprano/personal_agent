import speech_recognition as sr

def start_audio_listener():
    # Initialize the recognizer class
    recognizer = sr.Recognizer()
    
    # Use the system's default microphone as the audio source
    with sr.Microphone() as source:
        print("Initializing... Calibrating for ambient background noise.")
        # Listen for 1 second to adjust energy threshold based on surroundings
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listener is active! Speak into your microphone now...")
        
        # Keep the script listening in a loop
        while True:
            try:
                # Capture live audio from the microphone
                audio_data = recognizer.listen(source, timeout=None, phrase_time_limit=None)
                print("Audio captured! Processing speech...")
                
                # Recognize speech using Google Web Speech API
                # You can swap this out for other local engines like CMU Sphinx
                text_output = recognizer.recognize_google(audio_data)
                print(f"Recognized Text: {text_output}")
                return text_output
                    
            except sr.UnknownValueError:
                # Occurs if audio is captured but cannot be parsed as words
                print("Could not understand the audio. Please try speaking clearly.")
                break
                
            except sr.RequestError as e:
                # Occurs if the API request fails (e.g., loss of internet connection)
                print(f"API Request failed; check internet connection. Error: {e}")
                break

    return ""

